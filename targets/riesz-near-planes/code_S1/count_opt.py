# Curated by Paata Ivanisvili
# M orthogonal s-planes in R^{Ms}; in each plane f=F(counts) on K u (-K), K=positive orthant; counts of coordinates in intervals I_1..I_r of (0,oo)
# own part: pairs in the same plane; cross part: other planes. minimize trace/c over F in [0,1], E f = e, max condition in t at z=0.
import numpy as np, sys, itertools, time
from scipy.special import erf
from scipy.optimize import linprog
Phi=lambda x:0.5*(1+erf(x/np.sqrt(2)))
ph=lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi)
x60,w60=np.polynomial.legendre.leggauss(60)
def Vnodes(n=14):
    segs=[(0,.04),(.04,.12),(.12,.3),(.3,.7),(.7,1.5),(1.5,4),(4,12)]
    x,w=np.polynomial.legendre.leggauss(n); V=[];W=[]
    for a,b in segs: V.append((b-a)/2*x+(a+b)/2); W.append((b-a)/2*w)
    return np.concatenate(V),np.concatenate(W)
def mats(edges,v):
    # T_ab^{+-}=E[1_{I_a}(x) P_tau 1_{+-I_b}(x)], D_ab = E[1_{I_a} x d/dx P_tau 1_{+-I_b}], x~N(0,1), tau=v^2
    r=len(edges)-1; T=np.zeros((2,r,r)); D=np.zeros((2,r,r))
    for a in range(r):
        lo,hi=edges[a],min(edges[a+1],9.0)
        # refine near the edges on scale v
        cuts=sorted(set([lo,hi]+[c for c in (lo+v,lo+4*v,lo+10*v,hi-v,hi-4*v,hi-10*v) if lo<c<hi]))
        X=np.concatenate([(q-p)/2*x60+(p+q)/2 for p,q in zip(cuts[:-1],cuts[1:])]); G=np.concatenate([(q-p)/2*w60 for p,q in zip(cuts[:-1],cuts[1:])])*ph(X)
        for b in range(r):
            L,H=edges[b],edges[b+1]
            fH=np.zeros_like(X) if np.isinf(H) else ph((H-X)/v); fHm=np.zeros_like(X) if np.isinf(H) else ph((H+X)/v)
            PH=1.0 if np.isinf(H) else Phi((H-X)/v); PHm=1.0 if np.isinf(H) else Phi((H+X)/v)
            T[0,a,b]=(G*(PH-Phi((L-X)/v))).sum(); D[0,a,b]=(G*X*(ph((L-X)/v)-fH)/v).sum()
            T[1,a,b]=(G*(PHm-Phi((L+X)/v))).sum(); D[1,a,b]=(G*X*(fHm-ph((L+X)/v))/v).sum()
    return T,D
def states(s,r):
    return [n for n in itertools.product(range(s+1),repeat=r-1) if sum(n)<=s]
def dp(T,D,s,r):
    # returns matrices V (value^s) and G = s*D*T^{s-1} on count states
    sh=(s+1,)*(2*(r-1)); A=np.zeros(sh); A[(0,)*(2*(r-1))]=1.0
    def step(A,T):
        B=np.zeros_like(A)
        for a in range(r):
            for b in range(r):
                t=T[a,b]
                if t==0: continue
                sl_o=[slice(None)]*(2*(r-1)); sl_n=[slice(None)]*(2*(r-1))
                if a<r-1: sl_o[a]=slice(0,s); sl_n[a]=slice(1,s+1)
                if b<r-1: sl_o[r-1+b]=slice(0,s); sl_n[r-1+b]=slice(1,s+1)
                B[tuple(sl_n)]+=t*A[tuple(sl_o)]
        return B
    for i in range(s-1): A=step(A,T)
    return s*step(A,D)
def multinom(s,st,pr):
    from math import lgamma
    out=[]
    for n in st:
        full=list(n)+[s-sum(n)]
        out.append(np.exp(lgamma(s+1)-sum(lgamma(k+1) for k in full)+sum(k*np.log(max(p,1e-300)) for k,p in zip(full,pr))))
    return np.array(out)
def setup(s,edges,nq=10,minus=True):
    r=len(edges)-1; st=states(s,r); idx=tuple(np.array([n[i] for n in st]) for i in range(r-1))
    V,W=Vnodes(nq); N=len(st); Q=np.zeros((N,N)); 
    I=np.arange(N)
    L1=[];L2=[]
    for v,w in zip(V,W):
        T,D=mats(edges,v)
        for sg in ((0,1) if minus else (0,)):
            if T[sg].max()<1e-14: continue
            G=dp(T[sg],D[sg],s,r)
            ii=tuple(np.repeat(ix[:,None],N,1) for ix in idx)+tuple(np.repeat(ix[None,:],N,0) for ix in idx)
            Q+=2*w*G[ii]
        # cross part: L1(tau)=E[1_K f (|x|^2/tau) e^{-|x|^2/2tau}], L2=E[1_K f(sqrt(tau) N)]
        t=v*v; 
        # one coordinate: int_{I_a} e^{-x^2/2tau} dg , int x^2/tau e^{-x^2/2tau}
        sig=1/np.sqrt(1+1/t)
        pa=[];qa=[];ra=[]
        for a in range(r):
            lo,hi=edges[a],edges[a+1]
            f0=Phi(hi/sig)-Phi(lo/sig) if not np.isinf(hi) else 1-Phi(lo/sig)
            f2=f0-((hi/sig)*ph(hi/sig) if not np.isinf(hi) else 0)+(lo/sig)*ph(lo/sig)
            pa.append(sig*f0); qa.append(sig**3*f2/t); ra.append((Phi(hi/v) if not np.isinf(hi) else 1)-Phi(lo/v))
        m0=multinom(s,st,pa); full=np.array([list(n)+[s-sum(n)] for n in st])
        L1.append(m0*(full*(np.array(qa)/np.maximum(np.array(pa),1e-300))).sum(1)); L2.append(multinom(s,st,ra))
    L1=np.array(L1);L2=np.array(L2)
    C=np.einsum('t,tn,tm->nm',2*W,L1,L2)
    pr=[(Phi(edges[a+1]) if not np.isinf(edges[a+1]) else 1)-Phi(edges[a]) for a in range(r)]
    e0=multinom(s,st,pr)
    ts=np.concatenate([np.linspace(0.3,0.96,12),[0.98,0.99,1.01,1.02],np.linspace(1.05,3,16)])
    Lt=np.array([multinom(s,st,[(Phi(edges[a+1]/np.sqrt(t)) if not np.isinf(edges[a+1]) else 1)-Phi(edges[a]/np.sqrt(t)) for a in range(r)]) for t in ts])
    # E|x|^2 = s: derivative in t at t=1
    x2=[]
    for a in range(r):
        lo,hi=edges[a],edges[a+1]
        x2.append((pr[a]-(hi*ph(hi) if not np.isinf(hi) else 0)+lo*ph(lo))/pr[a])
    full=np.array([list(n)+[s-sum(n)] for n in st]); dt=e0*((full*np.array(x2)).sum(1)-s)
    return dict(s=s,st=st,Q=(Q+Q.T)/2,C=(C+C.T)/2,e0=e0,Lt=Lt,dt=dt,full=full)
def optimize(P,e,F0,iters=60,M_inf=True):
    # minimize T=-(1/e)F'QF + (1-2e)(1/e^2) F'CF  s.t. e0.F=e, 0<=F<=1, Lt F<=e, dt.F=0
    Q,C,e0,Lt,dt=P['Q'],P['C'],P['e0'],P['Lt'],P['dt']; H=-Q/e+(1-2*e)*C/e**2
    sc=1/e
    def T(F): return F @ H @ F
    Aeq=np.array([e0*sc,dt*sc]); beq=np.array([1.0,0.0]); Aub=Lt*sc; bub=np.ones(len(Lt))
    F=F0; val=None
    for it in range(iters):
        g=2*H @ F
        r=linprog(g*1e0/np.abs(g).max(),A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=(0,1),method='highs')
        if r.status!=0: return None
        d=r.x-F
        if val is None and (abs(e0 @ F-e)>1e-9*1 or abs(dt @ F)>1e-9 or (Lt @ F>e*(1+1e-9)).any()): F=r.x; val=T(F); continue
        a=d @ H @ d; b=g @ d
        if b>-1e-9: break
        l=1.0 if a<=0 else min(1.0,-b/(2*a))
        F=F+l*d; val=T(F)
    return val,F
if __name__=="__main__":
    s=int(sys.argv[1]); edges=[float(v) for v in sys.argv[2].split(',')]+[np.inf]
    t0=time.time(); P=setup(s,edges); print('setup',time.time()-t0,len(P['st']))
    tot=P['e0'].sum(); print('orthant weight',tot,2.0**-s)
    rng=np.random.default_rng(0)
    for fr in (0.9,0.7,0.5,0.3,0.15,0.05):
        e=tot*fr; best=None
        for st in range(6):
            F0=np.full(len(P['st']),fr) if st==0 else rng.random(len(P['st']))**rng.integers(1,5)
            r=optimize(P,e,F0)
            if r is not None and (best is None or r[0]<best[0]): best=r
        F=best[1]; own=-(F @ P['Q'] @ F)/e; cr=(1-2*e)*(F @ P['C'] @ F)/e**2
        print('s=%d fr=%.2f T=%.5f own=%.5f cross=%.5f'%(s,fr,best[0],own,cr),flush=True)
        if fr==0.5:
            nz=[(tuple(int(v) for v in P['full'][i]),round(float(F[i]),2)) for i in np.argsort(-P['e0']*F)[:14]]; print(nz)
