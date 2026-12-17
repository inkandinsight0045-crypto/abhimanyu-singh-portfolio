"""Optional offline browser checks after installing Playwright and Chromium."""
import os
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
import threading,functools
from pathlib import Path
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
site=Path(__file__).resolve().parents[1]/'site'
serv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(site)))
threading.Thread(target=serv.serve_forever,daemon=True).start()
def run():
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
  for w,theme in [(360,'light'),(360,'dark'),(768,'light'),(1280,'dark'),(1280,'light')]:
   t=b.new_page(viewport={'width':w,'height':850},color_scheme=theme,reduced_motion='reduce')
   errors=[]
   t.on('pageerror',lambda x:errors.append(str(x)))
   root=f'http://127.0.0.1:{serv.server_port}/'
   for n in ['index','g20','field','pilot','fire','time','livestock','tools']:
    t.goto(root+n+'.html')
    t.evaluate("document.fonts.ready")
    count=t.evaluate("""[...document.fonts].map(f=>f.status)""")
    assert set(count)=={'loaded'}, (n,count)
    width=t.evaluate('document.documentElement.scrollWidth')
    assert width<=w,(w,n,width)
    t.keyboard.press('Tab')
    assert t.evaluate("document.activeElement.className==='skip' && getComputedStyle(document.activeElement).outlineStyle!=='none'")
    t.keyboard.press('Enter')
    assert t.url.endswith('#main')
    if n=='pilot':
     t.focus('#margin')
     for _ in range(2):t.keyboard.press('ArrowLeft')
     assert t.inner_text('#net')=='−₹28,000' and '23.08' in t.inner_text('#break'),t.inner_text('#net')
     t.locator('[type=reset]').click()
     t.wait_for_function('document.getElementById("net").textContent==="+₹86,400"')
     t.locator('summary').click()
     assert len(t.locator('details tbody tr').all())==17
     assert t.evaluate("""()=>{for(let l=14;l<=30;l++)for(let m=8;m<=14;m++){let e=document.getElementById('margin');e.value=m;document.getElementById('lift').value=l;e.dispatchEvent(new Event('input',{bubbles:true}));let r=Number(document.getElementById('net').innerText.replace(/₹|,/g,'').replace('−','-'));if(r!==l*m*2600-600000)return false}return true}""")
     t.locator('[type=reset]').click()
    if n=='fire':
     for i,v in enumerate(['220','204','35']):
      t.select_option('#threshold',index=i)
      assert v in t.inner_text('#peak') and t.locator('.monthly:visible').count()==1
    if n=='tools':
     t.focus('#done');t.keyboard.press('Space')
     assert '100%' in t.inner_text('#state') and '78.1%' in t.inner_text('#state')
     t.keyboard.press('Space')
     assert '3 of 4' in t.inner_text('#state')
    if os.getenv('AXE_JS') and (w==360 or (w==1280 and theme=='light')):
     t.add_script_tag(path=os.environ['AXE_JS'])
     a=t.evaluate("""async()=> (await axe.run(document, {runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.map(r=>[r.id,r.nodes.slice(0,2).map(n=>n.target)])""")
     assert not a,(w,theme,n,a)
    assert not errors,errors
   t.goto(root+'index.html#pilot')
   assert t.locator('#pilot').bounding_box()['y']<100
   t.close()
   print('OK',w,theme,flush=True)
  b.close()
try:run()
finally:serv.shutdown()
# How it works: serve the local release on loopback, navigate with the keyboard,
# verify controls and layout in five viewing conditions, then close the server.
