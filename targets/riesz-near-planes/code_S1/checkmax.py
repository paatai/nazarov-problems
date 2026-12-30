# Curated by Paata Ivanisvili
# check of the maximum condition for all centres: (*) P_t f(z)+exp(-|z|^2/2t)(1-p rho(t)) <= 1 for z in R^s, t>0 (sufficient for M orthogonal planes)
import sys, numpy as np, time
from count2 import *
from scipy.optimize import minimize
def ev(S,F,lev,nx,z,t):
    # P_t f(z), f = F(counts) on K and on -K
    out=0
    for sg in (1,-1):
        A=np.ones(1)
        for k,zi in enumerate(z):
            p=[(1 if np.isinf(S.edges[a+1]) else Phi((S.edges[a+1]-sg*zi)/np.sqrt(t)))-Phi((S.edges[a]-sg*zi)/np.sqrt(t)) for a in range(S.r)]
            B=np.zeros(len(lev[k+1]))
            for a in range(S.r): np.add.at(B,nx[k][:,a],p[a]*A)
            A=B
        out+=A @ F
    return out
s=int(sys.argv[1]); edges=[float(v) for v in sys.argv[2].split(',')]+[np.inf]; fr=float(sys.argv[3])
S=Setup(s,edges,nq=8); b=best(S,(fr,),starts=5); F=b[2]; e=S.e0 @ F; p=2*e
print('s=%d T=%.5f own %.5f cross %.5f  M=1/p=%.4g'%(s,b[0],*S.parts(e,F),1/p),flush=True); np.save('F_s%d.npy'%s,F)
lev=[allstates(k,S.r) for k in range(s+1)]; ids=[{n:i for i,n in enumerate(L)} for L in lev]
nx=[np.array([[ids[k+1][tuple(n[c]+(c==a) for c in range(S.r))] for a in range(S.r)] for n in lev[k]]) for k in range(s)]
def rho(t): return S.mult([(1 if np.isinf(edges[a+1]) else Phi(edges[a+1]/np.sqrt(t)))-Phi(edges[a]/np.sqrt(t)) for a in range(S.r)]) @ F/e
G=lambda z,t: ev(S,F,lev,nx,z,t)+np.exp(-z @ z/(2*t))*(1-p*rho(t))
tt=np.exp(np.linspace(np.log(.05),np.log(6),200)); print('max rho(t)-1 on a fine t-grid: %.2e'%(max(rho(t) for t in tt)-1))
rng=np.random.default_rng(0); worst=(-1,); w=S.e0*F
for t in (0.02,0.05,0.1,0.2,0.3,0.45,0.6,0.75,0.9,1.0,1.15,1.4,1.8,2.5,4):
    bt=(-1,)
    for st in range(10):
        # start from a typical point of f, or a scaled one, or a symmetric one
        n=S.full[rng.choice(len(w),p=w/w.sum())]; z=[]
        for a in range(S.r):
            hi=min(edges[a+1],edges[a]+1.0); z+=list(edges[a]+(hi-edges[a])*rng.random(n[a]))
        z=np.array(z)*(1 if st<6 else rng.random()*1.2)
        r=minimize(lambda z:-G(z,t),z,method='L-BFGS-B',options=dict(maxiter=40))
        if -r.fun>bt[0]: bt=(-r.fun,np.sort(r.x))
    print('t=%.2f  sup=%.6f at'%(t,bt[0]),np.round(bt[1],2).tolist(),flush=True)
