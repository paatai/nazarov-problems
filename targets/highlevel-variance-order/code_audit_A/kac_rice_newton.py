"""Hostile audit A: check of Lemma 3.2 (Kac-Rice with height and index) and of the crude inequality of Cor 4.2.

Field: random trigonometric sums approximating the Bargmann-Fock field K(x) = exp(-|x|^2/2) (sigma = 1, Lambda = I).
All critical points in the box [0, S]^d are located by Newton's method from a fine grid of starting points; index and
height are computed from the exact Hessian and value.  The empirical density of index-k critical points with height
in I is compared with int_I p_k(u) du, p_k(u) = (2 pi)^(-d/2) phi(u) E[|det(Z - uI)| 1{ind = k}].
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B kac_rice_newton.py
"""

import math
import time

import numpy as np


def derivs(x, om, ph, amp):
    arg = x @ om.T + ph
    c, s = np.cos(arg), np.sin(arg)
    f = amp * c.sum(axis=1)
    g = -amp * (s @ om)
    h = -amp * np.einsum("ij,ja,jb->iab", c, om, om, optimize=True)
    return f, g, h


def critical_points(d, S, step, om, ph, amp):
    ax = np.arange(-0.3, S + 0.3, step)
    x = np.stack(np.meshgrid(*[ax] * d, indexing="ij"), axis=-1).reshape(-1, d)
    for _ in range(40):
        _, g, h = derivs(x, om, ph, amp)
        det = np.linalg.det(h)
        ok = np.abs(det) > 1e-9
        x, g, h = x[ok], g[ok], h[ok]
        dx = -np.linalg.solve(h, g[..., None])[..., 0]
        n = np.linalg.norm(dx, axis=1, keepdims=True)
        x = x + dx * np.minimum(1.0, 0.3 / np.maximum(n, 1e-300))
        keep = np.all((x > -1.5) & (x < S + 1.5), axis=1)
        x = x[keep]
    f, g, h = derivs(x, om, ph, amp)
    ok = (np.linalg.norm(g, axis=1) < 1e-8) & np.all((x >= 0) & (x < S), axis=1)
    x, f, h = x[ok], f[ok], h[ok]
    _, idx = np.unique(np.round(x, 4), axis=0, return_index=True)
    x, f, h = x[idx], f[idx], h[idx]
    # merge duplicates split by rounding
    order = np.lexsort(x.T)
    x, f, h = x[order], f[order], h[order]
    keep = np.ones(len(x), bool)
    for i in range(len(x)):
        if keep[i]:
            d2 = np.sum((x[i + 1:] - x[i]) ** 2, axis=1)
            keep[i + 1:][d2 < 1e-6] = False
    return f[keep], np.count_nonzero(np.linalg.eigvalsh(h[keep]) < 0, axis=1)


def run(d, S, step, samples, rng, nwaves=400):
    edges = np.array([-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0])
    cnt = np.zeros((samples, d + 1, len(edges) - 1))
    t0 = time.time()
    for s in range(samples):
        om = rng.standard_normal((nwaves, d))
        ph = rng.uniform(0, 2 * math.pi, nwaves)
        f, k = critical_points(d, S, step, om, ph, math.sqrt(2.0 / nwaves))
        for kk in range(d + 1):
            cnt[s, kk] = np.histogram(f[k == kk], bins=edges)[0]
    dens = cnt.mean(axis=0) / S**d
    se = cnt.std(axis=0, ddof=1) / math.sqrt(samples) / S**d
    a = rng.standard_normal((300000, d, d))
    lam = np.linalg.eigvalsh((a + np.transpose(a, (0, 2, 1))) / math.sqrt(2))
    pred = np.zeros_like(dens)
    for j in range(len(edges) - 1):
        us = np.linspace(edges[j], edges[j + 1], 21)
        w = np.ones(21)
        w[1:-1:2], w[2:-1:2] = 4, 2
        for u, ww in zip(us, w):
            sh = lam - u
            det, ind = np.abs(np.prod(sh, axis=1)), np.count_nonzero(sh < 0, axis=1)
            for kk in range(d + 1):
                pred[kk, j] += ww * (us[1] - us[0]) / 3 * (det * (ind == kk)).mean() * math.exp(-u * u / 2) / math.sqrt(2 * math.pi)
    pred *= (2 * math.pi) ** (-d / 2)
    print(f"d = {d}: {samples} samples on [0,{S:g}]^{d}, {int(cnt.sum())} critical points, {time.time() - t0:.0f} s; "
          "empirical density (s.e.) vs int_I p_k")
    for kk in range(d, -1, -1):
        print(f"  k = {kk}: " + "; ".join(
            f"[{edges[j]:.0f},{edges[j+1]:.0f}] {dens[kk, j]:.5f}({se[kk, j]:.5f}) vs {pred[kk, j]:.5f}" for j in range(dens.shape[1])))
    z = (dens - pred) / np.maximum(se, 1e-9)
    print(f"  largest |z| over cells with at least 30 points: {np.max(np.abs(z[cnt.sum(axis=0) >= 30])):.2f}", flush=True)


if __name__ == "__main__":
    rng = np.random.default_rng(20261222)
    run(2, 12.0, 0.4, 120, rng)
    run(3, 6.0, 0.5, 60, rng)
