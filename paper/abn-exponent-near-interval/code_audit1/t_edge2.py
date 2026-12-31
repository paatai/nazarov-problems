# Curated by Paata Ivanisvili
# Lemma 5.4: (a) with short gaps (near equality), (c) with the Poisson integral of the strip.
import numpy as np
from martin import Martin
rng=np.random.default_rng(5)
def near(r,M,k,sgn,tiny):
    # k components of total mass M in (1/2,1/2+r), gaps scaled by tiny
    l=rng.dirichlet(np.ones(k))*M; g=rng.dirichlet(np.ones(k+1))*(r-M)*tiny; x=.5; out=[]
    for i in range(k):
        x+=g[i]; out.append((x,x+l[i]) if sgn>0 else (-x-l[i],-x)); x+=l[i]
    return out
wa=0; wc=0; wl=0; wb=0
for tr in range(1500):
    r=10**rng.uniform(-6,-2); f=rng.uniform(0,1); M=r*10**rng.uniform(-3,-.05); tiny=10**rng.uniform(-9,0)
    E=[(-.5,.5)]; kp=rng.integers(1,5); km=rng.integers(0,4)
    if km==0: f=1.0
    E+=near(r,M*f,kp,1,tiny)
    if km: E+=near(r,M*(1-f)+1e-3*M,km,-1,tiny)
    try: m=Martin(E,100)
    except Exception: continue
    MM=m.meas()-1; ep=em=0; comp=[]
    for i in range(m.N):
        w=m.U[i]*m.W[i]/np.sqrt((abs(m.X[i])-.5)*(abs(m.X[i])+.5))
        if m.a[i]>.4: ep+=2/np.pi*w.sum(); comp.append((m.b[i]-.5,m.U[i].max()))
        elif m.b[i]<-.4: em+=2/np.pi*w.sum(); comp.append((-.5-m.a[i],m.U[i].max()))
    q=(ep+em)/((1+2*r)*MM)
    if q>wa: wa=q; arg=(r,M,tiny,m.N)
    comp.sort(); s=0; I=0
    for k,(d,u) in enumerate(comp):
        mx=max(v for _,v in comp[k:]); I+=mx*2*(np.sqrt(d)-np.sqrt(s)); s=d
    wb=max(wb,I/MM)
    for _ in range(8):
        Lam=10**rng.uniform(np.log10(4),3); ab=Lam*np.sqrt(r)
        if ab>1: continue
        ph=rng.uniform(-1,1)*np.pi/2*(1-10**rng.uniform(-6,0)); b=ab*np.exp(1j*ph); b1,b2=b.real,b.imag; v=0
        for i in range(m.N):
            if m.a[i]>.4 or m.b[i]<-.4:
                X=abs(m.X[i]); s=X-.5; bp=2*np.arcsinh(np.sqrt(s)); w=m.U[i]*m.W[i]/np.sqrt(s*(1+s)); sg=1 if m.a[i]>.4 else -1
                for t in (bp,-bp): v+=(np.sin(b1)/(np.cosh(b2-t)-sg*np.cos(b1))*w).sum()/(2*np.pi)
        q=(v-ep*b1/ab**2)/((Lam**-2+ab**2)*MM*b1/ab**2); wc=max(wc,q); wl=min(wl,q)
print("5.4(a) max quotient",wa,arg," 5.4(b)",wb," 5.4(c): needed C",wc," lower side",wl)
