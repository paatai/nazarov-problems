# Curated by Paata Ivanisvili
# Independent numerical check of E|f|^p - |Ef|^p <= E|grad f|^p  at p = 4/3, n <= 6.
# Maximise R(f) = (E|f|^p-|Ef|^p)/E|grad f|^p by multi-start L-BFGS with a smoothing
# homotopy (t^2+eps^2)^{p/2}, eps -> 0, followed by basin hopping from the best point that is not a multiple of a coordinate.
# Floating point, evidence only.  Usage: python3 search_primal.py p n number_of_starts seed      e.g.  4/3 6 1500 2
import numpy as np, sys, time
from scipy.optimize import minimize
from fractions import Fraction
p=float(Fraction(sys.argv[1])); n=int(sys.argv[2]); nst=int(sys.argv[3]); seed=int(sys.argv[4])
rng=np.random.default_rng(seed)
N=1<<n
idx=np.arange(N)
X=np.array([[1-2*((x>>j)&1) for j in range(n)] for x in range(N)],float)
nb=np.array([idx^(1<<j) for j in range(n)])        # neighbours
def R(f):
    f=np.asarray(f,float); m=f.mean()
    D=(f[None,:]-f[nb])/2
    return (np.mean(np.abs(f)**p)-abs(m)**p)/np.mean((D**2).sum(0)**(p/2))
def obj(f,eps):
    m=f.mean(); D=(f[None,:]-f[nb])/2; g2=(D**2).sum(0)
    s=f*f+eps*eps; A=np.mean(s**(p/2)-eps**p)
    u=m*m+eps*eps; Am=u**(p/2)-eps**p
    v=g2+1e-300 if eps==0 else g2+eps*eps*1e-4
    B=np.mean(v**(p/2))
    num=A-Am
    if num<=1e-14*B or not np.isfinite(num): return 50.0,np.zeros(N)
    W=p*v**(p/2-1)/N
    gB=0.5*((W[None,:]+W[nb])*D).sum(0)
    gA=p*(s+1e-300)**(p/2-1)*f/N-p*(u+1e-300)**(p/2-1)*m/N
    return np.log(B)-np.log(num), gB/B-gA/num
def norm(f): return f/np.max(np.abs(f))
def opt(f0):
    f=norm(f0)
    for eps in (1e-1,1e-2,1e-3,1e-5,0.0):
        r=minimize(obj,f,args=(eps,),jac=True,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=8000,maxcor=30,ftol=1e-16,gtol=1e-12))
        if np.max(np.abs(r.x))>0 and np.isfinite(r.fun) and r.fun<49: f=norm(r.x)
    return f,R(f)
def start(k):
    t=k%10
    if t==0: return rng.standard_normal(N)
    if t==1: return rng.choice([-1.,1.],N)+1e-3*rng.standard_normal(N)
    if t==2: return (rng.random(N)<rng.random()).astype(float)+1e-3*rng.standard_normal(N)
    if t==3: return rng.standard_cauchy(N)
    if t==4: # low degree
        f=np.zeros(N)
        for S in range(N):
            d=bin(S).count('1')
            if d<=2: f+=rng.standard_normal()*np.prod(X[:,[j for j in range(n) if S>>j&1]],axis=1)
        return f
    if t==5: # symmetric function plus noise
        w=rng.standard_normal(n+1); s=((X.sum(1)+n)//2).astype(int); return w[s]+1e-3*rng.standard_normal(N)
    if t==6: # odd function
        f=rng.standard_normal(N); return f-f[N-1-idx]
    if t==7: # sparse
        f=np.zeros(N); k0=rng.integers(1,max(2,N//4)+1); f[rng.choice(N,k0,replace=False)]=rng.standard_normal(k0); return f+1e-4*rng.standard_normal(N)
    if t==8: # threshold / linear function through a nonlinearity
        a=rng.standard_normal(n)*rng.choice([0,1],n,p=[.3,.7]); l=X@a+rng.standard_normal()*0.5; e=rng.choice([0.2,0.5,1,2,3]); return np.sign(l)*np.abs(l)**e+1e-3*rng.standard_normal(N)
    if t==9: # one coordinate restricted to a subcube plus noise
        f=X[:,0].copy(); 
        for j in range(1,n):
            if rng.random()<.5: f=f*(1+rng.uniform(-1,1)*X[:,j])/1
        return f+0.3*rng.standard_normal(N)
def dist_to_coord(f):
    f=f/np.sqrt(np.mean(f*f)); c=np.abs(X.T@f)/N; return 1-c.max()**2   # L2 mass off the best coordinate
t0=time.time(); res=[]; best=-1; bestoff=-1; bestofff=None
for k in range(nst):
    f,r=opt(start(k)); d=dist_to_coord(f)
    res.append((r,d))
    if r>best: best=r; bf=f
    if d>1e-3 and r>bestoff: bestoff=r; bestofff=f
res=np.array(res)
print(f"p={p:.6f} n={n} starts={nst} max R={best:.15f} (off-coordinate mass {dist_to_coord(bf):.2e});  starts ending at a coordinate: {(res[:,1]<1e-6).sum()};  best critical value away from coordinates: {bestoff:.12f}; time {time.time()-t0:.0f}s",flush=True)
# distinct local values away from the coordinates
v=np.unique(np.round(res[res[:,1]>1e-3][:,0],6))[::-1][:12]
print("   other local values:",v,flush=True)
if bestofff is not None:
    F=np.array([np.mean(bestofff*np.prod(X[:,[j for j in range(n) if S>>j&1]],axis=1)) for S in range(N)])
    o=np.argsort(-np.abs(F))[:8]
    print("   best one, largest Fourier coefficients:",[(int(S),bin(S).count('1'),round(float(F[S]),5)) for S in o],flush=True)
# basin hopping from the best point off the coordinates
if bestofff is not None and n>=2:
    f=bestofff; r=bestoff; hop=0
    for k in range(200):
        g,rg=opt(f+rng.choice([0.02,0.1,0.3])*rng.standard_normal(N)*np.max(np.abs(f)))
        if dist_to_coord(g)>1e-3 and rg>r+1e-12: f,r=g,rg; hop+=1
        best=max(best,rg)
    print(f"   after basin hopping: best off coordinates {r:.12f}, best overall {best:.15f}",flush=True)
