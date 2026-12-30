# Curated by Paata Ivanisvili
# faster version of count_opt.py (numba DP over count states), r intervals; see the head of count_opt.py
import numpy as np, sys, itertools, time
from math import lgamma
import numba as nb
from count_opt import Phi,ph,Vnodes,mats,multinom
from scipy.optimize import linprog
def allstates(k,r):
    out=[]
    def rec(pre,left,rr):
        if rr==1: out.append(tuple(pre+[left])); return
        for i in range(left+1): rec(pre+[i],left-i,rr-1)
    rec([],k,r); return out
@ nb.njit(parallel=True,fastmath=True)
def step(A,nx,Np,T):
    # B[nx[i,a],nx[j,b]] += T[a,b] A[i,j]
    n=A.shape[0]; r=nx.shape[1]; B=np.zeros((Np,Np))
    # first multiply in the second index: C[i,a',jnew]
    C=np.zeros((r,n,Np))
    for a in nb.prange(r):
        for i in range(n):
            for b in range(r):
                t=T[a,b]
                if t==0.0: continue
                for j in range(n): C[a,i,nx[j,b]]+=t*A[i,j]
    for a in range(r):
        for i in range(n):
            ii=nx[i,a]
            for j in range(Np): B[ii,j]+=C[a,i,j]
    return B
class Setup:
    def __init__(self,s,edges,nq=8,verbose=False):
        r=len(edges)-1; self.s=s; self.r=r; self.edges=edges
        lev=[allstates(k,r) for k in range(s+1)]; ids=[{n:i for i,n in enumerate(L)} for L in lev]
        nx=[np.array([[ids[k+1][tuple(n[c]+(c==a) for c in range(r))] for a in range(r)] for n in lev[k]]) for k in range(s)]
        st=lev[s]; N=len(st); self.full=np.array(st); V,W=Vnodes(nq); Q=np.zeros((N,N)); L1=[];L2=[]
        for v,w in zip(V,W):
            T,D=mats(edges,v)
            for sg in (0,1):
                if T[sg].max()**s<1e-16*(0.5/len(edges))**s and sg==1: continue
                A=np.ones((1,1))
                for k in range(s-1): A=step(A,nx[k],len(lev[k+1]),T[sg])
                Q+=2*w*s*step(A,nx[s-1],N,D[sg])
            t=v*v; sig=1/np.sqrt(1+1/t); pa=[];qa=[];ra=[]
            for a in range(r):
                lo,hi=edges[a],edges[a+1]; inf=np.isinf(hi)
                f0=(1 if inf else Phi(hi/sig))-Phi(lo/sig); f2=f0-(0 if inf else (hi/sig)*ph(hi/sig))+(lo/sig)*ph(lo/sig)
                pa.append(sig*f0); qa.append(sig**3*f2/t); ra.append((1 if inf else Phi(hi/v))-Phi(lo/v))
            m0=self.mult(pa); L1.append(m0*(self.full*(np.array(qa)/np.maximum(np.array(pa),1e-300))).sum(1)); L2.append(self.mult(ra))
        L1=np.array(L1);L2=np.array(L2); C=np.einsum('t,tn,tm->nm',2*W,L1,L2)
        self.Q=(Q+Q.T)/2; self.C=(C+C.T)/2
        pr=np.array([(1 if np.isinf(edges[a+1]) else Phi(edges[a+1]))-Phi(edges[a]) for a in range(r)]); self.e0=self.mult(pr)
        ts=np.concatenate([np.linspace(0.3,0.96,12),[0.98,0.99,1.01,1.02],np.linspace(1.05,3,16)])
        self.Lt=np.array([self.mult([(1 if np.isinf(edges[a+1]) else Phi(edges[a+1]/np.sqrt(t)))-Phi(edges[a]/np.sqrt(t)) for a in range(r)]) for t in ts])
        x2=np.array([(pr[a]-(0 if np.isinf(edges[a+1]) else edges[a+1]*ph(edges[a+1]))+edges[a]*ph(edges[a]))/pr[a] for a in range(r)])
        self.x2=x2; self.dt=self.e0*((self.full*x2).sum(1)-s)
    def mult(self,pr):
        lp=np.log(np.maximum(np.array(pr),1e-300)); lg=np.array([lgamma(k+1) for k in range(self.s+1)])
        return np.exp(lg[self.s]-lg[self.full].sum(1)+(self.full*lp).sum(1))
    def opt(self,e,F0,iters=80):
        s=self.s; H=-self.Q/e+(1-2*e)*self.C/e**2
        # scale variables by e0: use F itself; rows scaled
        Aeq=np.array([self.e0/e,self.dt/e]); beq=np.array([1.0,0.0]); Aub=self.Lt/e; bub=np.ones(len(self.Lt))
        F=F0; val=None
        for it in range(iters):
            g=2*H @ F
            res=linprog(g/np.abs(g).max(),A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=(0,1),method='highs')
            if res.status!=0: return None
            if val is None: F=res.x; val=F @ H @ F; continue
            d=res.x-F; a=d @ H @ d; b=g @ d
            if b>-1e-8: break
            F=F+(1.0 if a<=0 else min(1.0,-b/(2*a)))*d; val=F @ H @ F
        return val,F
    def parts(self,e,F): return -(F @ self.Q @ F)/e,(1-2*e)*(F @ self.C @ F)/e**2
def best(S,fracs,starts=5,seed=0,warm=None):
    rng=np.random.default_rng(seed); tot=S.e0.sum(); out=(1e9,)
    for fr in fracs:
        e=tot*fr; L=([] if warm is None else [warm])+[np.full(len(S.e0),fr)]+[rng.random(len(S.e0))**rng.integers(1,6) for _ in range(starts)]
        for F0 in L:
            r=S.opt(e,F0)
            if r is not None and r[0]<out[0]: out=(r[0],fr,r[1])
    return out
if __name__=="__main__":
    s=int(sys.argv[1]); edges=[float(v) for v in sys.argv[2].split(',')]+[np.inf]; t0=time.time()
    S=Setup(s,edges); print('setup %.1f N=%d'%(time.time()-t0,len(S.e0)),flush=True)
    b=best(S,[float(v) for v in sys.argv[3].split(',')],starts=int(sys.argv[4])); e=S.e0.sum()*b[1]
    print('s=%d edges'%s,edges,'T=%.5f fr=%.2f own=%.5f cross=%.5f C_s=%.5f time %.0f'%(b[0],b[1],*S.parts(e,b[2]),np.exp(np.log(s)+s/2-(s+1)/2*np.log(s)+lgamma((s+1)/2)),time.time()-t0),flush=True)
    F=b[2]; w=S.e0*F/e; print([(S.full[i].tolist(),round(float(F[i]),2),round(float(w[i]),3)) for i in np.argsort(-w)[:16]])
