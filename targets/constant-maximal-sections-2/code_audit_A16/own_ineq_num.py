# Curated by Paata Ivanisvili
# Hostile audit: numerical attack on Lemma 61 (random points on many scales and local minimization, no use of the certificate).
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def parts(v):
    a,b,c,al,be,ga=v
    D=(a+b)*(b+c)*(a+b+c); da=(b+c)*(a+b+c)+(a+b)*(b+c); db=(b+c)*(a+b+c)+(a+b)*(a+b+c)+(a+b)*(b+c); dc=(a+b)*(a+b+c)+(a+b)*(b+c); DN=al*da+be*db+ga*dc
    q=15*a*a+25*a*b+20*a*c+20*b*b+25*b*c+15*c*c; e=(a+b)*(b+c); P=q*e-2*b**4
    qN=al*(30*a+25*b+20*c)+be*(25*a+40*b+25*c)+ga*(20*a+25*b+30*c); eN=al*(b+c)+be*(a+2*b+c)+ga*(a+b); PN=qN*e+q*eN-8*b**3*be
    DD=(al+be)*(be+ga)*(al+be+ga); PP=(15*al*al+25*al*be+20*al*ga+20*be*be+25*be*ga+15*ga*ga)*(al+be)*(be+ga)-2*be**4
    c0=95/16*(PP/DD-(PN*D-P*DN)/D**2)
    s=a+b+c; sg=al+be+ga
    c1=-24*((al*b-a*be)/(a+b)**2-(ga*b-c*be)/(b+c)**2+((al-ga)*s-(a-c)*sg)/s**2)
    M=10*a*a+10*c*c-36*a*c+24*b*b; MN=al*(20*a-36*c)+48*b*be+ga*(20*c-36*a)
    ip=(3*a*al+4*b*be+3*c*ga+2*(a*be+b*al)+(a*ga+c*al)+2*(b*ga+c*be))/4
    H=(44+(a+c)/b+(a**3+c**3)/(3*a*b*c))/D
    c2=H*ip-(MN*D-M*DN)/D**2; c3=-12*((al-ga)*D-(a-c)*DN)/D**2; c4=3*DN/D**2
    return c0,c1,c2,c3,c4,ip/D
def quart_min(v):           # min over tau of (I_tau)/(tau^2 <x,N>/D)
    c0,c1,c2,c3,c4,w=parts(v)
    # c0/t^2+c1/t+c2+c3 t+c4 t^2 : critical points
    r=np.roots([2*c4,c3,0,-c1,-2*c0]); r=r[abs(r.imag)<1e-9*abs(r)].real; r=r[r!=0]
    return min((c0/t**2+c1/t+c2+c3*t+c4*t*t)/w for t in r) if len(r) else c2/w
def ratio(v):
    c0,c1,c2,c3,c4,w=parts(v); S=c2-c3*c3/(4*c4); return (S-c1*c1/(4*c0))/w, S/w
import mpmath as mp
mp.mp.dps=40
def ratio_mp(y):
    v=[mp.exp(mp.mpf(float(t))) for t in y]; c0,c1,c2,c3,c4,w=parts(v); return float((c2-c3*c3/(4*c4)-c1*c1/(4*c0))/w)
def quart_mp(y):
    v=[mp.exp(mp.mpf(float(t))) for t in y]; c0,c1,c2,c3,c4,w=parts(v)
    # minimum over tau of c0/t^2+c1/t+c2+c3 t+c4 t^2 : solve 2c4 t^4+c3 t^3-c1 t-2c0=0
    sc=mp.sqrt(mp.sqrt(c0/c4)) if c0>0 else mp.mpf(1)
    r=mp.polyroots([2*c4*sc**4,c3*sc**3,0,-c1*sc,-2*c0],maxsteps=400,extraprec=400); r=[mp.re(z)*sc for z in r if abs(mp.im(z))<mp.mpf(10)**-18*(1+abs(z)) and mp.re(z)!=0]
    return float(min((c0/t**2+c1/t+c2+c3*t+c4*t*t)/w for t in r))
B=7.0
def clip(f):
    return lambda y: f(y) if max(abs(y))<=B else 1e6+sum(max(0,abs(t)-B) for t in y)
best=1e9; bestS=1e9
for sc in (0.5,1.5,3,5):
    for _ in range(40000):
        v=np.exp(sc*rng.normal(size=6)); v[:3]/=v[:3].sum(); v[3:]/=v[3:].sum()
        c0=parts(v)[0]
        if not c0>1e-6*abs(parts(v)[5]): continue
        r,S=ratio(v)
        if r<best: best,arg=r,v
        bestS=min(bestS,S)
print("random search (N not almost parallel to x): min (S-c1^2/4c0)/(<x,N>/D) = %.4f, min S/(<x,N>/D) = %.4f at"%(best,bestS),np.round(arg,4))
for nm,fun,cnt in (("(S-c1^2/4c0)/(<x,N>/D)",ratio_mp,40),("min_tau I_tau/(tau^2 <x,N>/D)",quart_mp,24)):
    res=[]
    for _ in range(cnt):
        v0=1.2*rng.normal(size=6)
        o=minimize(clip(fun),v0,method="Nelder-Mead",options=dict(maxiter=1500,maxfev=1500,xatol=1e-7,fatol=1e-9)); y=np.exp(o.x); res.append((o.fun,np.round(y[:3]/y[:3].sum(),5),np.round(y[3:]/y[3:].sum(),5)))
    res.sort(key=lambda z:z[0]); print("local minimization (40 digits) of",nm,":",[round(z[0],4) for z in res[:6]],"at",res[0][1],res[0][2])
