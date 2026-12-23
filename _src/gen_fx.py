# Projector FX: bakes the colour split into one small image per selected project (media/<slug>/fx3.webp).
# #FF7700 and #0088FF are exact complements, so the two shifted copies add back up to the true colours.
# The split is set in SCREEN pixels: each tile is measured in the real page, because wide pictures are zoomed to fill tall tiles.
import os,sys,asyncio,numpy as np,cv2
from PIL import Image,ImageFilter
from playwright.async_api import async_playwright
GAP=5      # total distance between the two colours, in screen pixels at a 1440 window
R='/home/claude/site/v4/'; S='/home/claude/jjutt-site/site/'
async def boxes():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1440,'height':900})
        for u in ['http://127.0.0.1:8765/']+['http://127.0.0.1:8766/'+x+'/' for x in ('studios','brands','culture','santiago')]:
            await pg.goto(u,wait_until='domcontentloaded'); await pg.wait_for_timeout(600)
            for s,w,h in await pg.evaluate("[...document.querySelectorAll('.tile .media')].map(m=>[m.querySelector('img').getAttribute('src').replace(/^\\//,''),m.offsetWidth,m.offsetHeight])"):
                out.setdefault(s,(w,h))  # the main page comes first and wins
        await b.close()
    return out
tot=0
for src,(w,h) in asyncio.run(boxes()).items():
    im=Image.open(R+src).convert('RGB'); DENS=.85 if w>800 else 1.25; k=max(w/im.width,h/im.height)*DENS
    im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); a=np.asarray(im).astype(np.float32); d=GAP/2*DENS*.92; dy=d*.43
    sh=lambda x,y:cv2.warpAffine(a,np.float32([[1,0,x],[0,1,y]]),(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o=sh(-d,-dy)*[1,0x77/255,0]+sh(d,dy)*[0,0x88/255,1]
    f=R+src.replace('cover.jpg','fx3.webp'); Image.fromarray(o.clip(0,255).astype('uint8')).save(f,quality=50,method=6)
    n=os.path.getsize(f); tot+=n; print(src,(w,h),im.size,n)
print('total',tot)
