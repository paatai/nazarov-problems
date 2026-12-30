# Curated by Paata Ivanisvili
# Explicit finite purely atomic solutions: masses (1,w,w^2,mu) and three arbitrary points.
import numpy as np
w=np.exp(2j*np.pi/3); rng=np.random.default_rng(1)
def F(z,m): return max(abs(sum(m[k]/(z[j]-z[k]) for k in range(len(z)) if k!=j)) for j in range(len(z)))
for mu in (0.7,-2+1j,3.1j,1+1e-3):
    z=np.array([(mu-w)*(mu-w**2),(mu-1)*(mu-w**2),(mu-1)*(mu-w),0]); d=min(abs(z[a]-z[b]) for a in range(4) for b in range(a))
    print('mu =',mu,' max|field| =',F(z,[1,w,w**2,mu]),' smallest distance =',d)
z=rng.normal(size=3)+1j*rng.normal(size=3); print('three random points: max|field| =',F(z,[1/(z[1]-z[2]),1/(z[2]-z[0]),1/(z[0]-z[1])]))
