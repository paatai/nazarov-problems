# Curated by Paata Ivanisvili
# (H): on the whole curve, Re z > max T => Re zeta > 0 ; Re z < min T => Re zeta < 0 ?
import numpy as np, sys, warnings
from multiprocessing import Pool
from curve0 import Curve
warnings.filterwarnings('ignore')
def job(q):
    mu,sig,t,tau=q; C=Curve(mu,sig,t,tau)
    try: X=C.solve(steps=40)
    except Exception: X=None
    if X is None: return None
    pts=[]; a,be,om,v,b=C.unpack(X)
    cent=list(om)+list(v)+[0]
    for c in cent:
        rr=np.geomspace(1e-5,60,260)[:,None]; th=np.linspace(0,2*np.pi,241)[None,:]; pts.append((c+rr*np.exp(1j*th)).ravel())
    w=np.concatenate(pts); z=C.z(X,w); ze=C.ze(X,w); hi=z.real>max(t); lo=z.real<min(t)
    # normalised: Re zeta*(1+|z|^2)
    N=ze.real*(1+np.abs(z)**2)
    m1=N[hi].min(); m2=(-N[lo]).min(); return m1,m2,q
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); jobs=[]
    for _ in range(int(sys.argv[2])):
        k=rng.integers(2,5); r=rng.integers(1,5); s=rng.choice([.5,1,1.5,2,3]); mu=np.sort(rng.random(k)); mu=(mu-mu[0])/(mu[-1]-mu[0])*s; sig=rng.dirichlet(np.ones(k)*2); t=np.sort(rng.random(r)); tau=rng.dirichlet(np.ones(r)*2); jobs.append((mu,sig,t,tau))
    with Pool(8) as P: res=[x for x in P.imap(job,jobs) if x]
    print(len(jobs),'jobs',len(res),'solved'); bad=[x for x in res if min(x[0],x[1])<-1e-6]; print('violations',len(bad)); 
    for x in sorted(res,key=lambda x:min(x[0],x[1]))[:6]: print("%.4f %.4f"%x[:2],[np.round(y,3) for y in x[2]])
