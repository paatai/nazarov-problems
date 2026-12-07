"""Evidence only (not used in any proof).

Expected number of collisions E[L_T] = sum_{s=1}^{T} P(gamma_{n+s} = gamma'_{n+s}) of two independent walks in Z^3
that start at time n at independent uniform points of Lambda_n = {y : |y|_1 <= n, |y|_1 = n mod 2}, for
  * "plain": simple random walks (the variance proxy behind exponent d), and
  * "drift": the walks of Section 5: step law (1 +- d v_s w_i)/(2d) on +-e_i, direction w uniform in the
    Euclidean unit ball (independently for the two walks), speed profile v_s = vbar (1 + s/s_*)^(-d/(d+2)),
    s_* = n/vbar.
Collisions are counted for 1 <= s <= T = K s_*.  Only the difference walk X_s = S_s - S'_s is simulated; the
initial offset y - y' is integrated out exactly: E[L_T] = sum_s E[mu(-X_s)], mu = law of y - y' (computed by FFT).
Lemma 5.3 gives E[L] = O(n^(1-d)/vbar) for the drifted walks; for simple random walks E[L] is O(n^(2-d)) (Remark 5.8).

Run: python3 collisions.py > collisions_out.txt   (single-threaded; about one minute)
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math
import sys

import numpy as np

D = 3


def offset_law(n):
    """mu(w) = P(y - y' = w) for y, y' i.i.d. uniform on Lambda_n; array indexed by w + 2n."""
    r = np.arange(-n, n + 1)
    g = np.meshgrid(r, r, r, indexing="ij")
    l1 = np.abs(g[0]) + np.abs(g[1]) + np.abs(g[2])
    ind = ((l1 <= n) & ((l1 - n) % 2 == 0)).astype(float)
    size = 4 * n + 1
    ax = tuple(range(D))
    f1 = np.fft.rfftn(ind, s=(size,) * D, axes=ax)
    f2 = np.fft.rfftn(ind[::-1, ::-1, ::-1], s=(size,) * D, axes=ax)
    corr = np.clip(np.round(np.fft.irfftn(f1 * f2, s=(size,) * D, axes=ax)), 0, None)
    return corr / ind.sum() ** 2


def sample_ball(m, rng):
    x = rng.standard_normal((m, D))
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    return x * rng.random((m, 1)) ** (1.0 / D)


def steps(m, omega, v, rng):
    i = rng.integers(0, D, size=m)
    if omega is None:
        p_plus = np.full(m, 0.5)
    else:
        p_plus = 0.5 * (1.0 + D * v * omega[np.arange(m), i])
    sign = np.where(rng.random(m) < p_plus, 1, -1)
    st = np.zeros((m, D), dtype=np.int64)
    st[np.arange(m), i] = sign
    return st


def expected_collisions(n, m, vbar, K, drift, rng):
    mu = offset_law(n)
    c = 2 * n
    s_star = n / vbar
    T = int(K * s_star)
    om = sample_ball(m, rng) if drift else None
    omp = sample_ball(m, rng) if drift else None
    X = np.zeros((m, D), dtype=np.int64)
    acc = np.zeros(m)
    for s in range(1, T + 1):
        v = vbar * (1.0 + s / s_star) ** (-D / (D + 2.0))
        X += steps(m, om, v, rng) - steps(m, omp, v, rng)
        w = -X
        ok = np.all(np.abs(w) <= c, axis=1)
        if ok.any():
            ww = w[ok] + c
            acc[ok] += mu[ww[:, 0], ww[:, 1], ww[:, 2]]
    return T, acc.mean(), acc.std() / math.sqrt(m)


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    ns = [8, 16, 32, 64]
    vbar, K = 1.0 / 6.0, 20.0
    rng = np.random.default_rng(20261207)
    print("# d=%d vbar=%.4f K=%.0f pairs=%d seed=20261207" % (D, vbar, K, m))
    print("# n      T  mode   E[L_T]      s.e.       E[L_T]*n   E[L_T]*n^2*vbar")
    for drift in (False, True):
        for n in ns:
            T, el, se = expected_collisions(n, m, vbar, K, drift, rng)
            print("%3d %6d  %-5s  %.4e  %.2e  %.4f     %.4f" % (
                n, T, "drift" if drift else "plain", el, se, el * n, el * n * n * vbar), flush=True)


if __name__ == "__main__":
    main()
