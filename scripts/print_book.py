"""Create the offline, tagged A4 portfolio, separate CV and social preview."""
from build import *
from playwright.sync_api import sync_playwright
import os, tempfile, fitz
from pathlib import Path
css=(site/'assets/style.css').read_text().split('@media')[0].replace('url(','url(assets/')
css+=(root/'scripts/print.css').read_text()
import base64
for file in (site/'assets').glob('*.woff2'):
    css=css.replace('assets/'+file.name,'data:font/woff2;base64,'+base64.b64encode(file.read_bytes()).decode())
def html(body,title):
    return f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="author" content="Abhimanyu Singh"><title>{title}</title><style>{css}</style></head><body>{body}</body></html>'
def mail():return link('mailto:'+EMAIL,EMAIL)
def top(label):
    return '<header><span>Abhimanyu Singh &nbsp; / &nbsp; '+label+'</span><a href="#index">Back to index &nbsp; ↑</a></header>'
cover="""<article id="index" class="cover"><header><small>Research portfolio &nbsp; / &nbsp; Mumbai</small><span>17 December 2026</span></header>
<h1>Abhimanyu Singh</h1><p class="sub">Research and data analyst, sustainability and development</p>
<p class="bio">Bachelor of Science (BS) in Analytics and Sustainability Studies<br>Tata Institute of Social Sciences, Mumbai &nbsp; · &nbsp; 2025–2029</p>
<div class="reverse"><div><small>SMART TANK 5.0</small><div class="big">3rd place</div><p>National case competition<br>FLAME University, Pune</p><p>Team Aigeners · Chitale Bandhu</p>"""+link(EVENT,'1,233 event registrations')+'</div>'+firemap(True)+"""</div><p class="small">Map from case 03 &nbsp; / &nbsp; 704 MODIS detections in Arunachal Pradesh, 2025</p>
<div class="menu"><small>Open a case</small>"""
printcases=[gcase,*cases[:5]]
for j,(c,heading) in enumerate(zip(printcases,['Why is India missing from the ranking?','Who accounted for the largest crop sales?','What would make a retail trial pay?','Does March lead at higher confidence?','Whose time counts in the average?','Can milk sales cushion a financial shock?'])):
    number="R" if not j else "0"+str(j)
    cover+=f"""<a href="#{c['slug']}"><b>{number}</b><span>{heading}</span><i>{c['tag']}</i></a>"""
cover+='''</div><div class="copy"><h3>Paid remote internships and short research projects</h3><p>Available immediately, IST. Up to 30 hours a week through 15 January 2027 and 20 hours a week thereafter, over five days.</p></div><div class="bottom">'''+mail()+link(G20,'Live R Shiny dashboard')+link(LINK,'LinkedIn')+link('#cv','One-page CV')+'</div></article>'
def col(h,t):return '<div>'+section(h,t)+'</div>'
def pair(a,b):return '<div class="cols">'+a+b+'</div>'
def call(text):return '<div class="rule">'+text+'</div>'
def fig(c):return '<figure class="panel"><h3>'+c['caption']+'</h3>'+c['chart']+'<figcaption>'+c['take']+'</figcaption></figure>'
def page(j,c,body):
    z=f'<article id="{c["slug"]}">'+top('0'+str(j) if j else 'Featured dashboard')+f'<div class="ey">{c["tag"]} &nbsp; / &nbsp; {c["place"]}</div><h2>{c["headline"]}</h2><p class="intro">{c["intro"]}</p>'
    z+='<dl>'+''.join(f'<div><dt>{title}</dt><dd>{desc}</dd></div>' for title,desc in zip(['Role','Tools','Data','Output','Limits'],c['strip']))+'</dl>'
    credit = 'Our World in Data · IHME Global Burden of Disease. Independent R Shiny project by Abhimanyu Singh.' if c['slug']=='g20' else c['source']
    z+=body+'<div class="notes"><p>'+credit+'</p><p>'+c['ai']+'</p></div><div class="bottom">'+mail()+link('#cv','View CV')+link(LINK,'LinkedIn')+f'<span>0{j+2} / 08</span></div></article>'
    return z
f,pilot,fire,t,l,tool,g=cases
body1='<div class="panel"><div class="shelf"><div><h3>Top five and remaining sales · ₹ lakh</h3>'+cropchart()+'</div><div><h3>Households in each village</h3>'+small()+'</div></div><p class="small">Left · The top five contributed ₹109.8 lakh for onion and ₹42.2 lakh for soyabean (22.1%).<br>Right · Upper bar shows onion, lower bar soyabean. The same household can grow both.</p></div>'+ct
body1+=pair(col('How the overlap changed','I worked with the Agadgaon team (61 of 187 households) and analysed the five villages individually. Trimming spaces raised the overlap from 122 to 125. Of the rest, 35 grew only soyabean, 10 only onion and 17 neither.'),col('What counts as sales','I added main and by-product amounts. The sheet divides main receipts by kg sold to get a unit price. I kept zeroes and excluded a missing onion value. Gini measures how unevenly sales are spread. It ranges from zero towards one.'))
body1+=pair(col('Within the same household','Of 124 complete pairs, onion led in 76, soyabean in 41 and seven tied. A paired sign test excluding ties gives p = 0.0016. Shared village conditions may affect the result.'),col('Across separate groups','For the 10 onion-only and 35 soyabean-only households, Mann–Whitney U = 234.5, p = 0.107. These small groups give less clear evidence than the paired comparison.'))
body1+=call('Removing the five largest totals per crop leaves ₹276.6 lakh versus ₹149.1 lakh. The ratio falls from 2.02× to 1.86×. I’d verify the price source and deduct costs before comparing profit.')
body2=fig(pilot)+pair(col('The assumptions behind ₹12','The team assumed ₹68 realised per pack less ₹45 for production and packing, ₹7 freight and ₹4 for trade and expiry. We budgeted ₹3 lakh for tasting, ₹2 lakh for execution and ₹1 lakh for measurement.'),col('The hurdle for 200 test stores','200 × 13 weeks × 22 packs = 57,200 extra packs. At ₹12, break-even is 50,000 packs or 19.23 per store per week. At ₹10 it takes 23.08. The 200 comparison stores add no sales to the model.'))
body2+=pair(col('Where 22 comes from','A 10% target on ₹1.30 lakh crore implies ₹13,000 crore in retail sales. It cannot tell us the weekly lift without baseline sales and product mix. We treated 22 as a scenario for Bengaluru and Hyderabad.'),col('How I’d design the comparison','Pair stores by city, format, footfall and sales trend. Randomise within pairs. With 200 independent pairs, 80% power and 5% two-sided significance, detectable lift is about 0.198 paired standard deviations. Baseline data must supply that spread.'))
body2+=call('I presented the executive summary, growth and governance sections. Before expanding, I’d check reorders and deduct margin lost on other snacks. No trial was run.')
body3='<div class="panel shelf">'+firemap()+'<div><h3>March leads at every cutoff.</h3><p>All levels<br><b>220 of 704</b></p><p>At least 30%<br><b>204 of 664</b></p><p>At least 80%<br><b>35 of 111</b></p></div></div><div class="month"><h3>Monthly detections · all confidence levels</h3>'+firechart()+'</div>'
body3+=pair(col('Reading the peaks','January ranks second with 164. February dips to 28. March to May contributes 323, or 45.9%. December and the first three months all belong to 2025.'),col('What to verify','I grouped Terra and Aqua pixels by UTC month, keeping repeat passes. One fire can appear several times. I’d check local incident logs and compare more years.'))
body3+='<p class="small">MODIS Collection 6.1 family · file version 61.03. One dot per occupied grid cell. Generalised Survey of India / Esri India outline. Natural Earth locator. Approximate scale at 28° N.</p>'
body4=fig(t)+tt+pair(col('Domestic work','Including people who reported no domestic work lowers both averages. The male average falls from 88 to about 24 minutes. The female average falls from 289 to about 236. The first drop is larger.'),col('Caregiving','The female average falls from 137 to 46.6 minutes. The male average falls from 75 to 13.4. Here the larger drop is on the female side, so the gap narrows.'))
body4+=call('<b>How to check it</b> &nbsp; Multiply each participation rate by the corresponding participant minutes. For care, 0.34 × 137 − 0.179 × 75 gives 33.155 minutes. Round after subtracting.')+'<p class="copy">These rounded national inputs cannot explain individual choices. I’d repeat the comparison by age and residence using survey weights.</p>'
body5=fig(l)+tiles([('75.9%','Of the roster had stock'),('45.1%','Of those sold milk'),('63','Also had a price'),('7','Missing animal records')])
body5+=pair(col('Who enters the calculation?','The group draft used 188 roster entries. One record has a zero code and no village. I used 187 valid households. Among the 180 with an animal module, 142 reported a positive count. That gives 78.9% on the narrower base.'),col('What counts as a milk sale?','I matched the animal input records to milk rows with a positive quantity sold. Each household counts once. Requiring a positive price as well reduces the count from 64 to 63. One other milk seller lacked a positive stock count.'))
body5+=call('A sale on credit and cash received on the day of a medical bill count equally here. Only the second tells us that the money was available when the household needed it.')
body5+='<div class="copy">'+section('A question for the next interview','When was the last unexpected expense, when did the buyer pay, and how much was left after feed and veterinary costs? That sequence would help distinguish routine income from cash available in an emergency.')+'</div>'
def dashboard_qr(url):
    from reportlab.graphics.barcode import qrencoder
    qr=qrencoder.QRCode(None,qrencoder.QRErrorCorrectLevel.M)
    qr.addData(url)
    qr.make()
    n=qr.getModuleCount()
    modules=''.join(f'M{x+4} {y+4}h1v1h-1z' for y in range(n) for x in range(n) if qr.isDark(y,x))
    return f'<svg role="img" aria-label="Scan to open the G20 Child Observatory" viewBox="0 0 {n+8} {n+8}" xmlns="http://www.w3.org/2000/svg"><rect width="100%" height="100%" fill="white"/><path d="{modules}" fill="#092f2e" shape-rendering="crispEdges"/></svg>'

bodyG='<a class="live" href="'+G20+'"><div class="project"><b>G20 Child Observatory</b><span>16 indicators · 19 countries · 2010–2020</span><span class="address">'+G20.removeprefix('https://')+'</span></div><strong>Open R Shiny dashboard</strong>'+dashboard_qr(G20)+'</a>'+fig(g)
bodyG+=pair(col('What did it take to qualify?', 'I counted a year only when both mortality rates, learning-adjusted schooling and child homicide were recorded together. Fifteen countries had at least two such years.'),col('Why leave four countries unranked?', 'India, China, Indonesia and Saudi Arabia had no child homicide data in this panel. Filling the gaps with zero would have given all four the highest possible protection score.'))
bodyG+=pair(col('How I scored each country','I averaged each measure over complete years and scaled it to 0–100. Lower mortality and homicide rates scored higher. I combined both mortality scores into survival, then weighted survival, education and protection equally.'),col('What changes at the cutoff?', 'No country combined below-median under-five mortality with above-median schooling and child homicide. Canada’s mortality rate matched the median of 0.5325 per 100 live births. Allowing a tie on that measure added Canada.'))
bodyG+=call('<b>Try it in the app.</b> In <b>Indicator &amp; Trends</b>, spotlight India on the under-five mortality chart. Then search for India in the <b>Child Development Index</b> comparison table.')
def resume(inside):
    h='h2' if inside else 'h1'
    k='h3' if inside else 'h2'
    head=lambda x:f'<{k} class="block">{x}</{k}>'
    job=lambda a,b:f'<div class="job"><strong>{a}</strong><span>{b}</span></div>'
    z='<article id="cv">'+(top('CV') if inside else '<header><small>Curriculum vitae</small><span>Mumbai, India</span></header>')+f'<{h} class="name">Abhimanyu Singh</{h}><p class="cvsub">Field research, data analysis and sustainability</p><div class="cvtop">'+mail()+link(LINK,'LinkedIn')+'<span>Mumbai, India</span></div>'
    z+=head('Education')+job('Tata Institute of Social Sciences, Mumbai','Expected June 2029')+'<p><b>B.S. in Analytics and Sustainability Studies</b> &nbsp; · &nbsp; First-year CGPA <b>8.2</b></p><p>Coursework includes probability and inferential statistics, social research, R programming, SPSS, and environmental and social impact assessment.</p>'
    z+=head('National case competition')+job('3rd place · SMART TANK 5.0','December 2026')+'<p>FLAME University, Pune · Team Aigeners, TISS Mumbai</p><ul><li>Presented to industry judges in the final of a three-round competition with 1,233 registrations.</li><li>Calculated the weekly retail sales per store required for Chitale Bandhu’s 10% market share target. Proposed a 13-week trial comparing 200 test stores with 200 similar stores in Bengaluru and Hyderabad.</li></ul>'
    z+=head('Selected research and projects')+job('G20 Child Observatory · R Shiny',link(G20,G20.removeprefix('https://')))+'<p>Independently built and published a dashboard covering 16 indicators in 19 countries. Of 209 country-year records (2010–2020), 59 had all four index measures. Plotted trends for all 19 countries and ranked the 15 with at least two complete years.</p>'
    z+=job('Farming households in Ahilyanagar, Maharashtra','August 2026')+'<p>Collected primary data with the Agadgaon team, which covered 61 of the 187 households in a five-village study. Used Excel to compare estimated gross sales with crop reach. The five largest onion sales accounted for 28.4% of the total for that crop.</p>'
    z+=job('Seasonal fire detections in Arunachal Pradesh','')+'<p>Compared seasonal counts in a 2025 mapping project. Of 704 satellite detections, 323 occurred in the pre-monsoon months (45.9%).</p>'
    z+=head('Tools and methods')+'<p><b>Project work</b> &nbsp; R Shiny, Plotly, Leaflet, Excel, household surveys and mapping.</p><p><b>Coursework</b> &nbsp; R, dplyr, ggplot2, Quarto, SPSS, MATLAB and C++.</p>'
    return z+'</article>'
portfolio=cover+''.join(page(j,c,b) for j,(c,b) in enumerate(zip(printcases,[bodyG,body1,body2,body3,body4,body5])))+resume(True)
preview='<div style="width:1200px;height:630px;background:var(--deep);color:var(--paper);display:flex;gap:10px;align-items:center;padding:54px"><div style="width:515px"><small style="font-size:19px;color:var(--accent)">TISS Mumbai &nbsp; / &nbsp; Portfolio</small><h1 style="font-size:92px;margin:24px 0 26px;line-height:.99">Abhimanyu Singh</h1><p style="font-size:33px;line-height:1.23">Research and data analysis<br>for sustainability and development</p></div><div style="width:565px">'+firemap(True)+'</div></div>'
def make():
    with sync_playwright() as pw:
        args={'executable_path':os.environ['CHROME_BIN']} if os.getenv('CHROME_BIN') else {}
        b=pw.chromium.launch(**args)
        tab=b.new_page(viewport={'width':1200,'height':630},color_scheme='light')
        tmp=site/'_render.html'
        for name,content,title in [(book,portfolio,'Abhimanyu Singh | Research and data analysis portfolio'),(cv,resume(False),'Abhimanyu Singh | Curriculum vitae'),('preview',preview,'Research and data analysis')]:
            tmp.write_text(html(content,title),encoding='utf-8')
            tab.goto(tmp.resolve().as_uri()+'?'+name)
            tab.evaluate("document.fonts.ready")
            if tab.evaluate("[...document.fonts].some(f=>f.status==='error')"):
                tab.reload()
                tab.evaluate("document.fonts.ready")
            assert tab.evaluate("[...document.fonts].every(f=>f.status==='loaded')")
            if name=='preview':
                tab.screenshot(path=str(site/'assets'/'preview.png'))
                continue
            print(name,tab.evaluate("""Array.from(document.querySelectorAll('article')).map(a=>[a.id,a.clientHeight-a.scrollHeight,Math.round(a.getBoundingClientRect().bottom-a.lastChild.getBoundingClientRect().bottom)])"""))
            raw=tab.pdf(format='A4',print_background=True,tagged=True,outline=True,prefer_css_page_size=True)
            doc=fitz.open(stream=raw,filetype='pdf')
            doc.set_metadata(dict(title=title,author='Abhimanyu Singh',subject='Research and analytics'))
            doc.save(site/name,garbage=3,deflate=True)
            print('Pages',len(doc),'links', [len(pg.get_links()) for pg in doc])
            doc.close()
        tmp.unlink()
        b.close()
if __name__=='__main__':make()
# How it works: lay the same data out on A4 sheets, load the bundled fonts,
# print with structural tags and internal links, and add PDF author metadata.
