# Better search for large L(K)*d(K), K = conv{+-v_1,...,+-v_r} in B_2^m, m = 2,3,4.  Evidence only.
#  1/d(K) = max |b| over the polytope {b>=0, sum_j b_j|v_ij| <= 1}: exact, by its vertices.
#  L(K) = max_a min_s max{<y,a> : y>=0, |<v_i, s y>| <= 1}: exact in s and y (vertices), a by a grid with local refinement.
import numpy as np, itertools, sys, time
m=int(sys.argv[1]); T=float(sys.argv[2]); seed=int(sys.argv[3]); rng=np.random.default_rng(seed)
signs=np.array([(1,)+s for s in itertools.product((1,-1),repeat=m-1)],float)
def combos(n,bad=None):
    C=np.array(list(itertools.combinations(range(n),m)))
    if bad: C=C[[not any((i+bad) in c for i in c if i<bad) for c in map(set,C.tolist())]]
    return C
cache={}
def verts(A,rhs,C):
    M=A[C]; q=rhs[C]; dt=np.linalg.det(M); ok=np.abs(dt)>1e-10; y=np.linalg.solve(M[ok],q[ok][...,None])[...,0]
    return y[(y@A.T<=rhs+1e-9).all(1)]
def dK(V):
    r=len(V); C=cache.setdefault(('d',r),combos(r+m)); A=np.vstack([np.abs(V),-np.eye(m)]); y=verts(A,np.r_[np.ones(r),np.zeros(m)],C)
    return 1/np.linalg.norm(y,axis=1).max()
def LK(V,a0=None):
    r=len(V); C=cache.setdefault(('L',r),combos(2*r+m,r)); rhs=np.r_[np.ones(2*r),np.zeros(m)]
    Y=[verts(np.vstack([V*s,-V*s,-np.eye(m)]),rhs,C) for s in signs]
    f=lambda a: np.min([ (a@y.T).max(1) for y in Y],axis=0)
    a=np.abs(rng.normal(size=(600,m)))*(rng.random((600,m))<.85)+1e-12
    if a0 is not None: a=np.vstack([a,a0])
    a/=np.linalg.norm(a,axis=1,keepdims=True); v=f(a); b,best=a[v.argmax()],v.max(); st=.2
    for _ in range(12):
        c=np.abs(b+st*rng.normal(size=(60,m))); c/=np.linalg.norm(c,axis=1,keepdims=True); v=f(c)
        if v.max()>best: best=v.max(); b=c[v.argmax()]
        st*=.6
    return best,b
nrm=lambda V: V/np.maximum(1,np.linalg.norm(V,axis=1,keepdims=True))
res=[]; t0=time.time(); ev=0
while time.time()-t0<T:
    r=int(rng.integers(m,(8 if m<4 else 7))); V=nrm(rng.normal(size=(r,m))*(rng.random((r,m))<.7)*2+1e-6*rng.normal(size=(r,m))); cur=0; st=.4; a=None; fail=0
    while st>.004 and time.time()-t0<T:
        W=nrm(V+st*rng.normal(size=V.shape)*(rng.random(V.shape)<.5))
        try: d=dK(W); L,a1=LK(W,a); ev+=1
        except Exception: continue
        if np.isfinite(L) and L*d>cur and d>.1: V,cur,a=W,L*d,a1; out=(cur,d,L,L*d*d,r,W,a1); fail=0
        else:
            fail+=1
            if fail>12: st*=.8; fail=0
    if cur>0: res.append(out)
res.sort(key=lambda q:-q[0])
print('m=%d, seed %d: %d runs, %d evaluations; the largest values of L*d:'%(m,seed,len(res),ev))
for q in res[:5]: print('  L*d=%.4f  d=%.4f  L=%.4f  L*d^2=%.4f  vertices 2*%d'%q[:5])
np.set_printoptions(precision=4,suppress=True); print('  best body, vertices v_i (rows):\n',res[0][5],'\n  a =',res[0][6])
