# Curated by Paata Ivanisvili
# Illustration only (no part of a proof): four-arm probabilities a4(r,R) at level 0 for the random plane wave (|omega|=1).
# F is a sum of J random waves on a grid of step h; crossing components are counted in annuli by labelling.
import numpy as np, time, sys
from scipy.ndimage import label
rng=np.random.default_rng(20261222)
h=0.6; n=440; J=700; budget=float(sys.argv[1]) if len(sys.argv)>1 else 200.
x=(np.arange(n)-n/2)*h; half=n*h/2
pairs=[(4,8),(4,12),(4,16),(4,24),(4,32),(4,48),(4,64),(8,16),(8,32),(8,64)]
four=np.array([[0,1,0],[1,1,1],[0,1,0]])
eight=np.ones((3,3),int)
def crossings(S,rad,r,R,st):
    A=(rad>=r)&(rad<=R); L,k=label(S&A,structure=st)
    if k==0: return 0
    a=set(np.unique(L[A&(rad<r+1.5*h)])); b=set(np.unique(L[A&(rad>R-1.5*h)])); return len((a&b)-{0})
cnt={p:[0,0,0] for p in pairs}; t0=time.time(); ns=0
while time.time()-t0<budget:
    th=rng.uniform(0,2*np.pi,J); ph=rng.uniform(0,2*np.pi,J)
    E1=np.exp(1j*(np.outer(x,np.cos(th))+ph)); E2=np.exp(1j*np.outer(np.sin(th),x))
    F=(E1@E2).real; ns+=1
    for p in pairs:
        r,R=p; m=int(np.ceil(R/h))+1; step=max(1,int(2*half//(2*R+2)))
        cs=[-half+(i+.5)*2*half/step for i in range(step)]
        for cx in cs:
            for cy in cs:
                i=int(round(cx/h+n/2)); j=int(round(cy/h+n/2))
                if i-m<0 or j-m<0 or i+m+1>n or j+m+1>n: continue
                G=F[i-m:i+m+1,j-m:j+m+1]; u=np.arange(-m,m+1)*h; rad=np.hypot(u[:,None],u[None,:])
                q=crossings(G>0,rad,r,R,four); c=cnt[p]; c[0]+=1; c[1]+=(q>=1); c[2]+=(q>=2)
print("samples",ns,"time",round(time.time()-t0))
print("r R R/r  centres  P(+ crosses)  a4  2s.e.   a4*(R/r)  a4*(R/r)^(5/4)")
for p in pairs:
    N,c1,c2=cnt[p]; a=c2/max(N,1); lam=p[1]/p[0]
    print(p[0],p[1],round(lam,2),N,round(c1/max(N,1),4),round(a,4),round(2*(a*(1-a)/max(N,1))**.5,4),round(a*lam,3),round(a*lam**1.25,3))
