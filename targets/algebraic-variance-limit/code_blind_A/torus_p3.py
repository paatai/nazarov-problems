"""Evidence for P3/P4 on a non-Kostlan real projective surface: X = CP^1 x CP^1, L = O(1,1) or O(1,2), RX = RP^1 x RP^1.

A standard Gaussian real section of O(d1, d2) is f(th, ph) = sum_ij xi_ij a_i(th) b_j(ph) with
a_i(th) = sqrt(C(d1,i)) cos^i(th) sin^(d1-i)(th) (likewise b_j), so E f f' = cos^d1(th-th') cos^d2(ph-ph').
For even d1, d2, f is pi-periodic in both angles: the zero set lives on the flat torus [0,pi)^2.
With L = O(1,a) and power d (d1 = d, d2 = a d), g = g_FS + a g_FS, vol_g(RX) = pi^2 sqrt(a), and P3 predicts
    Var N_d / d -> pi^2 sqrt(a) sigma^2_BF(2),
with the same limit for the number Omega_d of nodal domains (P4).
Grid: step h in units of g_d (h/sqrt(d1) in th, h/sqrt(d2) in ph). Domains: positive pixels 4-connected, negative
pixels 8-connected (periodic). Components N: marching squares with saddles resolved consistently with that rule.
Check: Omega - N lies in [b0 - b1, b0] = [-1, 1] (mod-2 duality on the torus).

Usage: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B torus_p3.py h samples a d [d ...]
"""
import math
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

SEED = 20261221


def basis(d, G):
    th = (np.arange(G) + 0.5) * math.pi / G
    i = np.arange(d + 1)
    logc = np.array([0.5 * (math.lgamma(d + 1) - math.lgamma(k + 1) - math.lgamma(d - k + 1)) for k in i])
    c, s = np.cos(th), np.sin(th)
    loga = logc[None, :] + i[None, :] * np.log(np.abs(c))[:, None] + (d - i)[None, :] * np.log(np.abs(s))[:, None]
    sign = np.where((c[:, None] < 0) & (i[None, :] % 2 == 1), -1.0, 1.0)
    return sign * np.exp(loga)


def count(s):
    """Return (Omega, N) for the periodic sign pattern s (True = positive)."""
    G1, G2 = s.shape
    P = G1 * G2
    idx = np.arange(P).reshape(G1, G2)
    R = np.roll(idx, -1, axis=1)
    D = np.roll(idx, -1, axis=0)
    DR = np.roll(D, -1, axis=1)
    DL = np.roll(D, 1, axis=1)
    sr, sd = np.roll(s, -1, axis=1), np.roll(s, -1, axis=0)
    sdr, sdl = np.roll(sd, -1, axis=1), np.roll(sd, 1, axis=1)
    src, dst = [], []
    for nb, snb in ((R, sr), (D, sd)):
        m = s == snb
        src.append(idx[m]); dst.append(nb[m])
    for nb, snb in ((DR, sdr), (DL, sdl)):
        m = (~s) & (~snb)
        src.append(idx[m]); dst.append(nb[m])
    src, dst = np.concatenate(src), np.concatenate(dst)
    omega, _ = connected_components(coo_matrix((np.ones(src.size, np.int8), (src, dst)), shape=(P, P)), directed=False)
    # marching squares; cell (i,j) has corners a=(i,j), b=(i,j+1), c=(i+1,j+1), d=(i+1,j)
    a, b, c, dd = s, sr, sdr, sd
    side_id = np.stack([idx, P + R, D, P + idx], axis=-1).reshape(-1, 4)  # bottom h(i,j), right v(i,j+1), top h(i+1,j), left v(i,j)
    X = np.stack([a != b, b != c, dd != c, a != dd], axis=-1).reshape(-1, 4)
    k = X.sum(1)
    code = (a.astype(np.int8) + 2 * b + 4 * c + 8 * dd).reshape(-1)
    two = k == 2
    first = np.argmax(X[two], axis=1)
    last = 3 - np.argmax(X[two][:, ::-1], axis=1)
    rows = np.arange(two.sum())
    e1 = [side_id[two][rows, first]]
    e2 = [side_id[two][rows, last]]
    for cd, pairs in ((5, ((3, 0), (1, 2))), (10, ((0, 1), (2, 3)))):
        m = (k == 4) & (code == cd)
        for p, q in pairs:
            e1.append(side_id[m, p]); e2.append(side_id[m, q])
    e1, e2 = np.concatenate(e1), np.concatenate(e2)
    crossed = np.zeros(2 * P, bool)
    crossed[e1] = True
    crossed[e2] = True
    ncomp, _ = connected_components(coo_matrix((np.ones(e1.size, np.int8), (e1, e2)), shape=(2 * P, 2 * P)), directed=False)
    N = ncomp - (2 * P - crossed.sum())
    return omega, N


def main():
    h, samples, a = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    degrees = [int(x) for x in sys.argv[4:]]
    rng = np.random.default_rng(SEED + a)
    sig2 = 0.0150  # sigma^2_BF(2), Monte Carlo value recorded in the verified [KVL] Sec. 9.4 (evidence only)
    pred = math.pi ** 2 * math.sqrt(a) * sig2
    print(f"# L = O(1,{a}), grid step h = {h} (g_d units), samples = {samples}, seed = {SEED + a}")
    print(f"# prediction Var/d -> pi^2 sqrt({a}) sigma^2_BF(2) ~ {pred:.3f} (with sigma^2_BF(2) ~ 0.0150)")
    print("# d | grid | mean N | mean N/d | Var N/d (+-se) | mean Omega | Var Omega/d | #(Omega-N not in [-1,1]) | time")
    for d in degrees:
        d1, d2 = d, a * d
        assert d1 % 2 == 0 and d2 % 2 == 0
        G1, G2 = round(math.pi * math.sqrt(d1) / h), round(math.pi * math.sqrt(d2) / h)
        A, B = basis(d1, G1), basis(d2, G2)
        t0 = time.time()
        out = []
        for _ in range(samples):
            xi = rng.standard_normal((d1 + 1, d2 + 1))
            F = (A @ xi) @ B.T
            out.append(count(F > 0))
        r = np.array(out, float)
        Om, N = r[:, 0], r[:, 1]
        vN = N.var(ddof=1) / d
        se = vN * math.sqrt(2 / (samples - 1))
        bad = int(np.sum(np.abs(Om - N) > 1))
        print(f"{d:4d} | {G1}x{G2} | {N.mean():8.2f} | {N.mean() / d:6.4f} | {vN:6.4f} +- {se:6.4f} | {Om.mean():8.2f} | "
              f"{Om.var(ddof=1) / d:6.4f} | {bad} | {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
