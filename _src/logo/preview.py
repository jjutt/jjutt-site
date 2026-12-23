# Applies the JUTT mark (tab icon + header) to a copy of the built page. The wheel stays everywhere else.
import json,re,os,asyncio
D=json.load(open('/home/claude/logo/d.json'))['F']; h=open('/home/claude/site/v4/index.html',encoding='utf8').read()
h=h.replace('<symbol id="sun"',f'<symbol id="jj" viewBox="-50 -50 100 100"><path d="{D}" stroke-width=".9" stroke-linejoin="round"/></symbol><symbol id="sun"',1)
def sw(pat):
    global h
    m=re.search(pat,h,re.S); assert m,pat; h=h.replace(m[0],m[0].replace('#sun','#jj'),1)
sw(r'<a class="logo".*?</svg>'); sw(r'<svg class="[^"]*sunfix[^"]*".*?</svg>')
h=h.replace('</style>\n','</style>\n<style>.sunfix{transform:none!important;stroke:var(--accent)}.logo .sun{width:1.5em!important;height:1.5em!important}.logo{gap:.34em!important}@media(max-width:480px){.logo .sun{width:1.9em!important;height:1.9em!important}}</style>\n',1)
os.makedirs('/home/claude/logo/out',exist_ok=True); open('/home/claude/logo/out/index.html','w',encoding='utf8').write(h)
from playwright.async_api import async_playwright
async def main():
  import sys; sys.path.insert(0,'/tmp'); import fontroute
  async with async_playwright() as p:
    b=await p.chromium.launch(); s=open('favicon.svg').read(); open('out/favicon.svg','w').write(s)
    for n,z in (('favicon-32.png',32),('apple-touch-icon.png',180)):
      pg=await b.new_page(viewport={'width':z,'height':z}); q=s.replace('rx="20"','rx="0"') if z==180 else s
      await pg.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block;width:{z}px;height:{z}px}}</style>'+q); await pg.screenshot(path='out/'+n,omit_background=True)
    for i,(w,hh) in enumerate(((1440,900),(390,844))):
      pg=await b.new_page(viewport={'width':w,'height':hh}); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); await fontroute.setup(pg)
      async def r(x): await x.fulfill(body=h,content_type='text/html')
      await pg.route('http://127.0.0.1:8765/',r); await pg.goto('http://127.0.0.1:8765/'); await pg.wait_for_timeout(1500); await pg.evaluate("scrollTo({top:700,behavior:'instant'})"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'pv{i}.png'); print(er)
    await b.close()
asyncio.run(main())
