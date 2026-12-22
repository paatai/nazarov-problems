# Curated by Paata Ivanisvili
# Paper audit 2: numerical test of Lemma 2.1 and Lemma 2.3 (evidence only, no verdict depends on it).
# For random, clustered and lattice-like node sets it compares
#   rk_Y(3t/2, sqrt2 (t+1)^{m/2} s^2)  with  4(3+2 log t)^m rk_Y(t,s),
# and records the largest ratio that occurs, also without the constant 4(3+2 log t)^m,
# and the same with sigma instead of sigma^2 on the left (Remark 2.2).
import numpy as np
from itertools import product
rng=np.random.default_rng(7)
def sv_trig(Y,t):
    m=Y.shape[1]; B=np.array(list(product(range(-t,t+1),repeat=m)))
    return np.linalg.svd(np.exp(1j*Y@B.T),compute_uv=False)
def sv_alg(X,t):
    m=X.shape[1]; th=np.arccos(X); cols=[]
    for b in product(range(t+1),repeat=m):
        v=np.ones(len(X))
        for j,i in enumerate(b): v=v*np.cos(i*th[:,j])*(1 if i==0 else np.sqrt(2))
        cols.append(v)
    return np.linalg.svd(np.array(cols).T,compute_uv=False)
def nodes(kind,n,m):
    if kind=="random": return rng.uniform(-3,3,(n,m))
    if kind=="cluster": return rng.uniform(-3,3,(1,m))+10**rng.uniform(-3,-1)*rng.normal(size=(n,m))
    if kind=="clusters":
        c=rng.uniform(-3,3,(max(2,n//8),m)); return c[rng.integers(len(c),size=n)]+10**rng.uniform(-4,-1)*rng.normal(size=(n,m))
    if kind=="line": return np.outer(rng.uniform(-1,1,n),rng.normal(size=m))+1e-3*rng.normal(size=(n,m))
worst=dict(trig=0,alg=0,trig_noconst=0,linear=0)
bad=0
for m,ts in [(1,[2,4,8,16,32]),(2,[2,4,8]),(3,[2])]:
    for t in ts:
        for rep in range(12 if m<3 else 6):
            for kind in ["random","cluster","clusters","line"]:
                n=int(rng.integers(3,min(200,3*(2*t+1)**m)))
                Y=nodes(kind,n,m); a=sv_trig(Y,t); b=sv_trig(Y,3*t//2)
                X=np.clip(np.cos(Y),-1+1e-12,1-1e-12); aa=sv_alg(X,t); bb=sv_alg(X,3*t//2)
                for ls in np.linspace(-12,3,31):
                    s=10**ls
                    k=(a>=s).sum(); k2=(b>=max(np.sqrt(2)*(t+1)**(m/2)*s*s,1e-10)).sum()
                    c=4*(3+2*np.log(t))**m
                    if k2>c*k: bad+=1
                    if k>0: worst["trig"]=max(worst["trig"],k2/(c*k)); worst["trig_noconst"]=max(worst["trig_noconst"],k2/k)
                    k=(aa>=s).sum(); k2=(bb>=max(2**(2*m+1)*t**(2.5*m)*s*s,1e-10)).sum(); c=2**(m+2)*(3+2*np.log(t))**m
                    if k2>c*k: bad+=1
                    if k>0: worst["alg"]=max(worst["alg"],k2/(c*k))
                    k=(a>=s).sum(); k2=(b>=max(2**(m/2)*s,1e-10)).sum()
                    if k2>2**m*k: bad+=1
                    if k>0: worst["linear"]=max(worst["linear"],k2/(2**m*k))
print("Curated by Paata Ivanisvili")
print("violations:",bad)
for a,b in worst.items(): print("largest ratio %-13s %.3f"%(a,b))
