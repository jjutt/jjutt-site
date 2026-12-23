# Projector FX: bakes the colour split into one small image per selected project (media/<slug>/fx2.webp).
# #FF7700 and #0088FF are exact complements, so the two shifted copies add back up to the true colours.
import re,os,numpy as np
from PIL import Image,ImageFilter
R='/home/claude/site/v4/'; S='/home/claude/jjutt-site/site/'; tot=0; done=set()
h=''.join(open(f).read() for f in [R+'index.html']+[S+x+'/index.html' for x in ('studios','brands','culture','santiago') if os.path.exists(S+x+'/index.html')])
for m in re.finditer(r'<(?:a|div) class="tile([^"]*)"[^>]*?data-cat[^>]*>.*?<img src="/?(media/[^"]+)"',h):
    if m[2] in done: continue
    done.add(m[2]); lead='lead' in m[1]; W=960 if lead else 600; d=5 if lead else 8
    im=Image.open(R+m[2]).convert('RGB'); im=im.resize((W,round(W*im.height/im.width)),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32); p=np.pad(a,((d,d),(d,d),(0,0)),'edge'); H=a.shape[0]; dy=round(d*.43)
    s=lambda dx,y:p[d+y:d+y+H,d+dx:d+dx+W]
    o=s(d,dy)*[1,0x77/255,0]+s(-d,-dy)*[0,0x88/255,1]
    f=R+m[2].replace('cover.jpg','fx2.webp'); Image.fromarray(o.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)).save(f,quality=55,method=6)
    n=os.path.getsize(f); tot+=n; print(m[2],n)
print('total',tot)
