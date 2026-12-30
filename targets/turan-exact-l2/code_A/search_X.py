# Curated by Paata Ivanisvili
# numerical search for counterexamples to (X) (no part of the proofs); usage: search_X.py seed n density trials
# for given Lambda (T=1), delta: sup over measurable E subset [0,1], |E|=delta of K_{Lambda,E}(0,0) by alternating (E -> sublevel set of |p|, p extremal), many starts
import numpy as np
from math import comb
def legK(n,d):
    R=2/d-1
    P=[1.0,R]
    for k in range(1,n): P.append(((2*k+1)*R*P[k]-k*P[k-1])/(k+1))
    return sum((2*k+1)*P[k]**2 for k in range(n))/d
class Prob:
    def __init__(s,lam,M=2000):
        s.n=len(lam); s.lam=np.array(lam,float)
        s.t=(np.arange(M)+0.5)/M; s.M=M
        # orthonormal-ish basis on [0,1] by QR for conditioning, including t=0 row
        A=np.exp(1j*np.outer(np.concatenate([[0.0],s.t]),s.lam-s.lam.mean()))
        Q,R=np.linalg.qr(A[1:]/np.sqrt(M))
        s.B=Q*np.sqrt(M)      # values at t: M x n, orthonormal wrt dt on [0,1]
        s.e0=np.linalg.solve(R.T,A[0])  # row vector values at 0: A0 R^{-1}
    def K(s,w):
        G=(s.B.conj().T*w) @ s.B/s.M
        x=np.linalg.solve(G,s.e0.conj())
        K=(s.e0 @ x).real
        p=s.B @ x/K
        return K,p
    def opt(s,delta,w0,it=60):
        m=int(round(delta*s.M)); w=w0; best=0;wb=w0
        last=-1
        for i in range(it):
            K,p=s.K(w)
            if K>best: best=K;wb=w
            if abs(K-last)<1e-10*K: break
            last=K
            idx=np.argsort(abs(p)**2,kind='stable')[:m]
            w=np.zeros(s.M); w[idx]=1
        return best,wb
    def sup(s,delta,starts,rng):
        best=0;wb=None
        m=int(round(delta*s.M))
        for k in range(starts):
            if k==0:
                w=np.zeros(s.M); w[-m:]=1
            elif k==1: w=np.ones(s.M)*delta
            else:
                per=rng.uniform(0.05,1.0); ph=rng.uniform(0,1)
                f=np.cos(2*np.pi*(s.t/per+ph))+0.5*rng.normal()*s.t
                idx=np.argsort(f)[:m]; w=np.full(s.M,1e-3); w[idx]=1
            b,ww=s.opt(delta,w)
            if b>best: best=b;wb=ww
        return best,wb
def comps(w):
    d=np.diff(np.concatenate([[0],(w>0.5).astype(int),[0]])); a=np.where(d==1)[0]; b=np.where(d==-1)[0]
    M=len(w); return [(round(x/M,3),round(y/M,3)) for x,y in zip(a,b)]
# search for counterexamples to (X): maximize over Lambda (and E by alternating) the ratio K_{Lambda,E}(0,0)/kappa_*, n moderately large
import numpy as np, sys
class Prob2:
    def __init__(s,lam,M=1200):
        s.n=len(lam); s.lam=np.array(lam,float); s.M=M
        s.t=(np.arange(M)+0.5)/M
        # numerically stable orthonormal basis on [0,1]: use QR with column scaling, long double unavailable -> use SVD-free approach: Arnoldi-like (divided differences via iterative integration)
        # basis by "Arnoldi": f_{k+1} = (I - P) * integral operator applied (solve f' - i lam f = f_k)
        t=np.concatenate([[0.0],s.t]); c=s.lam.mean()
        # exponential B-spline type functions: psi_k = e^{i l_k t} * int_0^t e^{-i l_k s} psi_{k-1}(s) ds computed spectrally by Chebyshev? use fine quadrature (cumulative Gauss on cells)
        s.B=None
        A=np.exp(1j*np.outer(t,s.lam-c))
        # two-step QR using complex256 for accuracy
        A=A.astype(np.complex256)
        Q=np.zeros((M+1,s.n),dtype=np.complex256)
        for k in range(s.n):
            v=A[:,k].copy()
            for rep in range(3):
                for j in range(k):
                    v-=np.vdot(Q[1:,j],v[1:])/M*Q[:,j]
            nv=np.sqrt(np.vdot(v[1:],v[1:]).real/M)
            Q[:,k]=v/nv
        s.B=Q[1:].astype(complex); s.e0=Q[0].astype(complex)
    def K(s,w):
        G=(s.B.conj().T*w) @ s.B/s.M
        G=(G+G.conj().T)/2
        try: x=np.linalg.solve(G,s.e0.conj())
        except Exception: return 0,None
        K=(s.e0 @ x).real
        return K,s.B @ x/K
    def opt(s,delta,w,it=40):
        m=int(round(delta*s.M)); best=0;wb=w;last=-1
        for i in range(it):
            K,p=s.K(w)
            if p is None or not np.isfinite(K): break
            if K>best: best=K;wb=w
            if abs(K-last)<1e-9*abs(K): break
            last=K
            idx=np.argsort(abs(p)**2,kind='stable')[:m]
            w=np.zeros(s.M); w[idx]=1
        return best,wb
    def sup(s,delta,starts,rng,extra=[]):
        m=int(round(delta*s.M)); best=0;wb=None
        cand=[]
        w=np.zeros(s.M); w[-m:]=1; cand.append(w)
        cand.append(np.full(s.M,delta))
        for e in extra: cand.append(e)
        for k in range(starts):
            per=rng.uniform(0.1,1.0); ph=rng.uniform(0,1)
            f=np.cos(2*np.pi*(s.t/per+ph))
            idx=np.argsort(f)[:m]; w=np.full(s.M,1e-4); w[idx]=1; cand.append(w)
        for w in cand:
            b,ww=s.opt(delta,w)
            if b>best: best=b;wb=ww
        return best,wb
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); delta=float(sys.argv[3]); trials=int(sys.argv[4])
    ks=legK(n,delta)
    top=[]
    for tr in range(trials):
        kind=rng.integers(5)
        if kind==0: lam=np.sort(rng.uniform(0,1,size=n))*rng.choice([2,5,10,20,40,80])
        elif kind==1: lam=np.arange(n)*2*np.pi/rng.uniform(0.15,2.5)+rng.normal(size=n)*rng.choice([0,0.1,0.5,1,2])
        elif kind==2:
            q=int(rng.integers(2,n)); lam=(rng.integers(0,q,size=n))*2*np.pi/rng.uniform(0.15,1.5)+rng.normal(size=n)*rng.choice([0.05,0.3,1])
        elif kind==3: lam=np.concatenate([rng.normal(size=n-2)*0.3,rng.uniform(-1,1,size=2)*rng.choice([3,10,30])])
        else: lam=np.cumsum(rng.exponential(size=n))*rng.choice([0.3,1,3,6])
        lam=np.sort(lam)
        for i in range(1,n):
            if lam[i]-lam[i-1]<0.05: lam[i]=lam[i-1]+0.05
        P=Prob2(lam); b,w=P.sup(delta,8,rng)
        r=b/ks; best=(r,lam,w)
        # local improvement
        step=0.3
        for it in range(60):
            l2=np.sort(best[1]+rng.normal(size=n)*step*rng.choice([0.1,1,3]))
            for i in range(1,n):
                if l2[i]-l2[i-1]<0.05: l2[i]=l2[i-1]+0.05
            P=Prob2(l2); b,w=P.sup(delta,1,rng,extra=[best[2]])
            if b/ks>best[0]: best=(b/ks,l2,w)
        top.append(best)
        print('n',n,'d',delta,'kind',kind,'start %.4g'%r,'after %.4g'%best[0],'spread %.2f'%(best[1][-1]-best[1][0]),comps(best[2])[:6]); sys.stdout.flush()
    top.sort(key=lambda x:-x[0]); print('BEST',top[0][0],np.round(top[0][1]-top[0][1][0],3))
