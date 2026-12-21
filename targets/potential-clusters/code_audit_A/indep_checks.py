# Curated by Paata Ivanisvili
"""
indep_checks.py -- independent checks (hostile audit A) of K1-K5 of constructor_A.md for the clusters of
P_V = -Delta + V on the round S^2, with NON-polynomial potentials and negative controls.

Independent of code_A/: the basis is built from scipy.special.sph_harm_y (library routine), the matrix of V by
Gauss-Legendre x uniform quadrature, derivatives by geodesic central differences, sups over Fibonacci point sets.

Potentials (none is a polynomial, so the banding of Lemma 2.3(ii) is NOT exact):
  W1(x) = 4 cos(3 x1 + 1) + 3 x2 x3^2
  W2(x) = 6 exp(-2 |x - p0|^2),  p0 = (0.6, 0, 0.8)          (a Gaussian bump)
Negative controls:
  CONST  V = 3            (H^V_n = H_n exactly: every difference must be at rounding level)
  BIG    V = 60 x3        (n <= v_inf: hypothesis n > v_inf of Lemmas 2.1-2.2 fails for n <= 60)
  RAND   a random (2n+1)-dim subspace of H_{n-1}+H_n+H_{n+1} in place of H^V_n
  DEG+1  H_{n+1} in place of H^V_n
Quantities (sigma_n^2 = (2n+1)/(4 pi)):
  K1  number of eigenvalues in [n^2, n^2+2n] (expect 2n+1), spread max|lam - n(n+1)| (expect <= v_inf)
  K2  n ||Pi^V - Pi_n|| (expect <= v_inf, bounded)
  K3  n a_{n+o}, a_k = ||Pi_k Pi^V|| (expect bounded in n, decaying in |o|)
  K4  sup|Pi^V - Pi_n|, sup|grad_x(.)|/n, sup|grad_x grad_y(.)|/n^2, sup_x|Pi^V(x,x) - sigma_n^2| (expect O(1))
  K5  n * sup_{|u|,|v|<=R} |sigma_n^-2 Pi^V(Phi(u/n), Phi(v/n)) - J0(|u-v|)| over projection charts (expect O(1))

Usage: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 indep_checks.py [--ns 10,20,30,40]
"""
import argparse
import os
import time

os.environ.setdefault('OMP_NUM_THREADS', '2')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')
os.environ.setdefault('MKL_NUM_THREADS', '2')

import numpy as np  # noqa: E402
from scipy import special as sp  # noqa: E402

P0 = np.array([0.6, 0.0, 0.8])
POTS = {
    'W1': lambda x, y, z: 4 * np.cos(3 * x + 1) + 3 * y * z ** 2,
    'W2': lambda x, y, z: 6 * np.exp(-2 * ((x - P0[0]) ** 2 + (y - P0[1]) ** 2 + (z - P0[2]) ** 2)),
    'CONST': lambda x, y, z: 3.0 + 0 * x,
    'BIG': lambda x, y, z: 60 * z,
}


def lm_list(K):
    ls, ms = [], []
    for l in range(K + 1):
        for m in range(-l, l + 1):
            ls.append(l)
            ms.append(m)
    return np.array(ls), np.array(ms)


def real_basis(K, X, chunk=2000):
    """dim x N matrix of real orthonormal spherical harmonics (l <= K) at the unit vectors X (N x 3)."""
    ls, ms = lm_list(K)
    th = np.arccos(np.clip(X[:, 2], -1, 1))
    ph = np.arctan2(X[:, 1], X[:, 0])
    out = np.empty((len(ls), len(X)))
    am = np.abs(ms)[:, None]
    for s in range(0, len(X), chunk):
        Y = sp.sph_harm_y(ls[:, None], am, th[None, s:s + chunk], ph[None, s:s + chunk])
        R = np.where(ms[:, None] > 0, np.sqrt(2) * Y.real, np.where(ms[:, None] < 0, np.sqrt(2) * Y.imag, Y.real))
        out[:, s:s + chunk] = R
    return out


def quad_grid(Nt, Nphi):
    t, w = np.polynomial.legendre.leggauss(Nt)
    ph = 2 * np.pi * np.arange(Nphi) / Nphi
    T, PH = np.meshgrid(t, ph, indexing='ij')
    W = np.outer(w, np.full(Nphi, 2 * np.pi / Nphi))
    s = np.sqrt(1 - T ** 2)
    X = np.stack([s * np.cos(PH), s * np.sin(PH), T], axis=-1).reshape(-1, 3)
    return X, W.reshape(-1)


def fib(N):
    i = np.arange(N) + 0.5
    z = 1 - 2 * i / N
    phi = i * np.pi * (3 - np.sqrt(5))
    s = np.sqrt(1 - z ** 2)
    return np.stack([s * np.cos(phi), s * np.sin(phi), z], axis=1)


def frames(X):
    a = np.array([0.3141, -0.5772, 0.7543])
    e1 = np.cross(a, X)
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(X, e1)
    return e1, e2


def galerkin(K, pot, extra=24):
    X, W = quad_grid(K + extra, 2 * K + 2 * extra)
    B = real_basis(K, X)
    Vq = POTS[pot](X[:, 0], X[:, 1], X[:, 2])
    G = (B * W) @ B.T
    M = (B * (W * Vq)) @ B.T
    ls, _ = lm_list(K)
    A = np.diag(ls * (ls + 1.0)) + 0.5 * (M + M.T)
    lam, U = np.linalg.eigh(A)
    vinf = np.max(np.abs(POTS[pot](*fib(20000).T)))
    return lam, U, ls, vinf, np.max(np.abs(G - np.eye(len(ls))))


def cluster_space(n, pot, K, rng):
    ls, ms = lm_list(K)
    if pot == 'RAND':
        idx = np.where(np.abs(ls - n) <= 1)[0]
        Z = rng.standard_normal((len(idx), 2 * n + 1))
        Q, _ = np.linalg.qr(Z)
        U = np.zeros((len(ls), 2 * n + 1))
        U[idx] = Q
        return dict(U=U, ls=ls, count=None, spread=None, vinf=None, gram=0.0, gapb=None, gapa=None)
    if pot == 'DEG+1':
        U = np.zeros((len(ls), 2 * n + 3))
        U[np.where(ls == n + 1)[0], np.arange(2 * n + 3)] = 1.0
        return dict(U=U, ls=ls, count=None, spread=None, vinf=None, gram=0.0, gapb=None, gapa=None)
    lam, U, ls, vinf, gram = galerkin(K, pot)
    c = n * (n + 1.0)
    inw = np.where((lam >= c - n) & (lam <= c + n))[0]
    sel = np.argsort(np.abs(lam - c))[:2 * n + 1]
    rest = np.setdiff1d(np.arange(len(lam)), sel)
    return dict(U=U[:, sel], ls=ls, count=len(inw), spread=np.max(np.abs(lam[sel] - c)), vinf=vinf, gram=gram,
                gapb=c - np.max(lam[rest][lam[rest] < c]), gapa=np.min(lam[rest][lam[rest] > c]) - c, lam=lam)


def kernel_stats(n, U, ls, K, Nx=300, Ny=2500, h=1e-5):
    E = np.zeros((len(ls), 2 * n + 1))
    E[np.where(ls == n)[0], np.arange(2 * n + 1)] = 1.0
    out = {}
    pts = {}
    for name, N in (('x', Nx), ('y', Ny)):
        P = fib(N) if name == 'y' else fib(N) @ np.linalg.qr(np.random.default_rng(7).standard_normal((3, 3)))[0]
        e1, e2 = frames(P)
        sets = [P] + [np.cos(h) * P + s * np.sin(h) * e for e in (e1, e2) for s in (1, -1)]
        Bs = [real_basis(K, S) for S in sets]
        FV = [U.T @ B for B in Bs]
        F0 = [E.T @ B for B in Bs]
        d = lambda F, j: (F[1 + 2 * j] - F[2 + 2 * j]) / (2 * h)
        pts[name] = dict(P=P, FV=FV[0], F0=F0[0], dV=[d(FV, 0), d(FV, 1)], d0=[d(F0, 0), d(F0, 1)])
    x, y = pts['x'], pts['y']
    D = x['FV'].T @ y['FV'] - x['F0'].T @ y['F0']
    dist = np.arccos(np.clip(x['P'] @ y['P'].T, -1, 1))
    gx = np.sqrt(sum((x['dV'][i].T @ y['FV'] - x['d0'][i].T @ y['F0']) ** 2 for i in range(2)))
    gxy = np.sqrt(sum((x['dV'][i].T @ y['dV'][j] - x['d0'][i].T @ y['d0'][j]) ** 2 for i in range(2) for j in range(2)))
    near = dist <= np.pi / 2
    out['sup0'] = np.max(np.abs(D))
    out['dist_at_sup0'] = dist.flat[np.argmax(np.abs(D))]
    out['sup0_near'] = np.max(np.abs(D[near]))
    out['sup1'] = np.max(gx) / n
    out['sup2'] = np.max(gxy) / n ** 2
    out['diag'] = np.max(np.abs(np.sum(y['FV'] ** 2, axis=0) - (2 * n + 1) / (4 * np.pi)))
    return out


def local_limit(n, U, K, R=5.0, m=13, nbase=6):
    """n * sup |sigma_n^-2 Pi^V(Phi(u/n),Phi(v/n)) - J0(|u-v|)| over u,v in an m x m grid of [-R,R]^2."""
    s2 = (2 * n + 1) / (4 * np.pi)
    g = np.linspace(-R, R, m)
    W = np.array([(a, b) for a in g for b in g]) / n
    base = fib(nbase) @ np.linalg.qr(np.random.default_rng(11).standard_normal((3, 3)))[0]
    e1s, e2s = frames(base)
    worst = 0.0
    for x, e1, e2 in zip(base, e1s, e2s):
        Pts = np.sqrt(1 - np.sum(W ** 2, axis=1))[:, None] * x + W[:, :1] * e1 + W[:, 1:] * e2
        F = U.T @ real_basis(K, Pts)
        Kn = (F.T @ F) / s2
        J = sp.j0(n * np.sqrt(np.sum((W[:, None, :] - W[None, :, :]) ** 2, axis=2)))
        worst = max(worst, np.max(np.abs(Kn - J)))
    return n * worst


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ns', default='10,20,30,40')
    ap.add_argument('--pots', default='W1,W2,CONST,BIG,RAND,DEG+1')
    ap.add_argument('--kextra', type=int, default=16)
    args = ap.parse_args()
    ns = [int(s) for s in args.ns.split(',')]
    rng = np.random.default_rng(20261221)
    t0 = time.time()
    print('# indep_checks.py; numpy', np.__version__, '; args', vars(args))
    print('# columns: pot n K | K1: #in-window/2n+1, spread, v_inf, gaps | K2: n*||Pi^V-Pi_n|| | '
          'K3: n*a_{n+o}, o=-4..4 | K4: sup0 [dist], sup0(d<=pi/2), sup1/n, sup2/n^2, diag | K5: n*sup|k-J0|')
    for pot in args.pots.split(','):
        for n in ns:
            K = n + args.kextra
            r = cluster_space(n, pot, K, rng)
            U, ls = r['U'], r['ls']
            off = ls != n
            k2 = n * np.linalg.norm(U[off], 2) if U.shape[1] == 2 * n + 1 else n * 1.0
            prof = []
            for o in range(-4, 5):
                idx = np.where(ls == n + o)[0]
                prof.append(n * np.linalg.norm(U[idx], 2) if len(idx) else 0.0)
            ks = kernel_stats(n, U, ls, K)
            ll = local_limit(n, U, K)
            k1 = ('-' if r['count'] is None else
                  f"{r['count']}/{2 * n + 1} spread {r['spread']:.4f} vinf {r['vinf']:.3f} gaps {r['gapb']:.2f}/{r['gapa']:.2f}"
                  f" gram {r['gram']:.1e}")
            print(f"{pot:5s} n={n:3d} K={K:3d} | K1 {k1} | K2 {k2:.4f} | K3 " + ' '.join(f'{v:.3g}' for v in prof)
                  + f" | K4 {ks['sup0']:.4f} [{ks['dist_at_sup0']:.2f}] {ks['sup0_near']:.4f} {ks['sup1']:.4f}"
                  f" {ks['sup2']:.4f} {ks['diag']:.2e} | K5 {ll:.4f}   ({time.time() - t0:.0f}s)", flush=True)
    for pot in ('W1', 'W2'):
        n = 20
        a = cluster_space(n, pot, n + 16, rng)['U']
        b = cluster_space(n, pot, n + 26, rng)['U']
        a = np.vstack([a, np.zeros((b.shape[0] - a.shape[0], a.shape[1]))])
        s = np.linalg.svd(a.T @ b, compute_uv=False)
        print(f'# truncation test {pot} n={n}: K=n+16 vs n+26, max sine between cluster spaces '
              f'{np.sqrt(max(0.0, 1 - np.min(s) ** 2)):.1e}')
    print(f'# total {time.time() - t0:.0f}s')


if __name__ == '__main__':
    main()
