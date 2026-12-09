"""R5: optimise odd symmetric test functions on {-1,1}^n (n odd) with a saturated profile.

k = #{i : x_i = +1},  m = (n-1)/2.  F(k) = -F(n-k).  Free values F(m+1..m+K) = h_1..h_K,
F(k) = 1 for k > m+K.  Floating point only (exploration); output F is rounded to rationals with
denominator D and saved for r5_certify.py.
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln


def logw(n, ks):
    return gammaln(n + 1) - gammaln(ks + 1) - gammaln(n - ks + 1) - n * np.log(2.0)


def build(h, n, K):
    m = (n - 1) // 2
    ks = np.arange(m + 1, m + K + 2)  # levels m+1 .. m+K+1 (last one has F=1)
    F = np.concatenate([h, [1.0]])
    return m, ks, F


def parts(h, n, K, p):
    """returns (E|grad f|^p, E|f|^p) using symmetry: sum over k>m doubled."""
    m, ks, F = build(h, n, K)
    w = np.exp(logw(n, ks))
    Fm = np.concatenate([[-h[0]], F[:-1]])        # F(k-1) ; F(m) = -F(m+1)
    Fp = np.concatenate([F[1:], [1.0]])            # F(k+1)
    G = ks * ((F - Fm) / 2) ** 2 + (n - ks) * ((F - Fp) / 2) ** 2
    num = 2 * np.sum(w * G ** (p / 2))
    # E|f|^p: window levels plus saturated tail (|F|=1) beyond m+K+1 ; note last window level has F=1
    wsum_win = 2 * np.sum(w)
    den = 2 * np.sum(w * np.abs(F) ** p) + (1.0 - wsum_win)
    return num, den


def R(h, n, K, p):
    a, b = parts(h, n, K, p)
    return a / b


def optimise(n, K, p, h0=None):
    if h0 is None:
        t = (2 * np.arange(1, K + 1) - 1) / np.sqrt(n)
        h0 = np.minimum(1.0, 0.45 + 0.6 * t)
    f = lambda h: np.log(R(h, n, K, p))
    bounds = [(1e-6, 1.0)] * K
    res = minimize(f, h0, method="L-BFGS-B", bounds=bounds,
                   options={"maxiter": 50000, "maxfun": 10 ** 7, "ftol": 1e-15, "gtol": 1e-12})
    return np.exp(res.fun), res.x


if __name__ == "__main__":
    n = int(sys.argv[1])
    T = float(sys.argv[2])          # saturation point in t=(2k-n)/sqrt(n)
    ps = [float(a) for a in sys.argv[3:]]
    K = int(np.ceil(T * np.sqrt(n) / 2))
    h = None
    for p in ps:
        r, h = optimise(n, K, p, h)
        print(f"n={n} K={K} p={p:.5f} R_p ~ {r:.7f}", flush=True)
    np.savetxt(f"/tmp/blindA_n205/h_n{n}_K{K}_p{ps[-1]:.5f}.txt", h)
