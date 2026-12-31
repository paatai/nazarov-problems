# Curated by Paata Ivanisvili
# first level, Gauss space R^1: f = sum_{d<=n<=D} a_n h_n (complex a_n); c* of E(P_{rho+cs}|P_s f|^2)^q. P_rho by Gauss-Hermite (exact for polynomials)
import numpy as np, sys, time
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
from multiprocessing import Pool
def H(N,x):      # orthonormal Hermite functions values h_0..h_N times exp(-x^2/4) (scaled to avoid overflow)
    x=np.asarray(x); h=np.empty((N+1,)+x.shape); h[0]=np.exp(-x*x/4); 
    if N>0: h[1]=x*h[0]
    for n in range(1,N): h[n+1]=(x*h[n]-np.sqrt(n)*h[n-1])/np.sqrt(n+1)
    return h
class Model:
    def __init__(s,N,rho):
        s.N=N; z,w=hermegauss(N+3); w=w/w.sum(); L=2*np.sqrt(N)+7; s.x=np.linspace(-L,L,1200); e=np.exp(-rho); sg=np.sqrt(-np.expm1(-2*rho)); y=e*s.x[:,None]+sg*z[None,:]
        s.lw=np.log(w)[None,:]+y*y/2-s.x[:,None]**2/2*0; s.h=H(N,y); s.n=np.arange(N+1); s.mx=(s.lw).max(1,keepdims=True); s.wt=np.exp(s.lw-s.mx); s.mx=s.mx[:,0]
    def ev(s,a): return np.tensordot(a,s.h,1)
    def abc(s,a,q):
        n=s.n; D=lambda v: np.r_[v[1:]*np.sqrt(n[1:]),0]     # derivative on coefficients
        f,Nf,N2=s.ev(a),s.ev(n*a),s.ev(n*n*a); d1=D(a); f1=s.ev(d1); Nf1=s.ev(n*d1); g1=s.ev(D(n*a)); f2=s.ev(D(d1)); r=lambda u,v:(np.conj(u)*v).real; P=lambda F:(s.wt*F).sum(1)
        w=r(f,f); A0=r(f,Nf); w1=-2*A0; w2=2*r(Nf,Nf)+2*r(f,N2); Nw=2*A0-2*r(f1,f1); NA=r(f,N2)+r(Nf,Nf)-2*r(f1,g1); NG=2*r(f1,Nf1)-2*r(f2,f2); N2w=2*NA-2*NG
        K=P(w); K=np.maximum(K,1e-300); k0=P(w1)/K; k1=-P(Nw)/K; k00=P(w2)/K; k01=P(2*NA)/K; k11=P(N2w)/K
        lp=q*(np.log(K)+s.mx)-s.x**2/2; p=np.exp(lp-lp.max()); p/=p.sum(); v=lambda F,G:(p*F*G).sum()-(p*F).sum()*(p*G).sum()
        return q*q*v(k1,k1)+q*(p*(k11-k1*k1)).sum(),q*q*v(k0,k1)+q*(p*(k01-k0*k1)).sum(),q*q*v(k0,k0)+q*(p*(k00-k0*k0)).sum()
def root(A,B,C):
    if not np.isfinite(A+B+C) or A<=1e-7*(abs(B)+abs(C)+1e-9): return 0.
    d=B*B-A*C; return max(0.,(-B+np.sqrt(d))/A) if d>0 else 0.
def job(a):
    N,lr,q,cx,seed=a; M=Model(N,10.**lr); R=np.random.default_rng(seed); t0=time.time(); best=(0.,'')
    while time.time()-t0<150:
        d=R.integers(0,N); W=min(N,d+R.integers(1,14)); m=W-d+1
        def f(z): c=np.zeros(N+1,complex); c[d:W+1]=z[:m]+(1j*z[m:] if cx else 0); return -root(*M.abc(c/np.abs(c).max(),q))
        c=[(f(z),tuple(z)) for z in R.normal(size=(12,m*(1+cx)))]; c.sort(key=lambda x:x[0])
        o=minimize(f,np.array(c[0][1]),method='L-BFGS-B',options=dict(maxiter=60))
        if -o.fun>best[0]: best=(-o.fun,"levels %d-%d"%(d,W))
    return a,best
if __name__=="__main__":
    M=Model(12,.1); R=np.random.default_rng(0); a=R.normal(size=13)+1j*R.normal(size=13)      # check against finite differences
    def lj(s,c,q=1.5):
        m2=Model(12,.1+c*s); b=a*np.exp(-np.arange(13)*s); K=(m2.wt*np.abs(m2.ev(b))**2).sum(1); lp=q*(np.log(K)+m2.mx)-m2.x**2/2; return np.log(np.exp(lp-60).sum())
    A,B,C=M.abc(a,1.5); h=1e-3; print("check c=2: formula %.5f, finite differences %.5f"%(4*A+4*B+C,(lj(h,2)-2*lj(0,2)+lj(-h,2))/h**2))
    jobs=[(N,lr,q,cx,1) for q in (1.25,1.5) for N in (15,40) for lr in (-3,-1.5) for cx in (0,1)]
    with Pool(8) as p: R=p.map(job,jobs,chunksize=1)
    for (N,lr,q,cx,_),b in R: print("q=%.2f N=%d log10(rho)=%.1f %s: sup c* found %.4f %s"%(q,N,lr,'complex' if cx else 'real',b[0],b[1]))
