"""Optional archive-to-cache comparison. Supply the parent directory of the three older packages."""
import json,sys,hashlib
from pathlib import Path
src=Path(__file__).resolve().parent
previous=Path(sys.argv[1])
from lab import need,strip, raw,view_of,inspect
from collections import Counter
records=[]
files={}
def load(name):
    t=(previous/name).read_bytes()
    files[name]=hashlib.sha256(t).hexdigest()
    return json.loads(t) if not name.endswith('jsonl') else [json.loads(k) for k in t.splitlines()]
base='NOOPEDIA_ATOM_R2_OFFLINE_TESTS/'
cat=load(base+'inputs/catalog.json')
def add(key,p):
    if not p['atoms']:return
    refs=set()
    for a in p['atoms']: strip(a,refs,[])
    records.append((key,p,view_of(p,{k:{"name":k} for k in refs})[0]))
for r in load(base+'inputs/cases.jsonl'):
    if r['expected']=='PASS':
        p=r['packet']
        need(inspect(raw(p),cat,review=r['review'])[0]=='PASS',r['id'])
        add('QC-'+r['id'],p)
for r in load(base+'inputs/meaning.json'): add('QM-'+r['id'],r['packet'])
for r in load(base+'results/examples.json'):
    if r.get('verdict')=='PASS' and r.get('test_envelope'):add('QX-'+r['example'],r['test_envelope'])
for arm,r in load("NOOPEDIA_R2_REAL_KNOWLEDGE_CYCLE/results/runs.json").items():
    for k,item in r['results'].items():
        if 'packet' in item:records.append(('RC-'+k,item['packet'],item['reader_input']))
for n in range(1,9):
    for r in load(f"NOOPEDIA_R2_EXP_01_08/results/exp{n:02}.json")['rows']:
        records.append((r['case']['id'],r['packet'],r['view']))
print(Counter(k[:2] for k,*_ in records))
print(len(records),len(set(k for k,*_ in records)))
need((src/'baseline.json').read_bytes()==raw(dict(original_sha256=files,records=records)), 'baseline mismatch')
print('Matched the supplied historical cache exactly.')
