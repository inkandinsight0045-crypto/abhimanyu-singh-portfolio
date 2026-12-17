"""Private recalculation only. Run with the original TISS workbook as the argument."""
from pathlib import Path
import csv, sys, statistics
import openpyxl
from scipy.stats import mannwhitneyu

def extract(book, dest):
    wb = openpyxl.load_workbook(book, data_only=True, read_only=True)
    def sheet(i):
        return list(wb.worksheets[i].values)
    def write(name, columns, rows):
        with (dest / (name+'.csv')).open('w',newline='',encoding='utf-8') as f:
            csv.writer(f).writerows([columns.split(), *rows])
    def norm(x):
        return str(x).strip().upper()
    def ids(rows):
        return {norm(r[0]) for r in rows if r[0]}
    def positive(x):
        try: return float(x)>0
        except (ValueError,TypeError): return False
    base=[r for r in sheet(0)[1:] if r[4] is not None]
    homes={norm(r[4]):norm(r[3]).title() for r in base if r[4] and r[3]}
    assert len(homes)==187 and len(base)==188
    details, records = sheet(4)[1:],sheet(5)[1:]
    names=['Onion','Soyabean']
    raw, growers, sales, output=[],[],[],[]
    for crop in names:
        rec=[r for r in records if norm(r[1])==crop.upper()]
        raw.append({r[0] for r in rec})
        group=ids(rec)
        assert len(group)==len(rec) and group<=homes.keys()
        assert group==ids(r for r in details if norm(r[1])==crop.upper())
        growers.append(group)
        valid=[r for r in rec if r[5] is not None]
        assert all(r[13] is not None for r in valid)
        # Column G divides F by E. F is already a household amount.
        amounts={norm(r[0]):float(r[5])+float(r[13]) for r in valid}
        sales.append(amounts)
        x=sorted(amounts.values())
        assert min(x)>=0
        ranked=sum(i*v for i,v in enumerate(x,1))
        output.append([crop,len(group),len(x),sum(float(r[5]) for r in valid),sum(float(r[13]) for r in valid),
          sum(x[-5:]),statistics.median(x),ranked,sum(positive(r[4]) and float(r[5])==0 for r in valid)])
    write('crops','crop growers recorded main_inr byproduct_inr top5_inr median_inr rank_weighted_inr positive_kg_zero_inr',output)
    villages=[]
    for v in sorted(set(homes.values()),key=lambda v:-list(homes.values()).count(v)):
        vs={i for i in homes if homes[i]==v}
        villages.append([v,len(vs),len(vs&growers[0]),len(vs&growers[1]),len(vs.intersection(*growers))])
    write('villages','village households onion soyabean both',villages)
    a,b=sales
    matched=a.keys()&b.keys()
    wins=sum(a[i]>b[i] for i in matched)
    ties=sum(a[i]==b[i] for i in matched)
    # The distributional test uses disjoint groups. Missing sales never change grower status.
    x=[a[i] for i in a.keys()-growers[1]]
    y=[b[i] for i in b.keys()-growers[0]]
    u,p=mannwhitneyu(x,y,alternative='two-sided',method='asymptotic',use_continuity=True)
    from collections import Counter
    tie=sum(t**3-t for t in Counter(x+y).values())
    write('comparison','raw_both matched_sales onion_higher sales_ties onion_only_n soyabean_only_n exclusive_u tied_rank_correction exclusive_p',
          [[len(raw[0]&raw[1]),len(matched),wins,ties,len(x),len(y),u,tie,round(p,9)]])
    animals,products=sheet(10)[2:],sheet(12)[2:]
    seen=ids(animals)
    stock=ids(r for r in animals if positive(r[2]))
    milk=[r for r in products if norm(r[2])=='MILK' and positive(r[5])]
    assert seen<=homes.keys() and stock<=ids(products)
    write('livestock','roster_nonblank valid_households animal_module positive_count milk_sale_qty_with_stock milk_sale_qty_price_with_stock milk_qty_outside_stock',
          [[len(base),len(homes),len(seen),len(stock),len(stock&ids(milk)),len(stock&ids(r for r in milk if positive(r[7]))),len(ids(milk)-stock)]])
    wb.close()

if __name__=='__main__':
    extract(sys.argv[1], Path(__file__).resolve().parents[1]/'data')

# How it works: standardise codes privately, verify the crop sheet, then write sums,
# group sizes and rank statistics. No row in the exports represents a household.
