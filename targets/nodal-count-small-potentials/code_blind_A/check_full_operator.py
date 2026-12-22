"""Two-wave test for true eigenfunctions of -Delta + t V_eps (coupling of the clusters n-L..n+L included),
t of order one. Same comparison as in check_amplitudes.py; no part of the proof.
Sector: functions even in x2 and x3 (basis cos(m ph), m even)."""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
import count_nodal as cn
from check_amplitudes import crossings, period


def legendre_range(lo, hi, th):
    """out[l-lo, m] = normalized P_l^m(cos th) for even m <= hi."""
    x, s = np.cos(th), np.sin(th)
    ms = np.arange(0, hi + 1, 2)
    out = np.zeros((hi - lo + 1, len(ms), len(th)))
    lp = np.full(len(th), np.log(np.sqrt(0.5)))
    for m in range(hi + 1):
        if m:
            lp = lp + 0.5 * np.log((2 * m + 1.0) / (2 * m)) + np.log(s)
        if m % 2:
            continue
        p0, scale = np.ones(len(th)), lp.copy()
        p1 = np.sqrt(2 * m + 3.0) * x * p0
        if lo <= m <= hi:
            out[m - lo, m // 2] = p0 * np.exp(np.clip(scale, -740, 700))
        if lo <= m + 1 <= hi:
            out[m + 1 - lo, m // 2] = p1 * np.exp(np.clip(scale, -740, 700))
        for l in range(m + 2, hi + 1):
            A = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
            B = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1.0) ** 2 - 1))
            p0, p1 = p1, A * (x * p1 - B * p0)
            if (l & 31) == 0:
                big = np.maximum(np.maximum(np.abs(p0), np.abs(p1)), 1e-300)
                p0, p1, scale = p0 / big, p1 / big, scale + np.log(big)
            if l >= lo:
                out[l - lo, m // 2] = p1 * np.exp(np.clip(scale, -740, 700))
    return out, ms


def main(n, eps, t, Et, L=6, R=9.0, npts=60, seed=5):
    lo, hi = n - L, n + L
    xg, wg = leggauss(hi + 12)
    P, ms = legendre_range(lo, hi, np.arccos(xg))
    s2 = 1 - xg**2
    diagV = cn.d1 * xg**2 + 0.5 * (cn.d2 + cn.d3) * s2 + eps * xg**4
    idx = [(l, k) for k in range(len(ms)) for l in range(lo, hi + 1) if ms[k] <= l and (l - n) % 2 == 0]
    pos = {q: i for i, q in enumerate(idx)}
    H = np.zeros((len(idx), len(idx)))
    for k in range(len(ms)):
        D = np.einsum("aq,bq,q->ab", P[:, k], P[:, k], wg * diagV)
        C = None
        if k + 1 < len(ms):
            fac = 0.5 * (cn.d2 - cn.d3) * (1 / np.sqrt(2) if k == 0 else 0.5)
            C = fac * np.einsum("aq,bq,q->ab", P[:, k], P[:, k + 1], wg * s2)
        for l in range(lo, hi + 1):
            i = pos.get((l, k))
            if i is None:
                continue
            for l2 in range(lo, hi + 1):
                j = pos.get((l2, k))
                if j is not None:
                    H[i, j] += t * D[l - lo, l2 - lo]
                if C is not None:
                    j = pos.get((l2, k + 1))
                    if j is not None:
                        H[i, j] += t * C[l - lo, l2 - lo]
                        H[j, i] += t * C[l - lo, l2 - lo]
            H[i, i] += l * (l + 1.0)
    N0 = n * (n + 1.0)
    w, U = eigh(H, subset_by_value=(N0 + t * (Et - 0.06), N0 + t * (Et + 0.06)))
    i = int(np.argmin(abs((w - N0) / t - Et)))
    v, E = U[:, i], (w[i] - N0) / t
    mix = sum(v[pos[q]] ** 2 for q in idx if q[0] != n)
    T = next(tt for tt in (period(E, eps, ax) for ax in (0, 2, 1)) if tt)
    cstar, h = 1 / (2 * T), 1 / np.sqrt(N0)
    rng = np.random.default_rng(seed)
    G = np.linspace(-R, R, 15)
    Y = np.array([(a, b) for a in G for b in G if a * a + b * b <= R * R])
    cand = []
    while len(cand) < npts:
        x = rng.normal(size=3)
        x /= np.linalg.norm(x)
        cr = crossings(x, E, eps)
        if len(cr) != 2 or min(cr[0][1], cr[1][1]) < 0.15:
            continue
        if abs(np.cross(np.cross(cr[0][0], x), np.cross(cr[1][0], x)) @ x) < 0.3:
            continue
        f1 = np.cross(x, [0.31, -0.52, 0.79])
        f1 /= np.linalg.norm(f1)
        f2 = np.cross(x, f1)
        tang = Y[:, :1] * f1 + Y[:, 1:] * f2
        nr = np.linalg.norm(tang, axis=1)
        cand.append((cr, tang, np.cos(h * nr)[:, None] * x + np.sinc(h * nr / np.pi)[:, None] * h * tang, x))
    pts = np.concatenate([c[2] for c in cand])
    PP, _ = legendre_range(lo, hi, np.arccos(np.clip(pts[:, 0], -1, 1)))
    ph = np.arctan2(pts[:, 2], pts[:, 1])
    val = np.zeros(len(pts))
    for (l, k), c in zip(idx, v):
        nrm = 1 / np.sqrt(2 * np.pi) if k == 0 else 1 / np.sqrt(np.pi)
        val += c * nrm * PP[l - lo, k] * np.cos(ms[k] * ph)
    rows = []
    for a, (cr, tang, _, x) in enumerate(cand):
        z = val[a * len(Y):(a + 1) * len(Y)]
        cols = []
        for zz, J in cr:
            p = tang @ np.cross(zz, x)
            cols += [np.cos(p), np.sin(p)]
        A = np.array(cols).T
        s, *_ = np.linalg.lstsq(A, z, rcond=None)
        pred = [2 * cstar / (np.pi * J) for _, J in cr]
        rows.append(((s[0] ** 2 + s[1] ** 2) / pred[0], (s[2] ** 2 + s[3] ** 2) / pred[1],
                     pred[0] / pred[1], np.linalg.norm(A @ s - z) / np.linalg.norm(z)))
    rows = np.array(rows)
    q = lambda c: np.round(np.quantile(rows[:, c], [0.1, 0.5, 0.9]), 3)
    print(f"n={n} eps={eps} t={t} E={E:.4f} dim={len(idx)} mass outside degree n: {mix:.2e}")
    print("  a_i^2 fitted/predicted (10/50/90%):", q(0), q(1), " predicted ratio:", q(2), " residual:", q(3), flush=True)


if __name__ == "__main__":
    for n, t in ((60, 1.0), (60, 5.0), (120, 5.0), (240, 5.0)):
        main(n, 2.0, t, 1.45)
