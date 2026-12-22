# Curated by Paata Ivanisvili
# Hostile audit A: direct test of Theorem 1 for the Hilbert transform (kernel 1/(x-y)) on a grid of N cells of [0,1).
# Norm of the compression to piecewise constant functions (a lower bound of the true norm), exact cell integrals:
#   int_i int_j dx dy/(x-y) = h k(i-j), k(d) = (d+1)log|d+1| - 2 d log|d| + (d-1) log|d-1|.
# K_1, K_2 = suprema over about 4N/L intervals of each length L of a geometric list (a lower bound of the true constants).
# usage: nice -n 10 python3 check_hilbert.py [samples] [N]
import sys
import numpy as np
from tree_lib import phi_loglog, phi_exp, phi_vanish, phi_stairs


def bump_constants(u, v, Phi1, Phi2):
    N = len(u)
    K1 = K2 = 0.0
    for L in sorted(set(int(round(1.4 ** k)) for k in range(0, 40))):
        if L > N:
            break
        st = np.arange(0, N - L + 1, max(1, L // 4))
        idx = st[:, None] + np.arange(L)[None, :]
        for a, b, Phi, which in ((u, v, Phi1, 1), (v, u, Phi2, 2)):
            A, B = a[idx], b[idx].mean(axis=1)
            m = A.max(axis=1)
            ok = (m > 0) & (B > 0)
            if not ok.any():
                continue
            A, B, m = A[ok], B[ok], m[ok]
            lo, hi = np.log(A.mean(axis=1)) - 8, np.log(m) + 8
            for _ in range(45):
                c = (lo + hi) / 2
                big = Phi(A * np.exp(-c)[:, None]).mean(axis=1) > 1
                lo, hi = np.where(big, c, lo), np.where(big, hi, c)
            val = (np.exp(hi) * B).max()
            if which == 1:
                K1 = max(K1, val)
            else:
                K2 = max(K2, val)
    return K1, K2


def cascade(rng, n, s):
    w = np.ones(1)
    for _ in range(n):
        t = rng.beta(s, s, len(w))
        w = np.stack([2 * w * t, 2 * w * (1 - t)], axis=1).ravel()
    return w


if __name__ == '__main__':
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 512
    n = int(np.log2(N))
    rng = np.random.default_rng(7)
    d = np.arange(-N, N + 1).astype(float)
    xl = lambda t: np.where(t == 0, 0.0, t * np.log(np.abs(np.where(t == 0, 1.0, t))))
    k = xl(d + 1) - 2 * xl(d) + xl(d - 1)
    I = np.arange(N)
    K = k[(I[:, None] - I[None, :]) + N]
    x = (I + 0.5) / N
    for name, Phi in {'loglog(0.1)': phi_loglog(0.1), 'exp': phi_exp, 'vanish': phi_vanish, 'stairs': phi_stairs(2.0)}.items():
        worst, w1 = 0.0, None
        fam = [('cascade', cascade(rng, n, s1), cascade(rng, n, s2)) for s1 in (0.3, 1.0, 3.0) for s2 in (0.3, 1.0, 3.0) for _ in range(max(1, M // 9))]
        fam += [('u=1/v cascade', w, 1 / np.maximum(w, 1e-6)) for w in (cascade(rng, n, s) for s in (1.0, 3.0, 8.0))]
        fam += [('power %.2f' % a, np.abs(x - 0.5 + 1e-9) ** (-a), np.abs(x - 0.5 + 1e-9) ** a) for a in (0.5, 0.8, 0.9)]
        fam += [('spike u, v=dist', (I == N // 2) * float(N), np.abs(x - 0.5) + 1.0 / N)]
        for nm, u, v in fam:
            Mx = np.sqrt(v)[:, None] * K * np.sqrt(u)[None, :]
            nr = np.linalg.norm(Mx, 2)
            K1, K2 = bump_constants(u, v, Phi, Phi)
            if nr ** 2 / (K1 + K2) > worst:
                worst, w1 = nr ** 2 / (K1 + K2), (nm, float(round(K1, 3)), float(round(K2, 3)), float(round(nr ** 2, 3)))
        print('%-12s max ||H||^2/(K1+K2) = %.3f   attained by (family, K1, K2, norm^2) = %s;   (||H||^2 unweighted = pi^2 = 9.87)' % (name, worst, w1), flush=True)
