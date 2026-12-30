# Curated by Paata Ivanisvili
# N(w)=log|(w-w_+)/(w-w_-)|, w_± physical points over z=c±a. M(t)=N(t)-min(0,log|(t-c-a)/(t-c+a)|).
# quantities: E2 defect U(+)-U(-)-sum_{t>c} tau log|..| ; one-step: max_t M(t)-min_s N(inf_s); average: sum tau M(t)-sum sigma N(inf) ; contraction S'
import numpy as np, sys, warnings
from multiprocessing import Pool
from curve0 import Curve
warnings.filterwarnings('ignore')
def phys(C,X,x):
    # physical preimages: continue from the nearest atom: near t_i, w = v_i + (x-t_i)/z'(v_i)
    a,be,om,v,b=C.unpack(X); i=int(np.argmin(np.abs(C.t-x))); w=v[i]; N=400
    for q in np.linspace(0,1,N+1)[1:]:
        tar=C.t[i]+(x-C.t[i])*q
        for _ in range(8): w=w-(C.z(X,w)-tar)/C.dz(X,w)
    return w if abs(C.z(X,w)-x)<1e-9 else None
def job(q):
    mu,sig,t,tau,base=q; C=Curve(mu,sig,t,tau)
    try: X=C.solve(steps=40)
    except Exception: X=None
    if X is None: return None
    a_,be,om,v,b=C.unpack(X); out=[]; wm=phys(C,X,base)
    if wm is None: return None
    for x in np.linspace(base+.07,1.1,9):
        if np.min(np.abs(C.t-x))<.02: continue
        wp=phys(C,X,x)
        if wp is None: continue
        c=(x+base)/2;a=(x-base)/2; N=lambda w:np.log(np.abs((w-wp)/(w-wm))); Nt=N(v); Ns=np.concatenate([[0.],N(om)]); N0=np.log(np.abs((C.t-c-a)/(C.t-c+a))); M=Nt-np.minimum(0,N0)
        E2=float(C.U(X,wp)-C.U(X,wm)-(C.tau*np.minimum(0,N0)).sum())
        # K(t)=-dN/dt along physical = -Re[ (1/(v-wp)-1/(v-wm)) dv/dz ]
        K=-np.real((1/(v-wp)-1/(v-wm))/C.dz(X,v)); P=2*a/(a*a-(C.t-c)**2); S=(C.tau*np.where(C.t<c,(c-C.t)*K,(C.t-c)*(P-K))).sum()
        out.append((E2,float(M.max()-Ns.min()),float((C.tau*M).sum()-(C.sig*Ns).sum()),float(S),float(x)))
    if not out: return None
    return [min(o[i] for o in out) for i in range(4)],q
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); jobs=[]
    for _ in range(int(sys.argv[2])):
        k=rng.integers(2,5); r=rng.integers(1,5); s=rng.choice([.5,1,1.5,2]); mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s; sig=rng.dirichlet(np.ones(k)*2); t=np.sort(rng.random(r)); tau=rng.dirichlet(np.ones(r)*2); jobs.append((mu,sig,t,tau,float(sys.argv[3])))
    with Pool(8) as P: res=[x for x in P.imap(job,jobs) if x]
    print(len(jobs),'jobs',len(res),'solved')
    for i,nm in enumerate(['E2 defect','one step max-min','average AP','contraction S']):
        v=np.array([r[0][i] for r in res]); j=int(np.argmin(v)); print("%s: min %.5f, negative in %d; "%(nm,v[j],(v<-1e-9).sum()),[np.round(y,3) for y in res[j][1]])
