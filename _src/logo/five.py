import cv2,numpy as np,asyncio,base64,json
from playwright.async_api import async_playwright
U='/mnt/user-data/uploads/'; F=[('JJ long','a4784036'),('JJ short','3c158568'),('JJ stack','ca8951e3'),('JUTT v2','487a7c99'),('JUTT v3','76236cce'),('JUTT v1','85e3d66d')]
P={}
for n,f in F:
    b=cv2.threshold(cv2.imread(U+f+'-image.jpg',0),128,255,0)[1]
    cs=[cv2.approxPolyDP(c,7,True)[:,0].astype(float) for c in cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(c)>3000]
    A=np.vstack(cs); mn,mx=A.min(0),A.max(0); k=92/max(mx-mn); c=(mn+mx)/2
    P[n]=''.join('M'+'L'.join('%.2f,%.2f'%tuple((q-c)*k) for q in p)+'Z' for p in cs); print(n,len(cs),[len(p) for p in cs],'w/h %.2f'%((mx-mn)[0]/(mx-mn)[1]))
json.dump(P,open('five.json','w'))
f=base64.b64encode(open('/home/claude/cv/fonts/unbounded-latin-wght-normal.woff2','rb').read()).decode()
sv=lambda n,s,c,x='':f'<svg viewBox="-50 -50 100 100" width={s} height={s} style="{x}"><path d="{P[n]}" fill="{c}"/></svg>'
ic=lambda n,s:f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{s}px;height:{s}px;background:#171212;border-radius:{s*.2}px">{sv(n,s*.8,"#ff5b24")}</span>'
cols=''.join(f'<div class=c><b>{n}</b>{sv(n,190,"#f3eee6")}<div class=l>{ic(n,16)}{ic(n,32)}{ic(n,64)}</div><div class=h>{sv(n,36,"#ff5b24")}Joaquín Jutt</div></div>' for n,_ in F)
h=f'<style>@font-face{{font-family:U;src:url(data:font/woff2;base64,{f});font-weight:200 900}}body{{margin:0;background:#171212;color:#f3eee6;font:600 17px U;display:flex;width:1500px}}.c{{width:250px;padding:20px 0;text-align:center}}b{{display:block;margin-bottom:14px}}.l{{background:#dee1e6;padding:18px 0;display:flex;gap:16px;justify-content:center;align-items:center;margin:14px 0}}.h{{display:flex;align-items:center;justify-content:center;gap:9px}}</style>'+cols
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); g=await b.new_page(viewport={'width':1500,'height':440},device_scale_factor=1.3); await g.set_content(h); await g.wait_for_timeout(400); await g.screenshot(path='five.png'); await b.close()
asyncio.run(m())
