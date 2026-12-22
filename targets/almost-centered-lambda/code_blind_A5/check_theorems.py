# Curated by Paata Ivanisvili
# Direct test of the three statements for radial f (evidence only). In t = log|y| the mean over B(d e_1, R|y|), d = max(1-lam R,0)|y|, is a convolution;
# M_lam is computed as the maximum over 90 radii R in [0.02, 60]. For radial non-increasing f this is M_lam f up to the grid; for other radial f it is a
# lower bound of M_lam f, so g is replaced by something smaller, which makes the tests harder.
import numpy as np
from scipy.special import betainc
from scipy.signal import fftconvolve
h = 0.02
t = h * np.arange(-700, 1100)
off = h * np.arange(-900, 901)                       # w = t - t'
def frac(n, s, d, r):                                # part of the sphere |z| = s inside B(d e_1, r)
    if d == 0: return (s < r).astype(float)
    c = np.clip((s * s + d * d - r * r) / (2 * s * d), -1, 1)
    half = 0.5 * betainc((n - 1) / 2, 0.5, 1 - c * c)
    return np.where(c >= 0, half, 1 - half)
def kernels(n, lam):
    g = n - 2; ks = []
    for R in np.exp(np.linspace(np.log(0.02), np.log(60), 90)):
        d = max(1 - lam * R, 0.0)
        fine = 9; k = np.zeros(len(off))
        for j in range(fine):                        # average over the cell
            s = np.exp(-(off + h * ((j + 0.5) / fine - 0.5)))
            k += frac(n, s, d, R) * s ** (n - g) / fine
        k *= n * R ** (-n) * h                       # mean = n R^-n int m(s) s^(n-1) frac ds, m = s^-g u, |y| = 1
        if d > R:                                    # exact mass d^-g (harmonicity) removes the discretisation error of small balls
            k *= d ** (-g) / k.sum()
        ks.append(k)
    return ks
def maximal(u, ks):
    U = u.copy()
    for k in ks: U = np.maximum(U, fftconvolve(u, k, mode='same'))
    return U
def chi_inverse(n, lam, rho=0.2):
    g = n - 2; x, wx = np.polynomial.legendre.leggauss(120); dd = 0.5 * rho * (x + 1); th = 0.5 * np.pi * (x + 1)
    w = np.outer(wx * dd ** (n - 1), wx * np.sin(th) ** (n - 2)); w /= w.sum(); r = np.sqrt(1 + dd[:, None] ** 2 + 2 * dd[:, None] * np.cos(th))
    chi = lambda b: -np.log((w * r ** (b - g)).sum()) / (g - b)
    l = np.log(1 + lam * rho); lo, hi = 0.0, 0.25 * g
    if chi(hi) < l: return None
    for _ in range(60):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if chi(mid) < l else (lo, mid)
    return lo
rng = np.random.default_rng(3)
def monotone(n, kind):
    g = n - 2
    if kind == 0: L = rng.uniform(1, 9); return np.where(t < 0, np.exp(g * t), 1.0) * (t < L)                                # truncated extremal functions
    if kind == 1: e = rng.uniform(-0.3, 0.3); return np.where(t < 0, np.exp(g * t), np.exp(e * np.abs(t))) * (t < rng.uniform(1, 8))
    jumps = np.sort(rng.uniform(-6, 9, rng.integers(1, 12))); m = np.zeros_like(t); lev = np.sort(np.exp(-g * jumps * rng.uniform(0.6, 1.5)))[::-1]
    for a, l in zip(jumps[::-1], lev[::-1]): m[t < a] = l
    return np.exp(g * t) * m
for n in (3, 4, 6):
    g = n - 2; p = n / g
    out = []
    for lam in (0.02, 0.05, 0.2, 1.0):
        ks = kernels(n, lam); best = np.inf
        for trial in range(120):
            u = monotone(n, trial % 3)
            if (u ** p).sum() == 0: continue
            U = maximal(u, ks); best = min(best, ((U ** p).sum() - (u ** p).sum()) / (lam * (u ** p).sum()))
        out.append("lam=%g: %.2f" % (lam, best))
    print("n=%d, Theorem 3: smallest (||M f||^p-||f||^p)/(lam ||f||^p) over 120 non-increasing f: %s" % (n, ", ".join(out)), flush=True)
    for lam in (0.0, 0.001, 0.003):
        beta = chi_inverse(n, lam)
        if beta is None: continue
        ks = kernels(n, lam); worst = np.zeros(3); worst2 = 0
        for trial in range(60):
            u = np.zeros_like(t)
            for _ in range(rng.integers(1, 6)):
                a, l = rng.uniform(-6, 8), rng.exponential(3); sel = (t > a) & (t < a + min(l, 9 - a)); u[sel] += rng.exponential() * np.exp(rng.uniform(-3, 3) * (t[sel] - a) / max(l, 1))
            if u.max() == 0: continue
            v = maximal(u, ks) - u; one = int(round(1 / h)); cu = np.concatenate([[0], np.cumsum(u) * h]); B = cu[one:] - cu[:-one]          # B[i] = int_{t_i}^{t_i+1} u
            for i in range(0, len(B) - 3 * one, 25):
                if B[i] <= 1e-12: continue
                T = np.arange(i + 2 * one, len(t) - 1, 25)                                                                                  # index of log R
                W = np.cumsum(v[i:] * np.exp(-beta * (t[i:] - t[i]))) * h                                                                           # summed from t_i on (no cancellation)
                rhs = np.exp(-beta * (t[T] - t[i])) * B[T - one] + W[T - i - 1]
                dist = t[T] - t[i]; ra = B[i] / rhs
                for c_, (lo_, hi_) in enumerate(((2, 5), (5, 10), (10, 99))):
                    m_ = (dist >= lo_ - 1e-9) & (dist < hi_)
                    if m_.any(): worst[c_] = max(worst[c_], ra[m_].max())
            if lam == 0: worst2 = max(worst2, B.max() ** p / (((u + v) ** p).sum() - (u ** p).sum()) / h)
        print("n=%d, Theorem 1: lam=%g, beta=%.4f: largest b(0,er)/(right side with C=1) for log(R/r) in [2,5), [5,10), [10,..): %.2f, %.2f, %.2f%s" % (
            n, lam, beta, worst[0], worst[1], worst[2], "; Corollary 2: largest sup b(0,.)^p / D = %.2f" % worst2 if lam == 0 else ""), flush=True)
