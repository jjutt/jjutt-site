"""Builds the live site: index with real addresses + one light static page per project (EN + ES)."""
import re,json,html,os,asyncio,shutil,sys
from PIL import Image,ImageFilter
SRC='/home/claude/site/v4/'; OUT='/home/claude/jjutt-site/site/'; B='https://jjutt.com'
h=open(SRC+'index.html').read()
def absm(t): return re.sub(r'''(?<=["'`(])media/''','/media/',t)
s=absm(h).replace("const PATHS=false","const PATHS=true",1)
assert "const PATHS=true" in s
s=re.sub(r'href="#p/([^"$]+)"',r'href="/work/\1/"',s)
s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
s=re.sub(r'href="(favicon|apple-touch)',r'href="/\1',s)
open(OUT+'index.html','w').write(s)
P=json.loads(re.search(r'<script id="pdata" type="application/json">(.*?)</script>',h,re.S).group(1))
E=html.escape
def css():
    st=''.join(re.findall(r'<style[^>]*>(.*?)</style>',h,re.S)); keep=[]
    i=st.index('.ph{min-height:100%'); j=st.index('body.lock{'); keep.append(st[i:j])
    keep.append(re.search(r':root\{--bg:[^}]*\}',st).group(0))
    return keep
C=css()
CSS=C[1]+'''*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;min-width:0}html{background:var(--bg)}body{background:var(--bg);color:var(--ink);font:16px/1.5 'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}a{color:inherit;text-decoration:none}a:focus-visible{outline:2px solid var(--sun);outline-offset:4px}
.top{position:sticky;top:0;z-index:5;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 28px;background:var(--bg);border-bottom:1px solid var(--rule)}.top a.l{display:inline-flex;align-items:center;gap:.42em;font:600 20px/1.1 var(--disp)}.top svg{width:.95em;height:.95em;fill:var(--accent)}.top nav{display:flex;align-items:center;gap:18px;font-size:14px}.top .all{padding:9px 16px;border-radius:999px;background:var(--ink);color:var(--bg);font-weight:500;white-space:nowrap}
'''+C[0]+'''.ph{padding-top:56px}.ph h1{font:700 clamp(44px,8.5vw,140px)/.9 var(--disp);letter-spacing:-.03em;max-width:1400px}
.cta{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between;padding:34px 28px;border-top:1px solid var(--rule)}.cta a{border-bottom:1px solid var(--rule)}.cta a:hover{color:var(--sun)}
@media(max-width:700px){.ph{padding-top:40px}.top{padding:14px 20px}.top a.l{font-size:16px}.top nav{gap:12px}.cta{padding:28px 20px}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}'''
CSS=CSS.replace('\n','')
SUN=re.search(r'<symbol id="jj"[^>]*viewBox="([^"]+)"[^>]*>(.*?)</symbol>',h,re.S)
JS="(()=>{const r=matchMedia('(prefers-reduced-motion: reduce)').matches;const o=new IntersectionObserver(x=>x.forEach(({target:v,isIntersecting:i})=>{if(i){if(!v.src)v.src=v.dataset.src;if(!r)v.play().catch(()=>{})}else if(v.src)v.pause()}),{rootMargin:'300px 0px'});document.querySelectorAll('video[data-src]').forEach(v=>o.observe(v));document.querySelectorAll('a[hreflang]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('jj-lang',a.hreflang)}catch(e){}}));document.querySelectorAll('a[href^=\"/#\"],a.l').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('jj-lang',document.documentElement.lang)}catch(e){}}))})()"
def og(slug):
    os.makedirs(OUT+'og',exist_ok=True)
    f=SRC+f'media/{slug}/cover.jpg'
    if not os.path.exists(f): f=SRC+f'media/thumbs/{slug}.jpg'
    if not os.path.exists(f):  # no picture: the JJ mark on black, never another project's image
        from PIL import ImageDraw
        P=json.load(open('/home/claude/logo/final.json'))['S']; im=Image.new('RGB',(2400,1260),'#171212'); d=ImageDraw.Draw(im)
        for s in P.strip('Z').split('Z'): d.polygon([(1200+float(x)*8,630+float(y)*8) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)],fill='#FF5B24')
        im.resize((1200,630),Image.LANCZOS).save(OUT+f'og/{slug}.jpg',quality=85); return f'/og/{slug}.jpg'
    im=Image.open(f).convert('RGB'); W,H=1200,630
    k=max(W/im.width,H/im.height); bg=im.resize((round(im.width*k),round(im.height*k)))
    x,y=(bg.width-W)//2,(bg.height-H)//2; bg=bg.crop((x,y,x+W,y+H))
    if im.width/im.height<1.5:
        bg=bg.filter(ImageFilter.GaussianBlur(30)).point(lambda v:int(v*.55)); k=H/im.height; fg=im.resize((round(im.width*k),H),Image.LANCZOS); bg.paste(fg,((W-fg.width)//2,0))
    bg.save(OUT+f'og/{slug}.jpg',quality=80,optimize=True,progressive=True); return f'/og/{slug}.jpg'
async def render():
    from playwright.async_api import async_playwright
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1280,'height':800})
        await pg.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.abort())
        for L in ('en','es'):
            await pg.goto('http://localhost:8765/',wait_until='domcontentloaded')
            await pg.evaluate(f"localStorage.setItem('jj-lang','{L}')"); await pg.reload(wait_until='domcontentloaded')
            for d in P:
                await pg.evaluate(f"location.hash='p/{d['slug']}'"); await pg.wait_for_function(f"document.querySelector('#ph h2')&&location.hash.endsWith('/{d['slug']}')&&document.title.length"); await pg.wait_for_timeout(60)
                R[L,d['slug']]=await pg.evaluate("[document.querySelector('#ph').innerHTML,document.querySelector('#ph .sum')?.textContent||document.querySelector('#ph .ctx')?.textContent||'',document.querySelector('#ph .facts dd').textContent]")
        await b.close()
    return R
R=asyncio.run(render())
for d in ('work','es'): shutil.rmtree(OUT+d,ignore_errors=True)
urls=[B+'/']; big=0
for d in P:
    sl=d['slug']; img=og(sl)
    for L in ('en','es'):
        body,desc,role=R[L,sl]; pre='' if L=='en' else '/es'
        body=absm(body).replace('<h2>','<h1>',1).replace('</h2>','</h1>',1)
        body=re.sub(r'href="#p/([^"]+)"',lambda m:f'href="{pre}/work/{m.group(1)}/"',body)
        body=re.sub(r'<video src="([^"]+)"([^>]*?) autoplay(?:="")?',r'<video data-src="\1"\2 preload="none"',body)
        body=re.sub(r'(<video data-src="[^"]+") src="[^"]+"',r'\1',body)
        url=f'{B}{pre}/work/{sl}/'; title=f"{d['title']} · Joaquín Jutt"; desc=(desc or f"{role}, {d['client']}").strip(); sd=desc if len(desc)<=165 else desc[:160].rsplit(' ',1)[0]+'...'
        t=dict(en=('All work','See all work','Email Joaquín','ESP','es',f'/es/work/{sl}/'),es=('Todos los trabajos','Ver todos los trabajos','Escríbele a Joaquín','ENG','en',f'/work/{sl}/'))[L]
        ld=json.dumps({"@context":"https://schema.org","@type":"CreativeWork","name":d['title'],"url":url,"image":B+img,"description":sd,"inLanguage":L,"contributor":{"@type":"Person","name":"Joaquín Esteban Jutt","url":B,"description":role}},ensure_ascii=False).replace('</','<\\/')
        page=f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title><meta name="description" content="{E(sd)}"><link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{B}/work/{sl}/"><link rel="alternate" hreflang="es" href="{B}/es/work/{sl}/"><link rel="alternate" hreflang="x-default" href="{B}/work/{sl}/">
<meta property="og:type" content="article"><meta property="og:url" content="{url}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(sd)}"><meta property="og:image" content="{B}{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#171212"><meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@200..900&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script><style>{CSS}</style></head><body>
<header class="top"><a class="l" href="/"><svg viewBox="{SUN.group(1)}" aria-hidden="true">{SUN.group(2)}</svg>Joaquín Jutt</a><nav><a href="{t[5]}" hreflang="{t[4]}" lang="{t[4]}">{t[3]}</a><a class="all" href="/#work">{t[0]}</a></nav></header>
<main><article class="ph">{body}</article></main>
<footer class="cta"><a href="/#work">{t[1]}</a><a href="mailto:jjutt87@gmail.com">{t[2]}</a></footer>
<script>{JS}</script></body></html>'''
        assert '—' not in page and '–' not in page
        o=OUT+pre.lstrip('/')+('/' if pre else '')+f'work/{sl}/'; os.makedirs(o); open(o+'index.html','w').write(page); big=max(big,len(page.encode())); urls.append(url)
open(OUT+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>\n')
print(len(P),'projects',len(urls)-1,'pages, biggest',big,'bytes; index',len(s.encode()))

# ---- tailored versions: five projects first, hidden from search ----
BLUR=json.load(open('/home/claude/site/blur_uris.json'))
V={'studios':(['mumbi','my-cave-call','pivot','seed-people','missy'],'en'),
 'brands':(['canopi','african-giant','pivot','betatron','atiim'],'en'),
 'culture':(['mumbi','end-of-eating-everything','othello','weapons-of-mass-distraction','union-of-the-senses'],'en'),
 'santiago':(['canopi','african-giant','mumbi','lot-bo','missy'],'es')}
SZ=['wide lead','medium','medium','large','small']
by={d['slug']:d for d in P}
def rep(t,a,c,n=1):
    assert t.count(a)==n,(t.count(a),a[:70]); return t.replace(a,c)
pd=re.compile(r'(<script id="pdata" type="application/json">)(.*?)(</script>)',re.S)
for name,(five,lg) in V.items():
    tiles=''
    for n,(sl,sz) in enumerate(zip(five,SZ),1):
        d=by[sl]; loop=f' data-loop="/media/{sl}/loop.mp4?v={os.path.getsize(SRC+f"media/{sl}/loop.mp4")}"' if os.path.exists(SRC+f'media/{sl}/loop.mp4') else ''
        lab=f'<span class="lab">{E(d["label"])}</span>' if d.get('label') else ''
        pos=re.search(r'data-slug="'+sl+r'".*?<img [^>]*?loading="lazy"( style="[^"]*")?',s); ps=(pos.group(1) or '') if pos else ''
        tiles+=f'<a class="tile sz-{sz} rv" href="/work/{sl}/" data-slug="{sl}" data-cat="all"{loop}><div class="media" style="--bi:url({BLUR.get(sl,"")})"><img src="/media/{sl}/cover.jpg" alt="{E(d["title"])}, {E(d["client"])}" loading="lazy"{ps}><i class="vg"></i>{lab}</div><div class="meta"><span class="num">{n:02d}</span><span class="ttl disp">{E(d["title"])}</span><span class="role">{E(d["role"])} · {E(d["client"])} · {d["year"]}</span></div></a>\n'
    v=re.sub(r'(<div class="grid" id="grid">\n).*?(\n</div>\n</section>)',lambda m:m.group(1)+tiles+'</div>\n<p class="allw"><a class="morebtn" href="/#work">See all work</a></p>\n</section>',s,count=1,flags=re.S)
    assert v!=s
    dd=[dict(by[x],archive=False,next=five[(i+1)%5]) for i,x in enumerate(five)]+[dict(x,archive=True) for x in P if x['slug'] not in five]
    v=pd.sub(lambda m:m.group(1)+json.dumps(dd,ensure_ascii=False).replace('</','<\\/')+m.group(3),v,count=1)
    v=rep(v,"HOME=()=>PATHS?'/'+","HOME=()=>PATHS?'/%s/'+"%name)
    v=rep(v,'<a href="#archive">Archive</a>','<a href="/#archive">Archive</a>')
    v=v.replace('</head>','<style>.arch,.chips,.peek{display:none!important}.allw{margin:44px 0 0;text-align:center}.allw .morebtn{display:inline-block}</style></head>',1)
    v=rep(v,'<meta charset="UTF-8">','<meta charset="UTF-8"><meta name="robots" content="noindex">')
    if lg=='es':
        v=rep(v,"localStorage.getItem('jj-lang')||'en'","localStorage.getItem('jj-lang')||'es'").replace('<html lang="en">','<html lang="es">',1)
    assert '—' not in v and '–' not in v
    os.makedirs(OUT+name,exist_ok=True); open(OUT+name+'/index.html','w').write(v); print(name,len(v.encode()))
