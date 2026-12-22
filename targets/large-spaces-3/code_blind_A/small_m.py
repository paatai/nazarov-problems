# Search for bodies K = conv{+-v_i} in B_2^m with d(K) >= c and large L(K), small m (evidence only).
import numpy as np, itertools, sys, time
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
m=int(sys.argv[1]) if len(sys.argv)>1 else 2
def sphere_grid(m,k):
    if m==2: t=np.linspace(0,np.pi/2,k); return np.c_[np.cos(t),np.sin(t)]
    g=np.abs(rng.normal(size=(k*(6 if m==3 else 12),m))); g=np.vstack([g,np.eye(m),np.ones((1,m))]); return g/np.linalg.norm(g,axis=1,keepdims=True)
G=sphere_grid(m,41); signs=[np.array((1,)+s) for s in itertools.product((1,-1),repeat=m-1)]
def d(V): return (G@np.abs(V).T).max(1).min()
def Lval(V,a):
    best=np.inf; r=len(V)
    for s in signs:
        A=-(s[:,None]*V.T); res=linprog(np.ones(2*r),A_ub=np.hstack([A,-A]),b_ub=-a,bounds=(0,None),method='highs')
        if res.status==0: best=min(best,res.fun)
    return best
def L(V,sub=9):
    # all grid points for m=2, a random subset otherwise, refined by the worst one
    H=G if m==2 else G[rng.choice(len(G),min(len(G),sub*8),replace=False)]
    return max(Lval(V,a) for a in H[::(5 if m==2 else 1)])
best={}
t0=time.time(); T=float(sys.argv[3]) if len(sys.argv)>3 else 60
while time.time()-t0<T:
    r=rng.integers(m,m+3); V=rng.normal(size=(r,m)); V/=np.linalg.norm(V,axis=1,keepdims=True); cur=-1; step=.5
    for it in range(60):
        W=V+step*rng.normal(size=V.shape); W/=np.maximum(1,np.linalg.norm(W,axis=1,keepdims=True)); c=d(W)
        if c<0.12: continue
        val=L(W)*c*c
        if val>cur: V,cur=W,val; key=round(c,1); LL=val/c/c; best[key]=max(best.get(key,(0,)),(LL,c,LL*c,LL*c*c))
        else: step=max(.02,step*.93)
        if time.time()-t0>T: break
print('m=%d: largest L(K) found, by d(K) (rounded):'%m)
for k in sorted(best): print('  d=%.2f  L=%.3f  L*d=%.3f  L*d^2=%.3f'%(best[k][1],best[k][0],best[k][2],best[k][3]))
