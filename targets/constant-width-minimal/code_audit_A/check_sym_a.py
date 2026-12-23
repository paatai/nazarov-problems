# Audit of Theorem 5 (a) of constructor_A_symmetric.md (md5 1b480245...).  Evidence only.
# (1) all identities of Step 3 with random data; (2) Phi_G(K) >= Phi_G(M_n) for bodies K given by symmetric support functions.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(11)
def split(v):                          # pairs (sigma_j, alpha_j), j=0 (odd) or 1..l
    n=len(v); l=n//2; up=np.arange(n-l,n); lo=l-1-np.arange(l)
    s=(v[up]-v[lo])/2; a=(v[up]+v[lo])/2
    return up,lo,(np.r_[0,s] if n%2 else s),(np.r_[v[l],a] if n%2 else a)
def logE(x,B): return sum(np.log(np.diff(x[b])).sum() for b in B)
def blocks(n,k):
    c=np.sort(rng.choice(np.arange(1,n),k-1,replace=False)) if k>1 else []
    return [np.arange(i,j) for i,j in zip(np.r_[0,c].astype(int),np.r_[c,n].astype(int))]
g=lambda y:np.sqrt((np.maximum(y,0)**2).sum())**2+(np.sqrt((np.minimum(y,0)**2).sum())+np.sqrt(2))**2
worst=-9; mg=9; cnt=0
for t in range(30000):
    n=int(rng.integers(2,12)); k=int(rng.integers(1,min(n,4)+1)); B=blocks(n,k)
    y=np.concatenate([np.sort(rng.normal(size=len(b))*rng.exponential()+rng.normal()) for b in B]); P=np.concatenate([np.sort(rng.choice([rng.normal(size=len(b)),np.round(rng.normal(size=len(b)))])+rng.normal()) for b in B])
    # scale: y on the boundary of M_n, P with |P-rev P|<=2
    lo_,hi=0,1e3
    for _ in range(60):
        m=(lo_+hi)/2
        if g(m*y)<=4: lo_=m
        else: hi=m
    y=lo_*y; d=np.sqrt(sum(((P[b]-P[b][::-1])**2).sum() for b in B)); P=P*(2/d if d>1e-9 else 1)*rng.choice([1,rng.random()])
    Q=np.empty(n)
    for b in B:
        up,lo,s,a=split(P[b]); _,_,sg,al=split(y[b]); odd=len(b)%2
        A=lambda x:(a+np.abs(np.subtract.outer(x,s))).min(1)            # Lipschitz extension of s_j -> a_j
        assert np.allclose(A(s),a,atol=1e-9)
        q=np.empty(len(b)); Aa=A(al)
        if odd: q[len(b)//2]=-Aa[0]; sg,Aa=sg[1:],Aa[1:]
        q[up]=sg-Aa; q[lo]=-sg-Aa; Q[b]=q
    if any(len(b)>1 for b in B):
        assert all((np.diff(Q[b])>0).all() for b in B); mg=min(mg,logE(Q,B)-logE(y,B)); 
    worst=max(worst,((P+Q)**2).sum()); cnt+=1
print('(1) %d random cases: max |P+Q|^2 = %.12f (<=4), min E(Q)-E(y) = %.2e (>=0)'%(cnt,worst,mg))
# (2) Phi_G by direct maximization.  K = {h_K = |x|+f}, f odd, homogeneous of degree 1, invariant under permutations
def phiM(n,B,tries=4):
    best=-1e9
    for _ in range(tries):
        def F(z):
            y=np.concatenate([np.cumsum(np.r_[z[b[0]],np.exp(z[b[1:]])]) for b in B]); lo_,hi=0,50.
            for _ in range(50):
                m=(lo_+hi)/2
                if g(m*y)<=4: lo_=m
                else: hi=m
            return -logE(lo_*y,B)
        r=minimize(F,rng.normal(size=n)*.5-1,method='Nelder-Mead',options={'maxiter':40000,'maxfev':40000,'xatol':1e-9,'fatol':1e-11}); best=max(best,-r.fun)
    return best
def phiK(n,B,grad,tries=4):
    best=-1e9
    for _ in range(tries):
        def F(u):
            w=np.concatenate([np.sort(u[b]) for b in B]); w=w/np.linalg.norm(w); X=grad(w); X=np.concatenate([np.sort(X[b]) for b in B]); d=np.concatenate([np.diff(X[b]) for b in B])
            return -np.log(np.maximum(d,1e-300)).sum()
        r=minimize(F,np.concatenate([np.sort(rng.normal(size=len(b))) for b in B]),method='Nelder-Mead',options={'maxiter':40000,'maxfev':40000,'xatol':1e-9,'fatol':1e-11}); best=max(best,-r.fun)
    return best
def gradf(kind,c):
    def G(w):      # gradient of |x|+f at the unit vector w
        if kind=='ball': return w
        if kind=='abs': S=(w*abs(w)).sum(); return w+c*(abs(w)-S*w/2)               # f=c*sum x|x|/(2|x|)
        if kind=='cube': S=(w**3).sum(); return w+c*(3*w**2-2*S*w)                    # f=c*sum x^3/|x|^2
        if kind=='mix': S=(w**3).sum(); s1=w.sum()/np.sqrt(len(w)); e=np.ones(len(w))/np.sqrt(len(w)); return w+c*(3*s1**2*e-2*s1**3*w)   # f=c*(e.x)^3/|x|^2
    return G
def cmax(n,kind):    # largest c with convexity of |x| +- f, tested on random points and near coordinate structure
    m=0
    for _ in range(4000):
        w=rng.normal(size=n)*rng.choice([1.,.1,.01],n); w/=np.linalg.norm(w); h=1e-5; J=np.array([(gradf(kind,1.)( (w+h*e)/np.linalg.norm(w+h*e))-gradf(kind,1.)((w-h*e)/np.linalg.norm(w-h*e)))/(2*h) for e in np.eye(n)])
        D0=np.eye(n)-np.outer(w,w); m=max(m,abs(np.linalg.eigvalsh((J+J.T)/2-D0)).max())
    return 1/m
for n in (2,3,4,5,6):
    for B in ([np.arange(n)],)+(([np.arange(2),np.arange(2,n)],) if n>=4 else ()):
        pm=phiM(n,B); out=[]
        for kind in ('ball','abs','cube','mix'):
            c=.98*cmax(n,kind) if kind!='ball' else 0
            for sg in ((1,-1) if kind!='ball' else (1,)): out.append((kind+('+' if sg>0 else '-'),phiK(n,B,gradf(kind,sg*c))-pm))
        print('(2) n=%d blocks %s: log Phi(M_n) = %.5f; log Phi(K)-log Phi(M_n):'%(n,[len(b) for b in B],pm),', '.join('%s %.4f'%o for o in out),flush=True)
