"""System B: lexical section ranking over the immutable common Markdown view."""
from dataclasses import dataclass
import json
from pathlib import Path
import re
import unicodedata

from common_document import require

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT/"config/system_b.v1.json").read_bytes())
STOP = frozenset(CFG["stopwords"])
TOKEN = re.compile(CFG["token_pattern"])
CUES = set(CFG["cue_words"] + CFG["cue_symbols"])
SEP = CFG["separator"]


def words(text):
    norm = unicodedata.normalize("NFKC", text).casefold()
    norm = re.sub(r"n['’]t\b", " not", norm)
    return TOKEN.findall(norm)


def terms(text):
    return frozenset(words(text)) - STOP


def query(text):
    raw = words(text)
    cue = any(t in CUES or t[0].isdecimal() for t in raw)
    cue |= any(a+" "+b in CFG["cue_phrases"] for a,b in zip(raw,raw[1:]))
    return (frozenset(raw) - STOP, cue)


@dataclass(frozen=True)
class Section:
    paper: str
    sid: str
    order: int
    head: object
    body: tuple
    heading_terms: frozenset
    body_terms: frozenset
    caption: bool


def prepare(doc):
    view = doc.render("markdown")
    require(view.spans and view.spans[0].block.kind == "title", "Missing title")
    groups = []
    for pos, span in enumerate(view.spans[1:], 1):
        b = span.block
        if b.kind == "paragraph":
            require(groups and groups[-1][2] is not None and
                    groups[-1][2].block.section == b.section, "Orphan paragraph")
            groups[-1][3].append(span)
        elif b.kind == "heading":
            groups.append((f"S{b.section}", pos, span, []))
        elif b.kind in ("abstract", "caption"):
            groups.append(("A" if b.kind == "abstract" else f"C{b.caption}", pos, None, [span]))
        else:
            raise ValueError("Unsupported source kind")
    units = []
    for sid, order, heading, body in groups:
        if not body:
            continue
        path = heading.block.path if heading else ()
        units.append(Section(doc.paper_id, sid, order, heading, tuple(body),
                             terms(" ".join(path)), terms("\n".join(s.block.text for s in body)),
                             body[0].block.kind == "caption"))
    require(units and len({u.sid for u in units}) == len(units), "Invalid section IDs")
    return view, tuple(units)


def rank(pid, units, q):
    tokens, cue = q
    d = len(tokens) or 1
    result = []
    for u in units:
        require(pid == u.paper, "Cross-paper section")
        h, b = sorted(tokens & u.heading_terms), sorted(tokens & u.body_terms)
        t = int(cue and u.caption)
        numerator = 4*len(h) + len(b) + d*t
        result.append((u, dict(section_id=u.sid, source_order=u.order,
                         path=list(u.head.block.path) if u.head else [],
                         H=len(h)/d, B=len(b)/d, T=t, heading_hits=h, body_hits=b,
                         numerator=numerator, denominator=d, score=numerator/d)))
    return sorted(result, key=lambda pair: (-pair[1]["numerator"], pair[0].order, pair[0].sid))


def reference(span, start, end):
    """start and end bound the emitted block, including its marker, in evidence."""
    b = span.block
    first = start + span.content_start - span.start
    count = end-first
    require(0 <= count <= len(b.text), "Invalid reference")
    return dict(pointer=b.pointer, kind=b.kind, section=b.section,
                markdown_chars=[span.content_start,span.content_start+count],
                source_chars=[0,count], evidence_chars=[first,end],
                partial=count < len(b.text))


def assemble(view, ranked, cap, enc):
    """Try one full section at a time. Never append an orphan heading or marker."""
    title = view.spans[0]
    pid = title.block.paper_id
    evidence = view.text[:title.end]
    require(len(enc.encode_ordinary(evidence)) < cap, "No space after title")
    refs = [reference(title, 0, len(evidence))]
    selected, skipped = [], []
    seen, pointers = set(), set()
    stop = "no_more_sections"
    for u, info in ranked:
        require(u.paper == pid, "Cross-paper evidence")
        body = []
        for s in u.body:
            key = s.block.text
            if s.block.pointer in pointers or key in seen:
                skipped.append(s.block.pointer)
                continue
            pointers.add(s.block.pointer)
            seen.add(key)
            body.append(s)
        if not body:
            continue
        blocks = ([u.head] if u.head else []) + body
        candidate = evidence
        bounds = []
        for s in blocks:
            begin = len(candidate)+len(SEP)
            candidate += SEP + view.text[s.start:s.end]
            bounds.append((s, begin, len(candidate)))
        ids = enc.encode_ordinary(candidate)
        clipped = len(ids) > cap
        if clipped:
            candidate = enc.decode_bytes(ids[:cap]).decode("utf-8", errors="ignore")
            while candidate and len(enc.encode_ordinary(candidate)) > cap:
                candidate = candidate[:-1]
            require(candidate.startswith(evidence), "Non-prefix evidence")
        retained = []
        for s, begin, end in bounds:
            if s is u.head:
                if len(candidate) < end:
                    break
            else:
                content = begin+s.content_start-s.start
                if not candidate[content:min(end,len(candidate))].strip():
                    break
            retained.append((s, begin, min(end,len(candidate))))
        if len(retained) <= int(u.head is not None):
            stop = "insufficient_space_for_heading_and_body"
            break
        evidence = candidate[:retained[-1][2]]
        refs.extend(reference(s, lo, hi) for s,lo,hi in retained)
        selected.append(dict(section_id=u.sid, path=info["path"], score=info["score"],
                             block_pointers=[s.block.pointer for s,_,_ in retained],
                             truncated=clipped))
        if clipped or len(ids) == cap:
            stop = "section_cut" if clipped else "exact_section_boundary"
            break
    used = len(enc.encode_ordinary(evidence))
    require(selected and 0 < used <= cap, "No evidence or cap exceeded")
    gross = sum(r["source_chars"][1] for r in refs)
    require(len({r["pointer"] for r in refs}) == len(refs), "Repeated source block")
    return dict(paper_id=pid, cap=cap, used=used, unused=cap-used, selected=selected,
                evidence=evidence, source=refs, stop=stop, skipped_duplicates=skipped,
                unique_source_chars=gross, overlap_source_chars=0)
