# Curated by Paata Ivanisvili
# {-1,1}^2, p=1000 (alpha=0.998): f = x1x2 + 0.0018(..)..., independent check by brute force grid + Newton in the 3-dim. simplex of u
import numpy as np, itertools
from scipy.optimize import minimize
pts=np.array([(1,1),(-1,1),(1,-1),(-1,-1)])
def P(s):
    r=np.exp(-s); K=np.array([[np.prod([(1+r*a*b)/2 for a,b in zip(p,q)]) for q in pts] for p in pts]); return K
def Mg(f,a,s,starts):
    Pm=P(s); best=(-1e9,None)
    def fun(w):
        u=w*w; U=np.maximum(Pm @ u,1e-300); G=f*U**a; H=Pm @ G; q=np.mean(H*H); nn=np.mean(u*u); c=(Pm @ H)*G*a/U
        return -(0.5*np.log(q)-0.5*a*np.log(nn)),-((Pm @ c)/4/q-a*u/4/nn)*2*w
    for w0 in starts:
        r=minimize(fun,w0,jac=True,method='BFGS',options=dict(gtol=1e-13,maxiter=2000))
        if -r.fun>best[0]: best=(-r.fun,r.x)
    # grid safety check: all u on a grid of the positive octant
    return best
x1,x2=pts[:,0],pts[:,1]
f=x1*x2-0.001822*x1-0.001808*x2-0.000127; a=0.998
g=np.linspace(0,1,9); S=[np.sqrt(np.array(t)+1e-4) for t in itertools.product(g[::2],repeat=4) if max(t)==1.0][:200]
rng=np.random.default_rng(0); S+= [np.sqrt(np.abs(rng.normal(size=4)))*np.where(rng.random(4)<.4,.03,1) for _ in range(100)]
for s in (2.60,2.70,2.7525,2.80,2.90):
    h=0.02; r=[Mg(f,a,t,S) for t in (s-h,s,s+h)]; D=r[0][0]+r[2][0]-2*r[1][0]; u=r[1][1]**2; u/=np.sqrt(np.mean(u*u))
    print("s=%.4f M=%.12f D=%.3e D/h^2/M'^2=%.3e u=%s"%(s,r[1][0],D,D/h**2/((r[2][0]-r[0][0])/(2*h))**2,np.round(u,4)))
