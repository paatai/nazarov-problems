# Own check of Proposition 4 (iii) in ball arithmetic, from the definition of c_d in targets/centroid-circumcentre (independent formulas), and of the body Q.
import numpy as np
from flint import arb, acb, ctx
ctx.prec = 160
def integ(f, a, b): return acb.integral(lambda z, _: f(z), acb(a), acb(b)).real
S3 = arb(3).sqrt(); eta = S3/2; pi = arb.pi()
def I(q):   # int_Q y^q, integrating the area of the sections numerically (rigorous balls)
    P, per = 3*S3/4, 3*S3
    low = integ(lambda y: y**q*((1-y/eta)**2*P+(y/eta)*(1-y/eta)*per/2+(y/eta)**2*pi/4), 0, eta)
    return low+integ(lambda y: y**q*pi*(1-y*y), eta, 1)
def Y(d, g):
    """int_h^1 (t-g) t^(d-2) sqrt(1-t^2) dt - h^d/((d-1)d(d+1)), h=(d+1)g/d, with t = cos a; strictly decreasing in g, zero at g = c_d"""
    h = (d+1)*g/d; a0 = h.acos(); return integ(lambda a: (a.cos()-g)*a.cos()**(d-2)*a.sin()**2, 0, a0)-h**d/((d-1)*d*(d+1))
def cd(d):
    lo, hi = arb(1)/2, arb(d)/(d+1)
    for _ in range(60):
        m = ((lo+hi)/2).mid()
        if Y(d, m) > 0: lo = m
        else: hi = m
    return lo, hi
print('c_d (bisection with proved signs):', ', '.join('c_%d = %.7f' % (d, float(cd(d)[0].mid())) for d in (3, 4, 5, 6, 7, 10)))
for d, b in ((4, '0.6897'), (5, '0.7482')): assert Y(d, arb(b)) < 0
print('c_4 < 0.6897, c_5 < 0.7482: proved')
prev = None
for d in range(5, 21):
    r = I(d-2)/I(d-3); g = 2*r/S3; h = (d+1)*g/d
    ok = (h > 1) or bool(Y(d, g) < 0); assert ok; assert prev is None or r > prev; prev = r
    if d in (5, 6, 7, 19, 20): print('d = %2d  r_d/sqrt3 = %s   c_d/2 = %.6f' % (d, (r/S3).str(10), float(cd(d)[0].mid())/2))
assert prev > S3/2; print('all d = 5,...,20 proved; r_d increasing; r_20 > sqrt(3)/2; so Delta_d > c_d/2 for every d >= 5')
# d = 3, 4: the same Q gives less than c_d/2 (so the restriction d >= 5 in (iii) is needed for this Q)
for d in (3, 4): print('d = %d  r_d/sqrt3 = %.5f  c_d/2 = %.5f' % (d, float((I(d-2)/I(d-3)/S3).mid()), float(cd(d)[0].mid())/2))
# the body Q: support function against the sections, and its diameter (sampling)
rng = np.random.default_rng(0); et = np.sqrt(3)/2; q = np.array([[np.cos(a), np.sin(a), 0] for a in (np.pi/2, np.pi/2+2*np.pi/3, np.pi/2-2*np.pi/3)])
w = rng.normal(size=(200000, 3)); w /= np.linalg.norm(w, axis=1)[:, None]; cap = w[w[:, 2] >= et]; ci = np.linspace(0, 2*np.pi, 2000); rim = np.c_[np.cos(ci)/2, np.sin(ci)/2, 0*ci+et]; E = np.r_[q, cap[:3000], rim]
D = np.sqrt(((E[:, None]-E[None])**2).sum(-1).max()); print('diam Q (sampled) %.6f, sqrt 3 = %.6f' % (D, np.sqrt(3)))
bad = 0
for t in range(20000):   # random points of conv(E) at height s*eta must lie in (1-s)P + s*disc(1/2)
    j = rng.integers(0, len(E), 4); x = rng.dirichlet(np.ones(4)*rng.choice([.3, 1]))@E[j]; s = x[2]/et
    if s < 1:
        u = np.c_[np.cos(ci), np.sin(ci)]; hP = (u@q[:, :2].T).max(1); bad += (u@x[:2] > (1-s)*hP+s/2+1e-9).any()
print('points of Q outside the claimed sections:', bad)
# a genuine convex body in R^5 (not the limit): K_e = {(xi,z) in R^2 x R^3, (xi,|z|) in Q, <z,e> >= |z| cos eps}
for eps in (.3, .1, .03):
    m = (np.sin(eps)**2/2)/(1-np.cos(eps))           # mean of <omega,e> over the spherical cap of S^2 of radius eps
    # upper bound for the diameter: |(xi,y w)-(xi',y' w')|^2 <= |(xi,y)-(xi',y')|^2 + 2 y y'(1-cos 2 eps)
    j = rng.integers(0, len(E), (400000, 2)); a, b = E[j[:, 0]], E[j[:, 1]]; D2 = max(((a-b)**2).sum(1).max(), 3)+2*(1-np.cos(2*eps))
    print('eps=%.2f  |g-o|/diam >= %.5f   (c_5/2 = %.5f)' % (eps, float((I(3)/I(2)).mid())*m/np.sqrt(D2), float(cd(5)[0].mid())/2))
