# Curated by Paata Ivanisvili
# Lemma 1 and D4 of the report, n = 2, K = |x-y|^-3 (N = 3, c_0 = 1): M_1 = int_G int_G (x_1-y_1)^2 dsigma dw against 2 (sqrt2 l(G))^6 T^2 = 16 l(G)^6 T^2, where T^2 is
# (a) the largest quotient ||1_G T(1_G q)||^2/||1_G q||^2, q in span{1,x_1}, for T only (Lemma 1);  (b) the larger of the two quotients for 1_G only, T and T* (D4).
# Special cases: two point masses; one heavy common point mass; sigma on the line x_1 = 0 (then the dual test with x_1 is Sawyer's test for the positive kernel).
import numpy as np
from local_tests import top, plane
rng = np.random.default_rng(9)
def kern(X, Y): d = X[:, None]-Y[None]; r = np.hypot(d[..., 0], d[..., 1]); return np.where(r > 1e-12, d[..., 0]/np.where(r > 1e-12, r, 1)**3, 0.)
def one(X, Y, w, s):
    k = kern(X, Y); P = np.r_[X, Y]; l = max(np.ptp(P[:, 0]), np.ptp(P[:, 1])); M1 = ((X[:, 0, None]-Y[None, :, 0])**2*np.outer(w, s)).sum(); y = Y[:, 0]; f1, f2 = k @ s, k @ (s*y)
    a = top(*[np.array([v]) for v in ((w*f1*f1).sum(), (w*f1*f2).sum(), (w*f2*f2).sum(), s.sum(), (s*y).sum(), (s*y*y).sum())])[0]; b = max((w*f1*f1).sum()/s.sum(), (s*(w @ k)**2).sum()/w.sum()); return M1/(16*l**6*a) if a else 0, M1/(16*l**6*b) if b else 0
ra = rb = 0
for t in range(60000):
    nw, ns = rng.integers(1, 7, 2); q = rng.choice([1., 3.]); X = rng.random((nw, 2))**q*[rng.choice([1, .1, .01]), 1]; Y = rng.random((ns, 2))**q*[rng.choice([1, .1, .01]), 1]
    if rng.random() < .3: Y[0] = X[0]
    a, b = one(X, Y, np.exp(3*rng.normal(size=nw)), np.exp(3*rng.normal(size=ns))); ra, rb = max(ra, a), max(rb, b)
print('60000 random pairs: M_1/(16 l^6 T^2): largest value %.4f with test (a), %.4f with test (b); both must be <= 1' % (ra, rb))
v = []
for t in range(300):                             # heavy common point mass at 0
    p = rng.normal(size=2); M, s, w = np.exp(4*rng.normal(size=3)); z = np.r_[[0, 0], p, [0, 0], p, np.log([M, w]), np.log([M, s])]; v.append(plane(z, 2, 2, 2)[0])
print('sigma = M delta_0+s delta_p, w = M delta_0+t delta_p, 300 random M, s, t, p: ||T||^2/TL^2 between %.4f and %.4f' % (min(v), max(v)))
v = []
for t in range(150):                             # sigma on the line x_1 = 0
    X = np.c_[np.exp(rng.normal(size=6)*2)*rng.choice([-1, 1], 6), rng.normal(size=6)*3]; Y = np.c_[np.zeros(6), rng.normal(size=6)*3]; v.append(plane(np.r_[X.ravel(), Y.ravel(), 2*rng.normal(size=12)], 6, 6, 0)[0])
print('sigma on the line x_1 = 0, w arbitrary, 6+6 points, 150 random pairs: ||T||^2/TL^2 between %.4f and %.4f' % (min(v), max(v)))
