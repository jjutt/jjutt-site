import asyncio,io,base64,re
from PIL import Image
from playwright.async_api import async_playwright
SYM=re.search(r'<symbol id="sun".*?</symbol>',open('/home/claude/site/v4_template.html').read(),re.S)[0]
import json; SIG=json.load(open('/home/claude/logo/final.json'))['F']; F='/home/claude/cv/fonts/'; b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
T={'en':dict(line='I draw it.<br><em>Then I make it move.</em>',c=[('Animation',['Motion design','Visual effects','Title sequences']),('Direction',['Creative direction','Art direction','Storyboards']),('Design',['Illustration','Brand & packaging','Album art'])],foot='New York City &bull; Chile &bull; Worldwide',role='Creative Director<br>Animation &amp; Motion'),
'es':dict(line='Lo dibujo.<br><em>Después le doy vida.</em>',c=[('Animación',['Motion design','Efectos visuales','Títulos y créditos']),('Dirección',['Dirección creativa','Dirección de arte','Storyboards']),('Diseño',['Ilustración','Marca y packaging','Arte de álbum'])],foot='Nueva York &bull; Chile &bull; Todo el mundo',role='Director creativo<br>Animación y motion')}
def html(t):
    cols=''.join(f'<div class="L" data-n="Column {i+1} - {h}"><h3>{h}</h3>'+''.join(f'<p>{x}</p>' for x in xs)+'</div>' for i,(h,xs) in enumerate(t['c']))
    return f'''<style>@font-face{{font-family:U;src:url(data:font/woff2;base64,{b(F+'unbounded-latin-wght-normal.woff2')});font-weight:200 900}}@font-face{{font-family:I;src:url(data:font/woff2;base64,{b(F+'inter-latin-wght-normal.woff2')});font-weight:100 900}}
*{{margin:0;box-sizing:border-box}}html,body{{background:transparent}}#c{{position:relative;width:1080px;height:1440px;overflow:hidden;color:#f3eee6;font-family:I}}
.a{{position:absolute}}.full{{inset:0;position:absolute}}.full img{{position:absolute;left:0;top:-66px;width:1080px}}
.name{{left:56px;top:52px;font:600 34px/1.1 U;color:#171212;letter-spacing:-.01em;padding-left:86px}}.sun{{left:56px;top:50px;width:72px;height:64px}}
.role{{left:142px;top:91px;font:500 17px/1.35 I;color:#171212}}
.line{{left:56px;top:868px;font:700 65px/1.12 U;letter-spacing:-.03em;white-space:nowrap}}.line em{{font-style:normal;color:#FF8A2B}}
.cols{{left:56px;right:56px;top:1080px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;border-top:0}}
.cols h3{{font:600 23px/1 U;color:#5DB2FF;margin:0 0 18px;padding-top:26px}}.cols p{{font:500 25px/1.5 I}}
.rule{{left:56px;right:56px;top:1080px;height:2px;background:rgba(243,238,230,.28)}}
.url{{left:56px;bottom:52px;font:700 34px/1 U}}.foot{{right:56px;bottom:55px;font:500 22px/1 I;color:rgba(243,238,230,.8)}}</style>
<svg width="0" height="0" style="position:absolute">{SYM}</svg><div id="c">
<div class="full L" data-n="Base color" style="background:#171212"></div>
<div class="full L" data-n="Tiger art (swap for your original)"><img src="data:image/png;base64,{b('art.png')}"></div>
<div class="full L" data-n="Projector FX - orange and blue split"><img src="data:image/png;base64,{b('split.png')}"></div>
<div class="full L" data-n="Dark fade" style="background:linear-gradient(180deg,rgba(23,18,18,0) 38%,rgba(23,18,18,.08) 44%,rgba(23,18,18,.28) 50%,rgba(23,18,18,.6) 56%,rgba(23,18,18,.88) 62%,#171212 71%)"></div>
<svg class="a sun L" data-n="JUTT signature" viewBox="-47 -42 94 84" fill="#171212"><path d="{SIG}"/></svg>
<div class="a name L" data-n="Name">Joaquín Jutt</div><div class="a role L" data-n="Title">{t['role']}</div>
<div class="a line L" data-n="One-liner">{t['line']}</div><div class="a rule L" data-n="Line"></div><div class="a cols">{cols}</div>
<div class="a url L" data-n="Website">jjutt.com</div><div class="a foot L" data-n="Cities">{t['foot']}</div></div>'''
async def main():
    from psd_tools import PSDImage
    async with async_playwright() as p:
        br=await p.chromium.launch()
        for k,t in T.items():
            pg=await br.new_page(viewport={'width':1080,'height':1440},device_scale_factor=2)
            await pg.set_content(html(t)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            print(k,await pg.evaluate("[...document.querySelectorAll('.line,.cols p,.cols h3')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();return Math.round(b.right)})"))
            N='Joaquin-Jutt-Card-3x4-'+k.upper(); clip=dict(x=0,y=0,width=1080,height=1440)
            await pg.screenshot(path=N+'.png',clip=clip)
            names=await pg.evaluate("[...document.querySelectorAll('.L')].map(e=>e.dataset.n)")
            psd=PSDImage.new('RGB',(2160,2880))
            for i,n in enumerate(names):
                await pg.evaluate("i=>document.querySelectorAll('.L').forEach((e,j)=>e.style.visibility=i===j?'visible':'hidden')",i)
                im=Image.open(io.BytesIO(await pg.screenshot(clip=clip,omit_background=True))).convert('RGBA'); bx=im.getbbox(); 
                if n!='Base color': bx=im.getchannel('A').getbbox()
                psd.create_pixel_layer(im.crop(bx),name=n,top=bx[1],left=bx[0])
            psd.save(N+'.psd')
            q=PSDImage.open(N+'.psd'); print([l.name for l in q]); q.composite(force=True).convert('RGB').save(f'/tmp/psd_{k}.png')
        await br.close()
asyncio.run(main())
