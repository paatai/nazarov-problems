# Curated by Paata Ivanisvili
# Formula (4.1) of Theorem E(d) for a finite comb with 2 atoms and 6 arcs that is NOT balanced:
# F^2 = sum m_j^2/(z-x_j)^2 + sum 2 m_j c_j/(z-x_j) + sum r_a/(z-a), a = free ends; no poles at the feet b_k and at the critical point.
import numpy as np
from twigs import Conf, solve
c = Conf(1.0, 0.6); s = [np.array([0.4, 0.4+2*np.pi/3, 0.4+4*np.pi/3]), np.array([1.1, 1.1+2*np.pi/3, 1.1+4*np.pi/3])]; t = [np.array([.5, .9, .7]), np.array([.8, .4, .6])]; g = .04
X, c1, c2, res, F = solve(c, g, s, t); x1, x2, Z = X[:3]; a, b = X[3:9], X[9:]; p = g*np.r_[t[0], t[1]]; m1, m2 = c.m1-p[:3].sum(), c.m2-p[3:].sum()
F2 = lambda z: c.m**2*(z-Z)**2/((z-x1)*(z-x2))**2*np.prod([(z-bb)/(z-aa) for aa, bb in zip(a, b)], axis=0)
ra = []
for k in range(6):
    o = [i for i in range(6) if i != k]; z = a[k]; ra.append(c.m**2*(z-Z)**2/((z-x1)*(z-x2))**2*(z-b[k])*np.prod((z-b[o])/(z-a[o])))
rng = np.random.default_rng(1); z = rng.normal(size=8)+1j*rng.normal(size=8)
R = m1**2/(z-x1)**2+m2**2/(z-x2)**2+2*m1*c1/(z-x1)+2*m2*c2/(z-x2)+sum(r/(z-aa) for r, aa in zip(ra, a))
print("c_1', c_2' =", np.round([c1, c2], 5), " max |F^2 - formula (4.1)| / |F^2| at 8 random points:", (abs(F2(z)-R)/abs(F2(z))).max())
print("coefficient of 1/z at oo: sum 2 m_j c_j + sum r_a =", abs(2*m1*c1+2*m2*c2+sum(ra)))
