"""Stage one. This writer never imports an evaluator or receives a query."""
import re
from lab import admit, hashed, need


def write(source):
    display,units,roots = {},[],[]
    def ref(label):
        key='r'+hashed(label)[:12]
        display[key]={'name':label}
        return {'ref':key}
    def add(form,p,roles,**kw):
        ident='a'+str(1+len(roots))
        roots.append(dict(id=ident,form=form,p=p,roles=roles,e=['s1'],**kw))
        return {'atom':ident}
    def count(num):
        return {'quantity':num,'unit':'1'}
    if type(source)==dict:
        for x in source['rows']:
            v = count(x['amount'])
            ctx={k:({'date':v} if k=='applies' else v) for k,v in x.get('context',{}).items()}
            if x['unit']=='people':
                ctx['counted_entity']=ref('people')
            elif x['unit']!='dimensionless':
                v['unit']=ref(x['unit'])['ref']
                units.append(v['unit'])
            if x.get('exact'):
                v['exactness']='exact'
            if x.get('approximate'):
                v['exactness']='approximate'
            if 'uncertainty' in x:
                v['uncertainty']=x['uncertainty']
            add('ATTRIBUTE',x['measure'],{'subject':ref(source['subject'])},v=v,**({'ctx':ctx} if ctx else {}))
    elif ' sent the ' in source:
        a,obj,b,d,b2,c,d2,why=re.fullmatch(
            r'(.+?) sent the (.+?) to (.+?) on ([\d-]+)\. (.+?) sent the same item to (.+?) on ([\d-]+)\.(?: The second transfer was caused by (.+?)\.)?',source).groups()
        for sender,receiver,day in ((a,b,d),(b2,c,d2)):
            event=add('EVENT','sent',dict(sender=ref(sender),recipient=ref(receiver),item=ref(obj)),ctx={'on':{'date':day}})
        if why:
            add('RELATION','caused',dict(cause=ref(why),effect=event))
    elif source.startswith('On '):
        for clause in source.rstrip('.').split('. '):
            report,person,verb,obj,event,day=re.fullmatch(r'On ([\d-]+), (\w+) (affirmed|denied) that the (.+) (\w+) on ([\d-]+)',clause).groups()
            add('EVENT',event,{'participant':ref(obj)},by=ref(person),polarity='negative' if verb=='denied' else 'positive',
                ctx={'event_date':{'date':day},'statement_date':{'date':report}})
    else:
        rule,*facts=source.rstrip('.').split('. ')
        test,num,goods=re.fullmatch(r'If a room holds (more than|at least) (\d+) (.+), an inventory there is required',rule).groups()
        # A local rule variable binds the same room in both branches.
        var = ref('any one room')
        roots.append({'id':'a1','form':'CONDITIONAL','e':['s1'],
            'if':dict(form='RELATION',p='holds_at_least' if test=='at least' else 'holds_more_than',
                      roles=dict(room=var,goods=ref(goods),threshold=count(num))),
            'then':dict(form='EVENT',p='inventory',mode='required',roles=dict(room=var))})
        for fact in facts:
            where,num,obj=re.fullmatch(r'(\w+) holds (\d+) (.+)',fact).groups()
            add('ATTRIBUTE','stock',dict(subject=ref(where),goods=ref(obj)),v=count(num))
    return dict(atoms=roots,display=display,units=sorted(set(units)))


def freeze():
    from exp09_sources import corpus
    sealed=[]
    for doc in corpus():
        src=doc['source']
        packet,view=admit(src,write(src))
        sealed.append({'source':src,'packet':packet,'view':view})
    need(len(sealed)==50,'document count')
    return sealed


if __name__=='__main__':
    print(hashed(freeze()))
