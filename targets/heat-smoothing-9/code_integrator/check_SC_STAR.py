# Curated by Paata Ivanisvili
# N213, texts SC and STAR: independent check by the integrator (no proof uses it). Notation: R = |f|^{p/2-1} f, k = <NR,R>/|R|_2^2, E_j = mean over x_j, D_j = 1-E_j, (AV): sum_j |E_j f|^p <= (n-c d)|f|^p on T_d.
# (1) hostile audit 3.6: fourth derivative of |x|^p along a line (symbolic) and G_p(u,v) <= (p/8) <u*-v*,u-v> for p >= 3 (random vectors); (2) audit 3.5: E_A |E_A f|_p^p <= exp(-d s^2/3) |f|_p^p (maximised over T_d);
# (3) audit 3.4: rho(p,q) > 1; (4) (AV) with c = 1 for homogeneous f, and its dual form sum_j |D_j g|_p^p <= deg(g) |g|_p^p for all g (maximised: only evidence, open); (5) SC, Corollary 3: smallest k/min(p,d) found; (6) blind reader, Lemmas 1 and 2 of S2.
import numpy as np, sympy as sp, itertools
from scipy.optimize import minimize
rng = np.random.default_rng(4)
t, m, b = sp.symbols('t m b', positive=True); F = (t**2 + 1)**m; d4 = sp.simplify(sp.diff(F, t, 4) / (4 * m * (m - 1) * (1 + t**2)**(m - 4)) - (3 + (12 * m - 18) * t**2 + (2 * m - 1) * (2 * m - 3) * t**4)); print("(1) fourth derivative formula, difference:", d4)
w = 9.
for _ in range(200000):
    p = 3 + rng.exponential() * 5; k = rng.integers(1, 4); u = rng.normal(size=k); v = rng.normal(size=k) * rng.choice([.05, 1, 1]) + rng.choice([0, 1]) * u; nu, nv = np.linalg.norm(u), np.linalg.norm(v)
    G = (nu**p + nv**p) / 2 - np.linalg.norm((u + v) / 2)**p; H = (p / 8) * ((nu**(p - 2) * u - nv**(p - 2) * v) * (u - v)).sum()
    if H > 1e-9: w = min(w, H / G if G > 0 else 9.)
print("    p >= 3: smallest value of (p/8)<u*-v*,u-v>/G_p(u,v):", round(w, 6), "(>= 1)")
def walsh(n):
    X = np.array([[1 - 2 * ((k >> i) & 1) for i in range(n)] for k in range(2**n)]); W = np.array([X[:, [i for i in range(n) if (S >> i) & 1]].prod(1) for S in range(2**n)], float); return W, np.array([bin(S).count('1') for S in range(2**n)])
C = {n: walsh(n) for n in range(2, 6)}
def EA(c, A): return np.where([(S & A) == 0 for S in range(c.size)], c, 0.)
def maxi(fun, dim, starts):                                # maximise fun over R^dim \ 0
    best = -9.
    for _ in range(starts): r = minimize(lambda z: -fun(z), rng.normal(size=dim) * rng.choice([1, 1, 3], size=dim), method="L-BFGS-B", options=dict(maxiter=200)); best = max(best, -r.fun)
    return best
worst = -9.
for n in (3, 4):
    W, lev = C[n]; masks = [np.array([(S & A) == 0 for S in range(2**n)]) for A in range(2**n)]; sz = [bin(A).count('1') for A in range(2**n)]
    for d in range(1, n + 1):
        idx = np.where(lev >= d)[0]
        for p in (2., 3., 6., 20.):
            for s in (.1, .4, .8):
                def q(z):
                    c = np.zeros(2**n); c[idx] = z; f = c @ W; mx = abs(f).max(); return sum(s**sz[A] * (1 - s)**(n - sz[A]) * (abs((c * masks[A]) @ W / mx)**p).mean() for A in range(2**n)) / (abs(f / mx)**p).mean()
                worst = max(worst, np.log(maxi(q, idx.size, 3)) + d * s * s / 3)
print("(2) largest value of log(E_A|E_A f|^p/|f|^p) + d s^2/3 found:", round(float(worst), 5), "(<= 0)")
def rho(p, q):
    g = np.array([3**-.5, 3**.5]); P = np.array([.75, .25]); N = lambda r: g.max() if r == np.inf else (P @ g**r)**(1 / r); th = (1 / 2 - 1 / p) / (1 / 2 - (0 if q == np.inf else 1 / q)); return N(2)**(1 - th) * N(q)**th / N(p)
print("(3) rho(2.5,4), rho(4,oo), rho(3,6), rho(10,oo) =", [round(float(rho(*a)), 4) for a in ((2.5, 4), (4, np.inf), (3, 6), (10, np.inf))], "(> 1)")
hom = dual = -9.; kmin = 9.
for n in (3, 4, 5):
    W, lev = C[n]; Dm = [np.array([(S >> j) & 1 for S in range(2**n)], float) for j in range(n)]
    for d in range(1, n + 1):
        for p in (2.5, 4., 10.):
            for kind, idx in (("hom", np.where(lev == d)[0]), ("dual", np.where(lev <= d)[0]), ("k", np.where(lev >= d)[0])):
                def q(z):
                    c = np.zeros(2**n); c[idx] = z; f = c @ W; f = f / abs(f).max(); c = c / abs(c @ W).max(); fp = (abs(f)**p).mean()
                    if kind == "hom": return sum((abs((c * (1 - D)) @ W)**p).mean() for D in Dm) / fp - (n - d)
                    if kind == "dual": return sum((abs((c * D) @ W)**p).mean() for D in Dm) / fp - d
                    R = np.sign(f) * abs(f)**(p / 2); r = W @ R / 2**n; return -(lev * r**2).sum() / (r**2).sum() / min(p, d)
                v = maxi(q, idx.size, 4)
                if kind == "hom": hom = max(hom, v)
                elif kind == "dual": dual = max(dual, v)
                else: kmin = min(kmin, -v)
print("(4) homogeneous f of degree d: largest value of sum|E_j f|^p/|f|^p - (n-d):", f"{hom:.1e}", "  dual form, all g of degree <= k, largest value of sum|D_j g|^p/|g|^p - k:", f"{dual:.1e}")
print("(5) smallest k_p(f)/min(p,d) found, n <= 5:", round(float(kmin), 4))
lo = 9.; up = -9.
for _ in range(3000):
    n = int(rng.integers(3, 6)); W, lev = C[n]; d = int(rng.integers(1, n + 1)); c = np.where(lev >= d, rng.normal(size=2**n) * np.exp(rng.normal(size=2**n)), 0.); p = 2 + rng.exponential() * 6; f = c @ W; f /= (abs(f)**p).mean()**(1 / p)
    R = np.sign(f) * abs(f)**(p / 2); rh = W @ R / 2**n; k = (lev * rh**2).sum(); u = abs(f)**(p / 2); v = np.sign(f) * abs(f)**(p / 2 - 1); P = lambda g, s: ((W @ g / 2**n) * np.exp(-s * lev)) @ W
    s = rng.random() / (200 * k); lo = min(lo, (f * P(u, s) * P(v, s)).mean()); s = rng.exponential(); up = max(up, abs((f * P(u, s) * P(v, s)).mean()) / (2 * abs(f).max() * np.exp(-s * d / 2) * np.sqrt((u**2).mean() * (v**2).mean())))
print("(6) blind reader, S2: smallest E f P_t r P_t v for kt <= 1/200:", round(float(lo), 4), "(>= 1/8);  largest quotient in Lemma 1:", round(float(up), 4), "(<= 1)")
