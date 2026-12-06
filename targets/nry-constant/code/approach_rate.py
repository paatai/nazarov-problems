"""Finite-ell values of the optimal-shape pentagon (s*,t*) (evidence; illustrates kappa - value = O(1/ell))."""
import mpmath as mp
from geom import centroids_polygon
mp.mp.dps = 40
t = mp.findroot(lambda t: t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4, mp.mpf('0.2228'))
s = t**5/36 - t**4/12 + 5*t**3/36 - 19*t**2/36 + 4*t/3 + mp.mpf(7)/9
kap = mp.mpf('0.0902865829580702808890140910479573487991')
a = 1 - s*(1-t)
for e in [1, 2, 3, 4, 6, 8]:
    ell = mp.mpf(10)**e
    V = [(mp.mpf(-1), mp.mpf(0)), (-t, mp.mpf(0)), (mp.mpf(0), s*ell*t), (mp.mpf(0), s*ell*t+ell), (mp.mpf(-1), a*ell)]
    A, ca, P, cp = centroids_polygon(V)
    print("ell=1e%d  c_p-c_a=%s  kappa-value=%s  ell*(kappa-value)=%s" % (e, mp.nstr(cp-ca, 15), mp.nstr(kap-(cp-ca), 6), mp.nstr(ell*(kap-(cp-ca)), 6)))
