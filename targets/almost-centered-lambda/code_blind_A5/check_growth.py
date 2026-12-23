# Curated by Paata Ivanisvili
# Theorem 1, dependence of the ratio  b(0,er) / (right side with C = 1)  on R/r, up to log(R/r) = 150 (evidence only). For each n and lam: 60 radial f, half of them
# long power pieces u = e^{e t} with e near [0, beta], the critical range for the exponent beta. M_lam as in check_theorems.py (a lower bound of the true M_lam f, so g is
# made smaller and the test harder). "proof" is the constant e^{2 beta}/c_1, c_1 = (1-kappa_beta)e^{-theta}, that Section 3 gives for this beta. Last column: the
# limit R/r -> infinity for u = e^{e t}, computed from Lemma 1 alone: (beta-e)(e^e-1)/(e (exp((g-e)l - Lambda(e)) - 1)), maximised over 0 <= e < beta.
import numpy as np
from scipy.special import betainc
from scipy.signal import fftconvolve
h = 0.02; one = 50
t = h * np.arange(-700, 8000)
off = h * np.arange(-900, 901)
def frac(n, s, d, r):
    if d == 0: return (s < r).astype(float)
    c = np.clip((s * s + d * d - r * r) / (2 * s * d), -1, 1); half = 0.5 * betainc((n - 1) / 2, 0.5, 1 - c * c)
    return np.where(c >= 0, half, 1 - half)
def kernels(n, lam):
    g = n - 2; ks = []
    for R in np.exp(np.linspace(np.log(0.02), np.log(60), 90)):
        d = max(1 - lam * R, 0.0); k = np.zeros(len(off))
        for j in range(9):
            s = np.exp(-(off + h * ((j + 0.5) / 9 - 0.5))); k += frac(n, s, d, R) * s ** (n - g) / 9
        k *= n * R ** (-n) * h
        if d > R: k *= d ** (-g) / k.sum()
        ks.append(k)
    return ks
def maximal(u, ks):
    U = u.copy()
    for k in ks: U = np.maximum(U, fftconvolve(u, k, mode='same'))
    return U
def exponent(n, lam, rho=0.2):
    g = n - 2; x, wx = np.polynomial.legendre.leggauss(120); dd = 0.5 * rho * (x + 1); th = 0.5 * np.pi * (x + 1)
    w = np.outer(wx * dd ** (n - 1), wx * np.sin(th) ** (n - 2)); w /= w.sum(); r = np.sqrt(1 + dd[:, None] ** 2 + 2 * dd[:, None] * np.cos(th))
    Lam = lambda b: -np.log((w * r ** (b - g)).sum()); chi = lambda b: Lam(b) / (g - b)
    l = np.log(1 + lam * rho); lo, hi = 0.0, 0.25 * g
    for _ in range(60):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if chi(mid) < l else (lo, mid)
    beta, theta = lo, g / 4; kap = np.exp((g - beta - theta) * (chi(beta) - chi(beta + theta)))
    lim = max((beta - e) * ((np.exp(e) - 1) / e if e else 1) / (np.exp((g - e) * l - Lam(e)) - 1) for e in np.linspace(0, 0.999 * beta, 200)) if lam else np.nan
    return beta, np.exp(2 * beta) / ((1 - kap) * np.exp(-theta)), lim
edges = [(2, 5), (5, 10), (10, 20), (20, 40), (40, 80), (80, 150)]
for n in (3, 4, 6):
    for lam in (0.0, 0.001, 0.003):
        beta, proof, lim = exponent(n, lam); ks = kernels(n, lam); rng = np.random.default_rng(8); worst = np.zeros(len(edges))
        for trial in range(60):
            u = np.zeros_like(t)
            if trial % 2 == 0:
                a = rng.uniform(-6, 2); e = rng.uniform(-0.02, 1.3 * beta + 0.02); sel = (t > a) & (t < a + rng.uniform(20, 156 - a)); u[sel] = np.exp(e * (t[sel] - a))
            else:
                for _ in range(rng.integers(1, 7)):
                    a, l = rng.uniform(-6, 120), rng.exponential(20); sel = (t > a) & (t < min(a + l, 156)); u[sel] += rng.exponential() * np.exp(rng.uniform(-3, 3) * (t[sel] - a) / max(l, 1))
            if u.max() == 0: continue
            v = np.maximum(maximal(u, ks) - u, 0); cu = np.concatenate([[0], np.cumsum(u) * h]); B = cu[one:] - cu[:-one]
            for i in range(0, len(B) - 3 * one, 25):
                if B[i] <= 1e-9 * u.max(): continue
                T = np.arange(i + 2 * one, len(t) - 1, 25); dist = t[T] - t[i]
                W = np.cumsum(v[i:] * np.exp(-beta * (t[i:] - t[i]))) * h          # summed from t_i on: a difference of global cumulative sums loses all digits for large t
                ra = B[i] / (np.exp(-beta * dist) * B[T - one] + W[T - i - 1])
                for c_, (lo_, hi_) in enumerate(edges):
                    m_ = (dist >= lo_ - 1e-9) & (dist < hi_)
                    if m_.any(): worst[c_] = max(worst[c_], ra[m_].max())
        print("n=%d lam=%g beta=%.4f: largest ratio for log(R/r) in %s: %s; proof: %.0f; limit for powers (Lemma 1): %.1f" % (
            n, lam, beta, " ".join("[%d,%d)" % e_ for e_ in edges), " ".join("%.2f" % w_ for w_ in worst), proof, lim), flush=True)
