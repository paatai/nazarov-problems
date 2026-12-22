# Curated by Paata Ivanisvili
# Section formula (Lemma 2.3), formula (2.5) for the derivative in tau, first variation (Lemma 2.5): against direct geometry.
import numpy as np
from body import *
rng = np.random.default_rng(5)
print("Lemma 2.3 : S_H(x,tau) against the radial integration in the hyperplane")
for d in (3, 4, 5, 6):
    for k in range(3):
        c = np.zeros(8); c[0] = 1; c[1:] = rng.normal(size=7)*0.02
        H = Profile(c)
        yy = np.linspace(-1, 1, 401); p, q, X = H.pqX(yy)
        assert p.min() > 0.3 and q.min() > 0.2
        x = rng.uniform(0.15, 0.95); t = rng.uniform(-0.1, 0.1)
        a, b = S(H, d, x, t), section_geom(H, d, x, t)
        print(f" d={d} x={x:.3f} tau={t:+.3f}  S={a:.12f}  geometry={b:.12f}  rel.diff={abs(a-b)/b:.1e}")
print("(2.5) : dS/dtau, and Lemma 2.5 : dS/dr, against central differences")
for d in (3, 5, 6):
    c = np.zeros(8); c[0] = 1; c[1:] = rng.normal(size=7)*0.03
    g = np.concatenate([[0], rng.normal(size=6)])
    H = Profile(c); m = (d-2)/2
    x = rng.uniform(0.15, 0.95); t = rng.uniform(-0.1, 0.1); hh = 1e-4
    fd = (8*(S(H, d, x, t+hh)-S(H, d, x, t-hh))-(S(H, d, x, t+2*hh)-S(H, d, x, t-2*hh)))/(12*hh)
    fo = -2*m*kap(d)*(1-x)*x**((1-d)/2)*D(H, d, x, t)
    gp = Profile(g)
    ex = lambda r: Profile(c, (r, lambda y: gp.jets(y)))
    fd2 = (8*(S(ex(hh), d, x, t)-S(ex(-hh), d, x, t))-(S(ex(2*hh), d, x, t)-S(ex(-2*hh), d, x, t)))/(12*hh)
    fo2 = 2*m*kap(d)*x**((3-d)/2)*integ(H, x, t, m-1, lambda y: H.pqX(y)[0]*H.pqX(y)[1]*gp.jets(y)[0])
    print(f" d={d}  dS/dtau: {fd:.10f} {fo:.10f}    dS/dr: {fd2:.10f} {fo2:.10f}")
