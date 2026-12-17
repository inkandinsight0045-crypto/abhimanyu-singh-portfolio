"""Small, standalone SVG figures. Layout units are local to each viewBox."""
from check_results import *
from html import escape
import itertools
T='var(--teal)'; R='var(--red)'; G='var(--wash)'; I='var(--ink)'; M='var(--dim)'; P='var(--paper)'
def svg(w,h,body,label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{body}</svg>'
def tx(x,y,word,size=15,fill=I,anchor='start',wt=700):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{wt}" fill="{fill}">{escape(str(word))}</text>'
def rect(x,y,w,h,c,r=0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{c}"/>'
def line(x,y,x2,y2,c=G,w=1):
    return f'<path d="M{x} {y}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def dot(x,y,r,c):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}"/>'
def path(pts,col,fill='none',w=1):
    return '<path d="M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{fill}" stroke="{col}" stroke-width="{w}"/>'
def cropchart():
    z=''
    for i,a in enumerate(crops):
        y=22+i*79
        z+=tx(0,y,a['name'],19)+tx(520,y,f"₹{a['total']/1e5:.1f} lakh",19,I,'end')
        z+=rect(0,y+11,a['total']/4e7*520,28,G,2)+rect(0,y+11,a['top']/4e7*520,28,[R,T][i],2)
        z+=tx(8,y+31,f"{a['share']:.1f}%",16,P)
    return svg(520,151,z,'Five largest sales as a share of each crop total. Onion 28.4%, soyabean 22.1%.')
def small():
    z=''
    for j,v in enumerate(villages):
        y=j*41+14
        z+=tx(0,y+7,v['village'],14)+tx(194,y+7,'n='+v['households'],13,M,'end')
        for q,(c,k) in enumerate([(R,'onion'),(T,'soyabean')]):
            x=208+int(v[k])*5.55
            z+=rect(208,y-10+q*15,x-208,10,c)+tx(x+6,y+q*15,v[k],13)
    return svg(475,208,z,'Households by village. Onion and soyabean counts match in Agadgaon. Soyabean is more widespread in the other four villages.')
def firechart(index=0):
    a=series[index]; z='';scale=126/max(a)
    for j,q in enumerate(a):
        x=23+j*49
        c=R if j==2 else T
        z+=rect(x-15,156-q*scale,30,q*scale,c,1.6)+tx(x,148-q*scale,q,16,c,'middle')
        z+=tx(x,179,'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[j],15,I,'middle')
    return svg(590,186,z,f'{sum(a)} detections in 2025. March leads with {a[2]}, followed by January with {a[0]}. The axis starts at zero.')
def firemap(hero=False):
    a=[(float(r['lon']),float(r['lat'])) for r in rows('outline')]
    west=min(p[0] for p in a);north=max(p[1] for p in a)
    unit=529/(max(p[0] for p in a)-west)
    def pr(x,y):return (24+(x-west)*unit,15+(north-y)*unit/math.cos(math.radians(28)))
    dark='#103e3b' if hero else 'var(--map)'
    ink='#f8f5e9' if hero else I
    edge='#6daba1' if hero else M
    z=path([pr(*pt) for pt in a],edge,dark,1.3)
    colors=['#78c7b8','#f6cb7f','#ff734d'] if hero else [T,'var(--ochre)',R]
    for r in rows('fire_grid'):
        x,y=pr(float(r['centre_lon']),float(r['centre_lat']))
        v=int(r['count']);i=int(v>=3)+int(v>=8)
        z+=dot(x,y,[2.5,3.65,4.8][i],colors[i])
    z+=tx(40,34,'N',14,ink,'middle')+line(40,46,40,79,ink,1.8)+path([(34,57),(40,43),(46,57)],ink,ink)
    k=100/111.195*unit/math.cos(math.radians(28))
    z+=line(30,357,30+k,357,ink,2)+line(30,351,30,358,ink,2)+line(30+k,351,30+k,358,ink,2)+tx(30,345,'≈100 km',14,ink)
    def locator(lon,lat):return (445+(lon-65)*2.7,270+(38-lat)*2.76)
    z+=rect(438,268,120,105,'#092f2e' if hero else P,3)
    for _,group in itertools.groupby(rows('coast'),lambda r:r['segment']):
        pts=[locator(float(v['lon']),float(v['lat'])) for v in group]
        z+=path(pts,edge,'none',1.3)
    z+=tx(482,311,'India',13,ink,'middle')+dot(*locator(94.5,28),5,colors[2])
    for x,i,c in zip([27,88,153],['1–2','3–7','8+'],range(3)):
        z+=dot(x,396,3+c,colors[c])+tx(x+10,401,i,15,ink)
    z+=tx(553,401,'Detections per 0.1° cell',15,ink,'end')
    return svg(580,412,z,'Arunachal Pradesh, northeast India. A 0.1° grid groups 704 Terra and Aqua detections into 227 occupied cells. Larger circles indicate more detections. North is up.')
def gridchart():
    z=tx(0,16,'₹ / pack',14)+tx(346,16,'Extra packs per store per week',15,I,'middle')
    for j,x in enumerate(range(14,31,2)):z+=tx(90+j*61,43,x,16,I,'middle')
    for i,y in enumerate(range(14,7,-1)):
        z+=tx(39,70+i*31,f'₹{y}',15,I,'end')
        for j,x in enumerate(range(14,31,2)):
            v=net(x,y);c='var(--good)' if v>0 else 'var(--bad)'
            xx=60+j*61; yy=50+i*31
            z+=rect(xx,yy,59,29,c,2)+tx(xx+29,yy+20,f'{v/1e5:+.2f}'.replace('-','−'),14,I,'middle')
            if x==22 and y==12:z+=f'<rect x="{xx}" y="{yy}" width="59" height="29" fill="none" stroke="{I}" stroke-width="2.5"/>'
    return svg(610,270,z,'Modelled result in lakh rupees. At 22 extra packs a week the pilot earns ₹86,400 at ₹12 contribution but loses ₹28,000 at ₹10.')
def timechart():
    z=tx(0,17,'Daily gap in minutes',15,M)
    for j,t in enumerate(['Participants','Everyone aged 6+']):z+=tx([278,486][j],17,t,15,I,'middle')
    for i,(u,v) in enumerate(gaps):
        y=64+72*i
        z+=tx(0,y,time[2*i]['activity'],17)
        delta=(float(v)-u)/2; y1=y+delta;y2=y-delta;c=[R,T][i]
        z+=line(278,y1,486,y2,c,3)+dot(278,y1,6,c)+dot(486,y2,6,c)
        z+=tx(260,y1+6,u,21,c,'end')+tx(502,y2+6,'≈'+str(round(v)),21,c)
    return svg(574,178,z,'Including non-participants increases the unpaid domestic work gap from 201 to around 212 minutes. The care gap falls from 62 to around 33. The lines show direction only.')
def lifechart():
    z=''
    for i,(v,label) in enumerate(zip([n,stock['animal_module'],stock['positive_count'],stock['milk_sale_qty_with_stock']],['Valid household records','Animal module present','Positive animal count','Also sold milk'])):
        y=8+i*42
        z+=tx(0,y+19,label,15)+rect(213,y,286,25,G,2)+rect(213,y,v/n*286,25,R if i==3 else T,2)+tx(542,y+20,v,20,I,'end')
    return svg(546,173,z,'Of 187 households, 180 had animal records, 142 listed a positive count and 64 of those also recorded a positive milk sale quantity.')
def toolchart():
    z=''
    for i,r in enumerate(reg):
        x=23+i*47
        z+=tx(x,145,r['Learner ID'],14,I,'middle')
        for y in range(8):z+=rect(x-16,108-y*13,32,10,(R if r in todo else T) if y<int(r['Attended sessions']) else G,1.4)
    return svg(568,150,z,'Fictional attendance, eight scheduled sessions each. L05 attended four and is the only outstanding call.')
# How it works: the data module supplies every series. Helpers turn counts into
# coordinates, add visible text, then wrap the result in a named inline graphic.

def g20chart():
    z=''
    for i,year in enumerate(gyears):
        x=173+42*i
        z+=tx(x+19,17,year,13,M,'middle')
        for j,count in enumerate(gcoverage[i]):
            y=29+j*32+(8 if j==4 else 0)
            z+=rect(x,y,39,29,G if not count else R if j==4 else T,3)
            z+=tx(x+19.5,y+20,count,15,P if count else M,'middle')
    for j,label in enumerate(gnames):z+=tx(0,49+j*32+(8 if j==4 else 0),label,14,R if j==4 else I)
    return svg(636,201,z,'Countries reporting each indicator. Only 2010, 2017, 2018 and 2020 have all four measures for any country, with 15, 15, 15 and 14 complete records respectively.')
# How it works: each cell prints the number of countries reporting the measure
# that year. The last row counts countries reporting all four in the same year.
