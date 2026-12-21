"""Monte Carlo evidence (not proof): mean and variance of N(f_L), the number of connected components of the
zero set of f_L on the 2-torus, for the cube and ball cutoffs.

f_L(x) = Re sum_{k in Lambda_L} Z_k e^{i k.x} with Z_k i.i.d. standard complex Gaussians has covariance
proportional to K_L, so it has the law of f_L up to a constant factor (irrelevant for the zero set).
f_L is sampled by FFT on an n x n periodic grid, n = 16 L, and the components of {f_L = 0} are counted by
periodic marching squares: nodes are grid edges with a sign change, the two (or, at saddle squares, four)
crossings of a square are paired (saddles resolved by the sign of the bilinear centre value), and N is the
number of cycles of the resulting 2-regular graph.  Components that cross no grid edge are missed; the
n = 32 L control below estimates the discretisation error.

Usage: nice -n 10 python3 mc_torus2d.py   (single process)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import time
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def frequencies(L, cutoff):
    r = np.arange(-L, L + 1)
    k1, k2 = np.meshgrid(r, r, indexing="ij")
    k1, k2 = k1.ravel(), k2.ravel()
    if cutoff == "ball":
        keep = k1 ** 2 + k2 ** 2 <= L * L
        k1, k2 = k1[keep], k2[keep]
    return k1, k2


def sample_grid(Z, k1, k2, n):
    a = np.zeros((n, n), dtype=complex)
    a[k1 % n, k2 % n] = Z
    return np.fft.ifft2(a).real


def count_components(F):
    n = F.shape[0]
    s = F > 0
    sx = np.roll(s, -1, axis=0)
    sy = np.roll(s, -1, axis=1)
    Hc = s != sx
    Vc = s != sy
    idx = np.arange(n * n).reshape(n, n)
    Hid = idx
    Vid = n * n + idx
    bot, top = Hid, np.roll(Hid, -1, axis=1)
    left, right = Vid, np.roll(Vid, -1, axis=0)
    cb, ct = Hc, np.roll(Hc, -1, axis=1)
    cl, cr = Vc, np.roll(Vc, -1, axis=0)
    cnt = cb.astype(int) + ct + cl + cr
    rows, cols = [], []
    two = cnt == 2
    if two.any():
        E = np.stack([bot[two], top[two], left[two], right[two]], 1)
        C = np.stack([cb[two], ct[two], cl[two], cr[two]], 1)
        pair = E[C].reshape(-1, 2)
        rows.append(pair[:, 0]); cols.append(pair[:, 1])
    four = cnt == 4
    if four.any():
        F00 = F[four]
        F10 = np.roll(F, -1, axis=0)[four]
        F11 = np.roll(np.roll(F, -1, axis=0), -1, axis=1)[four]
        F01 = np.roll(F, -1, axis=1)[four]
        centre_like_00 = ((F00 + F10 + F11 + F01) > 0) == (F00 > 0)
        b, t, l, r = bot[four], top[four], left[four], right[four]
        rows += [np.where(centre_like_00, b, b), np.where(centre_like_00, l, t)]
        cols += [np.where(centre_like_00, r, l), np.where(centre_like_00, t, r)]
    rows = np.concatenate(rows) if rows else np.zeros(0, int)
    cols = np.concatenate(cols) if cols else np.zeros(0, int)
    active = np.concatenate([Hc.ravel(), Vc.ravel()])
    act_ids = np.flatnonzero(active)
    if act_ids.size == 0:
        return 0
    remap = -np.ones(2 * n * n, dtype=np.int64)
    remap[act_ids] = np.arange(act_ids.size)
    G = coo_matrix((np.ones(rows.size), (remap[rows], remap[cols])), shape=(act_ids.size, act_ids.size))
    ncomp, _ = connected_components(G, directed=False)
    return ncomp


def run(L, cutoff, nsamp, rng, res=16):
    k1, k2 = frequencies(L, cutoff)
    D = k1.size
    out = np.empty(nsamp, dtype=np.int64)
    for i in range(nsamp):
        Z = rng.normal(size=D) + 1j * rng.normal(size=D)
        out[i] = count_components(sample_grid(Z, k1, k2, res * L))
    return out


def sanity():
    n = 64
    x = 2 * np.pi * np.arange(n) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    tests = {
        "cos x (2 vertical circles)": (np.cos(X), 2),
        "cos x + 0.5 sin y (2 wavy circles)": (np.cos(X) + 0.5 * np.sin(Y), 2),
        "cos x + cos y (saddle level: degenerate, any count)": (np.cos(X) + np.cos(Y) + 1e-9 * np.sin(3 * X + Y), None),
        "cos x + cos y - 1 (1 contractible circle)": (np.cos(X) + np.cos(Y) - 1.0, 1),
        "cos 2x cos 2y + 0.3 (8 contractible circles)": (np.cos(2 * X) * np.cos(2 * Y) + 0.3, 8),
        "sin(x + 2y) (two closed geodesics of class (-2,1))": (np.sin(X + 2 * Y), 2),
    }
    for name, (F, expected) in tests.items():
        c = count_components(F)
        print(f"  sanity: {name}: N = {c}" + ("" if expected is None else f"  (expected {expected})"))


if __name__ == "__main__":
    print("sanity checks on explicit functions:")
    sanity()
    rng = np.random.default_rng(20261221)
    print("\nresolution control (same samples, n = 16L vs n = 32L):")
    for cutoff in ("cube", "ball"):
        L = 16
        k1, k2 = frequencies(L, cutoff)
        diffs = []
        for i in range(100):
            Z = rng.normal(size=k1.size) + 1j * rng.normal(size=k1.size)
            a = count_components(sample_grid(Z, k1, k2, 16 * L))
            b = count_components(sample_grid(Z, k1, k2, 32 * L))
            diffs.append(b - a)
        diffs = np.array(diffs)
        print(f"  {cutoff} L={L}: mean N(32L)-N(16L) = {diffs.mean():+.3f}, max |diff| = {np.abs(diffs).max()}, "
              f"fraction differing = {(diffs != 0).mean():.2f}")
    print("\ncutoff   L   samples   E N / L^2     Var N / L^2   Var N/(L^2 (1+log L)^2)   Var N / L^(5/2)   time")
    plan = [(4, 20000), (8, 20000), (16, 10000), (32, 5000), (64, 2500), (128, 800)]
    for cutoff in ("cube", "ball"):
        for L, ns in plan:
            t0 = time.time()
            N = run(L, cutoff, ns, rng)
            m, v = N.mean(), N.var(ddof=1)
            se_v = v * np.sqrt(2.0 / (ns - 1))
            print(f"{cutoff:5s} {L:4d} {ns:8d}   {m/L**2:9.4f}     {v/L**2:7.3f}+-{se_v/L**2:5.3f}   "
                  f"{v/(L**2*(1+np.log(L))**2):9.4f}               {v/L**2.5:8.4f}      {time.time()-t0:6.1f}s")
            sys.stdout.flush()
