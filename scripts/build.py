"""Refresh the static site from the CSVs. The included site is already built."""
import json,shutil,zipfile,re
from urllib.parse import urlsplit
from content import *
site=root/'site'
downloads=site/'evidence'
downloads.mkdir(exist_ok=True)
basefile=root/'domain.txt'
base=basefile.read_text().strip().rstrip('/') if basefile.exists() else ''
assert not base or re.fullmatch(r'https://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._-]+)*',base)
absolute=lambda x:(base+'/' if base else '')+x
indexTitle="Abhimanyu Singh | Research and data analyst | TISS Mumbai"
cv='Abhimanyu_Singh_CV.pdf'
book='Abhimanyu_Singh_Research_Portfolio.pdf'
def header(title,desc,slug):
    url=absolute(slug+'.html' if slug!='index' else '') or './'
    meta={'@context':'https://schema.org','@type':'Person','name':'Abhimanyu Singh','email':'mailto:'+EMAIL,'sameAs':[LINK],'affiliation':{'@type':'CollegeOrUniversity','name':'Tata Institute of Social Sciences, Mumbai'}}
    canon=f'<link rel="canonical" href="{url}">' if base else ''
    if base:meta.update(url=base+'/')
    return f"""<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">{canon}
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="{absolute('assets/preview.png')}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Abhimanyu Singh, TISS Mumbai. Research and data analysis with a map of satellite detections.">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title)}"><meta name="twitter:description" content="{escape(desc)}"><meta name="twitter:image" content="{absolute('assets/preview.png')}">
<link rel="icon" href="assets/mark.svg"><link rel="preload" href="assets/Fraunces400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/DMSans400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/DMSans700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css"><script type="application/ld+json">{json.dumps(meta)}</script>
<script defer src="assets/interact.js"></script></head><body><a class="skip" href="#main">Skip to content</a>
<div class="wrap"><nav aria-label="Main"><a class="brand" href="index.html"><img width="34" height="34" src="assets/mark.svg" alt="">Abhimanyu Singh</a><div class="row">
<a href="index.html#work">Work</a><a href="index.html#skills">Skills</a><a href="{cv}">CV</a><a href="#contact">Contact</a></div></nav><main id="main">"""
footer=f"""</main><footer id="contact"><div class="bottom"><div class="linkrow">
<a href="mailto:{EMAIL}">{EMAIL}</a>{link(LINK,'LinkedIn')}{link(book,'Portfolio PDF')}{link('evidence.zip','Code and data')}</div><span>Updated 17 December 2026</span></div>
<p style="margin-top:16px">Each case links to its methods and inputs. AI assisted with analysis checks, code, graphics and editing. Fieldwork is shared only in aggregate. This site uses no analytics or tracking cookies.</p></footer></div></body></html>"""
def card(i,c):
    url=c['slug']+'.html'
    thumb=(firechart() if i==2 else c['chart'])
    name='0'+str(i+1) if i!=5 else 'A'
    return f"""<article class="card" id="{c['slug']}"><div class="thumb" aria-hidden="true">{thumb}</div><span class="tag">{name} &nbsp; / &nbsp; {c['tag']}</span>
<h3>{c['title']}</h3><p>{c['result']}</p><div class="row"><span>{c['strip'][1]}</span><a href="{url}" aria-label="Read case ↗ · {c['tag']} and view data tables">Read case ↗</a></div></article>"""
def matrix():
    work=[('R Shiny and composite indices','G20 Child Observatory',6),('Fieldwork and Excel charts','Crop reach and receipts',0),('Python and statistical tests','Paired sign test and Mann–Whitney U',0),('Scenario modelling','Pilot break-even grid',1),('Geospatial aggregation','MODIS cutoffs and grid map',2),('Survey interpretation','Participation and time per person',3),('Data cleaning and joins','Household coverage audit',4),('JavaScript and rule testing','Fictional call queue',5)]
    return table('Evidence by method',['Method','Where to see it'],[[label,link(cases[i]['slug']+'.html',title)] for label,title,i in work])
def home():
    out=header(indexTitle,'Six research cases in sustainable development and business, with survey evidence, a retail pilot model, reproducible charts and a downloadable CV.','index')
    out+=f"""<div class="hero"><div><div class="eyebrow">TISS Mumbai &nbsp; / &nbsp; Research portfolio</div>
<h1>Abhimanyu Singh</h1><p class="dek">Research and data analyst, sustainability and development.</p>
<p class="sub">{DEGREE}<br>Tata Institute of Social Sciences, Mumbai · 2025–2029</p>
<p class="sub">I use field surveys and public data to test how much a result depends on who gets counted.</p>
<div class="actions"><a class="btn main" href="#work">View work ↓</a><a class="btn" href="{G20}">Live R Shiny app</a><a class="btn" href="{cv}" download>Download CV</a><a class="btn" href="mailto:{EMAIL}">Email me</a></div></div>
<a href="fire.html" class="canvas" ><div class="topline"><span>Arunachal Pradesh</span><span>MODIS &nbsp; / &nbsp; 2025</span></div>{firemap(True)}<div class="under"><strong>704 detections, one state</strong><span>↗</span></div></a></div>
<section class="proof" aria-label="Evidence at a glance"><div><strong>3rd place</strong>SMART TANK 5.0 · FLAME University<br>{link(EVENT,'1,233 event registrations')}</div><div><strong>187 households</strong>Five villages in Ahilyanagar<br>{link('field.html','Explore the fieldwork')}</div><div><strong>MoSPI &amp; NASA FIRMS</strong>Public survey and satellite data<br>{link('time.html','See the time-use comparison')}</div></section>
<section class="block" id="work"><div class="tag">Six research cases and a tool demo</div><h2>Selected work</h2>
<article class="featured" id="g20"><div><div class="tag">Featured · Independent R Shiny project</div><h3>G20 Child Observatory</h3><p>India has 11 years of mortality data. Why doesn’t it have a rank?</p><p>Only 59 of 209 country-year records met all four data requirements.</p><div class="actions"><a href="{G20}" class="btn main">Open R Shiny dashboard</a><a class="btn" href="g20.html">Read the case</a></div></div><div aria-hidden="true"><p class="tag">Countries reporting each measure</p>{g20chart()}</div></article>
<div class="cards">{''.join(card(i,c) for i,c in enumerate(cases[:6]))}</div></section>
<section id="skills" class="block skills"><div><div class="tag">Skills</div><h2>Methods in use</h2><p>Each case includes its calculations, data limits and a question to investigate next.</p></div>{matrix()}</section>
<section id="about" class="block profile"><div><div class="tag">About</div><h2>Working from Mumbai</h2></div><div>
<p>During rural immersion at TISS, I worked with the Agadgaon team. Across five villages, more households grew soyabean, but onion brought in more money. I wanted to know whether that difference came from just a few large sales. That is the kind of question I like to follow through the data.</p>
<p>I’m looking for paid remote research and data analyst internships or short projects with sustainability, development and policy teams.</p>
<p><b>Available immediately · IST</b><br>Up to 30 hours a week through 15 January 2027, then 20 hours a week. Five days per week, up to six hours a day, then four.</p>
<div class="linkrow">{link(TISS,'Degree programme')}{link(book,'Download portfolio')}{link('evidence.zip','Reproduce the work')}</div></div></section>"""
    return out+footer

def detail(i,c):
    ident='Case 0'+str(i+1) if i<5 else 'Tool demo' if i==5 else 'Featured dashboard'
    s=header(c['headline']+' | Abhimanyu Singh',c['intro'],c['slug'])
    s+=f"""<header class="title"><div class="eyebrow">{ident} &nbsp; / &nbsp; {c['tag']} &nbsp; / &nbsp; {c['place']}</div><h1>{c['headline']}</h1><p class="dek">{c['intro']}</p></header>"""
    s+='<dl>'+''.join(f'<div><dt>{title}</dt><dd>{desc}</dd></div>' for title,desc in zip(['Role','Tools','Data','Output','Limits'],c['strip']))+'</dl>'
    s+='<div class="lead"><div class="article"><h2 class="sr">Results</h2>'+figure(c['caption'],('<div class="wide" tabindex="0" role="region" aria-label="Scroll through the grid">'+c['chart']+'</div>' if i==1 else c['chart']),c['take'])+c['more']+'</div>'
    s+='<aside><span class="tag">Method</span><h2>How it works</h2><ol>'+''.join(f'<li>{l}</li>' for l in c['methods'])+'</ol>'+section('Sensitivity check',c['robust'])+c['aside']+'</aside></div>'
    s+=f"""<section class="endgrid"><h2>What I’d check next</h2><div><p>{c['limit']}</p><p>{c['next']}</p></div></section>
<section class="repro"><h2>Reproduce it</h2><p>{c['source']}</p><p>{c['ai']}</p>
<p>Download the evidence pack and run <code>python scripts/check_results.py</code>. {("The public checks use aggregates. Re-extracting them requires the private survey workbook." if i in (0,4) else "Run fire.py on the state project KMZ for a fresh count. The public checks use grouped detections." if i==2 else "The CSV inputs and calculations are included.")}</p>"""
    files=['check_results.py']+([c['script']+'.py'] if 'script' in c else [])+[f+'.csv' for f in c['files']]
    s+='<div class="linkrow">'+link('evidence.zip','Evidence pack')+''.join(f'<a href="evidence/{fn}" download>{fn}</a>' for fn in files)+'</div></section>'
    dest=cases[0] if i==6 else cases[i+1] if i<5 else None
    s+='<div class="next">'+link('index.html#work','← All work')+(link(dest['slug']+'.html',dest['tag']+' →') if dest else link(cv,'View CV →'))+'</div>'
    return s.replace('<form id="model">',f'<form id="model" data-weeks="{weeks}" data-cost="{cost}">')+footer

def build():
    with (data/'pilot_grid.csv').open('w',encoding='utf-8',newline='') as f:
        csv.writer(f).writerows([['packs_per_store_week','contribution_inr','net_inr']]+[[x,y,net(x,y)] for y in range(8,15) for x in range(14,31)])
    check()
    pages={'index':home(),**{c['slug']:detail(i,c) for i,c in enumerate(cases)}}
    for name,page in pages.items():(site/(name+'.html')).write_text(page,encoding='utf-8')
    for f in [*data.glob('*.csv'),*(root/'scripts'/f for f in ['field.py','fire.py','check_results.py'])]:
        shutil.copyfile(f,downloads/f.name)
    # A sitemap requires an absolute origin. Keep the unconfigured template out of robots.txt.
    origin=base or '[MY DOMAIN]'
    (site/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{origin}/{"" if s=="index" else s+".html"}</loc></url>\n' for s in pages)+'</urlset>\n')
    (site/'robots.txt').write_text('User-agent: *\nAllow: /\n'+('Sitemap: '+base+'/sitemap.xml\n' if base else ''))
    with zipfile.ZipFile(site/'evidence.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in [*data.iterdir(),*(root/'scripts'/fn for fn in ['field.py','fire.py','check_results.py','charts.py','content.py','export_charts.py']),root/'LICENSE',root/'METHODS.md']:
            z.write(f,f.relative_to(root))
if __name__=='__main__':build()
# How it works: assemble HTML around the prepared figures, export every grid
# combination, then copy public evidence beside the pages for offline access.
