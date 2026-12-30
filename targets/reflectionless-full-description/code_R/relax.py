# Curated by Paata Ivanisvili
# test of the relaxation lemma: block z_0<...<z_n (z_n pinned), left exterior, right exterior, F_{i+1}-F_i = 0 (i>=1), F_1-F_0 = e0 >= 0;
# remove the left exterior and the wall force: ratio new gap / old gap must be >= 1 and nonincreasing in i
import numpy as np
from scipy.optimize import fsolve
rng=np.random.default_rng(3)
k=lambda t,b: np.sign(t)*np.abs(t)**-b
def dif(lg,w,L,wl,R,wr,b,e0,left):
    g=np.exp(lg); z=-np.concatenate([np.cumsum(g[::-1])[::-1],[0]])   # z_n = 0, right exterior at R>0
    F=np.zeros(len(z))
    for i in range(len(z)):
        d=z[i]-z; F[i]=(w[d!=0]*k(d[d!=0],b)).sum()+(wr*k(z[i]-R,b)).sum()
        if left: F[i]+=(wl*k(z[i]-(z[0]-L),b)).sum()
    r=np.diff(F); r[0]-=e0*left; return r/((w[1:]+w[:-1])*g**-b)
np.seterr(all='ignore'); spur=0; bad=0; tot=0; worst=9
for rep in range(1500):
    b=rng.uniform(.1,.9); n=int(rng.integers(2,9)); w=np.exp(rng.normal(size=n+1)*rng.choice([.5,1.5,3])); L=np.exp(rng.normal(size=5)*2); wl=np.exp(rng.normal(size=5)*1.5)
    R=np.exp(rng.normal(size=5)*1.5); wr=np.exp(rng.normal(size=5)*1.5); e0=rng.choice([0,1.0,10.0])*w.mean()
    x0=np.log((w[1:]+w[:-1]))/(1+b)-np.log(w.sum())/(1+b)
    for sh in (0,-1,-2,1,2):
        s1,_,ok1,_=fsolve(dif,x0+sh,args=(w,L,wl,R,wr,b,e0,1),full_output=1,xtol=1e-13)
        if ok1==1 and abs(s1).max()<40: break
    s2,_,ok2,_=fsolve(dif,s1,args=(w,L,wl,R,wr,b,e0,0),full_output=1,xtol=1e-13)
    if ok1!=1 or ok2!=1 or abs(dif(s1,w,L,wl,R,wr,b,e0,1)).max()>1e-8 or abs(dif(s2,w,L,wl,R,wr,b,e0,0)).max()>1e-8: continue
    if max(abs(s1).max(),abs(s2).max())>40:
        spur+=1; print('spurious root: max|log gap| = %.1f, %.1f'%(abs(s1).max(),abs(s2).max())); continue
    r=s2-s1; tot+=1; worst=min(worst,-np.diff(r).max(),r.min()); bad+=(np.diff(r).max()>1e-7) or (r.min()<-1e-7)
print("solved",tot,"of 1500; violations",bad,"; smallest margin %.2e"%worst)
