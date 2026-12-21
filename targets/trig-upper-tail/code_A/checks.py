"""Evidence-only checks for targets/trig-upper-tail/constructor_A.md (Lemma G and Remark 6.2).

(1) Cube: the covariance of f_L on the DFT grid (2*pi/(2L+1)) Z^m is the identity.
(2) Ball: the Gram matrix of f_L on the grid (2*pi/M) Z^m has eigenvalues M^m D^{-1} #{k in Lambda_L : k = kappa mod M}.
(3) Remark 6.2: u(x,y) = L^2 (1 - cos((x-0.1)/L)) - eps T_n(2 L sin(y/L)), eps = (2+sqrt5)^{-n}, is a trigonometric
    polynomial with frequencies in Lambda_L / L (n <= L); it has about n/2 components in [-1/2,1/2]^2 while
    M_Q / |u(0)| stays bounded (M_Q = max of |u| over the unit polydisc around 0).
Run: python3 checks.py > checks_output.txt
"""
import itertools
import numpy as np


def lattice(L, m, cutoff):
    R = int(np.floor(L))
    pts = np.array(list(itertools.product(range(-R, R + 1), repeat=m)))
    if cutoff == "ball":
        pts = pts[(pts ** 2).sum(1) <= L * L]
    return pts


def kernel(K, D, diffs):
    return np.cos(diffs @ K.T).sum(1) / D


def check_cube(m, L):
    K = lattice(L, m, "cube")
    D = len(K)
    grid = np.array(list(itertools.product(range(2 * L + 1), repeat=m))) * 2 * np.pi / (2 * L + 1)
    diffs = (grid[:, None, :] - grid[None, :, :]).reshape(-1, m)
    G = kernel(K, D, diffs).reshape(len(grid), len(grid))
    return np.abs(G - np.eye(len(grid))).max()


def check_ball(m, L, M):
    K = lattice(L, m, "ball")
    D = len(K)
    grid = np.array(list(itertools.product(range(M), repeat=m))) * 2 * np.pi / M
    diffs = (grid[:, None, :] - grid[None, :, :]).reshape(-1, m)
    G = kernel(K, D, diffs).reshape(len(grid), len(grid))
    ev = np.sort(np.linalg.eigvalsh(G))
    counts = {}
    for k in K:
        key = tuple(np.mod(k, M))
        counts[key] = counts.get(key, 0) + 1
    pred = np.sort([M ** m * counts.get(kap, 0) / D for kap in itertools.product(range(M), repeat=m)])
    return np.abs(ev - pred).max(), pred.min(), pred.max()


def cheb(n, w):
    return np.cos(n * np.arccos(np.clip(w, -1, 1))) if np.isrealobj(w) else np.polynomial.chebyshev.chebval(w, [0] * n + [1])


def check_counterexample(L, n):
    eps = (2 + np.sqrt(5)) ** (-n)
    u = lambda x, y: L ** 2 * (1 - np.cos((x - 0.1) / L)) - eps * np.polynomial.chebyshev.chebval(2 * L * np.sin(y / L), [0] * n + [1])
    # components in the box: each maximal y-interval inside (-1/2,1/2) on which T_n(2L sin(y/L)) > 0 carries one oval
    # {(x-0.1)^2/2 ~ eps T_n}, centred at x = 0.1, of width <= 2 sqrt(2 eps) (well inside the box)
    ys = np.linspace(-0.5, 0.5, 200001)
    pos = np.polynomial.chebyshev.chebval(2 * L * np.sin(ys / L), [0] * n + [1]) > 0
    starts = np.sum(pos[1:] & ~pos[:-1])
    ovals = starts - (1 if pos[-1] else 0)  # intervals that close before y = 1/2 (pos[0] is False for these n)
    th = np.linspace(0, 2 * np.pi, 721)
    z1 = np.exp(1j * th)[:, None]
    z2 = np.exp(1j * th)[None, :]
    MQ = np.abs(u(z1, z2)).max()  # max modulus on the closed unit polydisc is attained on the torus |z1|=|z2|=1
    return ovals, MQ, abs(u(0.0, 0.0)), 2 * np.sqrt(2 * eps)


if __name__ == "__main__":
    print("(1) cube DFT grid, max |Cov - I|:")
    for m, L in [(2, 3), (2, 6), (3, 2), (3, 3)]:
        print(f"   m={m} L={L}: {check_cube(m, L):.2e}")
    print("(2) ball grid, max |eig - M^m n_kappa / D|, min and max predicted eigenvalue:")
    for m, L in [(2, 6), (2, 10.5), (3, 4), (3, 5.2)]:
        M = 2 * int(np.floor(L / np.sqrt(m))) + 1
        err, lo, hi = check_ball(m, L, M)
        print(f"   m={m} L={L} M={M}: err={err:.2e}  min={lo:.3f}  max={hi:.3f}")
    print("(3) counterexample to N(F;Q) <= C(1+log(M_Q/|F(x_Q)|))^m (L = 60):")
    for n in [4, 8, 16, 32, 48, 60]:
        ovals, MQ, u0, width = check_counterexample(60, n)
        print(f"   n={n:2d}: ovals in box={ovals:2d}  M_Q={MQ:8.3f}  |u(0)|={u0:.5f}  (1+log(M_Q/|u(0)|))^2={(1 + np.log(MQ / u0)) ** 2:7.2f}  oval width<={width:.1e}")
