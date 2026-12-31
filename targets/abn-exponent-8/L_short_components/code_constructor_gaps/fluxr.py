# Curated by Paata Ivanisvili
# random search against (FLUX).  usage: fluxr.py seed seconds t
import sys, time, numpy as np
from flux import flux
rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); t=float(sys.argv[3]); out=[]; n=0
def rs(M,mode):
    L=rng.exponential(size=M)**(1.5 if mode else .7); L/=L.sum(); G=rng.exponential(size=M-1)*np.exp(rng.normal()*1.1-1.6) if M>1 else []; x=0; r=[]
    for i in range(M):
        r.append((round(x,4),round(x+L[i],4))); x+=L[i]+(G[i] if i<M-1 else 0)
    return r
while time.time()-T0<float(sys.argv[2]):
    S=rs(rng.integers(1,5),rng.integers(2)); T=rs(rng.integers(2,5),rng.integers(2)); 
    if T[-1][1]>3.2 or S[-1][1]>3.2: continue
    if min(b-a for a,b in S+T)<.003: continue
    try: a,xg,r,N,Ha=flux(S,T,t,h=.01)
    except Exception as e: continue
    n+=1; ok=(r[:,1]>.04)&(r[:,1]<1.0)&(r[:,0]>.03); 
    if ok.sum()==0: continue
    k=np.argmax(np.where(ok,r[:,3],-9)); out.append((r[k,3],r[k,0],r[k,1],a.max(),S,T))
out.sort(key=lambda z:-z[0]); print("t=%g: %d pairs; largest flux ratio int_{a>s}|D|a/(|T||{a>s}|):"%(t,n))
for o in out[:7]: print("  %.4f at level %.3f, measure %.3f, max a %.3f"%o[:4],[tuple(map(float,q)) for q in o[4]],[tuple(map(float,q)) for q in o[5]])
