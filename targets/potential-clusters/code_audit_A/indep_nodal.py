# Curated by Paata Ivanisvili
"""
indep_nodal.py -- independent nodal counts and a direct check of the coupling (Prop. 6.1) of constructor_A.md.

Coupling: with Q an orthonormal basis of the cluster H^V_n (Galerkin of indep_checks.py) and A = Pi_n Q written in the
real basis Y_{n,k} of H_n, the polar factor U = L R^T of A = L S R^T is the map Sigma_0^{-1/2} Pi_n of Prop. 6.1.
For xi ~ N(0, I_{2n+1}):  eta = sum_k xi_k Y_{n,k}  (Gaussian spherical harmonic)  and  f^V = Q (U^T xi), which has the
law of the cluster ensemble.  Reported: sup|f^V - eta| / sigma_n on the grid (Prop. 6.1 predicts O(n^{-1/2})), and
N(f^V), N(eta) for the same xi.

Nodal counter (own implementation): grid theta_i = (i+1/2) pi/Nt, phi_j = 2 pi j/Np, Nt = 12n, Np = 24n; components of
{f>0} and {f<0} with 4-connectivity, glued across phi = 0 = 2 pi and through each pole (all cells of one sign in the polar
row); N = #domains - 1 (S^2, regular nodal set).  Controls: P_n(x.e) (N = n); a refined grid on a few samples.

Usage: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 indep_nodal.py
"""
import argparse
import functools
import os
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault('OMP_NUM_THREADS', '2')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')

import numpy as np  # noqa: E402
from scipy import ndimage, special as sp  # noqa: E402
from scipy.sparse import coo_matrix  # noqa: E402
from scipy.sparse.csgraph import connected_components  # noqa: E402

import indep_checks as ic  # noqa: E402

ic.POTS['V1'] = lambda x, y, z: 4 * x + 3 * y * z - 2 * z ** 2
ic.POTS['V2'] = lambda x, y, z: 6 * (x ** 2 * y - z ** 3) + 3 * x * z


def grid_evaluator(K, Nt, Np):
    ls, ms = ic.lm_list(K)
    th = (np.arange(Nt) + 0.5) * np.pi / Nt
    ph = 2 * np.pi * np.arange(Np) / Np
    Th = sp.sph_harm_y(ls[:, None], np.abs(ms)[:, None], th[None, :], 0.0).real
    Th *= np.where(ms != 0, np.sqrt(2.0), 1.0)[:, None]
    mi = np.arange(-K, K + 1)[:, None]
    T = np.where(mi > 0, np.cos(mi * ph[None, :]), np.where(mi < 0, np.sin(-mi * ph[None, :]), 1.0))
    E = np.zeros((len(ls), 2 * K + 1))
    E[np.arange(len(ls)), ms + K] = 1.0

    def ev(c):
        return ((Th * c[:, None]).T @ E) @ T

    st, ct = np.sin(th)[:, None], np.cos(th)[:, None]
    X = np.stack([st * np.cos(ph)[None, :], st * np.sin(ph)[None, :], ct * np.ones_like(ph)[None, :]], axis=-1)
    return ev, X


def n_components(F):
    pos = F > 0
    lp, npos = ndimage.label(pos)
    ln, nneg = ndimage.label(~pos)
    lab = np.where(pos, lp, ln + npos)
    L = npos + nneg
    a, b = [], []
    same = pos[:, 0] == pos[:, -1]
    a += list(lab[same, 0])
    b += list(lab[same, -1])
    for row in (0, F.shape[0] - 1):
        for sgn in (True, False):
            idx = np.where(pos[row] == sgn)[0]
            if len(idx) > 1:
                a += [lab[row, idx[0]]] * (len(idx) - 1)
                b += list(lab[row, idx[1:]])
    G = coo_matrix((np.ones(len(a)), (np.array(a, int) - 1, np.array(b, int) - 1)), shape=(L, L))
    ndom = connected_components(G, directed=False)[0]
    return ndom - 1


@functools.lru_cache(maxsize=None)
def coupled_cluster(n, pot, K):
    C = ic.cluster_space(n, pot, K, np.random.default_rng(0))
    Q, ls = C['U'], C['ls']
    idx = np.where(ls == n)[0]
    L, s, Rt = np.linalg.svd(Q[idx, :])
    return Q, idx, (L @ Rt), s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ns', default='20,30')
    ap.add_argument('--pots', default='CONST,V1,V2,W1,W2')
    ap.add_argument('--S', type=int, default=200)
    ap.add_argument('--coupling_ns', default='10,20,30,40')
    ap.add_argument('--coupling_S', type=int, default=20)
    ap.add_argument('--controls_only', action='store_true')
    args = ap.parse_args()
    t0 = time.time()
    print('# indep_nodal.py; numpy', np.__version__, '; args', vars(args))

    for n in (20, 31):
        K = n + 2
        ev, X = grid_evaluator(K, 12 * n, 24 * n)
        e = np.array([0.36, -0.48, 0.80])
        f = sp.eval_legendre(n, X @ e)
        print(f'control P_n(x.e): n={n} N={n_components(f)} (expect {n})')
    _, X = grid_evaluator(4, 240, 480)
    x, y, z = X[..., 0], X[..., 1], X[..., 2]
    for name, f, N in (('xy+0.05', x * y + 0.05, 2), ('z^2-0.25', z ** 2 - 0.25, 2), ('x^2-0.04', x ** 2 - 0.04, 2),
                       ('xyz+0.01', x * y * z + 0.01, 4)):
        print(f'control {name}: N={n_components(f)} (expect {N})')
    if args.controls_only:
        return

    print('# coupling: mean and max over samples of sqrt(n) * sup_grid|f^V - eta| / sigma_n  (Prop. 6.1: bounded)')
    for pot in [p for p in args.pots.split(',') if p != 'CONST']:
        row = []
        for n in [int(v) for v in args.coupling_ns.split(',')]:
            K = n + 16
            Q, idx, U, s = coupled_cluster(n, pot, K)
            ev, _ = grid_evaluator(K, 12 * n, 24 * n)
            rng = np.random.default_rng(1000 + n)
            sig = np.sqrt((2 * n + 1) / (4 * np.pi))
            r = []
            for _ in range(args.coupling_S):
                xi = rng.standard_normal(2 * n + 1)
                ce = np.zeros(Q.shape[0])
                ce[idx] = xi
                r.append(np.sqrt(n) * np.max(np.abs(ev(Q @ (U.T @ xi)) - ev(ce))) / sig)
            row.append(f'n={n}: {np.mean(r):.3f}/{np.max(r):.3f} (min sing. val. of Pi_n|H^V {s.min():.5f})')
        print(f'{pot:5s} ' + ' | '.join(row))

    print('# nodal counts, same xi for f^V and eta; grid 12n x 24n')
    print('# pot n S | mean N(f^V)/n^2 (stderr) | mean N(eta)/n^2 (stderr) | mean |N(f^V)-N(eta)|/n^2 | max |.|/n^2 | refine check')
    for n in [int(v) for v in args.ns.split(',')]:
        for pot in args.pots.split(','):
            K = n + 16
            Q, idx, U, _ = coupled_cluster(n, pot, K)
            ev, _ = grid_evaluator(K, 12 * n, 24 * n)
            ev2, _ = grid_evaluator(K, 24 * n, 48 * n)
            rng = np.random.default_rng(20261221 + n)
            NV, NE = [], []
            ref = []
            for s_ in range(args.S):
                xi = rng.standard_normal(2 * n + 1)
                ce = np.zeros(Q.shape[0])
                ce[idx] = xi
                cv = Q @ (U.T @ xi)
                NV.append(n_components(ev(cv)))
                NE.append(n_components(ev(ce)))
                if s_ < 5:
                    ref.append(n_components(ev2(cv)) - NV[-1])
            NV, NE = np.array(NV) / n ** 2, np.array(NE) / n ** 2
            d = np.abs(NV - NE)
            print(f'{pot:5s} {n:3d} {args.S:4d} | {NV.mean():.5f} ({NV.std(ddof=1) / np.sqrt(args.S):.5f}) | '
                  f'{NE.mean():.5f} ({NE.std(ddof=1) / np.sqrt(args.S):.5f}) | {d.mean():.5f} | {d.max():.5f} | '
                  f'refined-minus-base on 5 samples {ref}   ({time.time() - t0:.0f}s)', flush=True)
    print(f'# total {time.time() - t0:.0f}s')


if __name__ == '__main__':
    main()
