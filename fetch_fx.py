"""Optional one-time snapshot refresh from FRED."""
import csv
import io
from pathlib import Path
from urllib.request import urlopen

url = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU'
with urlopen(url, timeout=30) as response:
    records = csv.DictReader(io.StringIO(response.read().decode('utf-8-sig')))
    rows = [(r['observation_date'], r['DEXUSEU']) for r in records
            if r['observation_date'].startswith('2025-') and r['DEXUSEU'] not in ('', '.')]
assert rows[0][0]=='2025-01-02' and rows[-1][0]=='2025-12-31'
assert len(rows)==len(set(d for d,_ in rows)) and all(0<float(v)<5 for _,v in rows)
with Path('eurusd.csv').open('w',newline='') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['date','usd_per_eur'])
    writer.writerows(rows)
