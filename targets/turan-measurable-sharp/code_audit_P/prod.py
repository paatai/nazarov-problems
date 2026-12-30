# Curated by Paata Ivanisvili
# hostile audit of N129, Theorem P': products of N factors with different steps h_k <= hmax/|I|; for given p the worst E of measure delta is a sublevel set.
# q = (sup_I|p|/sup_E|p|) / ((1/2)(4|I|/|E|)^N); random search and hill climbing; must stay <= 1 for hmax=2 (and for 2 pi/3)
import numpy as np, sys
rng=np.random.default_rng(3); G=4001; t=(np.arange(G)+.5)/G
def q(al,be,h):
    lg=np.zeros(G)
    for a,b,k in zip(al,be,h): lg+=.5*np.log(np.sin(k*(t-a)/2)**2+np.sinh(k*b/2)**2+1e-300)
    s=np.sort(lg); mx=max(s[-1],sum(.5*np.log(np.sin(k*(0-a)/2)**2+np.sinh(k*b/2)**2+1e-300) for a,b,k in zip(al,be,h)),sum(.5*np.log(np.sin(k*(1-a)/2)**2+np.sinh(k*b/2)**2+1e-300) for a,b,k in zip(al,be,h)))
    d=(np.arange(G)+1)/G; N=len(h); v=mx-s-(np.log(.5)+N*np.log(4/d)); j=np.argmax(v[40:])+40; return np.exp(v[j]),d[j]
for hmax in (2.0,2*np.pi/3):
  for N in (1,2,3,5,8,12):
    best=(0,)
    for r in range(4):
        al=rng.random(N); be=np.zeros(N) if r%2 else rng.normal(size=N)*.1; h=hmax*rng.random(N)**.3; v,d=q(al,be,h); st=.2
        for k in range(1500):
            m=rng.random(N)<max(.3,1/N); a2=al+m*rng.normal(size=N)*st; b2=be+m*rng.normal(size=N)*st*.3*(rng.random()<.5); h2=np.clip(h+(rng.random(N)<.3)*rng.normal(size=N)*st,1e-3,hmax); v2,d2=q(a2,b2,h2)
            if v2>v: al,be,h,v,d=a2,b2,h2,v2,d2
            elif k%60==59: st*=.8
        if v>best[0]: best=(v,d,h.min(),h.max(),np.abs(be).max())
    print('hmax',round(hmax,3),'N',N,'max q',round(best[0],4),'delta',round(best[1],3),'h in [',round(best[2],3),round(best[3],3),'] max|Im z|',round(best[4],4),flush=True)
