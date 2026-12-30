# Curated by Paata Ivanisvili
# The small positive values of R_U in theoremQ_direct.out (N=1, 0.03 and 0.06) are a grid effect: a set of 30 grid points, one of them very near the zero.
# Here the mean of log|f/f(t0)| over E is computed with exact cell integrals of log near the zeros. One factor is enough: (5.3).
import numpy as np
rng=np.random.default_rng(3); worst=-9; where=None; claim=0; cnt=0
def cellmean(d,r,t0,x,a,b,K=4000):
    # mean over [a,b] of log rho, rho^2=((1-r)^2+4r sin^2(pi(t-x)/d))/(same at t0); substitution clusters nodes at zeros inside [a,b]
    zs=x+d*np.arange(np.floor((a-x)/d)-1,np.ceil((b-x)/d)+2); br=np.unique(np.concatenate([[a,b],zs[(zs>a)&(zs<b)],(zs+d/2)[(zs+d/2>a)&(zs+d/2<b)]]))
    tot=0; u=(np.arange(K)+.5)/K
    for p,q in zip(br[:-1],br[1:]):
        dz=np.min(np.abs(zs-p)); left=dz<np.min(np.abs(zs-q)); L=q-p
        y=L*u**4; w=L*4*u**3/K                                   # y = distance from the end nearer to a zero
        de=(dz if left else np.min(np.abs(zs-q)))+y
        g=(1-r)**2+4*r*np.sin(np.pi*de/d)**2; g0=(1-r)**2+4*r*np.sin(np.pi*(t0-x)/d)**2
        tot+=np.sum(.5*np.log(g/g0)*w)
    return tot
for tr in range(6000):
    d=float(np.exp(rng.uniform(np.log(.05),np.log(200)))); x=rng.uniform(-.5*min(d,1),1); r=1. if rng.random()<.7 else float(np.exp(rng.normal(0,.5)))
    zs=x+d*np.arange(-40,41); t0=rng.random() if rng.random()<.5 else float(rng.choice([0,1]))
    de0=np.min(np.abs(zs-t0)); 
    if de0<1e-6: continue
    # E = union of intervals of half length w around the zeros in I (worst sets), or random
    w=np.exp(rng.uniform(-6,0))*min(d/2,1); iv=[(max(z-w,0),min(z+w,1)) for z in zs if z+w>0 and z-w<1]
    if rng.random()<.2: a,b=np.sort(rng.random(2)); iv=[(a,b)]
    iv=[p for p in iv if p[1]-p[0]>1e-7]
    if not iv: continue
    cnt+=1; be=sum(q-p for p,q in iv); val=sum(cellmean(d,r,t0,x,p,q) for p,q in iv)/be
    R=-val-np.log(2*np.e/be)
    if R>worst: worst,where=R,(d,x,r,t0,w,len(iv))
    # claim m(rho) <= 2 L rho / r0
    rh=de0*rng.random(); m=sum(max(0,min(z+rh,1)-max(z-rh,0)) for z in zs); claim=max(claim,m-2*rh/de0)
print('max of -(1/|E|) int_E log|f/f(t0)| - log(2e L/|E|) over %d one-factor tests: %.5f at (d,x,r,t0,w,#)='%(cnt,worst),where); print('max of m(rho)-2L rho/r0: %.2e'%claim)
