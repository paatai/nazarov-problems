# Curated by Paata Ivanisvili
# Theorem 2(a): core points of A'_R in the disc of radius R+1; the set outside of A'_R is given by sets E_i of heights on k = 5 arcs.
import numpy as np
rng=np.random.default_rng(3)
delta,k=0.6,5
p=rng.dirichlet(np.ones(k)); alpha=2*np.pi*np.concatenate([[0],np.cumsum(p)])[:-1]
Epat=[[(.4,1.)],[(.2,.5),(.75,1.)],[(.4,1.)],[(.2,.5),(.75,1.)],[(.1,.25),(.55,1.)]]   # sets E_i with |E_i cap (0,h]| <= delta h
for E in Epat:
    h=np.linspace(0,1,20001)[1:]; m=sum(np.clip(h,a,b)-a for a,b in E); assert (m<=delta*h+1e-12).all()
def outside(zeta):   # indicator of T^{-1}(K\\A), given by the sets E_i of heights
    rho=np.abs(zeta)-RR; ang=np.mod(np.angle(zeta),2*np.pi); i=np.searchsorted(alpha,ang,side='right')-1; o=np.zeros(rho.shape,bool)
    for q,E in enumerate(Epat):
        for a,b in E: o|=(i==q)&(rho>=a)&(rho<=b)
    return o
print("mean of |E_i|:",round(float(sum(p[q]*sum(b-a for a,b in E) for q,E in enumerate(Epat))),4)," delta =",delta)
for RR in (50.,500.,5000.,50000.):
    n=30000; ell=np.sqrt(2*RR+1)/delta
    # start points: half of them near the circle, near ends of arcs; end points in the shell, many nearly tangent directions
    dep=np.where(rng.random(n)<.5,rng.exponential(1.5/delta,n),RR*(1-np.sqrt(rng.random(n))))
    dep=np.minimum(dep,RR); ph=np.where(rng.random(n)<.7,alpha[rng.integers(0,k,n)]+rng.normal(size=n)*ell/RR,rng.uniform(0,2*np.pi,n))
    z=(RR-dep)*np.exp(1j*ph)
    e=(RR+rng.random(n)**.5)*np.exp(1j*(ph+rng.normal(size=n)*np.where(rng.random(n)<.8,3/np.sqrt(RR),1.5)))
    d=e-z; L=np.abs(d)
    # part outside of D_R: solve |z+t d|=R
    b=(z*np.conj(d)).real; a=L**2; c=np.abs(z)**2-RR**2; t0=(-b+np.sqrt(np.maximum(b*b-a*c,0)))/a; t0=np.clip(t0,0,1)
    tt=(np.arange(300)+.5)/300; W=z[:,None]+(t0[:,None]+(1-t0)[:,None]*tt)*d[:,None]
    frac=outside(W).mean(1)*(1-t0)
    bad=frac>delta+5e-3
    dist=np.min([np.abs(z-np.exp(1j*al)*np.clip((z*np.exp(-1j*al)).real,RR,RR+1)) for al in alpha],axis=0)
    exc=(dep<3/delta)&(dist<ell)
    print(f"R={RR:7.0f}: violations {bad.sum():5d}, of these outside of the exceptional set {(bad&~exc).sum()}, max depth of a violation {dep[bad].max() if bad.any() else 0:.2f} (3/delta={3/delta:.1f}), max distance to an end point ray {dist[bad].max() if bad.any() else 0:.1f} (l={ell:.1f});"
          f" bound (7): {delta*(2*RR+1+3*k*delta**-2*np.sqrt(2*RR+1))/(2*RR*(1-min(.99,(2*RR+1+3*k*delta**-2*np.sqrt(2*RR+1))/(RR+1)**2))):.4f}",flush=True)
