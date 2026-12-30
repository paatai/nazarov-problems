# Curated by Paata Ivanisvili
# (6.3) of Theorem 4 with ball arithmetic: E = w0 h + q h^2 (1-w0)^2/(2(1-q)) <= 1/2 and q h <= 1/2 for 0 < k <= 1/4, 0 < q <= 2k, q <= 1/2
# variables v = k^(1/2) in [0,1/2], r = q/k in [0,2]:  q+k = v^2(1+r);  w0 = (2/pi) arctan(v ((1+r)/(1+v^2))^(1/2)) = v W, W = (2/pi) R (arctan(x)/x at x = vR), R = ((1+r)/(1+v^2))^(1/2)
# v h = (1/pi)(1+v^2)[(1-r v^2)^(1/2) + v arctan(v/(1-r v^2)^(1/2))];  q h^2 = r (v h)^2;  q h = r v (v h)
from flint import arb,ctx
import time
ctx.prec=80
def iv(a,b): a=arb(a);b=arb(b); return a.union(b)
def atanc(x):      # arctan(x)/x on a ball x >= 0 with x <= 1: decreasing, so use the end points
    lo=arb(x.lower()); hi=arb(x.upper()); f=lambda t: arb(1) if t<=arb(1e-9) else t.atan()/t
    if lo<=arb(1e-9): return f(hi).union(arb(1))
    return f(hi).union(f(lo))
def E(v,r):
    pi=arb.pi(); v2=v*v; R=((1+r)/(1+v2)).sqrt(); W=2/pi*R*atanc(v*R); s=(1-r*v2).sqrt(); vh=(1+v2)/pi*(s+v*(v/s).atan()); w0=v*W; q=r*v2
    return W*vh+r*vh*vh*(1-w0)**2/(2*(1-q)), r*v*vh
t0=time.time(); st=[(0.,.5,0.,2.)]; n=0; mx=[0,0]
while st:
    a,b,c,d=st.pop(); n+=1; e,g=E(iv(a,b),iv(c,d))
    if e<arb(.5) and g<arb(.5): mx=[max(mx[0],float(e.upper())),max(mx[1],float(g.upper()))]; continue
    assert n<200000 and b-a>1e-6
    if (b-a)*4>(d-c): m=(a+b)/2; st+=[(a,m,c,d),(m,b,c,d)]
    else: m=(c+d)/2; st+=[(a,b,c,m),(a,b,m,d)]
print('(6.3) verified on [0,1/2] x [0,2]:',n,'boxes processed; largest upper bounds %.4f and %.4f; time %.1f s'%(*mx,time.time()-t0))
import numpy as np
V=np.linspace(1e-6,.5,801); Rr=np.linspace(0,2,801); best=(0,)
vv,rr=np.meshgrid(V,Rr); R=np.sqrt((1+rr)/(1+vv**2)); W=2/np.pi*np.arctan(vv*R)/vv; s=np.sqrt(1-rr*vv**2); vh=(1+vv**2)/np.pi*(s+vv*np.arctan(vv/s)); e=W*vh+rr*vh**2*(1-vv*W)**2/(2*(1-rr*vv**2)); i=np.unravel_index(e.argmax(),e.shape)
print('floating point maximum of E: %.5f at v=%.4f, q/k=%.3f; max q h: %.5f'%(e.max(),vv[i],rr[i],(rr*vv*vh).max()))
