"""Public selections and controlled documents with independent scenario ledgers."""
import json
from pathlib import Path
from datetime import date, timedelta


def corpus():
    for item in json.loads(Path(__file__).with_name('exp09_inputs.json').read_text()):
        src = {k:item[k] for k in ('subject','rows')}
        yield dict(title=item['subject'],family='measurements',source=src,gold=src,
                   kind='normalized prior selection',**{k:item[k] for k in ('previous','url','locator')})
    for n, line in enumerate([
        'Fern Library|Mill College|Red Archive|atlas',
        'Slate Museum|Tide Gallery|Town Hall|ceramic bowl',
        'Juno Lab|Oak School|Dune Station|microscope',
        'Nova Guild|City Opera|Fir Quartet|violin',
        'Echo Theater|Club One|Royal Stage|puppet',
        'Bay Trust|Port House|Maple Trust|logbook',
        'Pine Park|Stone Garden|Park Annex|telescope',
        'Quill Press|Ink Club|Craft Lab|letterpress',
        'Iris Institute|Hill Campus|Flora Center|seed cabinet',
        'South Depot|East Office|North Store|label printer']):
        a,b,c,obj = line.split('|')
        start = date(2025-n,n+1,19)
        stop = start + timedelta(days=(n+1)*7)
        why = ['a recall','a closure','a restoration request','a timetable change','a space shortage'][n//2] if n%2==0 else None
        src = f'{a} sent the {obj} to {b} on {start}. {b} sent the same item to {c} on {stop}.'
        if why:
            src += f' The second transfer was caused by {why}.'
        yield dict(title=obj.capitalize()+' transfers',family='transfers',kind='authored narrative',source=src,
                   gold=dict(item=obj,dispatches=[[a,b,str(start)],[b,c,str(stop)]],cause=why))
    for n, line in enumerate([
        'Birch|Vale|tide clock|restarted','Ember|Fog|footpath|reopened',
        'Gray|Holt|journal|launched','Ives|Jade|screen|flickered',
        'Keen|Lake|cable car|stopped','Moss|Nell|vessel|docked',
        'Orr|Peak|canopy|collapsed','Quinn|Ray|glider|landed',
        'Sun|Thorn|choir|performed','Vale|Wynn|plum tree|bloomed']):
        a,b,obj,act = line.split('|')
        past = str(date(2010+n,12,30))
        days = [str(date(2010+n,12,31)),str(date(2011+n,1,1))]
        signs = [[True,False],[False,True],[True,True],[False,False]][n%4]
        lines = [f'On {day}, {who} {"affirmed" if sign else "denied"} that the {obj} {act} on {past}.'
                 for day,who,sign in zip(days,[a,b],signs)]
        yield dict(title=obj.capitalize()+' accounts',family='reports',kind='authored narrative',source=' '.join(lines),
                   gold=dict(thing=obj,event=act,date=past,voices=[[a,signs[0],days[0]],[b,signs[1],days[1]]]))
    for n, item in enumerate(['prints','orchids','posters','monographs','bicycles','kites','vases','benches','costumes','pottery samples']):
        minimum = [3,20,1,4,50,12,90,9,21,5][n]
        names = ['Cedar','Marble','Pearl']
        values = [minimum-1, minimum, minimum+n+1]
        counts = dict(zip(names,values[n%3:]+values[:n%3]))
        inclusive = n%2==0
        test = 'at least' if inclusive else 'more than'
        src = f'If a room holds {test} {minimum} {item}, an inventory there is required. '
        src += ' '.join(f'{place} holds {qty} {item}.' for place,qty in counts.items())
        yield dict(title='Inventory rule for '+item,family='rules',kind='authored rule',source=src,
                   gold=dict(goods=item,minimum=minimum,inclusive=inclusive,counts=counts))
