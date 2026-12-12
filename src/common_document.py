"""Pure, shared QASPER document schema and qasper-length-v1 serialization.
Only clean records are accepted. No filesystem, retrieval, scoring or model calls.
"""
from dataclasses import dataclass
import json
import re

VIEWS = ("canonical", "plain", "markdown")
SCHEMA = "qasper-length-v1"


def require(condition, error):
    if not condition:
        raise ValueError(error)


def _fields(obj, keys):
    require(type(obj) is dict and set(obj) == set(keys), "Unexpected or missing field")


def _id(value):
    require(type(value) is str and re.fullmatch(r"[A-Za-z0-9._-]+", value)
            and value not in (".", ".."), "Invalid source ID")
    return value


def _text(s):
    require(type(s) is str, "Source text must be a string")
    s.encode("utf-8", errors="strict")
    return s.replace("\r\n", "\n").replace("\r", "\n")


def parse_record(line):
    """Reject duplicate keys, even in nested objects."""
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), "Duplicate key")
        return result
    return json.loads(line, object_pairs_hook=unique)


@dataclass(frozen=True, slots=True)
class Question:
    paper_id: str
    question_id: str
    question: str

    @classmethod
    def from_record(cls, obj):
        _fields(obj, ("paper_id", "question_id", "question"))
        require(_text(obj["question"]).strip(), "Empty question")
        return cls(_id(obj["paper_id"]), _id(obj["question_id"]), obj["question"])


@dataclass(frozen=True, slots=True)
class Block:
    paper_id: str
    pointer: str        # zero-based JSON Pointer within the clean paper
    kind: str
    original: str | None
    section: int | None = None  # one-based, same number as the printed section ID
    path: tuple[str, ...] = ()
    caption: int | None = None

    @property
    def uid(self):
        return self.paper_id + "#" + self.pointer

    @property
    def text(self):
        return _text(self.original if self.original is not None else "")

    @property
    def parent_path(self):
        return self.path[:-1] if self.kind == "heading" else self.path

    @property
    def visual_available(self):
        return False if self.kind == "caption" else None


@dataclass(frozen=True, slots=True)
class Span:
    block: Block
    start: int          # half-open Unicode character offsets in the rendered view
    content_start: int  # excludes prefixes and source markers
    end: int


@dataclass(frozen=True, slots=True)
class View:
    name: str
    text: str
    spans: tuple[Span, ...]

    def sources(self, start, end):
        """Map an arbitrary character interval to overlapping non-markup content."""
        require(0 <= start <= end <= len(self.text), "Invalid interval")
        return tuple(s.block for s in self.spans
                     if max(start, s.content_start) < min(end, s.end))


@dataclass(frozen=True, slots=True)
class Document:
    paper_id: str
    blocks: tuple[Block, ...]

    @classmethod
    def from_record(cls, obj):
        _fields(obj, ("paper_id","title","abstract","full_text","figures_and_tables"))
        pid = _id(obj["paper_id"])
        blocks = []
        for field in ("title","abstract"):
            _text(obj[field])
            blocks.append(Block(pid, "/"+field, field, obj[field]))
        require(type(obj["full_text"]) is list and type(obj["figures_and_tables"]) is list,
                "Expected section and caption lists")
        for i, part in enumerate(obj["full_text"]):
            _fields(part, ("section_name","paragraphs"))
            name = part["section_name"]
            label = _text(name) if name is not None else ""
            path = tuple(t.strip() for t in label.split(":::")) if label.strip() else ()
            base = f"/full_text/{i}/"
            blocks.append(Block(pid,base+"section_name","heading",name,i+1,path))
            require(type(part["paragraphs"]) is list, "Expected paragraph list")
            for j, paragraph in enumerate(part["paragraphs"]):
                _text(paragraph)
                blocks.append(Block(pid,base+f"paragraphs/{j}","paragraph",paragraph,i+1,path))
        for k, image in enumerate(obj["figures_and_tables"]):
            _fields(image, ("caption",))
            _text(image["caption"])
            blocks.append(Block(pid,f"/figures_and_tables/{k}/caption","caption",
                                image["caption"],caption=k+1))
        return cls(pid,tuple(blocks))

    def render(self, name):
        require(name in VIEWS, "Unknown view")
        items, spans = [], []
        cursor = 0
        for b in self.blocks:
            value = b.text
            blank = not value.strip()
            if (blank and (b.kind != "heading" or name=="canonical")) or (
                    b.kind=="caption" and name=="canonical"):
                continue
            prefix = ""
            if name != "canonical":
                if b.kind=="title":
                    prefix = ("# " if name=="markdown" else "") + f"[D:{b.paper_id}] "
                elif b.kind=="abstract":
                    prefix = "[A] "
                elif b.kind=="heading":
                    if name=="markdown" and not blank:
                        prefix = "#"*(1+len(b.path))+" "
                    prefix += f"[S{b.section}]" + ("" if blank else " ")
                elif b.kind=="caption":
                    prefix = f"[C{b.caption}] "
            rendered = prefix + ("" if blank else value)
            start = cursor + (2 if items else 0)
            cursor = start + len(rendered)
            spans.append(Span(b,start,start+len(prefix),cursor))
            items.append(rendered)
        return View(name,"\n\n".join(items),tuple(spans))


def clean_pair(question, paper):
    """Strict join. A question can only address its own paper."""
    q, doc = Question.from_record(question), Document.from_record(paper)
    require(q.paper_id == doc.paper_id, "Cross-paper join")
    return q, doc
