# Curated by Paata Ivanisvili
"""Numerical test of the hypothesis (1D_p) for p = 4 and p = 6 (evidence only; the hypothesis is not claimed by anybody).
Compares R^1 with R^2 and R^3: (a) t -> 0: inf E|f|^{p-2} f Lf / E|f|^p over P_[d,D];  (b) sup ||S_t f||_p/||f||_p for some t > 0.
The integrands are polynomials, and Gauss-Hermite quadrature with enough nodes is exact for them. Local optimization from random starts and from
one-dimensional functions with random perturbation, so a value in R^m that is better than the one in R^1 would be a certificate, the converse is not."""
import numpy as np, itertools, sys
from math import sqrt
from scipy.optimize import minimize
rng = np.random.default_rng(11)

def setup(m, d, D, p):
    q = p * D // 2 + 1
    x, w = np.polynomial.hermite_e.hermegauss(q); w = w / w.sum()
    H = [np.ones_like(x), x]
    for n in range(1, D): H.append((x * H[n] - sqrt(n) * H[n - 1]) / sqrt(n + 1))
    al = [a for a in itertools.product(range(D + 1), repeat=m) if d <= sum(a) <= D]
    B = []
    for a in al:
        v = H[a[0]]
        for i in range(1, m): v = np.multiply.outer(v, H[a[i]])
        B.append(np.asarray(v).ravel())
    W = w
    for i in range(1, m): W = np.multiply.outer(W, w)
    return np.array(B), W.ravel(), np.array([sum(a) for a in al], float)

def energy(c, B, W, lev, p):                 # quotient and gradient
    f = c @ B; g = (c * lev) @ B; f2 = f ** (p - 2) * W
    Nn = (f2 * f) @ g; De = (f2 * f) @ f
    dN = B @ ((p - 1) * f2 * g) + lev * (B @ (f2 * f)); dD = p * (B @ (f2 * f))
    return Nn / De, dN / De - Nn / De ** 2 * dD
def smooth(c, B, W, lev, p, t):              # -log(||S_t f||/||f||)
    r = np.exp(-lev * t); f = c @ B; g = (c * r) @ B
    A = (g ** p) @ W; Bb = (f ** p) @ W
    return -(np.log(A) - np.log(Bb)) / p, -((r * (B @ (g ** (p - 1) * W))) / A - (B @ (f ** (p - 1) * W)) / Bb)

def best(fun, n, starts, warm=()):
    b = (1e9, None)
    for s in range(starts + len(warm)):
        c0 = rng.normal(size=n) if s < starts else warm[s - starts]
        c0 = c0 / np.linalg.norm(c0)
        r = minimize(fun, c0, jac=True, method='L-BFGS-B', options={'maxiter': 600, 'maxfun': 900})
        if r.fun < b[0]: b = (r.fun, r.x / np.linalg.norm(r.x))
    return b

worst = 1e9
for p, m, Dmax, st in ((4, 2, 7, 14), (4, 3, 4, 10), (6, 2, 5, 10)):
    for D in range(2, Dmax + 1):
        for d in range(1, D):
            B1, W1, l1 = setup(1, d, D, p); Bm, Wm, lm = setup(m, d, D, p)
            al = [a for a in itertools.product(range(D + 1), repeat=m) if d <= sum(a) <= D]
            emb = lambda c: np.array([c[a[0] - d] if sum(a[1:]) == 0 else 0.0 for a in al])
            out = []
            for name, F in [('t->0', lambda c, B, W, l: energy(c, B, W, l, p))] + [(f't={t}', (lambda c, B, W, l, t=t: smooth(c, B, W, l, p, t))) for t in (0.2, 1.0)]:
                v1, c1 = best(lambda c: F(c, B1, W1, l1), len(l1), 25)
                warm = [emb(c1) + 0.05 * rng.normal(size=len(al)) for _ in range(3)]
                vm, cm = best(lambda c: F(c, Bm, Wm, lm), len(lm), st, warm)
                worst = min(worst, vm / v1); out.append(f'{name}: {v1:.6f} / {vm:.6f}')
            print(f'p={p} m={m} d={d} D={D}  R^1 / R^{m}   ' + '   '.join(out), flush=True)
print('smallest quotient (value in R^m)/(value in R^1); below 1 would contradict (1D_p):', worst)
