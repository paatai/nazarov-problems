# Curated by Paata Ivanisvili
# LP test of Lemma 1 of constructor_B11 (logarithmic sinks): minimize Y(0) = P(0)-U(0), P >= 0 harmonic in |z|<R (Poisson integral of a
# non-negative boundary function), U = Green potential of the unit masses at the sinks, subject to Y >= 0 on a grid and
# regularized value of Y - log(|z-x|/dstar) >= 0 at each sink x.
import numpy as np, sys
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1])); R=8.0
def G(z,x): return np.log(np.abs((R*R-z*np.conj(x))/(R*(z-x))))
def pois(z,m):
    b=R*np.exp(2j*np.pi*np.arange(m)/m); return ((R*R-np.abs(z)**2)/np.abs(z-b)**2)/m
def test(x,Th,m=160):
    ds=1/Th; n=len(x)
    grid=[]
    for r in np.concatenate([np.linspace(0.4,7.6,16)]): grid+=list(r*np.exp(2j*np.pi*(np.arange(int(8*r)+8)+rng.random())/(int(8*r)+8)))
    for a in x:
        for r in np.geomspace(3*ds,0.4,6): grid+=list(a+r*np.exp(2j*np.pi*(np.arange(4)+rng.random())/4))
    z=np.array(grid); z=z[np.abs(z)<7.8]
    keep=np.min(np.abs(z[:,None]-x[None,:]),axis=1)>2.9*ds; z=z[keep]
    U=G(z[:,None],x[None,:]).sum(1)
    A=np.array([pois(w,m) for w in z]); 
    Ax=np.array([pois(w,m) for w in x]); 
    with np.errstate(divide='ignore'): GG=G(x[:,None],x[None,:]).copy()
    np.fill_diagonal(GG,np.log((R*R-np.abs(x)**2)/R)-np.log(ds)); bx=GG.sum(1)
    c=pois(0.0,m)
    res=linprog(c,A_ub=-np.vstack([A,Ax]),b_ub=-np.concatenate([U,bx]),bounds=(0,None),method='highs')
    return res.fun-G(0.0,x).sum() if res.status==0 else np.nan
for Th in (1e4,1e8):
    L=np.log(Th)
    conf={"1 sink":np.array([1.0+0j]),
     "10 on half circle":1.0*np.exp(1j*np.linspace(-np.pi/2,np.pi/2,10)),
     "40 on half circle":1.0*np.exp(1j*np.linspace(-np.pi/2,np.pi/2,40)),
     "40 on circle":1.0*np.exp(2j*np.pi*np.arange(40)/40),
     "60 on a segment x=1, |y|<4":1.0+1j*np.linspace(-4,4,60),
     "3 tight clusters of 15":np.concatenate([c+1e-2*(rng.standard_normal(15)+1j*rng.standard_normal(15)) for c in (1.02,1.02j,-1.02)]),
     "50 random in annulus 1..3":(1+2*rng.random(50))*np.exp(2j*np.pi*rng.random(50))}
    for k,v in conf.items():
        import time; t0=time.time(); print("Theta %.0e"%Th,k,"min Y(0)/log Theta = %.3f"%(test(v,Th)/L)," (%.1fs)"%(time.time()-t0),flush=True)
