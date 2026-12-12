"""Decode the supported shapes without access to the question bank."""
from lab import need


def read(view):
    def name(ref):
        return view['display'][ref['ref']]['name']
    roots=view['atoms']
    sentences,records=[],[]
    for a in roots:
        p=a.get('p')
        roles=a.get('roles',{})
        ctx=a.get('ctx',{})
        if a['form']=='CONDITIONAL':
            q,r=a['if'],a['then']
            need(q['roles']['room']==r['roles']['room'] and r['p']=='inventory'
                 and r.get('mode')=='required' and q['p'] in {'holds_more_than','holds_at_least'},'unsupported policy')
            minimum=int(q['roles']['threshold']['quantity'])
            cond='≥' if q['p']=='holds_at_least' else '>'
            goods=name(q['roles']['goods'])
            sentences.append(f'An inventory is mandatory for each room with a count {cond} {minimum} of {goods}.')
            records.append(dict(kind='rule',op=cond,n=minimum,goods=goods))
        elif p=='stock':
            room=name(roles['subject'])
            qty=int(a['v']['quantity'])
            goods=name(roles['goods'])
            sentences.append(f'The {goods} count for {room} is {qty}.')
            records.append(dict(kind='stock',room=room,n=qty,goods=goods))
        elif p=='sent':
            sender,receiver,item=(name(roles[k]) for k in ('sender','recipient','item'))
            day=ctx['on']['date']
            sentences.append(f'On {day} the {item} was sent from {sender} to {receiver}.')
            records.append(dict(kind='transfer',handle=a['id'],origin=sender,destination=receiver,object=item,day=day))
        elif p=='caused':
            cause=name(roles['cause'])
            effect=roles['effect']['atom']
            event=next(x for x in roots if x['id']==effect)
            need(event['p']=='sent','cause target')
            sentences.append(f"The stated cause of the transfer on {event['ctx']['on']['date']} was {cause}.")
            records.append(dict(kind='cause',effect=effect,reason=cause))
        elif a['form']=='EVENT' and 'by' in a:
            speaker=name(a['by'])
            when,on=ctx['statement_date']['date'],ctx['event_date']['date']
            sign=a.get('polarity','positive')
            who=name(roles['participant'])
            verb='denies' if sign=='negative' else 'affirms'
            sentences.append(f"In a statement dated {when}, {speaker} {verb} that the {who} {p} on {on}.")
            records.append(dict(kind='claim',speaker=speaker,sign=sign,when=when,on=on,object=who,verb=p))
        else:
            need(a['form']=='ATTRIBUTE','unsupported reading')
            entity=name(roles['subject'])
            v=a['v']
            detail={k:(x['date'] if isinstance(x,dict) else x) for k,x in ctx.items() if k!='counted_entity'}
            unit=name(ctx['counted_entity']) if 'counted_entity' in ctx else (
                'dimensionless' if v['unit']=='1' else view['display'][v['unit']]['name'])
            rec=dict(kind='measure',item=entity,p=p,number=v['quantity'],scale=unit,conditions=detail,
                     exactness=v.get('exactness','unspecified'),uncertainty=v.get('uncertainty'))
            labeling=''.join(f' ({k} = {x})' for k,x in detail.items())
            qualifier='' if rec['exactness']=='unspecified' else rec['exactness']+' '
            delta=' ± '+v['uncertainty'] if 'uncertainty' in v else ''
            sentences.append(f"{entity} — {p.replace('_',' ')}{labeling} = {qualifier}{v['quantity']}{delta} {unit}.")
            records.append(rec)
        records[-1]['root']=a['id']
    return {'text':' '.join(sentences),'data':records}
