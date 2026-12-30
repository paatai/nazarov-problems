# Curated by Paata Ivanisvili
# Paper audit 1 of paper/abn-constant, Remark 6.4(b): random search against the inequality of the induction step
#   N0+N1 <= a0*a1*sqrt(k0*k1)*( z0^2+z1^2+(x0-x1)^2/2 )
# under  xj^2+zj^2 <= Nj <= min( aj*kj*zj^2 , aj*(xj^2+zj^2) ),  aj,kj >= 1.
import numpy as np
rng=np.random.default_rng(7)
worst=-9; arg=None
for rep in range(400):
    n=200000
    a=np.exp(rng.exponential(1.0,(2,n))*rng.choice([0,0.2,1,3])); k=np.exp(rng.exponential(1.0,(2,n))*rng.choice([0.05,0.3,1,3]))
    z=np.exp(rng.normal(0,rng.choice([0.3,1,3]),(2,n)))
    u=np.sqrt(np.maximum(a*k-1,0))*z                    # upper end of x_j
    x=u*rng.random((2,n))
    mode=rng.integers(0,4)
    l=np.sqrt(k-1)*z
    if mode==1: x=np.minimum(u,l)
    if mode==2: x[1]=np.minimum(u[1],x[0])
    if mode==3: x[0]=np.minimum(u[0],l[1]); x[1]=np.minimum(l[1],u[1])
    N=np.minimum(a*k*z**2,a*(x**2+z**2))
    ok=(x**2+z**2<=N*(1+1e-12)).all(0)
    r=np.log(N.sum(0))-np.log(a[0]*a[1]*np.sqrt(k[0]*k[1])*((z**2).sum(0)+0.5*(x[0]-x[1])**2))
    r=np.where(ok,r,-9); i=r.argmax()
    if r[i]>worst: worst=r[i]; arg=(a[:,i],k[:,i],x[:,i],z[:,i])
print('max of log(lhs/rhs) over 8e7 samples: %.3e (<= 0 up to rounding)'%worst); print(arg)
