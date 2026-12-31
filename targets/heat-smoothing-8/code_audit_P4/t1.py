# Curated by Paata Ivanisvili
# (T1), a=1: E[K^{q-2} Gh^2] - E[K^{q-1} P g2] <= C2*Kq(K) + C1*E[K^{q-1} Gh],  K=P(M^2), Gh=P(Gamma(M)+2MG), g2=Gamma2(M)+4Gamma(M,G)+4G^2, M>0, G>=0
import numpy as np, sys
from math import lgamma
from scipy.optimize import minimize
from scipy.special import gammaln
from multiprocessing import Pool
class Full:
    def __init__(s,n): s.n=n; s.dim=2**n; s.mu=np.full(s.dim,1/s.dim); s.fl=[np.arange(s.dim)^(1<<j) for j in range(n)]
    def ker(s,rho):
        p=(1+np.exp(-rho))/2; k=np.array([[p,-np.expm1(-rho)/2],[-np.expm1(-rho)/2,p]]); A=np.ones((1,1))
        for _ in range(s.n): A=np.kron(A,k)
        return A
    def N(s,F): return .5*sum(F-F[k] for k in s.fl)
    def G(s,F,H): return .25*sum((F-F[k])*(H-H[k]) for k in s.fl)
    def G2(s,M): return sum((M-M[a]-M[b]+M[a][b])**2 for a in s.fl for b in s.fl if a is not b)/16+s.G(M,M)
class Rad:
    def __init__(s,n): s.n=n; s.dim=n+1; s.k=np.arange(n+1); g=gammaln; s.mu=np.exp(g(n+1)-g(s.k+1)-g(n-s.k+1)-n*np.log(2))
    def ker(s,rho):
        n=s.n; e=-np.expm1(-rho)/2; b=lambda m: np.exp(gammaln(m+1)-gammaln(np.arange(m+1)+1)-gammaln(m-np.arange(m+1)+1)+np.arange(m+1)*np.log(e)+(m-np.arange(m+1))*np.log1p(-e))
        A=np.zeros((n+1,n+1))
        for k in range(n+1): A[k]=np.convolve(b(k)[::-1],b(n-k))      # k-(flips among k)+(flips among n-k)
        return A
    def sh(s,F): return np.r_[F[0],F[:-1]],np.r_[F[1:],F[-1]]
    def N(s,F): d,u=s.sh(F); return .5*(s.k*(F-d)+(s.n-s.k)*(F-u))
    def G(s,F,H): d,u=s.sh(F); d2,u2=s.sh(H); return .25*(s.k*(F-d)*(H-d2)+(s.n-s.k)*(F-u)*(H-u2))
    def G2(s,M):
        d,u=s.sh(M); dd=s.sh(d)[0]; uu=s.sh(u)[1]; k,n=s.k,s.n
        return (k*(k-1)*(M-2*d+dd)**2*(k>1)+(n-k)*(n-k-1)*(M-2*u+uu)**2*(n-k>1)+2*k*(n-k)*(2*M-d-u)**2)/16+s.G(M,M)
def terms(S,A,q,M,G):
    K=A@(M*M); g=S.G(M,M)+2*M*G; Gh=A@g; P2=A@(S.G2(M)+4*S.G(M,G)+4*G*G); NK=S.N(K); B=K**(q-1); NB=S.N(B); mu=S.mu
    return (mu*K**(q-2)*(Gh**2-K*P2)).sum(),(mu*((q-1)*K**(q-2)*NK**2+(2-q)*NK*NB-K**(2-q)*NB**2)).sum(),(mu*B*Gh).sum(),(mu*K**(q-2)*(NK**2+Gh**2)).sum()
def job(a):
    kind,n,rho,q,useG=a; S=Full(n) if kind=='full' else Rad(n); A=S.ker(rho); rng=np.random.default_rng(1); m=S.dim
    def f(z,C=None):
        th=z[:m]-z[:m].max(); M=np.exp(th); G=M*np.exp(np.clip(z[m:],-40,40)) if useG else 0*M
        L,Kq,E,sc=terms(S,A,q,M,G); den=Kq+(E if useG else 0)
        return -L/den if den>1e-10*sc else 0.
    st=[]
    for t in range(240):
        k=np.arange(m); u=t%5
        if u==0: th=rng.normal(size=m)*10.**rng.uniform(-1.5,.8)
        elif u==1: th=rng.uniform(-4,4)*np.log(k+10.**rng.uniform(-3,1))
        elif u==2: th=-(k-rng.uniform(0,m))**2*10.**rng.uniform(-2,1)*rng.choice([1,-1])/m
        else: th=np.cumsum(rng.normal(size=m))*10.**rng.uniform(-1.5,.7)
        z=np.r_[th,rng.normal()*3+rng.normal(size=m)*10.**rng.uniform(-1,.5)-np.log(rho)*rng.integers(0,2)] if useG else th
        st.append((f(z),t,z))
    st.sort(key=lambda x:x[0]); best=-st[0][0]
    for v,t,z in st[:6]:
        o=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=400),bounds=[(-80,80)]*len(z)); best=max(best,-o.fun)
    return a,best
if __name__=="__main__":
    useG=int(sys.argv[1]); fn=(1,2,3) if useG else (1,2,3,4); rn=[int(x) for x in sys.argv[2].split(',')]
    jobs=[(kd,n,rho,q,useG) for kd,ns in (('full',fn),('rad',rn)) for n in ns for q in (1.2,1.5,1.8) for rho in (1e-4,.01,.1,1.)]
    with Pool(8) as P: R=dict(P.imap(job,jobs,chunksize=1))
    for q in (1.2,1.5,1.8):
        for rho in (1e-4,.01,.1,1.): print("G=%d q=%.1f rho=%g: "%(useG,q,rho)," full"," ".join("n=%d:%.4f"%(n,R[('full',n,rho,q,useG)]) for n in fn)," | rad"," ".join("n=%d:%.4f"%(n,R[('rad',n,rho,q,useG)]) for n in rn),flush=True)
