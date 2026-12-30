# Curated by Paata Ivanisvili
import random,subprocess,mpmath as mp
from own_M import Cert
random.seed(20261230); c=Cert('/tmp/mr/run/cert_S_1333_1400.txt'); IJ=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
def val(reg,u,v,s,factor=True):
    mp.mp.dps=60 if reg==3 else int(80+abs(u)*2.2)
    if reg==3: M,H=c.mid((u,v),s)
    else: M,H=c.hat(reg,mp.exp(mp.mpf(u)),mp.mpf(v),s,factor)
    return [M[i][j] for i,j in IJ]+[H]
def rnd(reg):
    if reg<3: return -1-random.choice([random.random(),6*random.random(),60*random.random()]),random.random()*3.14159
    while True:
        a,b=random.uniform(-2.75,2.75),random.uniform(0,2.75)
        if a*a+b*b>.13 and (a-1)**2+b*b>.13 and a*a+b*b<7.4: return a,b
def run(inp): return [list(map(float,l.split())) for l in subprocess.run(['./harness1'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')]
# 1. values at single points
pts=[(reg,)+rnd(reg)+(random.uniform(1.333,1.4),) for reg in (0,1,2,3) for _ in range(60)]
out=run('\n'.join('P %d 0 %.17g 0 %.17g 0 0 %.17g 0'%p for p in pts)); bad=0; wid=0
for p,o in zip(pts,out):
    w=val(*p)
    for e in range(11):
        lo,hi=o[2*e],o[2*e+1]; ok=lo-1e-40<=w[e]<=hi+1e-40; bad+=not ok; wid=max(wid,hi-lo)
        if not ok: print('NOT INSIDE',p,e,lo,hi,mp.nstr(w[e],17))
print('points: %d x 11 entries, outside of the enclosure: %d, largest width %.1e'%(len(pts),bad,wid))
# 2. enclosures on cells, at random points of the cell and all s of the interval
cells=[]
for reg in (0,1,2,3):
    for _ in range(25):
        u,v=rnd(reg); hu=random.choice([.125,.0625,.03125,.0078125]); hv=hu/2 if reg<3 else hu; hs=random.choice([.0335,.01675,.004]); s0=random.uniform(1.333+hs,1.4-hs) if hs<.0335 else 1.3665
        if reg==3: hu=hv=random.choice([.0625,.03125,.0078125,.004])
        if reg<3: u=min(u,-1-hu); v=min(max(v,hv),3.14159)
        cells.append((reg,0,u,hu,v,hv,0,s0,hs))
    if reg<3:
        for _ in range(12): cells.append((reg,1,0,0,random.uniform(.05,3.1),.0625,random.choice([80.0,40.0,20.0]),1.3665,.0335))
inp='';X=[]
for cc in cells:
    inp+='C %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n'%cc; x=[[random.uniform(-1,1) for _ in range(3)] for _ in range(6)]; X.append(x); inp+='\n'.join('%.17g %.17g %.17g'%tuple(y) for y in x)+'\n'
out=run(inp); k=0; bad=0; tot=0; wd=0; we=0
for cc,x in zip(cells,X):
    reg,end,u0,hu,v0,hv,T,s0,hs=cc
    for y in x:
        o=out[k]; k+=1; v=mp.mpf(v0)+mp.mpf(hv)*y[1]; s=mp.mpf(s0)+mp.mpf(hs)*y[2]; u=mp.mpf(u0)+mp.mpf(hu)*y[0] if not end else -mp.mpf(T)-random.choice([0,random.random(),50*random.random(),400*random.random()])
        if reg==3 and v<0: continue
        w=val(reg,u,v,s)
        for e in range(11):
            tot+=1; ok=o[2*e]-1e-40<=w[e]<=o[2*e+1]+1e-40; bad+=not ok
            if end: we=max(we,o[2*e+1]-o[2*e])
            else: wd=max(wd,o[2*e+1]-o[2*e])
            if not ok: print('NOT INSIDE',cc,y,e,o[2*e],o[2*e+1],mp.nstr(w[e],17))
print('cells: %d (of them %d end cells z<=e^-T), %d entries tested at interior points, outside: %d; largest width %.1e, end cells %.1e'%(len(cells),sum(c[1] for c in cells),tot,bad,wd,we))
