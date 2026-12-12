"""Reading licensed expressions from an evidence-free view."""
from lab import need


def read(view):
    def name(x):
        return view['display'][x['ref']]['name']
    def parse(root):
        if root['form']=='COMPOUND' and root['op']=='NOT':
            inner,=root['args']
            group=name(inner['roles']['voters'])
            obj=name(inner['roles']['proposal'])
            quantifier={'all_approved':all,'any_approved':any}[inner['p']]
            witness=[n for n in range(3) if not quantifier([member<n for member in range(2)])]
            text=('Not all' if quantifier is all else 'None of')+f' the {group} approved the {obj}.'
            return text,dict(group=group,proposal=obj,possible_counts=witness)
        if root['form']=='COMPOUND' and root['op']=='AND':
            parts=root['args']
            need(all(a['p']=='individual_award' and a['roles']['award']==parts[0]['roles']['award'] for a in parts),'award scope')
            who=[name(a['roles']['recipient']) for a in parts]
            prize=parts[0]['roles']['award']
            return f"{' and '.join(who)} each received a separate {prize}.",dict(individual_recipients=who,award=prize)
        p,r=root['p'],root['roles']
        if p=='joint_award':
            who=[name(x) for x in r['recipients']]
            prize=r['award']
            return f"{' and '.join(who)} shared a single {prize}.",dict(shared_by=who,award=prize)
        if p=='reported_win':
            a,b,c=map(name,[r['speaker'],r['listener'],r['winner']])
            return f"{a} told {b} that {c} had won the {r['prize']}.",dict(speaker=a,listener=b,reported_winner=c,prize=r['prize'])
        if p=='reported_arrival':
            a,b=name(r['speaker']),name(r['traveller'])
            key,=root['ctx']
            d=root['ctx'][key]['date']
            target={'said_on':'statement','arrived_on':'arrival'}[key]
            text=(f"On {d}, {a} reported the arrival of {b}." if target=='statement'
                  else f"According to {a}, {b} arrived on {d}.")
            return text,dict(speaker=a,traveller=b,date=d,dated_event=target)
        need(p=='sighting','unknown interpretation')
        a,b=name(r['observer']),name(r['target'])
        if 'instrument' in r:
            obj=name(r['instrument'])
            return f'{a} used a {obj} to see {b}.',dict(observer=a,seen=b,instrument=obj)
        obj=name(r['held_by_target'])
        return f'{a} saw {b}, who had a {obj}.',dict(observer=a,seen=b,possession_of_seen=obj)
    modes={a.get('mode') for a in view['atoms']}
    need(modes in ({'candidate_reading'},{None}),'mixed alternatives')
    uncertain='candidate_reading' in modes
    parts=[parse(root) for root in view['atoms']]
    status='unresolved' if uncertain else 'determinate'
    text=' '.join(('Possible reading — ' if uncertain else '')+s for s,_ in parts)
    return dict(text=text,data=dict(status=status,meanings=[d for _,d in parts]))
