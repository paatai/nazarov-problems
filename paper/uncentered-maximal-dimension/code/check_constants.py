"""Hostile audit: independent recomputation of the explicit constants in constructor_A.md.

(a) kappa_n(lambda) of Prop. 7.3 (max over v of h(v) = v^{n-2}(n-(n-2)(v-lambda)^2)/2 on [lambda, 1+lambda], and n/2 lambda^{n-2})
    and its expansion 1 + (n-2) lambda + c2 lambda^2, c2 = (n-2)(n^2-3n+1)/(2n) (derived by the auditor);
    brute-force check of the pointwise bound <f>_{B(c,r)} <= kappa f(x) for n = 3 by Monte Carlo over balls with |x-c| <= lambda r.
(b) phi(c) of Sec. 4.4 and the threshold rho* = 1/(1+min phi).
(c) C(p) = int_0^1 p t^{p-1} / Phi^{-1}((1+t)/2) dt of Sec. 5.2.
(d) rho(g) = sup_s ||m_s g||_p^p / ||g||_p^p for g = 1_[0,1] (exact (p+3)/(p+1)), Gaussian, exp(-|y|) (Sec. 4.3/6.3).
(e) The reverse-Hardy identity of Prop. 4.1 on g = 1_[0,1] (equality case) and g = exp(-v).
Output: check_constants.txt (stdout), check_constants.json.
"""
import json, math
import numpy as np
from scipy import integrate, optimize, special, stats

out = {}

# (a)
def kappa(n, lam):
    h = lambda v: 0.5 * v ** (n - 2) * (n - (n - 2) * (v - lam) ** 2)
    r = optimize.minimize_scalar(lambda v: -h(v), bounds=(lam, 1 + lam), method="bounded", options={"xatol": 1e-13})
    vals = [-r.fun, h(lam), h(1 + lam), 0.5 * n * lam ** (n - 2)]
    return max(vals), r.x

ka = {}
for n in (3, 5, 10):
    for lam in (0.01, 0.1, 0.3):
        k, v = kappa(n, lam)
        ka[f"n={n},lam={lam}"] = {"kappa": round(k, 5), "(1+lam)^n": round((1 + lam) ** n, 5), "argmax_v": round(v, 5)}
out["kappa_table"] = ka
exp = {}
for n in (3, 5, 10, 20):
    lam = 1e-4
    k, v = kappa(n, lam)
    c1 = (k - 1) / lam
    k2, _ = kappa(n, 2 * lam)
    c2_num = (k2 - 1 - 2 * lam * (n - 2)) / (4 * lam ** 2)
    exp[f"n={n}"] = {"(kappa-1)/lam": round(c1, 4), "n-2": n - 2, "c2_numeric": round(c2_num, 3),
                     "c2_formula": round((n - 2) * (n * n - 3 * n + 1) / (2 * n), 3),
                     "argmax_v_minus_1_over_lam": round((v - 1) / lam, 4), "(n-1)/n": round((n - 1) / n, 4)}
out["kappa_expansion"] = exp

# brute-force Monte Carlo check of <f>_B <= kappa f(x), n = 3, f = min(1, |x|^{-1})
rng = np.random.default_rng(0)
def ball_avg_f(c, r, m=200000):
    w = rng.normal(size=(m, 3)); w /= np.linalg.norm(w, axis=1, keepdims=True)
    w *= rng.random((m, 1)) ** (1 / 3)
    y = c + r * w
    return np.minimum(1.0, 1.0 / np.linalg.norm(y, axis=1)).mean()
worst = {}
for lam in (0.1, 0.3):
    kap, _ = kappa(3, lam)
    best = 0.0
    for trial in range(300):
        X = rng.uniform(0.2, 6.0)
        x = np.array([X, 0, 0])
        r = math.exp(rng.uniform(math.log(0.05), math.log(8.0)))
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        c = x + lam * r * rng.random() ** (1 / 3) * d
        ratio = ball_avg_f(c, r, 40000) / min(1.0, 1.0 / X)
        best = max(best, ratio)
    worst[f"lam={lam}"] = {"max_sampled_ratio": round(best, 4), "kappa_3": round(kap, 4)}
out["kappa_mc_n3"] = worst

# (b)
def phi(c):
    I = integrate.quad(lambda a: (2 * a * a - 4 * a * c + c * c) * math.exp(-a), 0, c)[0]
    return -0.5 * c * math.exp(-c) + I / (2 * c)
r = optimize.minimize_scalar(phi, bounds=(0.1, 5), method="bounded", options={"xatol": 1e-12})
# Monte Carlo of phi via sampling A~Exp(1), U~U[0,1]
A = rng.exponential(size=2_000_000); Uu = rng.random(2_000_000)
c0 = r.x
out["crosspolytope"] = {"argmin_c": round(r.x, 5), "min_phi": round(r.fun, 6), "rho_star": round(1 / (1 + r.fun), 5),
                        "phi_MC_at_argmin": round(float(np.mean(np.abs(A - c0 * Uu)) - np.mean(A)), 4)}

# (c)
def Cp(p):
    f = lambda t: p * t ** (p - 1) / stats.norm.ppf((1 + t) / 2)
    return integrate.quad(f, 0, 1, limit=400)[0]
out["slab_C(p)"] = {str(p): round(Cp(p), 5) for p in (1.5, 2.0, 4.0)}

# (d)
def rho_num(g, p, L=40.0, h=2e-3, smax=12.0):
    y = np.arange(-L, L, h)
    gv = g(y)
    G = np.concatenate([[0], np.cumsum(gv) * h])
    norm = (gv ** p).sum() * h
    best = 0
    for s in np.exp(np.linspace(math.log(0.05), math.log(smax), 120)):
        k = max(1, int(round(s / h)))
        avg = (G[k:] - G[:-k]) / (k * h)          # average over [y_i, y_i + s], i = 0..len-k
        # m_s g(y) = max over windows containing y = sliding max of avg over windows starting in [y-s, y]
        from scipy.ndimage import maximum_filter1d
        A_ = np.full(len(y), 0.0); A_[:len(avg)] = avg
        ms = maximum_filter1d(A_, size=k + 1, origin=k // 2)
        best = max(best, (ms ** p).sum() * h / norm)
    return best
rho = {}
for p in (1.5, 2.0, 4.0):
    rho[str(p)] = {"indicator_exact": round((p + 3) / (p + 1), 4),
                   "indicator_num": round(rho_num(lambda y: ((y >= 0) & (y <= 1)).astype(float), p), 4),
                   "gaussian": round(rho_num(lambda y: np.exp(-y * y / 2), p), 4),
                   "laplace": round(rho_num(lambda y: np.exp(-np.abs(y)), p), 4)}
out["rho_products"] = rho

# (e) reverse Hardy
def rev_hardy(g, Hg, p):
    a = integrate.quad(lambda v: Hg(v) ** p, 0, np.inf, limit=400)[0]
    b = integrate.quad(lambda v: g(v) ** p, 0, np.inf, limit=400)[0]
    return a / b
rh = {}
for p in (1.5, 2.0, 4.0):
    rh[str(p)] = {"p/(p-1)": round(p / (p - 1), 5),
                  "indicator": round(rev_hardy(lambda v: 1.0 if v <= 1 else 0.0, lambda v: 1.0 if v <= 1 else 1 / v, p), 5),
                  "exp(-v)": round(rev_hardy(lambda v: math.exp(-v), lambda v: (1 - math.exp(-v)) / v if v > 0 else 1.0, p), 5)}
out["reverse_hardy"] = rh

print(json.dumps(out, indent=1))
json.dump(out, open("check_constants.json", "w"), indent=1)
