# Curated by Paata Ivanisvili
from hstep import *
def job2(seed):
    rng=np.random.default_rng(seed+5000); out=[]
    for _ in range(8):
        m=int(rng.integers(2,6)); K=int(rng.integers(m,22)); ex=sorted([0,K]+list(rng.choice(np.arange(1,K),m-1,replace=False))) if K>m else list(range(m+1)); ex=[int(e) for e in ex]
        typ=rng.integers(0,3); t=np.sort(rng.random(m)**2*rng.choice([.3,1.,3.,6.])) if typ==0 else np.sort(rng.random(m)*6.2) if typ==1 else np.sort(rng.choice([.2,1.,2.5,4.,5.5])+.1*rng.random(m))
        if np.diff(t).min()<1e-4: continue
        v=V(ex,coeffs(ex,t)); r=[m,v]
        for j in (0,m):
            for k in (0,m-1): e2=ex[:j]+ex[j+1:]; t2=np.delete(t,k); r.append(v-V(e2,coeffs(e2,t2)))
        bestall=min(v-V(ex[1:],coeffs(ex[1:],np.delete(t,k))) for k in range(m)); r.append(bestall); r+= [ex,t.tolist()]
        out.append(r)
    return out
if __name__=="__main__":
    with Pool(8) as P: R=[x for r in P.map(job2,range(160)) for x in r]
    print("samples",len(R),"max V/m",max(r[1]/r[0] for r in R)); print("worst increments: (low freq,first zero) %.4f, (low,last zero) %.4f, (high,first) %.4f, (high,last) %.4f, (low, best zero) %.4f"%tuple(max(r[i] for r in R) for i in range(2,7)))
    w=max(R,key=lambda r:r[6]); print(w)
