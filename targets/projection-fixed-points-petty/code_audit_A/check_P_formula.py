# Audit A: 8 - P(K) = (16/(9|K|^2)) int int m(x.z_1,...,x.z_4) dN^4 dS_K(x), random zonotopes
import io,contextlib,numpy as np
from scipy.spatial import ConvexHull
src=open(__file__.replace('check_P_formula','check_identities')).read().split("print('C3:")[0]; exec(src)
s2=open(__file__.replace('check_P_formula','check_identities')).read(); exec(s2[s2.index('def zonotope'):s2.index("print('C2 for")])
E3=np.array([[[ (a-b)*(b-c)*(c-a)/2 for c in range(3)] for b in range(3)] for a in range(3)]); w=0
for k in range(10):
    A=rng.normal(size=(rng.integers(6,9),3)); V=zonotope(A); V=V[ConvexHull(V).vertices]; n,a,vol,_=facets(V); B=.5*a[:,None]*n
    P=4/3*np.abs(np.einsum('ia,jb,kc,abc->ijk',B,B,B,E3)).sum()/vol**2                       # |Pi K|, all facets, h = sum |w.b|
    R=sum(ai*four(A,ni)[2] for ai,ni in zip(a,n))/3/vol**2; w=max(w,abs(8-P-R)); 
print('largest |8 - P - formula| for 10 random zonotopes: %.1e; last case P = %.6f'%(w,P))
