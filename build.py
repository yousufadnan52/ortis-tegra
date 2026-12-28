import csv
import datetime as dt, random, json, duckdb
from pathlib import Path
random.seed(31)
db=duckdb.connect()
db.execute("create table marks(day date, issuer varchar,sector varchar,ccy varchar,units int,px decimal(12,2), fx decimal(10,5),cost decimal(14,2))")
assets=[
('Atlas Systems','Technology',21000,118),('Summit Logic','Technology',9500,92),
('Meridian Bank','Financials',19300,96),('Vale Capital','Financials',8700,65),
('Linden Medical','Health care',11300,142),('Alder Labs','Health care',4600, 90),
('Harbor Rail','Industrials',17100, 70),('Nord Works','Industrials',8400,84),
('Fern Foods','Consumer',12300,82),('Cedar Retail','Consumer',6300,46)]
with open('eurusd.csv') as source:
    rates = [(dt.date.fromisoformat(r['date']),float(r['usd_per_eur'])) for r in csv.DictReader(source)]
assert len(rates)>240 and all(x[0]<y[0] for x,y in zip(rates,rates[1:]))
assert all(0<v<5 for _,v in rates)
prices=[a[-1] for a in assets]

bench=100
history=[]
rows=[]
for i,(day,fx) in enumerate(rates):
 shock=random.gauss(.00048,.007)
 if i:
  bench*=1+shock

 for j,(name,sector,q,p) in enumerate(assets):
  if i:prices[j]=round(prices[j]*(1+shock+random.gauss(.00008,.009)),2)
  eur=j in (3,5,7,9)
  rows.append((day,name,sector,'EUR' if eur else 'USD',q,prices[j],fx if eur else 1,q*p*(rates[0][1] if eur else 1)))
 history.append([day.isoformat(),round(bench,5)])

db.executemany('insert into marks values (?,?,?,?,?,?,?,?)',rows)
db.execute(Path('valuation.sql').read_text())
for rec,(day,nav,n) in zip(history,db.sql('select day,sum(mv)+650000,count(distinct issuer) from positions group by day order by day').fetchall(),strict=True):
 assert rec[0]==day.isoformat() and n==10
 rec.append(float(nav))
hold=db.sql('select issuer,sector,ccy,units,px,mv,mv-cost from positions where day=(select max(day) from positions) order by mv desc').fetchall()
assert float(sum(h[5] for h in hold)+650000)==history[-1][2]
snapshots = {}
for d,*row in db.sql('select day,issuer,sector,ccy,units,px,mv,mv-cost from positions order by day,mv desc').fetchall():
    snapshots.setdefault(d.isoformat(), []).append(row)
for d,_,total in history:
    assert float(sum(row[5] for row in snapshots[d])+650000)==total
print(history[0],history[-1])
Path('index.html').write_text(Path('template.html').read_text().replace('__DATA__',json.dumps([history,snapshots,dict((d.isoformat(),v) for d,v in rates)],default=float)))
