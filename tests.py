"""Verify the release with Python 3.10+ and no network. Run without -O."""
from pathlib import Path
import json,re,sys,struct,zipfile
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'scripts'))
import build as b
from check_results import check, rows, grid
if not __debug__: raise RuntimeError('Enable assertions by running python tests.py')
check()
site=root/'site'
expected={'index':b.home(),**{c['slug']:b.detail(i,c) for i,c in enumerate(b.cases)}}
assert len(expected)==8 and len(b.cases)==7
assert all(len(c['result'].split())<=12 and 3<=len(c['methods'])<=5 for c in b.cases)
assert all(len(c['strip'])==5 and c['ai'].startswith('AI ') for c in b.cases)
assert len(grid)==7 and all(len(a)==17 for a in grid)
assert len(rows('time_use'))==4 and len(rows('confidence'))>12
class Doc(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.attributes={}
        self.img=self.table=self.h1=0
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] and a['id'] not in self.ids
            self.ids.add(a['id'])
        if t=='svg':
            self.img+=1
            assert a['role']=='img' and a['aria-label'].strip()
        if t=='img': assert 'alt' in a
        if t=='table':self.table+=1
        if t=='h1':self.h1+=1
        if t=='meta':self.attributes[a.get('property',a.get('name'))]=a.get('content')
        for key in ['href','src']:
            if key in a:self.links.append(a[key])
docs={}
for name,source in expected.items():
    page=site/(name+'.html')
    s=page.read_text(encoding='utf-8')
    assert source==s, f'Run scripts/build.py to refresh {name}'
    assert not re.search(r'\[NEEDS|\[MY DOMAIN\]|\[ATTACH|\[PROOF|\bTODO\b|\ufffd|▯|□',s)
    d=Doc()
    d.feed(s)
    assert d.h1==1 and d.img>=1 and d.table>=1 and s.count('<svg')==s.count('<svg xmlns=')==s.count('</svg>')
    assert len(re.findall(r'<svg[^>]*><title>[^<]+</title>',s))==d.img
    assert d.attributes['description'] and d.attributes['og:image']==b.absolute('assets/preview.png')
    assert d.attributes['twitter:image']==d.attributes['og:image'] and d.attributes['twitter:card']=='summary_large_image'
    person=json.loads(re.search(r'application/ld\+json">(.+?)</script>',s).group(1))
    assert person['@type']=='Person' and person['name']=='Abhimanyu Singh' and person['sameAs']==[b.LINK]
    assert bool(b.base)==('rel="canonical"' in s)
    assert len(re.findall(r'<tbody>.+?</tbody>',s,re.S))==d.table
    for tbl in re.findall(r'<table>(.*?)</table>',s,re.S):
        nr=tbl.count('scope="col"')
        tr=re.findall(r'<tr>(.*?)</tr>',tbl,re.S)
        assert nr>=2 and len(tr)>1 and '<caption>' in tbl
        for row in tr:
            cells=re.findall(r'<t[dh][^>]*>(.+?)</t[dh]>',row,re.S)
            assert len(cells)==nr and all(cell.strip() for cell in cells)
    docs[page.name]=d
external={b.G20,b.PIB,b.NASA,b.TISS,b.EVENT,b.LINK,'mailto:'+b.EMAIL}
seen=set()
for filename,d in docs.items():
    for path in d.links:
        assert path
        u=urlsplit(path)
        if u.scheme:
            if b.base and path.startswith(b.base+'/'):continue
            assert path in external and (u.scheme=='mailto' or u.scheme=='https' and u.hostname)
            seen.add(path)
            continue
        target=unquote(u.path) or filename
        assert not u.netloc and (site/target).resolve().is_relative_to(site) and (site/target).is_file(), (filename,path)
        if u.fragment:assert u.fragment in docs[target].ids
assert seen==external and 'pilot' in docs['index.html'].ids
for path in re.findall(r'url\((.*?)\)',(site/'assets/style.css').read_text()):
    assert (site/'assets'/path).is_file()
assert struct.unpack('>II',(site/'assets/preview.png').read_bytes()[16:24])==(1200,630)
assert [n.text for n in ET.parse(site/'sitemap.xml').findall('.//{*}loc')]==[(b.base or '[MY DOMAIN]')+'/'+('' if name=='index' else name+'.html') for name in expected]
assert (site/'robots.txt').exists()
# Check key narrative conclusions as well as the independent input assertions.
words={
'g20':['59 of 209','2010','2020','0.5325','5.81','3.30','R Shiny','16 indicators','19 countries'],
'index':['3rd place','1,233','187 households','2025–2029','30 hours','15 January 2027','20 hours','17 December 2026'],
'field':['28.4%','22.1%','386.4','191.3','109.8','42.2','276.6','149.1','2.02×','1.86×','0.672','0.633','0.107','234.5','0.0016','122 to 125','124 households','134 / 135','160 / 160','₹2,88,362','₹1,19,550','₹1,02,000','₹50,000'],
'pilot':['57,200','+₹86,400','−₹28,000','50,000','19.23','23.08','200','13 weeks','₹3,125','₹13,000','₹6 lakh','0.198','5%','80%','1,233','₹12','₹10'],
'fire':['489 of 704','69.5%','220','164','204 of 664','35 of 111','323 of 704','45.9%','61.03','6.1','0.1°','28°','100 km','227'],
'time':['201','212','62','33','33.155','211.687','46.58','13.425','2024','25 February 2025','age 6+'],
'livestock':['64 of 142','45.1%','75.9%','78.9%','63','188','187','180','38','78'],
'tools':['L03 and L08 each attended exactly 75%.','L12 attended 8/8','78.1%','L05','12 learners','3 of 4']}
for name,items in words.items():
    for phrase in items:assert phrase in expected[name],(name,phrase)
for csvfile in (root/'data').glob('*.csv'):
    assert csvfile.read_bytes()==(site/'evidence'/csvfile.name).read_bytes()
for script in (site/'evidence').glob('*.py'):
    assert script.read_bytes()==(root/'scripts'/script.name).read_bytes()
with zipfile.ZipFile(site/'evidence.zip') as z:
    assert z.testzip()==None and 'METHODS.md' in z.namelist()
    for item in z.namelist():
        assert z.read(item)==(root/item).read_bytes() and len(z.read(item))>0
        assert Path(item).suffix in {'.txt','.py','.csv','.md'} or item=='LICENSE'
print('All numerical checks passed. Verified',len(docs),'pages,',sum(d.table for d in docs.values()),'tables,',sum(d.img for d in docs.values()),'SVGs and',sum(len(d.links) for d in docs.values()),'link or resource references.')
print('Remote destinations checked against the source list only. No network request made.')
try:
    import fitz
except ImportError:
    print('Install PyMuPDF for optional PDF checks.')
else:
    for file,pages in [(b.book,8),(b.cv,1)]:
        with fitz.open(site/file) as pdf:
            assert len(pdf)==pages and pdf.metadata['author']=='Abhimanyu Singh' and pdf.metadata['title']
            assert 'Marked true' in pdf.xref_get_key(pdf.pdf_catalog(),'MarkInfo')[1]
            assert pdf.xref_get_key(pdf.pdf_catalog(),'StructTreeRoot')[0]=='xref'
            count=0
            for idx,page in enumerate(pdf):
                assert abs(page.rect.width-595)<2 and abs(page.rect.height-842)<2
                t=page.get_text()
                assert len(t)>650 and 'Abhimanyu Singh' in t and not re.search('[□▯�]',t)
                if idx in (2,3):assert t.count('₹')>=10
                for l in page.get_links():
                    count+=1
                    if 'uri' in l:assert l['uri'].rstrip('/') in {v.rstrip('/') for v in external}
                    else:assert 0<=l['page']<pages
                if idx==pages-1:
                    assert 'CGPA' in t and '8.2' in t and 'SGPA' not in t
                    assert any(l.get('uri','').rstrip('/')==b.G20.rstrip('/') for l in page.get_links())
                if pages==8 and idx in (0,1):
                    assert any(l.get('uri','').rstrip('/')==b.G20.rstrip('/') for l in page.get_links())
            if pages==8:assert [l['page'] for l in pdf[0].get_links() if 'page' in l]==list(range(1,8))
            print('Verified',pages,'tagged A4 pages and',count,'links in',file)
try:
    from fontTools.ttLib import TTFont
    for path in (site/'assets').glob('*.woff2'):
        assert 0x20B9 in TTFont(path).getBestCmap()
    print('All three fonts include the rupee glyph.')
except ImportError:
    print('Install fonttools and brotli for optional font checks.')
# How it works: recompute each result, rebuild the HTML in memory, check the
# rendered values, trace references, then inspect the downloads and PDF structure.
