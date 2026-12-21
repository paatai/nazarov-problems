"""Companion to bigbump_s2.py (evidence only; constructor_A.md, Section 11).

For each sample of the Kostlan field F = f_n on S^2 and each cap radius r (rescaled projective distance
rho = sqrt(n) * angle(x, +-c)), compute on the same sample
  Nin(r) = number of components of Z(F) contained in the two open caps {rho < r}  (the gain term of
           Theorem 2: N(h_xi; B°) with B the caps), and
  D(r)   = N(bg + y_r K_c) - N(F),  y_r = exp(r^2/2)   (the loss; mean = Phi(y_r) - E N).
Nin is computed through the bijection {domains with closure in U} <-> {components of Z(F) in U}
(a domain inside U is mapped to its outer boundary component): a domain is counted if all its grid
points have rho < r.  Run with python3 -B (no bytecode cache).
Usage: python3 -B capcount_s2.py n samples seed res workers r1,r2,...
"""
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from bigbump_s2 import S4, S8, Sampler, nodal_count


def domain_max_rho(mask, structure, wrap_diag, rho):
    lab, nl = ndimage.label(mask, structure=structure)
    if nl == 0:
        return np.zeros(0)
    rows, cols = [], []
    Nt, Np = mask.shape
    a, b = lab[:, 0], lab[:, -1]
    m = (a > 0) & (b > 0)
    rows += list(a[m]); cols += list(b[m])
    if wrap_diag:
        for sh in (1, -1):
            bb = np.roll(b, sh)
            mm = (a > 0) & (bb > 0)
            mm[0 if sh == 1 else -1] = False
            rows += list(a[mm]); cols += list(bb[mm])
    half = Np // 2
    for r in (0, Nt - 1):
        a, b = lab[r, :half], lab[r, half:]
        m = (a > 0) & (b > 0)
        rows += list(a[m]); cols += list(b[m])
    if rows:
        g = coo_matrix((np.ones(len(rows)), (np.array(rows) - 1, np.array(cols) - 1)), shape=(nl, nl))
        nc, comp = connected_components(g, directed=False)
    else:
        nc, comp = nl, np.arange(nl)
    mx = np.asarray(ndimage.maximum(rho, lab, index=np.arange(1, nl + 1)))
    out = np.full(nc, -np.inf)
    np.maximum.at(out, comp, mx)
    return out


def worker(args):
    n, res, M, seed, rs = args
    smp = Sampler(n, res)
    cx = np.sin(smp.th)[:, None] * np.cos(smp.ph)[None, :]
    rho = np.sqrt(n) * np.arccos(np.minimum(np.abs(cx), 1.0))
    rng = np.random.default_rng(seed)
    out = np.empty((M, 1 + 2 * len(rs)), dtype=int)
    for k in range(M):
        F = smp.sample(rng)
        fc = F[smp.ic, smp.jc]
        bg = F - fc * smp.K
        out[k, 0] = nodal_count(F)
        mr = np.concatenate([domain_max_rho(F > 0, S8, True, rho), domain_max_rho(F < 0, S4, False, rho)])
        for i, r in enumerate(rs):
            out[k, 1 + 2 * i] = int(np.sum(mr < r))
            out[k, 2 + 2 * i] = nodal_count(bg + np.exp(r * r / 2) * smp.K) - out[k, 0]
    return out


def main():
    n, M, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res, nw = float(sys.argv[4]), int(sys.argv[5])
    rs = [float(v) for v in sys.argv[6].split(",")]
    t0 = time.time()
    chunks = [(n, res, M // nw + (1 if i < M % nw else 0), seed * 1000 + i, rs) for i in range(nw)]
    with Pool(nw) as pool:
        out = np.concatenate(pool.map(worker, chunks))
    base = out[:, 0]
    dens = base.mean() / (4 * np.pi * n)
    print(f"n={n} res={res:g} M={len(out)} time={time.time() - t0:.0f}s  EN={base.mean():.3f} "
          f"(per unit area {dens:.5f})", flush=True)
    print("     r   E Nin(r) (s.e.)   -E D(r) (s.e.)   2 pi r^2 * EN/area   E[Nin + D] (s.e.)")
    for i, r in enumerate(rs):
        nin, d = out[:, 1 + 2 * i], out[:, 2 + 2 * i]
        se = lambda v: v.std(ddof=1) / np.sqrt(len(v))
        print(f"{r:6.2f}  {nin.mean():7.3f} ({se(nin):.3f})  {-d.mean():7.3f} ({se(d):.3f})"
              f"      {2 * np.pi * r * r * dens:8.3f}          {(nin + d).mean():7.3f} ({se(nin + d):.3f})", flush=True)


if __name__ == "__main__":
    main()
