# Curated by Paata Ivanisvili
# sup over K of min_x rho_K(x) |K|x^perp| / |K|  (is it 3/4 ?)
import numpy as np, sys
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def fib(n):
    i=np.arange(n)+.5; z=1-i/n; p=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.stack([s*np.cos(p),s*np.sin(p),z],1)
G=fib(3000)
def val(P,refine=True):
    P=np.concatenate([P,-P]); h=ConvexHull(P); n=h.equations[:,:3]; d=-h.equations[:,3]; T=P[h.simplices]
    ar=.5*np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); vol=(ar*d).sum()/3
    f=lambda x: (.5*np.abs(x@n.T)@ar)/np.max(x@(n/d[:,None]).T,axis=-1)/vol
    v=f(G); i=np.argsort(v)[:12]; best=v[i[0]]
    if refine:
        X=G[i]; s=.03
        for _ in range(12):
            C=(X[:,None]+s*rng.normal(size=(len(X),24,3))); w=f(C.reshape(-1,3)).reshape(len(X),24); j=w.argmin(1); m=w.min(1); cur=f(X)
            X=np.where((m<cur)[:,None],C[np.arange(len(X)),j],X); s*=.6
        best=min(best,f(X).min())
    return best
octa=np.eye(3)
cubo=np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1.]])
f_=(1+5**.5)/2; ico=np.array([[0,1,f_],[0,-1,f_],[1,f_,0],[-1,f_,0],[f_,0,1],[-f_,0,1]])
print('octahedron',val(octa),'cuboctahedron',val(cubo),'icosahedron',val(ico),'ball',val(fib(400)),'cube',val(np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]])),flush=True)
# local search in the class with cubic symmetry: orbits of points
from itertools import permutations, product
SG=np.array([np.array([[s[i] if j==p[i] else 0 for j in range(3)] for i in range(3)]) for p in permutations(range(3)) for s in product((1,-1),repeat=3)],float)
def orb(x): return np.concatenate([SG@np.array(v) for v in x])
def obj(z): 
    x=z.reshape(-1,3)
    try: return -val(orb(x))
    except Exception: return 0
best=(-1,None)
for t in range(10):
    k=rng.integers(1,4); x=np.abs(rng.normal(size=(k,3))); x/=np.linalg.norm(x,axis=1)[:,None]; 
    if t%2: x[0]=[1,.02,.01]
    r=minimize(obj,x.ravel(),method='Nelder-Mead',options=dict(maxfev=350,xatol=1e-4,fatol=1e-6))
    if -r.fun>best[0]: best=(-r.fun,r.x.reshape(-1,3)); print('cubic',t,k,best[0],np.round(best[1],4).tolist(),flush=True)
