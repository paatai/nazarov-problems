# Curated by Paata Ivanisvili
# Floating point checks of the width inequality in its sharp cases; no proof uses them.
import numpy as np
from scipy.spatial import ConvexHull
from check_bodies import H
rng = np.random.default_rng(5); worst = 9
for d in (2, 3, 4, 7, 20):            # two-point inequality: (M+m) S(M,m) - m psi(M) - M psi(-m) >= 0, S = max(M,Z+m/d)+m
    h, X0 = 1+1/d, 1.; Z = X0*(1-1/d); M, m = np.exp(rng.uniform(-6, 3, (2, 400000))); m[:200000] = M[:200000]*np.exp(rng.normal(size=200000)*.05)
    psi = lambda X: np.maximum(np.abs(X), Z+np.abs(X)/d)+np.abs(X)+h*X*np.maximum(np.log(X0/np.abs(X)), 0); v = ((M+m)*(np.maximum(M, Z+m/d)+m)-m*psi(M)-M*psi(-m))/((M+m)*(M+m+Z)); worst = min(worst, v.min())
print('two-point inequality: min of the normalized difference %.2e [>=0]' % worst)
for d in (3, 4, 6, 19):               # planar polygons conv{p_j, z-p_j/d}, z = s(1-1/d) v: perimeter/4 >= E H
    mn = 9; na = 9
    for _ in range(6000):
        s = rng.uniform(1, 1.3); z = s*(1-1/d)*np.array([1., 0]); k = rng.random()
        if k < .3: a = rng.uniform(0, np.pi); th = np.array([a, a+np.pi+rng.normal()*.1, a+np.pi+rng.normal()*.1, a+rng.normal()*.1])
        else: th = rng.uniform(0, 2*np.pi, 3)
        P = np.c_[np.cos(th), np.sin(th)]; P3 = P[:3]; A = np.r_[P3.T, np.ones((1, 3))]
        if abs(np.linalg.det(A)) < 1e-9: continue
        lam = np.linalg.solve(A, [0, 0, 1.]);
        if lam.min() < 0: continue
        K = np.r_[P3, z-P3/d]; per = ConvexHull(K).area; v = per/4-lam@H(np.clip(P3[:, 0], -1+1e-13, 1-1e-13), s, d); mn = min(mn, v)
    for _ in range(500):              # antipodal pairs: equality
        s = rng.uniform(1, 1.3); a = rng.uniform(.01, np.pi-.01); p = np.array([np.cos(a), np.sin(a)]); z = np.array([s*(1-1/d), 0]); per = ConvexHull(np.array([p, -p, z-p/d, z+p/d])).area; na = min(na, -abs(per/4-.5*(H(p[0], s, d)+H(-p[0], s, d))))
    print('d=%d: planar triples: min of perimeter/4 - E H = %.5f [>=0]; antipodal pairs, largest defect of the equality %.1e' % (d, mn, -na))
