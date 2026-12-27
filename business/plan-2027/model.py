# Python 3, standard library only. All monetary values are million XOF.
import csv, json, pathlib
BASE=pathlib.Path(__file__).resolve().parent
data=json.loads((BASE/'assumptions.json').read_text())
sku={r[0]:r[1:] for r in data['sku']}
def calculate(cfg):
    rows=[dict(month=i+1,revenue=0.,days=0.,direct=0.,mrr=0.) for i in range(12)]
    for start,code in cfg['starts']:
        label,price,days,other,duration=sku[code]
        assert start+duration-1<=12
        for m in range(start-1,start+duration-1):
            rows[m]['days']+=days/duration
            rows[m]['direct']+=(days*data['day_cost']+other)/duration
        rows[start+duration-2]['revenue']+=price
    for first,last,code in cfg['support']:
        label,price,days,other,duration=sku[code]
        for m in range(first-1,last):
            rows[m]['revenue']+=price; rows[m]['mrr']+=price
            rows[m]['days']+=days; rows[m]['direct']+=days*data['day_cost']+other
    cash=cfg['cash']; prev=0
    for r in rows:
        r['fixed']=sum(cfg['fixed']); r['cap']=cfg['engineers']*cfg['days']*cfg['util']
        r['overflow']=max(0,r['days']-r['cap'])
        r['direct']+=r['overflow']*data['overflow_premium']
        r['contribution']=r['revenue']-r['direct']
        r['operating']=r['contribution']-r['fixed']
        r['receipts']=data['collection']*r['revenue']+(1-data['collection'])*prev
        r['investment']=cfg['invest'] if r['month']==1 else 0
        cash+=r['receipts']-r['direct']-r['fixed']-r['investment']
        r['cash']=cash; prev=r['revenue']
    return rows
if __name__=='__main__':
    for cfg in data['scenarios']:
        rows=calculate(cfg)
        with (BASE/(cfg['name'].lower()+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
            w.writerows({k:round(v,6) for k,v in r.items()} for r in rows)
        print(cfg['name'],sum(r['revenue'] for r in rows),sum(r['operating'] for r in rows),rows[-1]['cash'])
