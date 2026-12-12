"""Reproduce the two sealed stages, then generate and score later questions."""
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
from datetime import date
from decimal import Decimal
from exp09_author import freeze
from exp09_reader import read
from lab import need,hashed,raw,wire,admit

PACKETS='6c492fb51cfa7bc64ad3eb174422a2eb1582ab3675234318dc7680c41f7ddef2'
READINGS='0d1738d8631ebc71dafc27237936c67396cc0815f28783c633ab9dc1c13ae186'
DRAW='c9c05f434cb5eee7f3a4f289af7864912c5c00c386e1a8cd2d33eca7ca5efab3'


def isolated_read(views):
    script = """import json,sys
sys.path.insert(0,sys.argv[1])
from exp09_reader import read
from lab import raw
sys.stdout.buffer.write(raw([read(v) for v in json.load(sys.stdin.buffer)]))
"""
    batch=subprocess.run([sys.executable,'-I','-B','-S','-c',script,str(Path(__file__).resolve().parent)],
                         input=raw(views),stdout=subprocess.PIPE,check=True)
    return json.loads(batch.stdout)


def answer(records,query):
    op,key=query
    def subset(kind):
        return [r for r in records if r['kind']==kind]
    measures,events,claims,rules,stock=map(subset,['measure','transfer','claim','rule','stock'])
    def find(rows,**filters):
        return next(r for r in rows if all(r[k]==v for k,v in filters.items()))
    def measure(pair):
        return find(measures,p=pair[0],conditions=pair[1])
    def given(v):
        return ['explicit',v]
    def computed(v):
        return ['derivable',v]
    def verify(actual,offered):
        return ['false premise',actual] if actual!=offered else given(actual)
    def days(a,b):
        return (date.fromisoformat(a)-date.fromisoformat(b)).days
    def test(value):
        rule=rules[0]
        return value>=rule['n'] if rule['op']=='≥' else value>rule['n']
    try:
        if op=='causality':
            target=find(events,day=key)['handle']
            return given(find(subset('cause'),effect=target)['reason'])
        if op=='subject': return given(measures[0]['item'])
        if op in ('value','unit','status','uncertainty'):
            return given(measure(key)[dict(value='number',unit='scale',status='exactness',uncertainty='uncertainty')[op]])
        if op=='test_value': return verify(measure(key[:2])['number'],key[2])
        if op=='number': return computed(len(measures))
        if op=='different': return computed(len({m['p'] for m in measures}))
        if op=='scales': return computed(len({m['scale'] for m in measures}))
        if op=='difference':
            a,b=measure(key[0]),measure(key[1])
            if a['scale']==b['scale']:
                return computed(str(max(Decimal(a['number']),Decimal(b['number']))-min(Decimal(a['number']),Decimal(b['number']))))
        if op=='sender': return given(find(events,day=key)['origin'])
        if op=='recipient': return given(find(events,day=key)['destination'])
        if op=='departure': return given(find(events,origin=key)['day'])
        if op=='item': return given(events[0]['object'])
        if op=='test_sender': return verify(find(events,day=key[0])['origin'],key[1])
        if op in ('days','bridge','parties','chain') and len(events)==2:
            a,b=sorted(events,key=lambda e:e['day'])
            if a['destination']==b['origin'] and a['object']==b['object']:
                if op=='days': return computed(days(b['day'],a['day']))
                if op=='bridge': return computed(b['origin'])
                if op=='chain': return computed([a['origin'],b['destination']])
                return computed(len({e[k] for e in events for k in ('origin','destination')}))
        if op=='reported': return given(find(claims,speaker=key)['when'])
        if op=='speaker': return given(find(claims,when=key)['speaker'])
        if op=='event_day': return given(claims[0]['on'])
        if op=='event_verb': return given(claims[0]['verb'])
        if op=='stance': return given('denied' if find(claims,speaker=key)['sign']=='negative' else 'affirmed')
        if op=='test_date': return verify(find(claims,speaker=key[0])['when'],key[1])
        if len(claims)==2:
            recent=max(claims,key=lambda r:r['when'])
            if op=='latest': return computed(recent['speaker'])
            if op=='delay': return computed(days(recent['when'],recent['on']))
            if op=='agreement': return computed(len({r['sign'] for r in claims})==1)
            if op=='denials': return computed(sum(r['sign']=='negative' for r in claims))
        if op=='stock': return given(find(stock,room=key)['n'])
        if op=='test_stock': return verify(find(stock,room=key[0])['n'],key[1])
        if op=='threshold': return given(rules[0]['n'])
        if op=='operator' and rules: return given(rules[0]['op'])
        if op=='goods': return given(rules[0]['goods'])
        if op=='boundary': return computed(test(rules[0]['n']))
        if op=='applies': return computed(test(find(stock,room=key,goods=rules[0]['goods'])['n']))
        if op=='triggered': return computed(sorted(r['room'] for r in stock if r['goods']==rules[0]['goods'] and test(r['n'])))
    except (StopIteration,IndexError):
        pass
    return ['unknown',None]


def run():
    from exp09_sources import corpus
    lock=raw(freeze())
    need(hashed(json.loads(lock))==PACKETS,'packet commitment changed')
    stores=json.loads(lock)
    decoded=isolated_read([item['view'] for item in stores])
    need(hashed(decoded)==READINGS,'reading commitment changed')
    from exp09_questions import select
    rows=[]
    expected,correct,loss=Counter(),Counter(),Counter()
    pool_size=0
    count_causes=0
    for i,(doc,sealed,reading) in enumerate(zip(corpus(),stores,decoded),1):
        need(doc['source']==sealed['source'],'wrong document')
        packet,view=sealed['packet'],sealed['view']
        digest=hashed(sealed)
        qbank,total,pool_hash=select(doc['gold'],doc['family'],hashed([DRAW,PACKETS,digest]))
        pool_size+=total
        # First-root erasure leaves no broken references. Recheck admission.
        smaller={'atoms':wire(packet['atoms'][1:]),'display':view['display'],
                 'units':[a['v']['unit'] for a in packet['atoms'] if a.get('form')=='ATTRIBUTE']}
        _,thin=admit(doc['source'],smaller)
        other=read(thin)
        for q in qbank:
            gold=[q['gold_status'],q['expected']]
            out=answer(reading['data'],q['query'])
            altered=answer(other['data'],q['query'])
            q.update(status=out[0],answer=out[1],correct=raw(out)==raw(gold),after_erasure=altered)
            expected[gold[0]]+=1
            correct[gold[0]]+=q['correct']
            loss[gold[0]]+=q['correct'] and raw(altered)!=raw(gold)
            count_causes+=q['slot']=='cause' and out[0]=='explicit'
        # Keep every transfer and the cause words. Change only the root they explain.
        if doc['family']=='transfers' and any(a.get('p')=='caused' for a in packet['atoms']):
            versions={}
            query=next(q['query'] for q in qbank if q['slot']=='cause')
            for control in ('drop_relation','retarget_to_a1'):
                altered=wire(packet['atoms'])
                if control=='drop_relation':
                    altered.pop()
                else:
                    altered[-1]['roles']['effect']={'atom':'a1'}
                _,test_view=admit(doc['source'],dict(atoms=altered,display=view['display']))
                test_reading=read(test_view)
                versions[control]=dict(text=test_reading['text'],result=answer(test_reading['data'],query))
            doc['cause_controls']=versions
        n=sum(q['correct'] for q in qbank)
        k=sum(raw(q['after_erasure'])!=raw([q['gold_status'],q['expected']]) for q in qbank)
        rows.append(dict(id=f'09-{i:03d}',**doc,packet=packet,view=view,reading=reading,
                         packet_sha256=hashed(packet),sealed_sha256=digest,pool_sha256=pool_hash,pool_size=total,
                         questions=qbank,checks={'Ten distinct queries':len(set(q['text'] for q in qbank))==10,
                                               'All keys and statuses matched':n==10},
                         detail=f'{n}/10 matched. With root a1 removed, {k} missed the original key.'))
    selected=hashed([[q['query'] for q in r['questions']] for r in rows])
    need(selected=='544b226e9a5b6f38c013842d4484f2db06212ad99b04d6b29d74e59ab9c8e702','selection changed')
    changed=[q['after_erasure'][0] for r in rows for q in r['questions']
             if raw(q['after_erasure'])!=raw([q['gold_status'],q['expected']])]
    controls=[v['result'] for r in rows for v in r.get('cause_controls',{}).values()]
    return dict(summary=dict(documents=len(rows),public_selections=20,controlled=30,candidates=pool_size,
                             questions=sum(expected.values()),correct=sum(correct.values()),by_status=dict(expected),
                             correct_by_status=dict(correct),causal_answers=count_causes,
                             cause_tests=len(controls),cause_abstentions=sum(v==['unknown',None] for v in controls),
                             missed_after_erasure=sum(loss.values()),loss_by_status=dict(loss),
                             changed_status_counts=dict(Counter(changed)),
                             unique_wordings=len({q['text'] for r in rows for q in r['questions']})),
                commitments=dict(bank=PACKETS,readings=READINGS,draw=DRAW,selected=selected),
                rows=rows)
