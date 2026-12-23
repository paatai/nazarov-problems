"""Hostile audit A, N062: attack on Lemma 1(i).
Functions omitting Sigma_eps are G=-phi^alpha, Re phi>=0, |G|^p=|phi|^q, q=alpha p.  We try to make
   R_k(phi)=int_{D_k}|phi|^q v^beta / int_{Q_0}|phi|^q v^beta ,  Q_0=[0,1)x[1,2), D_k=[0,1)x[2^-k,2^{1-k}),
as large as possible over phi = sum_j c_j i/(w-x_j-i h0) - i a (w-i h0) + i C  (c_j,a>=0, C real), h0=2^{-k-2}: these are functions of
positive real part in {Im w>h0}, a half-plane that contains B_0(k).  Lemma 1(i) says R_k <= C_1 (k+1) 2^{-k tau},
tau=min(1+beta,2+beta-q), C_1 independent of k.  We print max R_k * 2^{k tau}/(k+1)."""
import numpy as np, sys
from scipy.optimize import minimize
def nodes(k,nu_per=6):
    # quadrature on D_k (u-mesh finer than 2^-k) and Q_0
    xg,wg=np.polynomial.legendre.leggauss(6)
    def panels(a,b,m):
        e=np.linspace(a,b,m+1); c=(e[1:]+e[:-1])/2; h=(e[1:]-e[:-1])/2
        return (c[:,None]+h[:,None]*xg).ravel(),(h[:,None]*wg).ravel()
    ud,wd=panels(0,1,max(4,2**(k-1)) if k<=9 else 2**8); vd,wvd=panels(2.0**-k,2.0**(1-k),1)
    uq,wq=panels(0,1,4); vq,wvq=panels(1,2,2)
    D=(ud[:,None]+1j*vd[None,:]).ravel(); WD=(wd[:,None]*wvd[None,:]).ravel()
    Q=(uq[:,None]+1j*vq[None,:]).ravel(); WQ=(wq[:,None]*wvq[None,:]).ravel()
    return D,WD,Q,WQ
def run(q,beta,ks,rng,starts=6,J=24):
    tau=min(1+beta,2+beta-q); out=[]
    for k in ks:
        D,WD,Q,WQ=nodes(k); h0=2.0**(-k-2); WD=WD*D.imag**beta; WQ=WQ*Q.imag**beta; best=0
        for s in range(starts):
            m=J if s%3 else 1
            x=rng.uniform(0,1,m) if s%3!=2 else rng.uniform(-3,4,m)
            if s==0: x=np.array([0.5])
            KD=1j/(D[:,None]-x-1j*h0); KQ=1j/(Q[:,None]-x-1j*h0)
            KD=np.hstack([KD,(-1j*(D-1j*h0))[:,None],1j*np.ones((len(D),1))]); KQ=np.hstack([KQ,(-1j*(Q-1j*h0))[:,None],1j*np.ones((len(Q),1))])
            def f(y):
                c=np.concatenate([np.exp(y[:m]),[np.exp(y[m])],[y[m+1]]])
                pd=KD@c; pq=KQ@c; ad=abs(pd); aq=abs(pq)
                N=(WD*ad**q).sum(); M=(WQ*aq**q).sum()
                gd=q*(WD*ad**(q-2)*pd.conj())@KD; gq=q*(WQ*aq**(q-2)*pq.conj())@KQ
                g=gd.real/N-gq.real/M; g=g*np.concatenate([np.exp(y[:m]),[np.exp(y[m])],[1.0]])
                return -(np.log(N)-np.log(M)),-g
            y0=np.concatenate([rng.normal(size=m),[-3],[rng.normal()]])
            r=minimize(f,y0,jac=True,method='L-BFGS-B',options=dict(maxiter=300),bounds=[(-25,8)]*(m+1)+[(-1e3,1e3)])
            best=max(best,np.exp(-r.fun))
        out.append(best*2.0**(k*tau)/(k+1))
    return tau,out
if __name__=="__main__":
    rng=np.random.default_rng(0); ks=[1,2,3,4,5,6,7,8]
    print("columns k=",ks)
    for p,beta,eps in ((1,0,0.1),(1,0,0.5),(1,0,1.2),(1,0,np.pi/2),(1,0,2.5),(1.5,0,1.2),(1,-0.5,1.0),(3,2,1.3),(0.5,-0.7,0.3),(2,3,0.05)):
        q=p*(2-2*eps/np.pi); tau,o=run(q,beta,ks,rng)
        print("p=%.1f beta=%.1f eps=%.3f q=%.3f tau=%.3f: max R_k 2^{k tau}/(k+1) ="%(p,beta,eps,q,tau)," ".join("%.3f"%t for t in o),flush=True)
