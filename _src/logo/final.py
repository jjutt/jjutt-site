# Joaquín's JJ stack (his own drawing, traced) and JUTT v2 (matched). Paths are centred in a -50..50 box.
import re,json,asyncio
J="M249.8,846 L437.8,509 L656.5,509 L593.7,621 L620,621 Q637.7,621 649.5,600 L846,250 Q861,223 880,223 L1116.8,223 L768.4,846 Z"
def tr(p,dx,dy,k=1): return re.sub(r'(-?[\d.]+),(-?[\d.]+)',lambda m:f'{(float(m[1])+dx)*k:.2f},{(float(m[2])+dy)*k:.2f}',p)
raw=J+tr(J,94,367); x0,x1,y0,y1=249.8,1210.8,223,1213; k=92/max(x1-x0,y1-y0)
S=tr(raw,-(x0+x1)/2,-(y0+y1)/2,k).strip(); F=json.load(open('/home/claude/logo/fam.json'))['F']
json.dump(dict(S=S,F=F),open('/home/claude/logo/final.json','w'))
if __name__=='__main__':
    open('/tmp/t.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1536 1536"><rect width="1536" height="1536"/><path transform="translate(730.3,718) scale({1/k})" d="{S}" fill="#fff"/></svg>')
    O='/mnt/user-data/outputs/'; sv=lambda p,c:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 100 100"><path d="{p}" fill="{c}"/></svg>'
    fav=lambda r,s:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 100 100"><rect x="-50" y="-50" width="100" height="100" rx="{r}" fill="#171212"/><path transform="scale({s})" d="{S}" fill="#FF5B24"/></svg>'
    for n,p in (('JJ-stack',S),('JUTT-signature',F)):
        for c,v in (('white','#fff'),('black','#171212'),('orange','#FF5B24')): open(O+f'{n}-{c}.svg','w').write(sv(p,v))
    import os; os.makedirs('out',exist_ok=True); open('out/favicon.svg','w').write(fav(20,.8))
    from playwright.async_api import async_playwright
    async def m():
      async with async_playwright() as p:
        b=await p.chromium.launch()
        async def shot(svg,z,f):
            g=await b.new_page(viewport={'width':z,'height':z}); await g.set_content(f'<style>body{{margin:0;background:transparent}}svg{{display:block;width:{z}px;height:{z}px}}</style>'+svg); await g.screenshot(path=f,omit_background=True); await g.close()
        await shot(open('/tmp/t.svg').read(),1536,'/tmp/t.png'); await shot(fav(20,.8),32,'out/favicon-32.png'); await shot(fav(0,.66),180,'out/apple-touch-icon.png')
        await shot(fav(0,.6),1080,O+'JJ-profile-photo-1080.png')
        for c,v in (('white','#fff'),('orange','#FF5B24')): await shot(sv(S,v),1000,O+f'JJ-reel-corner-{c}.png'); await shot(sv(F,v),2000,O+f'JUTT-reel-end-frame-{c}.png')
        await b.close()
    asyncio.run(m())
