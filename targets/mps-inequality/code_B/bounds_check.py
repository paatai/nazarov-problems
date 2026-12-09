"""Checks of the elementary bounds in constructor_B.md and of the 'arbitrary 1-separated' claims of Theorems B, C.
(a) Theorem B(c): S(a, eps) = sum_i J(a-i, eps^2 2^{-floor log2 i}) / i  <=  1/eps^2 + 2 log(1/eps) + 2.47.
(b) Theorem C(c): (1/pi) sum_{s>=1} 1/(a+s) sum_{k<a} 1/(s+k)  <=  (1/pi)(H_a/a + pi^2/6) <= 0.842.
(c) Leakage of T^A into random 1-separated reals above M, and of T^B into random 1-separated reals below the B block.
Usage: nice -n 10 python bounds_check.py   (writes bounds_check.txt)
"""
import numpy as np
from scipy.integrate import quad
from dual_check import mps_dual, coeffs_of, NG

out = open("bounds_check.txt", "w")


def log(s):
    print(s); out.write(s + "\n"); out.flush()


def J(K, d):
    return quad(lambda x: (1 - x) ** K / (x + d), 0, 1, limit=200, points=[min(1.0, 1.0 / (K + 1))])[0]


log("(a) J-sum of Theorem B(c) vs bound")
for eps in (0.05, 0.12, 0.25, 0.5):
    for a in (1, 2, 5, 10, 100, 1000, 5000):
        S = sum(J(a - i, eps ** 2 * 2.0 ** (-np.floor(np.log2(i)))) / i for i in range(1, a + 1))
        bnd = 1 / eps ** 2 + 2 * np.log(1 / eps) + 2.47
        log(f"  eps={eps:.2f} a={a:5d}: S={S:9.4f}  bound={bnd:9.4f}  ok={S <= bnd}")

log("(b) Hilbert sum of Theorem C(c)")
for a in (1, 2, 10, 100, 1000, 10000):
    s = np.arange(1, 4_000_001, dtype=float)
    # inner sum_{k=0}^{a-1} 1/(s+k) = psi(s+a) - psi(s)
    from scipy.special import digamma
    inner = digamma(s + a) - digamma(s)
    tot = np.sum(inner / (a + s)) / np.pi
    tail = a * np.log(1 + a / s[-1]) / s[-1] / np.pi  # crude tail bound beyond s_max
    Ha = np.sum(1.0 / np.arange(1, a + 1))
    log(f"  a={a:6d}: sum={tot:.5f} (+tail<={tail:.1e})  bound={(Ha / a + np.pi ** 2 / 6) / np.pi:.5f}")

log("(c) leakage into arbitrary 1-separated reals (eta=0.03, eps=0.25)")
rng = np.random.default_rng(3)
eta, eps = 0.03, 0.25


def pair(Tc, mus):
    """int_I e_mu T = sum_k Tc(k) sinc(mu + k), k in [-NG/2, NG/2)."""
    K = NG // 2
    ks = np.arange(-K, K)
    c = Tc[ks % NG]
    keep = np.abs(c) > 1e-13
    ks, c = ks[keep], c[keep]
    return np.array([np.sum(c * np.sinc(mu + ks)) for mu in mus])


for M, nmu in ((64, 400), (512, 600)):
    A = np.arange(1, M + 1)
    u = np.exp(2j * np.pi * rng.random(M))
    TA = mps_dual(A, A.astype(float), u, eta, eps)
    TAc = coeffs_of(TA)
    gaps = 1 + rng.exponential(0.6, size=nmu)
    mus = M + 1 + np.cumsum(np.r_[0.0, gaps[:-1]]) + rng.random() * 0.9
    X = pair(TAc, mus)
    log(f"  Thm B: M={M}, {nmu} random 1-sep reals above (span {mus[-1]-M:.0f}): sum|leak|={np.sum(np.abs(X)):.4f}")
for a_low, nB in ((100, 300), (400, 800)):
    gaps = 1 + rng.exponential(0.6, size=a_low)
    lam = -np.cumsum(gaps)[::-1]  # 1-separated reals, max = -gaps[0] <= -1
    B = np.arange(0, nB)  # theta + B with theta = 0.37, lowest element 0.37 >= max lam + 1
    theta = 0.37
    R = a_low + np.arange(1, nB + 1)
    u = np.exp(2j * np.pi * rng.random(nB))
    S = mps_dual(B, R.astype(float), u, eta, None)
    Sc = coeffs_of(S)
    Y = pair(Sc, lam - theta)
    log(f"  Thm C: |Lambda_1|={a_low} random 1-sep reals below, |B|={nB}: sum|leak|={np.sum(np.abs(Y)):.4f}"
        f"  (bound {0.842 + 23.31 * eta:.3f})")
out.close()
