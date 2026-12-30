# Curated by Paata Ivanisvili
# Paper audit 1 of dilation-homogeneous: (8.2) of Theorem 1.3 (b), (c) on segments of the cone, weights |x|^d l^(N-1), as linear programs;
# and the violating caps of (1.8) for d = 1/2, eps = 0.05 (they appear only for very long tubes).
import numpy as np
exec(open('lemma41_lp.py').read().split("n=120; s=")[0])
n=150; s=(np.arange(n)+.5)/n
def seg(eps,rng):                     # random segment in the planar sector |angle|<eps
    r=np.exp(rng.normal(size=2)*rng.choice([.01,.3,2]))
    if rng.random()<.7: r[1]=r[0]*(1+eps*rng.normal()*.4)      # segments across the cone
    th=(2*rng.random(2)-1)*eps*rng.choice([1,.999,.5]); P=np.array([[r[i]*np.cos(th[i]),r[i]*np.sin(th[i])] for i in range(2)]); return P
for case in 'bc':
    worst=9;cnt=0;nonlc=0
    for it in range(4000):
        d=float(rng.choice([.2,1,3,20])); N=int(rng.choice([2,3,5,20,200,3000])); eps=1/(250*(1+d))/np.sqrt(N) if case=='b' else min(.16,(1000*d)**-.5)
        P=seg(eps,rng); X=P[0][None,:]*(1-s[:,None])+P[1][None,:]*s[:,None]; lp=.5*d*np.log((X**2).sum(1))
        u=rng.random(); l=np.ones(n) if u<.2 else (s+10**rng.uniform(-3,3) if u<.6 else 1-s+10**rng.uniform(-3,3))
        f=lp+(N-1)*np.log(l); f-=f.max(); w=np.exp(f); w/=w.sum(); C=randC(n); dl=rng.uniform(.03,.97)
        if C.all(): continue
        t=1-w[C].sum()
        if t>=1 or t<1e-9: continue
        b=1-(1-t)**dl if case=='b' else dl*t+10*t*t
        worst=min(worst,b-maxF(w,C,dl)); cnt+=1; nonlc+=(np.diff(f,2).max()>1e-13)
    print('Theorem 1.3 (%s) on segments: %d cases (%d with a density that is not log-concave), smallest slack %.2e'%(case,cnt,nonlc,worst))
from mpmath import mp,mpf,quad,tan,hyp2f1
mp.dps=60
d=mpf('.5'); n_=2; al=n_+d; a=1/tan(mpf('.05')*mpf('.9'))
G=lambda u:(1+u*u)**(d/2+1)/(d+2)                # primitive of u (1+u^2)^(d/2)
h=lambda x:(G(x)-G(a))**(1/al)
for dl in (mpf('.02'),mpf('.5'),mpf('.98')):
    best=min(((h(dl*e+(1-dl)*e*r)-dl*h(e)-(1-dl)*h(e*r))/h(e*r),q) for q in range(1,40) for r in (2,8,64) for e in [a*mpf(2)**q])
    print('d=1/2, eps=0.05, delta=%s: smallest relative defect %s at eta = 2^%d a (negative: (1.8) violated by a cap)'%(mp.nstr(dl,3),mp.nstr(best[0],3),best[1]))
