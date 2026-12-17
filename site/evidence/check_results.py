"""Read the released aggregates. Python 3.10+, standard library only."""
import csv, math, statistics
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
from datetime import date
root=Path(__file__).resolve().parents[1]
data=root/'data'
if not data.exists(): data=Path(__file__).parent
def rows(file):
    with (data/(file+'.csv')).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
def ints(r): return {k:int(v) for k,v in r.items()}
def rnd(x,n=1):return float(D(str(x)).quantize(D(1).scaleb(-n),rounding=ROUND_HALF_UP))
ctx=rows('context')[0]
villages=rows('villages')
n,on,soy,both=[sum(int(v[k]) for v in villages) for k in ['households','onion','soyabean','both']]
split=(soy-both,both,on-both,n-(on+soy-both))
crops=[]
for a in rows('crops'):
    total=float(a['main_inr'])+float(a['byproduct_inr'])
    m=int(a['recorded'])
    top=float(a['top5_inr'])
    gini=2*float(a['rank_weighted_inr'])/(m*total)-(m+1)/m
    crops.append(dict(name=a['crop'],n=m,total=total,top=top,share=100*top/total,rest=total-top,
                  mean=total/m,median=float(a['median_inr']),gini=gini,growers=int(a['growers'])))
o,s=crops
raw_ratio=o['total']/s['total']
trim_ratio=o['rest']/s['rest']
cmp=rows('comparison')[0]
wins,ties,pairs=[int(cmp[k]) for k in ['onion_higher','sales_ties','matched_sales']]
losses=pairs-ties-wins
sign_p=2*sum(math.comb(pairs-ties,j) for j in range(min(wins,losses)+1))/2**(pairs-ties)
a,b=int(cmp['onion_only_n']),int(cmp['soyabean_only_n'])
u=float(cmp['exclusive_u'])
sigma=math.sqrt(a*b/12*((a+b+1)-int(cmp['tied_rank_correction'])/((a+b)*(a+b-1))))
mw_p=math.erfc(max(0,abs(u-a*b/2)-0.5)/(sigma*math.sqrt(2)))
p=ints(rows('pilot')[0])
cost=p['tasting']+p['execution']+p['measurement']
margin=p['realisation']-p['production']-p['freight']-p['variable']
weeks=p['weeks']*p['test_stores']
volume=weeks*p['lift']
def net(lift,contrib): return weeks*lift*contrib-cost
target=p['benchmark_crore']*p['target_pct']/100
retail=target*10**7/(p['weeks_year']*p['outlets'])
normal=statistics.NormalDist()
mde=(normal.inv_cdf(.975)+normal.inv_cdf(.80))/math.sqrt(p['test_stores'])
grid=[[net(x,y) for x in range(14,31)] for y in range(8,15)]
confidence=list(map(ints,rows('confidence')))
series=[[sum(r['count'] for r in confidence if r['month']==m and r['confidence']>=lo)
             for m in range(1,13)] for lo in (0,30,80)]
fires=series[0]; cluster=sum(fires[:3])+fires[11]; pre=sum(fires[2:5])
time=rows('time_use')
def minutes(r):return D(r['participation_pct'])*D(r['minutes_per_participant'])/100
all_time=list(map(minutes,time))
gaps=[(int(time[i+1]['minutes_per_participant'])-int(time[i]['minutes_per_participant']),all_time[i+1]-all_time[i]) for i in [0,2]]
stock=ints(rows('livestock')[0])
reg=rows('education_records')
def rate(r):return int(r['Attended sessions'])/int(r['Scheduled sessions'])
flagged=[r for r in reg if rate(r)<.75]
todo=[r for r in flagged if r['Follow-up complete']=='No']
exact=[r['Learner ID'] for r in reg if rate(r)==.75]
attended,scheduled=[sum(int(r[k]) for r in reg) for k in ['Attended sessions','Scheduled sessions']]


grows=rows('g20_core')
gmeasures=list(grows[0])[3:]
gyears=list(range(2010,2021))
gnames=['Under-five mortality','Infant mortality','Schooling','Child homicide','All four measures']
def complete(r):return all(r[k]!='NA' for k in gmeasures)
def available(year):
    sample=[r for r in grows if int(r['year'])==year]
    return [sum(r[k]!='NA' for r in sample) for k in gmeasures]+[sum(complete(r) for r in sample)]
gcoverage=[available(y) for y in gyears]
gbase=[r for r in grows if complete(r)]
gmeans={}
for code in sorted(set(r['iso3'] for r in gbase)):
    sample=[r for r in gbase if r['iso3']==code]
    if len(sample)>=2:
        gmeans[code]=[statistics.mean(float(r[k]) for r in sample) for k in gmeasures]
gmedians=list(map(statistics.median,zip(*gmeans.values())))
def test_gap(t,strict=True):
    return (t[0]<gmedians[0] if strict else t[0]<=gmedians[0]) and t[2]>gmedians[2] and t[3]>gmedians[3]
def scaled(row,j):
    v=[t[j] for t in gmeans.values()]
    score=(row[j]-min(v))/(max(v)-min(v))*100
    return score if j==2 else 100-score
gscores={k:((scaled(row,0)+scaled(row,1))/2+scaled(row,2)+scaled(row,3))/3 for k,row in gmeans.items()}

def check():
    assert len(grows)==len({(r['iso3'],r['year']) for r in grows})==209
    assert len({r['country'] for r in grows})==19 and len(gbase)==59 and len(gmeans)==15
    assert set(r['iso3'] for r in grows)-set(gmeans)=={'IND','IDN','CHN','SAU'}
    assert gcoverage==[[19,19,17,15,15]]+[[19,19,0,15,0]]*6+[[19,19,19,15,15]]*2+[[19,19,0,15,0],[19,19,19,14,14]]
    assert list(map(sum,zip(*gcoverage)))==[209,209,74,164,59]
    assert rnd(5900/209)==28.2
    assert gmeans['CAN'][0]==gmedians[0]==.5325
    assert not any(test_gap(t) for t in gmeans.values())
    assert [c for c,t in gmeans.items() if test_gap(t,False)]==['CAN']
    assert [rnd(gscores[c],2) for c in ['JPN','USA','ZAF','BRA']]==[99.88,80.78,27.26,30.51]
    india=[r for r in grows if r['iso3']=='IND']
    assert [sum(r[m]!='NA' for r in india) for m in gmeasures]==[11,11,3,0]
    assert [float(india[j][gmeasures[0]]) for j in [0,-1]]==[5.81,3.3]
    assert list(ctx.values())==['3','1233','2025','2029','2027-01-15','6','4','5','2026-12-17']
    assert [int(ctx[k])*int(ctx['days_week']) for k in ('hours_before','hours_after')]==[30,20]
    assert n==187 and len(villages)==5 and split==(35,125,10,17) and sum(split)==187
    assert [(v['village'],*map(int,list(v.values())[1:])) for v in villages]==[('Agadgaon',61,41,41,31),('Pimpalgaon Landga',46,34,41,34),('Sonewadi',38,28,37,28),('Parewadi',22,19,21,19),('Mathani',20,13,20,13)]
    assert both-int(cmp['raw_both'])==3 and int(cmp['raw_both'])==122
    assert (on,soy)==(135,160) and (o['n'],s['n'])==(134,160)
    assert all(int(x['positive_kg_zero_inr'])==2 for x in rows('crops'))
    assert [(x['total'],x['top'],x['median']) for x in crops]==[(38640532,10984000,102000),(19127923.5,4222000,50000)]
    assert [[rnd(x[k]/1e5) for k in ('total','top','rest')] for x in crops]==[[386.4,109.8,276.6],[191.3,42.2,149.1]]
    assert [(rnd(x['share']),round(x['mean']),rnd(x['gini'],3)) for x in crops]==[(28.4,288362,.672),(22.1,119550,.633)]
    assert (rnd(raw_ratio,2),rnd(trim_ratio,2))==(2.02,1.86)
    assert (wins,losses,ties,pairs)==(76,41,7,124) and round(sign_p,4)==.0016
    assert (a,b,u)==(10,35,234.5) and round(mw_p,3)==.107 and round(mw_p,9)==float(cmp['exclusive_p'])
    assert list(p.values())==[200,200,13,22,68,45,7,4,300000,200000,100000,10,130000,10,800000,52]
    assert (cost,margin,weeks,volume,target,retail)==(600000,12,2600,57200,13000,3125)
    assert net(22,12)==86400 and net(22,10)==-28000 and cost/margin==50000
    assert rnd(cost/margin/weeks,2)==19.23 and rnd(cost/10/weeks,2)==23.08 and rnd(mde,3)==.198
    for y,line in enumerate(grid,8):
        for x,v in enumerate(line,14):assert v==x*y*200*13-600000
    assert series==[[164,28,220,83,20,26,8,3,15,26,34,77],[158,28,204,73,20,24,6,3,15,24,34,75],[26,5,35,16,2,2,0,0,3,2,9,11]]
    assert [list(map(int,r.values())) for r in rows('arunachal_modis_monthly')]==[[i+1,*v] for i,v in enumerate(zip(*series))]
    assert [sum(j) for j in series]==[704,664,111] and all(max(j)==j[2] for j in series)
    counts=[int(x['count']) for x in rows('fire_grid')]
    assert len(counts)==227 and sum(counts)==704
    bins=[[v for v in counts if lo<=v<=hi] for lo,hi in [(1,2),(3,7),(8,704)]]
    assert [(len(g),sum(g)) for g in bins]==[(142,190),(66,281),(19,233)]
    assert [j.index(max(j)) for j in series]==[2,2,2]
    assert all(sorted(j)[-2]==j[0] for j in series)
    assert len(rows('pilot_grid'))==119
    assert [list(map(int,r.values())) for r in rows('pilot_grid')]==[[x,y,x*y*2600-600000] for y in range(8,15) for x in range(14,31)]
    assert (cluster,pre,rnd(100*cluster/704),rnd(100*pre/704))==(489,323,69.5,45.9)
    assert [(float(x['participation_pct']),int(x['minutes_per_participant'])) for x in time]==[(27.1,88),(81.5,289),(17.9,75),(34,137)]
    assert all_time==list(map(D,['23.848','235.535','13.425','46.58']))
    assert gaps==[(201,D('211.687')),(62,D('33.155'))] and [round(x[1]) for x in gaps]==[212,33]
    assert [rnd(x) for x in all_time]==[23.8,235.5,13.4,46.6] and [round(x) for x in all_time]==[24,236,13,47]
    assert list(stock.values())==[188,187,180,142,64,63,1]
    assert (rnd(142/187*100),rnd(142/180*100),rnd(64/142*100),rnd(142/188*100))==(75.9,78.9,45.1,75.5)
    assert (187-180,180-142,142-64)==(7,38,78)
    assert [int(r['Attended sessions']) for r in reg]==[8,7,6,5,4,8,7,6,5,4,7,8] and all(int(r['Scheduled sessions'])==8 for r in reg)
    assert len(reg)==12 and (attended,scheduled)==(75,96) and rnd(100*attended/scheduled)==78.1
    assert len(flagged)==4 and exact==['L03','L08'] and len(todo)==1 and todo[0]['Learner ID']=='L05'
    assert len(set(r['Centre'] for r in reg))==2
    assert [r['Learner ID'] for r in flagged]==['L04','L05','L09','L10']
    assert [rate(r)*100 for r in reg]==[100,87.5,75,62.5,50,100,87.5,75,62.5,50,87.5,100]
    assert sum(r['Follow-up complete']=='Yes' for r in flagged)==3 and 3/4*100==75 and 4/4*100==100
if __name__=='__main__':
    check()
    print('Crop groups',split,'\nOnion and soyabean',crops)
    print('Ratios',raw_ratio,trim_ratio,'Sign p',sign_p,'Mann–Whitney U and p',u,mw_p)
    print('Pilot packs',volume,'net at 12 and 10',net(22,12),net(22,10),'break-even',cost/margin/weeks)
    print('Fire totals',list(map(sum,series)),'Dec + Jan–Mar',cluster,'Mar–May',pre)
    print('Minutes, M then F for each activity',*all_time,'Gaps',gaps)
    print('Livestock',stock,'Attendance',attended,scheduled,'Open',todo[0]['Learner ID'])
    print('G20 coverage', len(gbase), 'of',len(grows),'eligible countries',len(gmeans),'strict gaps',sum(test_gap(t) for t in gmeans.values()))
    print('All numerical checks passed.')
# How it works: read the CSV columns, calculate each exhibit, then stop on any
# disagreement with the checked edition. Tests use full precision before rounding.
