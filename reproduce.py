"""Read only packaged results. No API, model, credentials or original project required."""
import sys,json,hashlib,math,csv
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'src'))
def offline(event,args):
 if event in ('socket.connect','subprocess.Popen'):raise RuntimeError('Offline only')
sys.addaudithook(offline)
if not __debug__:raise SystemExit('Do not use -O')
for line in (root/'SHA256SUMS.txt').read_text().splitlines():
 h,f=line.split('  ',1)
 assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
from study_analysis import analyze
from evaluation import answer_f1
def load(p):return json.loads((root/p).read_bytes())
def lines(p):return [json.loads(x) for x in (root/p).read_text(encoding='utf8').splitlines()]
r=load('results/conditions.json')
a=load('results/analysis.json')
s=load('config/study.a01.json')['evaluation']['bootstrap']
refs={x['question_id']:x for x in lines('data/eval/annotations/evaluation_references.jsonl')}
text={x['job']:x for x in lines('results/content.jsonl')}
assert len(r)==len(text)==1200 and len(refs)==200
assert len(set(x['paper_id'] for x in r))==159
assert len(set(x['job'] for x in r))==1200
for x in r:
 t=text[x['job']]
 q=x['question_id']
 assert x['used']+x['unused']==x['cap'] and 0<x['used']<=x['cap']
 assert x['paper_id']==refs[q]['paper_id']
 assert math.isclose(answer_f1([refs[q]],{q:t['answer']})['Answer F1'],x['answer_f1'],abs_tol=1e-12)
 for k in ('correctness','completeness'):assert t['judge'][k]==x[k] and type(x[k]) is int and 0<=x[k]<=4
def compare(x,y):
 if isinstance(x,dict):
  assert x.keys()==y.keys()
  for k in x:compare(x[k],y[k])
 elif isinstance(x,list):
  assert len(x)==len(y)
  for u,v in zip(x,y):compare(u,v)
 elif isinstance(x,float):assert math.isclose(x,y,abs_tol=1e-12,rel_tol=1e-12)
 else:assert x==y
out=analyze(r,a['plan'],s)
for k in out:compare(out[k],a[k])
with (root/'results/attempts.csv').open(encoding='utf-8-sig') as f:attempts=list(csv.DictReader(f))
for role in ('generation','judging'):
 g=[x for x in attempts if x['role']==role]
 assert len(g)==a[role]['attempts'] and set(x['job'] for x in g)==set(text)
 assert sum(int(x['committed_micro_usd']) for x in g)==a[role]['committed']
 for k,target in [('total_input','input_tokens'),('output','output_tokens')]:assert sum(int(x[k]) for x in g)==a[role][target]
 assert math.isclose(sum(float(x['estimated_usd']) for x in g),float(a[role]['usd']))
print('PASS: package hashes, official F1 x1200, judge scores, all cells, paired comparisons, bootstrap intervals, usage and cost')
print(json.dumps(out,indent=2))
