# Curated by Paata Ivanisvili
# as count2.py, with a second quadratic form T2 = E_mu[|x|^2 x.R]/c ; weights 1+lam(|x|^2/s-1)
from count2 import *
def mats2(edges,v):
    r=len(edges)-1; T=np.zeros((2,r,r));D=np.zeros((2,r,r));T2=np.zeros((2,r,r));D2=np.zeros((2,r,r))
    for a in range(r):
        lo,hi=edges[a],min(edges[a+1],9.0)
        cuts=sorted(set([lo,hi]+[c for c in (lo+v,lo+4*v,lo+10*v,hi-v,hi-4*v,hi-10*v) if lo<c<hi]))
        X=np.concatenate([(q-p)/2*x60+(p+q)/2 for p,q in zip(cuts[:-1],cuts[1:])]); G=np.concatenate([(q-p)/2*w60 for p,q in zip(cuts[:-1],cuts[1:])])*ph(X)
        for b in range(r):
            L,H=edges[b],edges[b+1]; inf=np.isinf(H)
            P=(1.0 if inf else Phi((H-X)/v))-Phi((L-X)/v); dP=(ph((L-X)/v)-(0 if inf else ph((H-X)/v)))/v
            Pm=(1.0 if inf else Phi((H+X)/v))-Phi((L+X)/v); dPm=((0 if inf else ph((H+X)/v))-ph((L+X)/v))/v
            for sg,(p,dp) in enumerate(((P,dP),(Pm,dPm))):
                T[sg,a,b]=(G*p).sum(); D[sg,a,b]=(G*X*dp).sum(); T2[sg,a,b]=(G*X*X*p).sum(); D2[sg,a,b]=(G*X**3*dp).sum()
    return T,D,T2,D2
from count_opt import x60,w60
class Setup2(Setup):
    def __init__(self,s,edges,nq=8):
        r=len(edges)-1; self.s=s; self.r=r; self.edges=edges
        lev=[allstates(k,r) for k in range(s+1)]; ids=[{n:i for i,n in enumerate(L)} for L in lev]
        nx=[np.array([[ids[k+1][tuple(n[c]+(c==a) for c in range(r))] for a in range(r)] for n in lev[k]]) for k in range(s)]
        st=lev[s]; N=len(st); self.full=np.array(st); V,W=Vnodes(nq); Q=np.zeros((N,N)); Q2=np.zeros((N,N)); L1=[];L2=[];L3=[]
        for v,w in zip(V,W):
            T,D,T2,D2=mats2(edges,v)
            for sg in (0,1):
                if sg==1 and T[1].max()**s<1e-16*(0.5/len(edges))**s: continue
                A=np.ones((1,1))
                for k in range(s-2): A=step(A,nx[k],len(lev[k+1]),T[sg])
                B1=step(A,nx[s-2],len(lev[s-1]),T[sg]); Bd=step(A,nx[s-2],len(lev[s-1]),D[sg])
                Q+=2*w*s*step(B1,nx[s-1],N,D[sg])
                Q2+=2*w*(s*step(B1,nx[s-1],N,D2[sg])+s*(s-1)*step(Bd,nx[s-1],N,T2[sg]))
            t=v*v; sig=1/np.sqrt(1+1/t); pa=[];qa=[];ra=[];q4=[]
            for a in range(r):
                lo,hi=edges[a],edges[a+1]; inf=np.isinf(hi)
                f0=(1 if inf else Phi(hi/sig))-Phi(lo/sig); f2=f0-(0 if inf else (hi/sig)*ph(hi/sig))+(lo/sig)*ph(lo/sig)
                f4=3*f2-(0 if inf else (hi/sig)**3*ph(hi/sig))+(lo/sig)**3*ph(lo/sig)
                pa.append(sig*f0); qa.append(sig**3*f2); q4.append(sig**5*f4); ra.append((1 if inf else Phi(hi/v))-Phi(lo/v))
            pa,qa,q4=map(np.array,(pa,qa,q4)); m0=self.mult(pa); ok=pa>1e-60; e2=np.where(ok,qa/np.maximum(pa,1e-60),0); e4=np.where(ok,q4/np.maximum(pa,1e-60),0)
            s2=(self.full*e2).sum(1); var=(self.full*(e4-e2**2)).sum(1)
            L1.append(m0*s2/t); L3.append(m0*(s2**2+var)/t); L2.append(self.mult(ra))
        L1,L2,L3=map(np.array,(L1,L2,L3)); C=np.einsum('t,tn,tm->nm',2*W,L1,L2); C2=np.einsum('t,tn,tm->nm',2*W,L3,L2)
        self.Q=(Q+Q.T)/2; self.C=(C+C.T)/2; self.Q2=(Q2+Q2.T)/2; self.C2=(C2+C2.T)/2
        pr=np.array([(1 if np.isinf(edges[a+1]) else Phi(edges[a+1]))-Phi(edges[a]) for a in range(r)]); self.e0=self.mult(pr)
        ts=np.concatenate([np.linspace(0.3,0.96,12),[0.98,0.99,1.01,1.02],np.linspace(1.05,3,16)])
        self.Lt=np.array([self.mult([(1 if np.isinf(edges[a+1]) else Phi(edges[a+1]/np.sqrt(t)))-Phi(edges[a]/np.sqrt(t)) for a in range(r)]) for t in ts])
        x2=np.array([(pr[a]-(0 if np.isinf(edges[a+1]) else edges[a+1]*ph(edges[a+1]))+edges[a]*ph(edges[a]))/pr[a] for a in range(r)])
        self.x2=x2; self.dt=self.e0*((self.full*x2).sum(1)-s)
    def forms(self,e): return -self.Q/e+(1-2*e)*self.C/e**2, -self.Q2/e+(1-2*e)*self.C2/e**2
    def optH(self,H,e,F0,iters=80):
        Aeq=np.array([self.e0/e,self.dt/e]); beq=np.array([1.0,0.0]); Aub=self.Lt/e; bub=np.ones(len(self.Lt)); F=F0; val=None
        for it in range(iters):
            g=2*H @ F; res=linprog(g/np.abs(g).max(),A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=(0,1),method='highs')
            if res.status!=0: return None
            if val is None: F=res.x; val=F @ H @ F; continue
            d=res.x-F; a=d @ H @ d; b=g @ d
            if b>-1e-8: break
            F=F+(1.0 if a<=0 else min(1.0,-b/(2*a)))*d; val=F @ H @ F
        return val,F
if __name__=="__main__":
    s=int(sys.argv[1]); edges=[float(v) for v in sys.argv[2].split(',')]+[np.inf]; t0=time.time(); S=Setup2(s,edges); tot=S.e0.sum()
    print('setup %.0f'%(time.time()-t0),len(S.e0),flush=True); rng=np.random.default_rng(0)
    for lam in [float(v) for v in sys.argv[3].split(',')]:
        best_=(9e9,)
        for fr in (0.05,0.1,0.25,0.5,0.8):
            e=tot*fr; H1,H2=S.forms(e); H=(1-lam)*H1+lam*H2/s
            for st in range(3):
                F0=np.full(len(S.e0),fr) if st==0 else rng.random(len(S.e0))**rng.integers(1,6)
                r=S.optH(H,e,F0)
                if r is not None and r[0]<best_[0]: best_=(r[0],fr,r[1] @ H1 @ r[1],r[1] @ H2 @ r[1]/s)
        print('s=%d lam=%.2f min V_lam=%.5f at fr=%.2f: V=%.5f, E|x|^2x.R/s=%.5f (%.0fs)'%(s,lam,*best_,time.time()-t0),flush=True)
