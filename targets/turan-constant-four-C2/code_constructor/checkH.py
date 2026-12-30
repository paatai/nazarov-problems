# Curated by Paata Ivanisvili
# numerical checks for Theorem H: (i) one removal step: mean_[0,X] log|q'/q -+ iS/2| - log(S/2) for large SX/m ; (ii) log-mean functional D_X(p)/m, single scales and average over scales
import numpy as np
from multiprocessing import Pool
def logmean(f,X,N=4000):
    t=(np.arange(N)+.5)/N*X; return np.mean(np.log(np.abs(f(t))+1e-300))
def rnd(rng,n,kind):
    if kind==0: lam=np.sort(rng.random(n))
    elif kind==1: lam=np.sort(np.concatenate([.02*rng.random(n//2),1-.02*rng.random(n-n//2)]))
    else: lam=np.sort(10**(-4*rng.random(n)))
    lam=lam-lam.min(); lam=lam/lam.max(); return lam-.5
def zerosum(lam,t): # coefficients of the sum vanishing at t (n-1 points)
    A=np.exp(1j*np.outer(t,lam)); u,s,vh=np.linalg.svd(A); return vh[-1].conj()
def job(seed):
    rng=np.random.default_rng(seed); w1=[];w2=[]
    for _ in range(60):
        n=int(rng.integers(2,8)); m=n-1; lam=rnd(rng,n,int(rng.integers(0,3)))
        c=rng.normal(size=n)+1j*rng.normal(size=n) if rng.random()<.5 else None
        for S in (30*m,100*m):
            L=lam*S; cc=c if c is not None else zerosum(L,np.sort(rng.random(m)*rng.choice([.02,.2,1.])))
            q=lambda t:np.exp(1j*np.outer(t,L)) @ cc; dq=lambda t:np.exp(1j*np.outer(t,L)) @ (1j*L*cc)
            for e in (.5,-.5):
                w1.append((np.mean(np.log(np.abs(dq((np.arange(20000)+.5)/20000)/q((np.arange(20000)+.5)/20000)-1j*e*S)))-np.log(S/2),S/m))
        # (ii)
        S=10**rng.uniform(-1,3)*m; L=lam*S; z=rng.random()*10**(-3*rng.random()); T=np.sort(z*(1+.3*rng.random()*(rng.random(m)-.5))) if rng.random()<.6 else np.sort(rng.random(m)*10**(-3*rng.random(m)))
        if rng.random()<.3: cc=rng.normal(size=n)+0j
        else: cc=zerosum(L,T)
        q=lambda t:np.exp(1j*np.outer(t,L)) @ cc; p0=np.log(abs(q(np.array([0.]))[0])+1e-300); X=np.geomspace(1e-3,1,13); D=np.array([(p0-logmean(q,x))/m for x in X]); w2.append((D.max(),D.mean()))
    return w1,w2
if __name__=="__main__":
    with Pool(8) as P: R=P.map(job,range(64))
    w1=np.array([x for r in R for x in r[0]]); w2=np.array([x for r in R for x in r[1]])
    for s in (30,100): v=w1[np.isclose(w1[:,1],s)]; print("removal step, SX/m=%d: max of mean log|q'/q-i lambda|-log(S/2) = %.4f (log 2 = .6931), samples %d"%(s,v[:,0].max(),len(v)))
    print("D_X(p)/m: largest single scale %.4f (C_0=1.2785), largest average over 13 scales %.4f, samples %d"%(w2[:,0].max(),w2[:,1].max(),len(w2)))
