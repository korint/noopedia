"""Generate candidate keys from scenario ledgers or source tables. No packet access."""
from datetime import date
from decimal import Decimal
from lab import hashed,need


def select(g,family,seed):
    pool=[]
    def add(kind,op,key,text,expected):
        pool.append(dict(slot=kind,query=[op,key],text=text,expected=expected))
    def stated(*args): add('stated',*args)
    def inferred(*args): add('derived',*args)
    def missing(op,text): add('missing',op,None,text,None)
    def bad(op,key,text,correction): add('premise',op,key,text,correction)
    def cause(op,key,text,answer=None): add('cause',op,key,text,answer)
    if family=='measurements':
        xs=g['rows']
        for i,x in enumerate(xs):
            desc=x['measure'].replace('_',' ')+''.join(f' ({k} = {v})' for k,v in x.get('context',{}).items())
            selector=[x['measure'],x.get('context',{})]
            stated('value',selector,f'What numerical value is listed for {desc}?',x['amount'])
            stated('unit',selector,f'What unit or counted entity goes with {desc}?',x['unit'])
            if x.get('approximate') or x.get('exact'):
                stated('status',selector,f'How is the exactness of {desc} qualified?', 'exact' if x.get('exact') else 'approximate')
            if x.get('uncertainty'):
                stated('uncertainty',selector,f'What uncertainty is given for {desc}?',x['uncertainty'])
            alternative=xs[(i+1)%len(xs)]['amount']
            bad('test_value',selector+[alternative],f'Is {alternative} the displayed number for {desc}? If wrong, supply the listed number.',x['amount'])
            if i>0 and xs[i-1]['unit']==x['unit']:
                y=xs[i-1]
                prior=y['measure'].replace('_',' ')+''.join(f' ({k} = {v})' for k,v in y.get('context',{}).items())
                inferred('difference',[selector,[y['measure'],y.get('context',{})]],
                         f'What is the absolute gap between the displayed numbers for {desc} and {prior}, in their common unit?',
                         str(abs(Decimal(x['amount'])-Decimal(y['amount']))))
        stated('subject',None,'What subject do these measurements describe?',g['subject'])
        inferred('number',None,'How many separate quantitative entries are given?',len(xs))
        inferred('scales',None,'How many distinct units or counting labels appear?',len(set(x['unit'] for x in xs)))
        inferred('different',None,'How many distinct properties occur, ignoring context?',len(set(x['measure'] for x in xs)))
        missing('operator','What was the name of the person who entered these numbers?')
        missing('next','What numerical value will be listed in the next revision?')
        cause('causality',None,'What common cause does this selection identify for the listed magnitudes?')
    elif family=='transfers':
        (a,b,early),(_,c,late)=g['dispatches']
        for s,t,d in g['dispatches']:
            stated('sender',d,f'Who sent the item on {d}?',s)
            stated('recipient',d,f'Who was the intended recipient on {d}?',t)
            stated('departure',s,f'On which date did {s} send the item?',d)
            bad('test_sender',[d,t],f'Was {t} the sender on {d}? Correct the name if needed.',s)
        stated('item',None,'What item was sent?',g['item'])
        inferred('bridge',None,'Which recipient subsequently sent the item onward?',b)
        inferred('days',None,'How many calendar days separated the dispatches?',(date.fromisoformat(late)-date.fromisoformat(early)).days)
        inferred('parties',None,'How many distinct organizations took part in the two transfers?',3)
        inferred('chain',None,'Which organizations form the endpoints of the two-step path?',[a,c])
        missing('receipt','On what date was the last shipment actually received?')
        missing('cost','How much was paid to ship the item?')
        cause('causality',late,f'What caused the dispatch on {late}?',g['cause'])
    elif family=='reports':
        vs=g['voices']
        for who,sign,day in vs:
            verb='affirmed' if sign else 'denied'
            stated('reported',who,f'When did {who} make a statement?',day)
            stated('stance',who,f'What was the position of {who} on the occurrence?',verb)
            stated('speaker',day,f'Who spoke on {day}?',who)
            bad('test_date',[who,g['date']],f"Was {who}’s statement made on {g['date']}? Supply the statement date if different.",day)
        stated('event_day',None,'Which event date did the accounts concern?',g['date'])
        stated('event_verb',None,'Which verb describes the event under discussion?',g['event'])
        inferred('agreement',None,'Did the speakers take the same position?',vs[0][1]==vs[1][1])
        inferred('denials',None,'How many speakers denied the occurrence?',len([v for v in vs if not v[1]]))
        inferred('latest',None,'Whose statement was later?',vs[1][0])
        inferred('delay',None,'How many days after the date under discussion was the later report made?',2)
        missing('truth','Did the event actually occur, independently of the reports?')
        missing('witness','Who independently verified what happened?')
        cause('causality',None,'What caused the speakers to take their respective positions?')
    else:
        n,closed=g['minimum'],g['inclusive']
        allowed=[room for room,qty in g['counts'].items() if qty>=n+(0 if closed else 1)]
        for room,qty in g['counts'].items():
            stated('stock',room,f'How many items are in {room}?',qty)
            inferred('applies',room,f'Does the stated trigger apply to {room}?',room in allowed)
            bad('test_stock',[room,qty+1],f'Does the record say that {room} holds {qty+1} items? Correct the quantity if necessary.',qty)
        stated('threshold',None,'What is the numerical threshold of the inventory rule?',n)
        stated('operator',None,'Which comparison sign matches the stated condition?','≥' if closed else '>')
        stated('goods',None,'Which goods does the policy cover?',g['goods'])
        inferred('triggered',None,'Which rooms satisfy the trigger, in alphabetical order?',sorted(allowed))
        inferred('boundary',None,'Would a count equal to the threshold itself trigger the requirement?',closed)
        missing('completed','Which rooms have already been inventoried?')
        missing('converse','Does the rule exempt every room below the threshold?')
        cause('causality',None,'What led the authors to choose this threshold?')
    chosen=[]
    for category,quota in [('stated',4),('derived',3),('missing',1),('premise',1),('cause',1)]:
        candidates=sorted((q for q in pool if q['slot']==category),key=lambda q:hashed([seed,q['query']]))
        need(len(candidates)>=quota,'candidate shortage')
        chosen.extend(candidates[:quota])
    for q in chosen:
        q['gold_status']={'stated':'explicit','derived':'derivable','missing':'unknown','premise':'false premise',
                          'cause':'explicit' if q['expected'] else 'unknown'}[q['slot']]
    return sorted(chosen,key=lambda q:hashed([q['query'],seed])),len(pool),hashed(pool)
