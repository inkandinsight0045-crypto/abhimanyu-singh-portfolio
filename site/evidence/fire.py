"""Recount a pre-clipped project KMZ or a pre-clipped FIRMS CSV, keeping repeat passes."""
import csv, sys, zipfile, math
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as ET
D=Path(__file__).resolve().parents[1]/'data'
def save(name,cols,rows):
    with (D/(name+'.csv')).open('w',encoding='utf-8',newline='') as fh:
        csv.writer(fh).writerows([cols.split(),*rows])
def simplify(pts,tol=.017):
    a,b=pts[0],pts[-1]
    x,y=b[0]-a[0],b[1]-a[1]
    if len(pts)<3: return pts
    dist=[abs(x*(p[1]-a[1])-y*(p[0]-a[0]))/math.hypot(x,y) if x or y else math.dist(p,a) for p in pts]
    if max(dist)<=tol:return [a,b]
    k=dist.index(max(dist))
    return simplify(pts[:k+1])[:-1]+simplify(pts[k:])
def recount(source):
    boundary=None
    if source.suffix.lower()=='.kmz':
        with zipfile.ZipFile(source) as z:
            ps=ET.fromstring(z.read('doc.kml')).findall('.//{*}Placemark')
        boundary=[tuple(map(float,p.split(',')[:2])) for p in ps[0].find('.//{*}coordinates').text.split()]
        rec=[{v.get('name'):v[0].text for v in p.findall('.//{*}Data')} for p in ps[1:]]
    else:
        with source.open(encoding='utf-8-sig') as f: rec=list(csv.DictReader(f))
    if not rec or not all(r['acq_date'][:4]=='2025' and r['instrument']=='MODIS' and
         r['satellite'] in ('Aqua','Terra','A','T') for r in rec): raise ValueError('Expected a state-only MODIS 2025 export')
    if len(rec)!=704: raise ValueError('Check the spatial subset before replacing portfolio aggregates.')
    counts=Counter((int(r['acq_date'][5:7]),int(r['confidence'])) for r in rec)
    save('confidence','month confidence count',[[m,c,n] for (m,c),n in sorted(counts.items())])
    save('arunachal_modis_monthly','month all ge30 ge80',[[m]+[sum(n for (i,c),n in counts.items() if i==m and c>=t) for t in (0,30,80)] for m in range(1,13)])
    grid=Counter((math.floor(float(r['longitude'])*10),math.floor(float(r['latitude'])*10)) for r in rec)
    save('fire_grid','centre_lon centre_lat count',[[f'{(i+.5)/10:.2f}',f'{(j+.5)/10:.2f}',n] for (i,j),n in sorted(grid.items())])
    if boundary:save('outline','lon lat',[[round(x,4),round(y,4)] for x,y in simplify(boundary)])
    print(Counter(r['version'] for r in rec))
if __name__=='__main__':recount(Path(sys.argv[1]))
# How it works: group UTC dates and confidence values, sum above each cutoff,
# and place detections in 0.1-degree cells. A KMZ also supplies the map outline.
