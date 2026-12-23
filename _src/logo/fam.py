import numpy as np,json,asyncio,base64
from playwright.async_api import async_playwright
s=.565; g=26; h=g*(1+s*s)**.5
up=lambda x,y:(x+s*y,-y)   # slanted frame, y up from baseline
def J(x=0,y=0,H=623): return [up(a,b) for a,b in ((0,0),(0,337),(190,337),(190,224),(266,224),(266,H),(492,H),(492,0))],x,y
def put(p,dx,dy): return [(a+dx,b+dy) for a,b in p]
j=J()[0]
# stack: gap between the two Js equal everywhere
dy=337+g; dx=492+h-266-s*dy   # stem of the lower J runs parallel to the upper J, one gap away
stack=[j,put(j,dx,dy)]
U=[up(a,b) for a,b in ((0,0),(0,421),(190,421),(190,224),(266,224),(266,421),(492,421),(492,0))]
w=.42; dn=lambda a,b:(a+w*b,b)
T=[dn(a,b) for a,b in ((0,0),(492,0),(492,220),(355,220),(355,421),(145,421),(145,220),(0,220))]
full=[j,put(U,492+h,0),put(T,0,g),put(T,492+h,g)]
def norm(ps,z=92):
    A=np.vstack(ps); mn,mx=A.min(0),A.max(0); c=(mn+mx)/2; k=z/max(mx-mn); return ''.join('M'+'L'.join('%.2f,%.2f'%tuple((np.array(q)-c)*k) for q in p)+'Z' for p in ps)
S,Fu=norm(stack),norm(full); O=json.load(open('five.json'))
for n,p in (('jj-stack',S),('jutt-full',Fu)):
    for c,v in (('white','#fff'),('black','#171212'),('orange','#ff5b24')): open(f'/mnt/user-data/outputs/{n}-{c}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 100 100"><path d="{p}" fill="{v}"/></svg>')
json.dump(dict(S=S,F=Fu),open('fam.json','w'))
f=base64.b64encode(open('/home/claude/cv/fonts/unbounded-latin-wght-normal.woff2','rb').read()).decode()
sv=lambda p,z,c:f'<svg viewBox="-50 -50 100 100" width={z} height={z}><path d="{p}" fill="{c}"/></svg>'
ic=lambda p,z:f'<span class=i style="width:{z}px;height:{z}px;border-radius:{z*.2}px">{sv(p,z*.82,"#ff5b24")}</span>'
row=lambda t,p:f'<div class=c><b>{t}</b>{sv(p,250,"#f3eee6")}<div class=l>{ic(p,16)}{ic(p,32)}{ic(p,64)}</div><div class=h>{sv(p,38,"#ff5b24")}Joaquín Jutt</div></div>'
H=f'<style>@font-face{{font-family:U;src:url(data:font/woff2;base64,{f});font-weight:200 900}}body{{margin:0;background:#171212;color:#f3eee6;font:600 18px U;display:flex;width:1400px}}.c{{width:350px;padding:24px 0;text-align:center}}b{{display:block;margin-bottom:18px;font-size:15px}}.l{{background:#dee1e6;padding:18px 0;display:flex;gap:18px;justify-content:center;align-items:center;margin:20px 0}}.i{{display:inline-flex;align-items:center;justify-content:center;background:#171212}}.h{{display:flex;align-items:center;justify-content:center;gap:10px}}</style>'+row('Your JJ stack',O['JJ stack'])+row('JJ stack, matched',S)+row('Your JUTT v2',O['JUTT v2'])+row('JUTT v2, matched',Fu)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); g=await b.new_page(viewport={'width':1400,'height':520},device_scale_factor=1.4); await g.set_content(H); await g.wait_for_timeout(400); await g.screenshot(path='/mnt/user-data/outputs/JJ-JUTT-matched-test.png'); await b.close()
asyncio.run(m())
