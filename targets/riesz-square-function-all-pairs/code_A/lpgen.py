# Curated by Paata Ivanisvili
# General LP: find zero-sum kernels sum_k |y|^{-s-k} int |z-lambda y|^{-(s-k)} d eta_k(lambda) with nonnegative multipliers
# at all grid points (l,tau), margin in degree l=1.  d may be finite or np.inf (Schoenberg: coefficient of c^l).
import numpy as np, sys, math, time
from scipy.special import loggamma, binom
from scipy.linalg import null_space
import highspy
from scipy.optimize import linprog

def logM(l,tau,k,s,d):
    """complex log of M_l^{(k)} (without pi^{d/2}); for d=inf the coefficient-of-c^l version (common factor 2^l/l! dropped)"""
    z=loggamma((l+s-1j*tau)/2)+loggamma((l-k+1j*tau)/2)
    z=z-loggamma(complex((s-k)/2))  # sign of Gamma((s-k)/2) kept via complex log
    if np.isfinite(d):
        z=z+loggamma((d-s+k)/2)-loggamma((l+d-s+1j*tau)/2)-loggamma((l+d+k-1j*tau)/2)
    return z

def bin_poly(w,j):
    v=np.ones_like(w)
    for m in range(j): v=v*(w-m)/(m+1)
    return v

class Family:
    """functionals for one k: polynomial atoms at 1 (order j=0..n), pairs at lambda (0.5<lam<1 or lam>1)"""
    def __init__(self,k,lams=(),polydeg=None):
        self.k=k; n=int(math.floor(k-1e-12)) if k>0 else -1
        if abs(k-1)<1e-12: n=1   # B0 family: degree-1 constant term is removed by adding a positive multiple of P_x
        if polydeg is None: polydeg=n
        self.n=min(polydeg,n); self.lams=list(lams)
        # unknown vector: q_0..q_n (binomial basis), then c_lam
        m=self.n+1+len(self.lams)
        rows=[]
        # moments i<k
        for i in range(int(math.ceil(k-1e-9)) if k>0 else 0):
            r=np.zeros(m)
            for j in range(self.n+1):
                r[j]=binom(i,j)-((-1)**i if j==i else 0)
            for a,lam in enumerate(self.lams): r[self.n+1+a]=lam**i-(1-lam)**i
            rows.append(r)
        # Q(k)=0 for even l (parity of lambda<0 atoms: even)
        r=np.zeros(m)
        for j in range(self.n+1): r[j]=np.real(bin_poly(np.array([k+0j]),j))[0]
        for a,lam in enumerate(self.lams): r[self.n+1+a]=lam**k-abs(1-lam)**k
        if abs(k-1)>1e-9 or True: rows.append(r)
        A=np.array(rows)
        self.ns=null_space(A,rcond=1e-11) if m>0 else np.zeros((0,0))
    def Q(self,w,l):
        cols=[bin_poly(w,j) for j in range(self.n+1)]
        for lam in self.lams:
            v=np.exp(w*math.log(lam))
            if lam<1: v=v-np.exp(w*math.log(1-lam))
            else: v=v-(-1)**l*np.exp(w*math.log(lam-1))
            cols.append(v)
        return np.array(cols)  # shape (m, ntau)

def build(fams,s,d,Ls,taus):
    rows_logabs=[];cols_phase=[]
    blocks=[]
    for l in Ls:
        row=[]
        for f in fams:
            if f.ns.shape[1]==0: continue
            w=f.k-1j*taus
            QM=f.ns.T@f.Q(w,l)          # (ncomb, ntau) complex
            lm=logM(l,taus,f.k,s,d)
            la=np.log(np.abs(QM)+1e-300)+np.real(lm)
            ph=np.angle(QM)+np.imag(lm)
            row.append((la,ph))
        la=np.concatenate([r[0] for r in row]);ph=np.concatenate([r[1] for r in row])
        mx=la.max(axis=0)
        blocks.append((np.exp(la-mx)*np.cos(ph)).T)
    return np.vstack(blocks)

def solve(fams,s,d,Ls,taus,wfun=lambda t:(1+t)**-6.0,verbose=True):
    A=build(fams,s,d,Ls,taus)
    n=A.shape[1]
    colsc=np.abs(A).max(axis=0)+1e-300; A=A/colsc
    Lrep=np.repeat(np.array(Ls),len(taus)); trep=np.tile(taus,len(Ls))
    W=np.where(Lrep==1,wfun(trep),0.0)
    c=np.zeros(n+1);c[-1]=-1
    res=linprog(c,A_ub=np.hstack([-A,W[:,None]]),b_ub=np.zeros(len(A)),bounds=[(-1,1)]*n+[(None,1)],method='highs-ipm')
    x=res.x[:-1] if res.x is not None else None
    if verbose:
        print(f"  s={s} d={d} ncol={n} nrow={len(A)} status={res.status} delta={res.x[-1] if x is not None else None}",flush=True)
    return res,A,x
