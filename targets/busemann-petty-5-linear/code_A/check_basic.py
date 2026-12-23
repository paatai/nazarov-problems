# Curated by Paata Ivanisvili
# Numerical sanity checks (evidence only, no proof uses them):
# (1) <grad h, grad rho> >= rho (h - rho) on the sphere, for random symmetric polytopes (convex hulls) and for l_p balls in R^3, R^5
# (2) the kernel Theta(t) of (Laplace R)^2 has the Funk-Hecke multipliers lambda_l^2 nu_l^2
import numpy as np
from scipy.special import eval_gegenbauer, gammaln
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(3)
def polytope(n, N):
    V = rng.normal(size=(N, n)); V /= np.linalg.norm(V, axis=1)[:, None]; V *= rng.uniform(.7, 1.3, size=N)[:, None]
    return np.vstack([V, -V])
from scipy.optimize import linprog
def h_grad(V, v): i = np.argmax(V @ v); return V[i] @ v, V[i]
def gauge_grad(V, v):  # ||v||_K = max <v,xi>, xi in K° : dual LP
    r = linprog(-v, A_ub=V, b_ub=np.ones(len(V)), bounds=[(None, None)] * len(v), method='highs'); return -r.fun, r.x
worst = 1e9
for n, N in ((3, 8), (3, 20), (5, 12), (5, 40)):
    V = polytope(n, N)
    for _ in range(150):
        v = rng.normal(size=n); v /= np.linalg.norm(v)
        h, X = h_grad(V, v); g, xi = gauge_grad(V, v); rho = 1 / g
        gh = X - h * v; grho = -(xi - g * v) * rho ** 2
        worst = min(worst, gh @ grho - rho * (h - rho))
print("(1) polytopes: min of <grad h,grad rho> - rho(h-rho) = %.2e (should be >= 0)" % worst)
worst = 1e9
for n in (3, 5, 8):
    for pp in (1.3, 3., 7.):
        qq = pp / (pp - 1); v = rng.normal(size=(4000, n)); v /= np.linalg.norm(v, axis=1)[:, None]
        g = (np.abs(v) ** pp).sum(1) ** (1 / pp); xi = np.sign(v) * np.abs(v) ** (pp - 1) * g[:, None] ** (1 - pp)
        h = (np.abs(v) ** qq).sum(1) ** (1 / qq); X = np.sign(v) * np.abs(v) ** (qq - 1) * h[:, None] ** (1 - qq)
        rho = 1 / g; gh = X - h[:, None] * v; grho = -(xi - g[:, None] * v) * rho[:, None] ** 2
        worst = min(worst, np.min((gh * grho).sum(1) - rho * (h - rho)))
print("    l_p balls: min = %.2e" % worst)
x, w = leggauss(4000); ph = (x + 1) * np.pi / 2; wp = w * np.pi / 2
for n in (9, 14, 30):
    t = np.cos(ph); u = np.sin(ph) ** 2; dens = np.sin(ph) ** (n - 2); I = (wp * dens).sum()
    cn = I / (wp * dens * u ** -.5).sum()
    Th = cn * ((n - 3) ** 2 * u ** -.5 - (n - 4) * (4 * n - 18) * u ** -1.5 + 3 * (n - 4) * (n - 6) * u ** -2.5)
    out = []
    for l in (0, 2, 4, 6, 8):
        P = eval_gegenbauer(l, n / 2 - 1, t) / eval_gegenbauer(l, n / 2 - 1, 1.0)
        mult = (wp * dens * Th * P).sum() / I
        nu = np.prod([(2 * j - 1) / (n - 3 + 2 * j) for j in range(1, l // 2 + 1)]) if l else 1.0
        out.append((mult, (l * (l + n - 2) * nu) ** 2))
    print("(2) n=%2d  Theta multipliers / lambda^2 nu^2: " % n + "  ".join("%.6g/%.6g" % o for o in out))
