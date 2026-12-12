import sys,json,sqlite3,hashlib,tempfile,shutil
from pathlib import Path
def deny(event,args):
 if event in ('socket.connect','subprocess.Popen'):raise RuntimeError('offline')
sys.addaudithook(deny)
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import resume26 as r
sys.argv=['resume26.py','--dataset','final','--system','both','--budget','all','--live','--resume','--worker','judge']
p=r.prepare()
import study_calls as sc,judge_a02 as a
d=Path('runs/step26/A02')
for seal in p.glob('*.seal'):
 for k,h in json.loads(seal.read_bytes()).items():
  assert hashlib.sha256((p/(k+'.initial.json' if '.initial.' in seal.name else k)).read_bytes()).hexdigest()==h
r.release_ops.verify_initial(p)
db=sqlite3.connect((p/'judge_calls.sqlite').as_uri()+'?mode=ro',uri=True)
first=a.replay(db)
blind=json.loads((p/'blind.json').read_bytes())
assert len(blind)==len(json.loads((p/'scores.json').read_bytes()))==1200
changes=[]
audit=[]
def scores(x):return [x['correctness'],x['completeness']] if x else None
def blocked(*args):raise AssertionError('dispatch')
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'copy.sqlite'
 shutil.copyfile(d/'original.sqlite',f)
 c=sc.Calls(f,'judge',blocked,9500000)
 assert len(c.states)==50 and set(c.states)=={'done'} and c.total==378207
 for job,seq,raw in db.execute("select job,seq,value from outcome where seq<=63 and state!='retry' order by seq"):
  n,v=first[job]
  assert n==db.execute('select min(seq) from charges where job=?',(job,)).fetchone()[0]
  assert c.run(job,r.study.judge(*blind[job]))==v
  old=scores(json.loads(raw))
  row=dict(original_seq=seq,selected_seq=n,old=old,new=scores(v))
  audit.append(row)
  if old and old!=scores(v):changes.append(row)
 assert len(audit)==50 and sum(x['old'] is None for x in audit)==8
 c.ledger.close()
print('changes',changes)
base=dict(correctness=0,completeness=4,justification='x'*1200)
def parse(x,stop='end_turn'):
 return sc.parse('judge',dict(model=a.CFG['judge']['model'],stop_reason=stop,content=[dict(type='text',text=x if isinstance(x,str) else json.dumps(x))]))
assert parse(base)==base
for x in ['{','{"correctness":1,"correctness":2,"completeness":0,"justification":"x"}',base|dict(extra=1),base|dict(correctness=True),base|dict(completeness=5),base|dict(correctness=-1),base|dict(completeness=2.0),base|dict(justification='  '),base|dict(justification=None),{},base]:
 try:parse(x,'max_tokens' if x is base else 'end_turn')
 except ValueError:continue
 raise AssertionError('validation')
assert sc.systemic(['missing']*3) and sc.systemic(['missing']*8+['done']*42) and sc.systemic(['missing']*20+['done']*180)
assert not sc.systemic(['done']*50)
print('PASS',len(audit),len(changes),sum(x['original_seq']!=x['selected_seq'] for x in audit))
out=d/'replay.json'
data=json.dumps(audit,indent=2)
if out.exists():assert out.read_text()==data
else:out.write_text(data)
