"""Ambiguous and clarified microtexts with a separate semantic scoring key."""
from datetime import date
import re
from lab import admit, need, hashed, wire, raw
from pathlib import Path
from exp13_reader import read
import json
import sys
import subprocess


def cases():
    names=[('Ada','Bea'),('Cora','Dana'),('Eva','Flo'),('Gina','Hana'),('Ivy','Jess'),
           ('Kaya','Lina'),('Mia','Nora'),('Orla','Pia'),('Rosa','Sara'),('Tara','Uma')]
    prizes=['medal','trophy','ribbon','title','scholarship','grant','prize','cup','badge','award']
    honors=['commendation','certificate','citation','grant','prize','reward','medal','patent','trophy','fellowship']
    groups=['editors','readers','students','judges','trustees','voters','members','delegates','reviewers','designers']
    objects=['change','plan','text','rule','map','route','budget','design','scheme','project']
    devices=['telescope','camera','spotting scope','telephoto lens','video monitor','periscope','mirror','zoom lens','field glass','drone camera']
    for group in range(5):
        for i,(a,b) in enumerate(names):
            index=10*group+i
            key=i%2
            if group==0:
                family='pronoun'
                loose=f'{a} told {b} that she had won the {prizes[i]}.'
                tight=loose.replace('she',('the former','the latter')[key])
                meanings=[dict(speaker=a,listener=b,reported_winner=w,prize=prizes[i]) for w in [a,b]]
            elif group==1:
                family='time attachment'
                d=str(date(2011+i,i+1,i+5))
                loose=f'{a} said {b} arrived on {d}.'
                tight=[f'On {d}, {a} said {b} had arrived.',f'{a} said that on {d} {b} arrived.'][key]
                meanings=[dict(speaker=a,traveller=b,dated_event=e,date=d) for e in ('statement','arrival')]
            elif group==2:
                family='joint or individual'
                loose=f'{a} and {b} received a {honors[i]}.'
                tight=[f'{a} and {b} jointly received one {honors[i]}.',
                       f'{a} and {b} each received a separate {honors[i]}.'][key]
                meanings=[dict(shared_by=[a,b],award=honors[i]),dict(individual_recipients=[a,b],award=honors[i])]
            elif group==3:
                family='negation scope'
                g,obj=groups[i],objects[i]
                loose=f"All the {g} didn't approve the {obj}."
                tight=[f'Not all the {g} approved the {obj}.',f'None of the {g} approved the {obj}.'][key]
                # Binary success counts in a two-member witness population.
                meanings=[dict(group=g,proposal=obj,possible_counts=[0,1]),dict(group=g,proposal=obj,possible_counts=[0])]
            else:
                family='instrument attachment'
                t=devices[i]
                loose=f'{a} saw {b} with a {t}.'
                tight=[f'Using a {t}, {a} saw {b}.',f'{a} saw {b}, who had a {t}.'][key]
                meanings=[dict(observer=a,seen=b,instrument=t),dict(observer=a,seen=b,possession_of_seen=t)]
            for j,text in enumerate((loose,tight)):
                yield dict(id=f'13-{index*2+j+1:03d}',pair=f'pair-{index+1:02d}',family=family,
                           title=family.capitalize()+' · '+('clarified' if j else 'ambiguous'),
                           source=text,expected={'status':'determinate' if j else 'unresolved',
                                                 'meanings':[meanings[key]] if j else meanings})


def write(text):
    """Recognize the licensed readings under five narrow English constructions."""
    display={}
    def ref(label):
        handle='o'+hashed(label)[:12]
        display[handle]={'name':label}
        return {'ref':handle}
    def event(predicate,**args):
        return dict(form='EVENT',p=predicate,roles=args)
    def package(*variants):
        mode={'mode':'candidate_reading'} if len(variants)>1 else {}
        return {'atoms':[dict(id=f'a{k+1}',e=['s1'],**mode,**v) for k,v in enumerate(variants)],'display':display}
    s=text.removesuffix('.')
    if ' told ' in s:
        speaker,listener,mention,prize=re.fullmatch(r'(\w+) told (\w+) that (.+) had won the (.+)',s).groups()
        candidates={'she':[speaker,listener],'the former':[speaker],'the latter':[listener]}[mention]
        return package(*(event('reported_win',speaker=ref(speaker),listener=ref(listener),
                               winner=ref(person),prize=prize) for person in candidates))
    if ' said ' in s:
        day=re.search(r'\d{4}-\d{2}-\d{2}',s)[0]
        if s.startswith('On '):
            a,b=re.fullmatch(r'On [\d-]+, (\w+) said (\w+) had arrived',s).groups()
            targets=['said_on']
        elif 'that on' in s:
            a,b=re.fullmatch(r'(\w+) said that on [\d-]+ (\w+) arrived',s).groups()
            targets=['arrived_on']
        else:
            a,b=re.fullmatch(r'(\w+) said (\w+) arrived on [\d-]+',s).groups()
            targets=['said_on','arrived_on']
        return package(*(dict(event('reported_arrival',speaker=ref(a),traveller=ref(b)),ctx={k:{'date':day}}) for k in targets))
    if ' received ' in s:
        people,what=s.split(' received ')
        a,b=re.match(r'(\w+) and (\w+)',people).groups()
        award=what.split()[-1]
        one=event('joint_award',recipients=[ref(a),ref(b)],award=award)
        two=dict(form='COMPOUND',op='AND',args=[event('individual_award',recipient=ref(n),award=award) for n in (a,b)])
        if 'jointly' in s: return package(one)
        if 'each' in s: return package(two)
        return package(one,two)
    if ' approve' in s:
        group,proposal=re.fullmatch(r"(?:All|Not all|None of) the (\w+)(?: didn't)? approve(?:d)? the (\w+)",s).groups()
        def negate(q):
            expr=dict(form='RELATION',p=q,roles=dict(voters=ref(group),proposal=ref(proposal)))
            return dict(form='COMPOUND',op='NOT',args=[expr])
        if s.startswith('None'): return package(negate('any_approved'))
        if s.startswith('Not'): return package(negate('all_approved'))
        return package(negate('all_approved'),negate('any_approved'))
    if s.startswith('Using'):
        obj,a,b=re.fullmatch(r'Using a (.+), (\w+) saw (\w+)',s).groups()
        target=['instrument']
    else:
        a,b,prep,obj=re.fullmatch(r'(\w+) saw (\w+)(, who had| with) a (.+)',s).groups()
        target=['held_by_target'] if 'who' in prep else ['instrument','held_by_target']
    return package(*(event('sighting',observer=ref(a),target=ref(b),**{role:ref(obj)}) for role in target))


def equal(left,right):
    return left['status']==right['status'] and sorted(map(str_normal,left['meanings']))==sorted(map(str_normal,right['meanings']))


def str_normal(obj):
    return str(sorted(obj.items()))


def run():
    items=[]
    for case in cases():
        writer=write(case['source'])
        packet,view=admit(case['source'],writer)
        items.append((case,writer,packet,view))
    program='''import json,sys
sys.path.insert(0,sys.argv[1])
from exp13_reader import read
from lab import raw
sys.stdout.buffer.write(raw([read(v) for v in json.load(sys.stdin.buffer)]))
'''
    data=subprocess.run([sys.executable,'-I','-B','-S','-c',program,str(Path(__file__).resolve().parent)],
                        input=raw([x[-1] for x in items]),stdout=subprocess.PIPE,check=True)
    rows=[]
    for (case,writer,packet,view),result in zip(items,json.loads(data.stdout),strict=True):
        alt=wire(writer)
        if len(alt['atoms'])==2:
            ambiguous=wire(writer)
            alt['atoms']=alt['atoms'][:1]
            _,partial=admit(case['source'],alt)
            case['partial_reading']=read(partial)
            alt['atoms'][0].pop('mode')
            action='force first reading'
            detail='The text leaves two readings open. The control asserts the first.'
        else:
            alt=wire(ambiguous)
            action='ignore clarification'
            detail='The clarification selects one reading. The control still lists both.'
        _,challenged=admit(case['source'],alt)
        other=read(challenged)
        swapped=wire(view)
        swapped['atoms'].reverse()
        good=equal(result['data'],case['expected'])
        controls=dict(change=action,reading=other,correct=equal(other['data'],case['expected']))
        rows.append(dict(**case,packet=packet,view=view,reading=result,control=controls,detail=detail,
                  checks={'Status and interpretation set matched':good,
                          'Order independent':equal(read(swapped)['data'],result['data']),
                          'Changed commitment detected':not controls['correct']}))
    pairs=[rows[i:i+2] for i in range(0,len(rows),2)]
    def meanings(row):
        return row['reading']['data']['meanings']
    return dict(summary=dict(examples=len(rows),families=5,pairs=len(pairs),
        ambiguous=sum(r['reading']['data']['status']=='unresolved' for r in rows),
        determinate=sum(r['reading']['data']['status']=='determinate' for r in rows),
        exact=sum(r['checks']['Status and interpretation set matched'] for r in rows),
        narrowed_to_one=sum(len(meanings(b))==1 and meanings(b)[0] in meanings(a) and len(meanings(a))==2 for a,b in pairs),
        first_guess_matches_clarification=sum(meanings(a)[0]==meanings(b)[0] for a,b in pairs),
        truncated_views_unresolved=sum(a['partial_reading']['data']['status']=='unresolved' for a,b in pairs),
        truncated_views_complete=sum(equal(a['partial_reading']['data'],a['expected']) for a,b in pairs),
        forced_guess_errors=sum(not a['control']['correct'] for a,b in pairs),
        ignored_clarification_errors=sum(not b['control']['correct'] for a,b in pairs)),rows=rows)
