"""Case copy and data tables, shared by the site and print edition."""
from charts import *
import calendar
EMAIL='inkandinsight0045@gmail.com'
LINK='https://www.linkedin.com/in/abhimanyu-singh-550934381/'
PIB='https://www.pib.gov.in/PressReleasePage.aspx?PRID=2106113'
NASA='https://firms.modaps.eosdis.nasa.gov/content/descriptions/FIRMS_MODIS_Firehotspots.html'
EVENT='https://api.unstop.com/competitions/smart-tank-50-national-case-competition-flame-university-pune-1757615'
TISS='https://admissions.tiss.ac.in/view/6/admissions/ba-ma-admissions/about-ba-programmes/'
DEGREE='Bachelor of Science (BS) in Analytics and Sustainability Studies'
def link(url,label):return f'<a href="{url}">{label}</a>'
def table(title,headers,body):
    return '<div class="scroll" role="region" tabindex="0" aria-label="'+title+'"><table><caption>'+title+'</caption><thead><tr>'+''.join(f'<th scope="col">{col}</th>' for col in headers)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+str(r[0])+'</th>'+''.join(f'<td>{v}</td>' for v in r[1:])+'</tr>' for r in body)+'</tbody></table></div>'
def indian(v):
    s=str(round(v)); pre=s[:-3]
    return '₹'+(','.join([pre[:len(pre)%2]]*(len(pre)%2)+[pre[j:j+2] for j in range(len(pre)%2,len(pre),2)])+',' if pre else '')+s[-3:]
def money(v):return ('+' if v>0 else '−' if v<0 else '')+indian(abs(v))
def figure(title,body,note):return f'<figure><h3>{title}</h3>{body}<figcaption>{note}</figcaption></figure>'
def section(title,body):return f'<h3>{title}</h3><p>{body}</p>'
def extra(title,body):return f'<details><summary>{title}</summary>{body}</details>'
def tiles(items):return '<div class="tiles">'+''.join(f'<div><strong>{k}</strong>{l}</div>' for k,l in items)+'</div>'
ct=table('Recorded sales per growing household · rupees',['Crop','Sales records','Mean','Median','Gini'],[[a['name'],f"{a['n']} / {a['growers']}",indian(a['mean']),indian(a['median']),f"{a['gini']:.3f}"] for a in crops])
vt=table('Households growing each crop',['Village','Surveyed','Onion','Soyabean','Both'],[list(v.values()) for v in villages])
gt=table('Gross sales · ₹ lakh',['Crop','Top five','Remaining','All','Top five share'],[[a['name'],*['%.1f'%(a[k]/1e5) for k in ['top','rest','total']],f"{a['share']:.1f}%"] for a in crops])
gridtable=table('After pilot costs · exact rupees',['Packs / week']+['₹'+str(i) for i in range(8,15)],[[v]+[money(net(v,k)) for k in range(8,15)] for v in range(14,31)])
ft=table('Monthly detections · UTC, 2025',['Month','All','≥30%','≥80%'],[[calendar.month_abbr[i],*v] for i,v in enumerate(zip(*series),1)]+[['Year',*map(sum,series)]])
gtbl=table('Grid cells · 2025',['Detections per cell','Cells','Detections'],[[label,len(group),sum(group)] for label,group in [(label,[int(r['count']) for r in rows('fire_grid') if lo<=int(r['count'])<=hi]) for label,lo,hi in [('1–2',1,2),('3–7',3,7),('8+',8,704)]]])
tt=table('Daily minutes · India, age 6+',['Work','Group','Took part','Participants','Everyone ≈'],[[r['activity'],['Men and boys','Women and girls'][i%2],r['participation_pct']+'%',r['minutes_per_participant'],str(rnd(all_time[i]))] for i,r in enumerate(time)])
lt=table('Reading the livestock records',['Condition','Households','Out of'],[['Valid household code and village',187,188],['Animal input sheet present',180,187],['Positive animal count',142,180],['Also reported selling milk',64,142],['Also have a positive price',63,64]])
dt=table('Fictional attendance register',['Learner','Centre','Attended','Attendance','Call'],[[r['Learner ID'],r['Centre'][-1],r['Attended sessions']+'/8',f"{rate(r)*100:g}%",'Open' if r in todo else 'Done' if r in flagged else 'Not due'] for r in reg])
pilotwidget="""<form id="model"><fieldset><legend>Test the pilot model</legend><div class="inputs">
<label for="lift">Extra packs per store per week <output id="lv" for="lift">22</output><input type="range" min="14" max="30" value="22" id="lift"></label>
<label for="margin">Contribution per pack <output id="mv" for="margin">₹12</output><input type="range" min="8" max="14" value="12" id="margin"></label></div>
<div class="answer" role="status"><strong id="net">+₹86,400</strong><span id="break">Break-even at 19.23 packs per store per week</span></div><button type="reset">Reset assumptions</button></fieldset></form>"""
firewidget="""<div class="feature"><label for="threshold">Minimum confidence</label>
<select id="threshold"><option>All detections</option><option>30% or higher</option><option>80% or higher</option></select>"""+''.join(f'<div class="monthly" {"" if i==0 else "hidden"}>{firechart(i)}</div>' for i in range(3))+'''<p id="peak" role="status">March leads with 220 of 704 detections.</p></div>'''
toolwidget="""<div class="feature"><label class="check"><input type="checkbox" id="done"> Mark the fictional L05 call complete</label><p id="state" role="status">3 of 4 calls complete. Attendance stays at 78.1%.</p></div>"""
cases=[
dict(slug='field',tag='Field research',place='Ahilyanagar · August 2026',title='How much of onion sales came from just five households?',headline='Five households accounted for 28.4% of onion sales.',result='The top five accounted for 28.4% of recorded onion sales.',strip=['Field team, solo analysis','Excel · Python','TISS field survey','Sales comparison','Gross sales only'],
intro='Soyabean reached 160 households and onion reached 135. Can a handful of unusually large sales explain why onion sales were higher overall?',
chart=cropchart(),caption='Estimated gross sales · ₹ lakh',take='The five largest totals contributed ₹109.8 lakh for onion and ₹42.2 lakh for soyabean. The remaining onion sales still exceed total soyabean sales.',
more=tiles(zip(split,['Soyabean only','Both crops','Onion only','Neither crop']))+ct+section('The household comparison','Among 124 households with sales recorded for both crops, onion led in 76, soyabean in 41 and seven tied. A two-sided paired sign test gives p = 0.0016 after dropping ties. Households in the same village may share prices and shocks, so this is exploratory.')+figure('Two crops across five villages',small(),'Upper bar · onion. Lower bar · soyabean. A household may appear in both bars.')+vt+gt,
methods=['I collected data with the Agadgaon team, which covered 61 of 187 households. I analysed all five villages individually and used Excel for my original charts.',
'In the TISS cleaned workbook, trimming household codes raised the overlap from 122 to 125. The separate crop details sheet confirms membership. “Only” refers to these two crops.',
'In Block 3.1, add main and by-product amounts in rupees. Column G divides the main amount by kg sold, supporting a row-total interpretation of “Selling Price”. No outside price series enters the estimate.',
'Exclude one missing onion amount. Retain zeros, including two per crop with positive quantities. Calculate mean, median and uncorrected Gini within recorded growers. Higher Gini means less equal sales.'],
robust='Removing each crop’s five largest sales separately leaves ₹276.6 lakh versus ₹149.1 lakh. The ratio falls from 2.02× to 1.86×, about 1.9 to 2 times. The five largest soyabean sales account for 22.1% of its total.',
aside=section('Why use two tests?','A Mann–Whitney comparison needs independent groups. Among households growing just one of the two crops, the groups are small (10 onion, 35 soyabean). U = 234.5, two-sided p = 0.107 with tie and continuity corrections. This is weak evidence of a distributional difference in that subset. Pairing answers a different question about households that grew both.'),
limit='These are sample receipts before costs. The price source and whether responses came from records or recall remain unconfirmed.',
next='Check the zero amounts against field forms and compare cultivation, transport and selling costs before discussing profits.',
source='TISS Rural Immersion Programme · Final Cleaned Data.xlsx, Blocks 1, 3 and 3.1. Private workbook, August 2026 study.',ai='AI helped recompute the statistics from the workbook and prepare the charts and text.',files=['crops','villages','comparison'],script='field'),
dict(slug='pilot',tag='Business analysis',place='SMART TANK 5.0 · December 2026',title='Would the pilot still pay if each pack earned ₹2 less?',headline='A ₹2 cut per pack turns a gain of ₹86,400 into a loss of ₹28,000.',result='Two rupees per pack reverse the pilot decision.',strip=['Growth and governance','Scenario model','Team assumptions','Break-even grid','No sales trial'],
intro='At 22 extra packs per store per week, should Chitale Bandhu expand its Bakarwadi trial? The answer depends on what each pack contributes after variable costs.',
chart=gridchart(),caption='Pilot result after fixed costs · ₹ lakh',take='Read across a row for higher sales. At 22 packs, the outlined cell assumes ₹12 per pack. At ₹10, the same trial loses money.',
more=pilotwidget+tiles([('57,200','Extra packs'),('₹6 lakh','Trial cost'),('50,000','Break-even packs'),('19.23','Packs per store / week')])+section('From market share to the pilot','A 10% share of a ₹1.30 lakh crore benchmark means ₹13,000 crore annually. At an illustrative 8 lakh active outlets over 52 weeks, that is ₹3,125 in weekly retail sales per outlet. We cannot infer incremental packs from that figure without current sales and product mix. We used 22 as a scenario.')+section('What I worked on','I presented the executive summary, growth analysis and governance sections for Team Aigeners. The pilot economics are a team proposal. The event recorded 1,233 registrations. The third-place result is reported in my CV.')+extra('Full grid · every integer scenario',gridtable),
methods=['Propose a 13-week trial in Bengaluru and Hyderabad. Count sales from 200 test stores, with 200 comparison stores for estimating lift.',
'Assume ₹68 realised per pack, less ₹45 production and packaging, ₹7 freight and ₹4 variable trade and expiry costs. That leaves ₹12.',
'Budget ₹3 lakh for tasting, ₹2 lakh for field execution and ₹1 lakh for measurement. All cost inputs are team assumptions.',
'Multiply lift by 200 stores, 13 weeks and contribution. Subtract the fixed ₹6 lakh once. At ₹12 the model breaks even at 50,000 extra packs.'],
robust='The required weekly lift rises from 19.23 packs at ₹12 to 23.08 at ₹10. A 22-pack lift clears only the first threshold.',
aside=section('How I would test the proposal','Match stores within city and format on baseline sales, footfall and trends. Randomise within each pair if feasible. Compare changes in test and comparison stores. With 200 independent pairs, 80% power and a two-sided 5% test, the approximate detectable lift is 0.198 times the standard deviation of paired changes. A baseline is needed to express it in packs.'),
limit='We proposed the trial. Its assumed costs and lift remain unverified. Retail market share and manufacturer contribution measure different things.',
next='Check full-price reorders and subtract margin lost on other snacks before deciding whether to expand.',
source='Team Aigeners · Chitale Bandhu case model, slides 3, 11 and 14. '+link(EVENT,'Event and registrations')+'.',ai='AI helped check the arithmetic, draft the test design and build the scenario calculator.',files=['pilot','pilot_grid']),
dict(slug='fire',tag='Geospatial analysis',place='Arunachal Pradesh · 2025',title='Does March still lead when the confidence threshold rises?',headline='489 of 704 detections fell in December or January–March.',result='March stays first at both stricter confidence thresholds.',strip=['Seasonal analysis','Python · GIS','Terra and Aqua','Map · monthly counts','One year'],
intro='January, February, March and December account for 69.5% of the year’s detections. Would March still lead if we removed lower-confidence pixels?',
chart=firemap(),caption='MODIS thermal detections · 2025',take='Each circle groups detections in a 0.1° cell. The colour and size show the count. The inset locates the state in northeast India.',
more=firewidget+ft+section('Why the time window matters','January had 164 detections and March had 220. February had only 28, so the concentration was uneven. December belongs to the end of the same calendar year. This is a grouping of months, not a continuous four-month sequence.')+gtbl,
methods=['Use the Arunachal Pradesh project KMZ, derived from NASA FIRMS MODIS active fire data for Terra and Aqua. The version field reads 61.03 across all 704 records (Collection 6.1 family).',
'Count detections by UTC acquisition month in calendar 2025. Keep all repeated observations in the baseline.',
'Apply inclusive confidence cutoffs of 30% and 80%. The monthly chart rescales to the peak within each series.',
'Group the map into 0.1° cells. Use the project’s generalised Survey of India / Esri India outline and a Natural Earth coastline inset. The scale is approximate at 28° N.'],
robust='March leads with 204 of 664 detections at 30% or above and 35 of 111 at 80% or above. March through May accounts for 323 of 704 (45.9%) before filtering.',aside='',
limit='A satellite can detect the same fire on several passes. These counts do not measure burned area or establish a seasonal trend.',
next='Match detections against dated local incident logs and compare the same months over multiple years.',
source=link(NASA,'NASA FIRMS field definitions')+' · Arunachal_Pradesh_Seasonal_Fires_2025.kmz. Original download date and boundary edition unrecorded.',ai='AI helped aggregate the KMZ, test the cutoffs and draw the map.',files=['arunachal_modis_monthly','confidence','fire_grid','outline','coast'],script='fire'),
dict(slug='time',tag='Survey analysis',place='India · Time Use Survey 2024',title='Whose time counts in a national average?',headline='A 201-minute gap grows once everyone counts.',result='Including zeroes widens the domestic gap but narrows the caregiving gap.',strip=['Table analysis','Python · averages','MoSPI 2024','Gap comparison','Rounded inputs'],
intro='Among participants, the domestic work gap is 201 minutes. What changes when we include everyone aged six and older?',
chart=timechart(),caption='Female minus male time · minutes a day',take='Domestic work rises from 201 to about 212 minutes. The caregiving gap falls from 62 to about 33. The lines show direction, with values labelled at each end.',
more=tt+table('Female minus male · minutes a day',['Activity','Participants','Everyone ≈'],[[time[2*i]['activity'],u,str(rnd(v,3))] for i,(u,v) in enumerate(gaps)])+section('Why the gaps move in opposite directions','For domestic work, including zeroes lowers the male average from 88 to about 24 minutes and the female average from 289 to about 236. The larger drop for men and boys widens the gap. For care, the female average falls by more minutes, so the gap narrows.')+section('Try one calculation','For unpaid care, 34.0% × 137 gives 46.58 minutes. For men and boys, 17.9% × 75 gives 13.425. The difference is 33.155 minutes before rounding.'),
methods=['Use the national estimates for age six and above in MoSPI’s 2024 Time Use Survey release of 25 February 2025.',
'Read participation rates from Table 1 and participant minutes from Table 2. Use all reported activities for household members.',
'Multiply each rate as a fraction by participant minutes. Subtract male from female averages before rounding.'],
robust='Using caregiving as a second activity reverses the direction of the change. Including zeroes reduces both group averages, but need not reduce their difference.',aside='',
limit='Published inputs are rounded. A daily national average cannot explain why an individual missed work or study.',
next='Repeat the comparison by age and residence using survey weights when the unit records are available.',source=link(PIB,'MoSPI · Time Use Survey 2024, Tables 1 and 2')+' · India, survey day, age 6+.',ai='AI helped recalculate both gaps and present the denominator change.',files=['time_use']),
dict(slug='livestock',tag='Development research',place='Ahilyanagar · Group case',title='When does owning livestock mean cash is available?',headline='64 of 142 livestock households recorded a milk sale.',result='Only 45.1% of livestock households recorded milk sales.',strip=['Group case reanalysis','Python · joins','TISS field survey','Coverage audit','No shock dates'],
intro='A family may own cattle and still have no cash for an unexpected bill. How many households with animals recorded a positive quantity of milk sold?',
chart=lifechart(),caption='From survey coverage to recorded milk sales',take='Of the 142 households reporting livestock, 64 (45.1%) recorded a milk sale. The other 78 may use milk at home, sell other products or lack a sale record.',
more=lt+section('Why the denominator changed','The group draft counted 188 roster entries. One had a zero household code and no village. Among 187 usable records, 180 matched the animal module and 142 recorded a positive animal count. The remaining seven are missing from the module. I kept them separate from the 38 without a positive count.')+section('What the narrower measure misses','One household has a recorded milk sale without a matching positive stock count. It sits outside the 64. A sale could also precede the stock count. A follow-up would check the reference periods before treating the mismatch as an error.'),
methods=['Reanalyse the group study “Can Livestock Be Used as a Safety Net?” using the same five-village workbook as the crop case.',
'Start with valid codes in Block 1. Match Block 4 animal inputs and keep households reporting a positive animal count.',
'In Block 4.1, count each of those households once if a milk row lists a positive quantity sold. Retain households without a sale record in the denominator.'],
robust='Requiring a positive recorded price as well as a positive quantity leaves 63 households. Livestock coverage is 75.9% of the valid roster or 78.9% of those in the animal module.',aside='',
limit='Milk is one way to earn. A sale does not show whether money arrived during a shock, covered costs or prevented borrowing.',
next='Ask when the expense arose, when payment arrived and what remained after feed and veterinary costs.',
source='TISS group case · Final Cleaned Data.xlsx, Blocks 1, 4 and 4.1. This portfolio adds a new aggregate check.',ai='AI helped recheck the roster, join the modules and write this interpretation of the group case.',files=['livestock'],script='field'),
dict(slug='tools',tag='Appendix · fictional data',place='Programme monitoring',title='Which learner still needs a call?',headline='One call is open even though attendance is 78.1%.',result='L05 is the only open call under the 75% rule.',strip=['Tool demonstration','Rule checks','Fictional register','Call queue','No outcomes'],
intro='A coordinator calls families when attendance falls below 75%. Does closing the last call change the programme’s attendance rate?',
chart=toolchart(),caption='Eight scheduled sessions per learner',take='Each filled block is one attended session. L05 at Centre A attended four sessions and has no completed follow-up.',
more=toolwidget+dt,methods=['Use a fictional register for two centres with 12 learners in total.',
'Divide attended sessions by scheduled sessions. Flag rates strictly below 75%.','Check whether each flagged learner has a completed call.'],
robust='L03 and L08 each attended exactly 75%. L12 attended 8/8. Only four learners fall below the threshold and three calls are complete.',aside='',
limit='A completed call measures contact. It cannot establish learning or future attendance.',
next='Verify the four absences for L05 and ask about barriers before deciding on support.',
source='Fictional education register · November 2026. No actual learner records.',ai='AI assisted with the fictional example, its logic checks and the interactive demonstration.',files=['education_records'])]
# How it works: keep narrative and evidence in one ordered list. Tables and charts
# are calculated from the same CSV inputs so the print and web versions agree.

G20='https://abhimanyusingh.shinyapps.io/g20-child-observatory/'

gtable=table('Country coverage by year',['Year','Under-five','Infant','Schooling','Homicide','All four'],[[year,*row] for year,row in zip(gyears,gcoverage)]+[['Total',*map(sum,zip(*gcoverage))]])
gintro='India’s under-five mortality rate fell from 5.81 to 3.30 deaths per 100 live births between 2010 and 2020. The dashboard shows all 11 years of that trend, yet India has no index score.'
gai='AI helped verify the calculations and prepare this portfolio page.'
gcase=dict(slug='g20',tag='G20 Child Observatory',place='Independent project · 2010–2020',title='Why is India missing from the ranking?',headline='Why is India on the chart but missing from the ranking?',result='Fifteen countries qualified for the index. Four lacked sufficient data.',strip=['Sole developer','R Shiny · Plotly · Leaflet','OWID · IHME','Live dashboard','Uneven coverage'],
intro=gintro,chart=g20chart(),caption='How many of the 19 countries reported each measure?',take='Only 59 of 209 country-year records had all four measures. They came from four years alone, even though both mortality series cover the full period.',
more='<div class="actions"><a href="'+G20+'" class="btn main">Open the live R Shiny dashboard</a></div>'+gtable+section('Why India stays on the trend chart','The dataset has no child homicide observations for India, China, Indonesia or Saudi Arabia. Entering zero would have rewarded missing data with the highest possible protection score. I kept the available trends visible and left those four countries unranked.'),
methods=['I built and published the G20 Child Observatory in R Shiny. It covers 16 indicators across 19 countries from 2010 to 2020. I used Plotly for the charts and Leaflet for the map.',
'Use the four core series from Our World in Data. Require at least two years with both mortality measures, learning-adjusted schooling and child homicide. The two IHME mental health indicators appear only in the wider dashboard.',
'For each eligible country, average each measure over complete years, then scale across countries from 0 to 100. Reverse mortality and homicide so lower rates score higher.',
'Average the two mortality scores for survival. Give survival, schooling and protection equal weight. Filters change the display but preserve the common reference group.'],
robust='The dashboard tests for below-median under-five mortality, above-median schooling and above-median child homicide. No country meets all three strict conditions. In a separate check for this portfolio, allowing equality on mortality alone adds Canada. Its rate exactly matches the median of 0.5325 per 100 live births.',
aside=section('How to inspect the result','In Indicator &amp; Trends, choose Under-five mortality rate and spotlight India under Historical trend. Then search for India in the Child Development Index comparison table. The data gap appears as “Insufficient Data”.'),
limit='One homicide measure cannot describe every aspect of child safety. Four countries have no index score, and the observation years vary across the others.',
next='I would compare rankings under alternative weights and check whether one unusual year shifts a country’s position.',
source=link(G20,'G20 Child Observatory')+' · My independent R Shiny project using Our World in Data and IHME Global Burden of Disease.',ai=gai,files=['g20_core'])
cases.append(gcase)
