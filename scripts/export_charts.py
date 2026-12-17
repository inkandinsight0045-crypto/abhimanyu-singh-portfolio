"""Optional. Run python scripts/export_charts.py to make static SVG copies."""
from pathlib import Path
import re
import charts as c
out=Path(__file__).resolve().parents[1]/'charts'
palette=dict(ink='#112f30',paper='#fbfaf5',teal='#00665d',red='#aa391d',dim='#465e5b',
             wash='#d8e3db',map='#e4ebe1',ochre='#87600c',good='#cae7d9',bad='#f8dfce')
def export():
    c.check()
    out.mkdir(exist_ok=True)
    figures={'g20_coverage':c.g20chart(),'crop_sales':c.cropchart(), 'villages':c.small(), 'pilot':c.gridchart(),
             'map':c.firemap(),'monthly_all':c.firechart(),'monthly_30':c.firechart(1),
             'monthly_80':c.firechart(2), 'time':c.timechart(),'livestock':c.lifechart(),
             'fictional_attendance':c.toolchart()}
    for name,svg in figures.items():
        svg=re.sub(r'var\(--([a-z]+)\)',lambda m:palette[m.group(1)],svg)
        svg=svg.replace('<svg ', '<svg font-family="DM Sans, Arial, sans-serif" ')
        (out/(name+'.svg')).write_text(svg,encoding='utf-8')
    print('Wrote',len(figures),'charts in',out)
if __name__=='__main__':export()
# How it works: call the site chart functions, replace the CSS colours with
# the light palette and write one file per figure or confidence setting.
