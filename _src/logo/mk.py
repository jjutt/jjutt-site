import numpy as np
def mark(g=6,r=0):
    """JUTT mark on a clean grid. g = half the gap between letters."""
    O=np.array([0.,0.]); u=np.array([1,-196/972]); v=np.array([219/678,-1.]); w=np.array([.835,1.])
    W=490; f=lambda a,b,d:O+a*u+b*d
    L=196;G=70  # left stem, notch
    out={}
    for n,x0,top in (('J',-W,680),('U',0,466)):
        a,b=x0+(0 if x0 else g),x0+W-(g if x0 else 0)
        out[n]=[f(p,q,v) for p,q in ((b,g),(a,g),(a,466 if n=='J' else top),(x0+L,466),(x0+L,252),(x0+L+G,252),(x0+L+G,top),(b,top))]
    for n,x0 in (('T1',-W),('T2',0)):
        a,b=x0+(0 if x0 else g),x0+W-(g if x0 else 0)
        out[n]=[f(p,q,w) for p,q in ((a,g),(b,g),(b,156),(x0+346,156),(x0+346,372),(x0+144,372),(x0+144,156),(a,156))]
    P=np.vstack([np.array(p) for p in out.values()]); mn,mx=P.min(0),P.max(0); c=(mn+mx)/2; k=92/max(mx-mn)
    return {n:[(q-c)*k for q in p] for n,p in out.items()}
def d(m): return ''.join('M'+'L'.join(f'{x:.2f},{y:.2f}' for x,y in p)+'Z' for p in m.values())
if __name__=='__main__':
    D=d(mark(13)); F=d(mark(22)); 
    svg=lambda p,c,bg='',vb='-50 -50 100 100':f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{bg}<path d="{p}" fill="{c}" stroke="{c}" stroke-width=".9" stroke-linejoin="round"/></svg>'
    open('jutt-mark-white.svg','w').write(svg(D,'#fff')); open('jutt-mark-black.svg','w').write(svg(D,'#171212')); open('jutt-mark-orange.svg','w').write(svg(D,'#ff5b24'))
    open('favicon.svg','w').write(svg(F,'#ff5b24','<rect x="-50" y="-50" width="100" height="100" rx="20" fill="#171212"/>').replace('<path','<path transform="scale(.76)"'))
    import json; json.dump(dict(D=D,F=F),open('d.json','w')); print(len(D),D[:120])
