# Curated by Paata Ivanisvili
# Section 7 / sheet: "for d = 3 a numerical search gives |s-o|/R >= 0.406". Own search (floating point, no proof):
# K = conv( {+-(cos b, 0, -+ sin b...)} u spherical region theta <= T(phi) ), T an even pi-periodic trigonometric polynomial.
import numpy as np
N = 9000; i = np.arange(N)+.5; z = 1-2*i/N; f = np.pi*(1+5**.5)*i; U = np.c_[np.sqrt(1-z*z)*np.cos(f), np.sqrt(1-z*z)*np.sin(f), z]
mu = 3*(U[:, 2]**2).mean()                                    # check of the quadrature: should be 1
ph = np.linspace(0, 2*np.pi, 36, endpoint=False)
def body(p):
    T = np.clip(p[0]+p[1]*np.cos(2*ph)+p[2]*np.cos(4*ph)+p[3]*np.cos(6*ph), .05, np.pi/2); X = [np.array([[1., 0, 0], [-1, 0, 0]])]
    for r in np.linspace(0, 1, 15): t = T*r; X.append(np.c_[np.sin(t)*np.cos(ph), np.sin(t)*np.sin(ph), np.cos(t)])
    return np.vstack(X)
def val(p, U=U): return 3*((U @ body(p).T).max(1)*U[:, 2]).mean()
rng = np.random.default_rng(2); best = (0, None)
for s in range(6):
    p = np.array([rng.uniform(.7, 1.3), rng.uniform(-.2, .3), 0, 0]); v = val(p); st = .15
    for it in range(260):
        q = p+st*rng.normal(size=4)*[1, 1, .6, .4]; w = val(q)
        if w > v: p, v = q, w
        else: st = max(.003, st*.985)
    if v > best[0]: best = (v, p)
print('quadrature check', round(float(mu), 6), ' largest |s| found:', round(float(best[0]), 5), ' parameters', np.round(best[1], 3))
N = 200000; i = np.arange(N)+.5; z = 1-2*i/N; f = np.pi*(1+5**.5)*i; U2 = np.c_[np.sqrt(1-z*z)*np.cos(f), np.sqrt(1-z*z)*np.sin(f), z]
print('same body, 200000 directions:', round(float(np.mean([3*((u @ body(best[1]).T).max(1)*u[:, 2]).mean() for u in np.array_split(U2[rng.permutation(N)], 10)])), 5))
