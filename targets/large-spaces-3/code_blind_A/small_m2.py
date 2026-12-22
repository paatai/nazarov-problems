# Hill climbing for large L(K)*d(K), K = conv{+-v_i} in B_2^m, m = 2,3,4 (evidence only).
import numpy as np, itertools, sys, time
from scipy.optimize import linprog, minimize
m=int(sys.argv[1]); T=float(sys.argv[2]); rng=np.random.default_rng(7)
signs=[np.array((1,)+s) for s in itertools.product((1,-1),repeat=m-1)]
def grid(k):
    g=np.abs(rng.normal(size=(k,m)))*(rng.random((k,m))<.8)+1e-9; g=np.vstack([g,np.eye(m),np.ones((1,m))]); return g/np.linalg.norm(g,axis=1,keepdims=True)
G=grid(4000)
def d(V):   # min over b of a maximum of linear functions of b on the sphere: grid + local refinement
    A=np.abs(V); val=(G@A.T).max(1); b=G[val.argmin()]; best=val.min(); s=.1
    for _ in range(60):
        C=np.abs(b+s*rng.normal(size=(40,m))); C/=np.linalg.norm(C,axis=1,keepdims=True); w=(C@A.T).max(1)
        if w.min()<best: best=w.min(); b=C[w.argmin()]
        else: s*=.8
    return best
def Lval(V,a):
    best=np.inf; r=len(V)
    for s in signs:
        A=-(s[:,None]*V.T); res=linprog(np.ones(2*r),A_ub=np.hstack([A,-A]),b_ub=-a,bounds=(0,None),method='highs')
        if res.status==0: best=min(best,res.fun)
    return best
def norm(V): return V/np.maximum(1,np.linalg.norm(V,axis=1,keepdims=True))
res=[]; t0=time.time()
while time.time()-t0<T:
    r=int(rng.integers(m,2*m+2)); V=norm(rng.normal(size=(r,m))*(rng.random((r,m))<.7)*2); a=np.abs(rng.normal(size=m)); a/=np.linalg.norm(a); cur=-1; step=.4; p=rng.choice([1.,2.])
    for it in range(150):
        W=norm(V+step*rng.normal(size=V.shape)*(rng.random(V.shape)<.5)) if it%3 else V
        e=np.abs(a+(step*rng.normal(size=m) if it%3!=1 else 0)); e/=np.linalg.norm(e); c=d(W)
        if c<.1: continue
        l=Lval(W,e)
        if np.isfinite(l) and l*c**p>cur: V,a,cur=W,e,l*c**p; out=(l*c,c,l,l*c*c,r)
        else: step=max(.01,step*.96)
        if time.time()-t0>T: break
    if cur>0: res.append(out)
res.sort(reverse=True)
print('m=%d, %d runs; largest L*d:'%(m,len(res)))
for q in res[:4]: print('  L*d=%.3f  d=%.3f  L=%.3f  L*d^2=%.3f  vertices 2*%d'%q)
q=max(res,key=lambda q:q[3]); print('  largest L*d^2=%.3f at d=%.3f, L=%.3f'%(q[3],q[1],q[2]))
print('  smallest d met: %.3f with L*d=%.3f'%min((q[1],q[0]) for q in res))
