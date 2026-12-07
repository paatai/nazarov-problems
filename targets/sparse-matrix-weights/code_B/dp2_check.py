"""Checks for Theorem E (constructor_B.md, Sec. 4): the Lerner operator of the active family on the real 2x2 weight of
Domelevo-Petermichl, arXiv:2611.29784, Sec. 3 (weight built by code_audit/dp26_weight_test.py).

f = V e_1 = (p, p b);  ||L f||_W^2 = int (Lp)^2/p + int q (L(pb) - b Lp)^2, and on F_N (final continuing cells)
    L(pb) - b Lp = -sqrt(N) sum_k gamma_k X_k w_{k+1},   gamma_k = sum_{m<=k} (2s)^{-m},  X_k = Lambda_k^{-1/2}.

modes:
  identity  brute force on 4^N cells (N=3..6): the commutator identity on F_N, the norm split, p(R_0) = 1
  moments   exact path enumeration (N <= 20): E_P Z_N^2, E_a (sum gamma X w)^2, and the F_N part of ||L f||_W^2
  bellman   value iteration m_N = sup E Z_N^2 on a large grid (DP26 Lemma 10 predicts m_N >= c N log N)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

sys.dont_write_bytecode = True  # never write a cache into code_audit/
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit'))
from dp26_weight_test import build, grid_weight  # noqa: E402


def position(k, j):
    x = 0
    for t in range(j):
        x = 4 * x + 2 * ((k >> (j - 1 - t)) & 1) + 1
    return x


def lerner(F, N):
    out = np.zeros_like(F)
    for j in range(N):
        size = 4 ** (N - j)
        for k in range(2 ** j):
            sl = slice(position(k, j) * size, (position(k, j) + 1) * size)
            out[sl] += F[sl].mean()
    return out


def path_arrays(D):
    """per final path k: omega_{t+1}, X_t, gamma_t (t < N) and Z_N, Lambda_N."""
    N, s = D['N'], D['s']
    K = np.arange(2 ** N)
    om = np.stack([2.0 * ((K >> (N - 1 - t)) & 1) - 1 for t in range(N)], 1)
    X = np.stack([D['Lam'][t][K >> (N - t)] ** -0.5 for t in range(N)], 1)
    a = np.stack([D['a'][t][K >> (N - t)] for t in range(N)], 1)
    gam = np.array([sum((2 * s) ** -m for m in range(t + 1)) for t in range(N)])
    Z = np.zeros(2 ** N)
    for t in range(N):
        Z = (Z + a[:, t]) * np.sqrt(1 + om[:, t] * a[:, t])
    return om, X, a, gam, Z, D['Lam'][N]


def identity(N, bias):
    D = build(N, bias)
    Wc = grid_weight(D)
    q = Wc[:, 1, 1]
    b = -Wc[:, 0, 1] / q
    p = 1 / (Wc[:, 0, 0] - q * b * b)
    Lp, Lpb = lerner(p, N), lerner(p * b, N)
    Lf = np.stack([Lp, Lpb], 1)
    norm2 = np.einsum('ni,nij,nj->n', Lf, Wc, Lf).mean()
    split = ((Lp ** 2 / p) + q * (Lpb - b * Lp) ** 2).mean()
    om, X, a, gam, Z, Lam = path_arrays(D)
    final = np.array([position(k, N) for k in range(2 ** N)])
    comm = (Lpb - b * Lp)[final]
    formula = -np.sqrt(N) * (gam[None, :] * X * om).sum(1)
    FN = (q[final] * comm ** 2).sum() * 4.0 ** -N
    FN_formula = D['s'] ** N * N * np.mean(Lam * formula ** 2 / N)
    return dict(pR0=p.mean(), split_err=abs(norm2 - split) / norm2, comm_err=np.abs(comm - formula).max() / np.abs(formula).max(),
                FN_err=abs(FN - FN_formula) / FN, norm2=norm2, FN=FN)


def moments(N, bias):
    D = build(N, bias)
    s = D['s']
    K = np.arange(2 ** N)
    S = np.zeros(2 ** N); Dr = np.zeros(2 ** N); Z = np.zeros(2 ** N); asum = 0.0
    for t in range(N):
        node = K >> (N - t)
        om = 2.0 * ((K >> (N - 1 - t)) & 1) - 1
        X = D['Lam'][t][node] ** -0.5
        a = D['a'][t][node]
        g = sum((2 * s) ** -m for m in range(t + 1))
        S += g * X * om
        Dr += g * X * a
        Z = (Z + a) * np.sqrt(1 + om * a)
        asum += a.mean()
    Lam = D['Lam'][N]
    EZ2 = np.mean(Z ** 2)
    ES2 = np.mean(Lam * S ** 2)
    drift = np.mean(Lam * Dr ** 2)
    return dict(EZ2_over_N=EZ2 / N, ES2_over_N=ES2 / N, drift_over_N=drift / N,
                FN_over_N2=s ** N * ES2 / N, a_mean=asum / N)


def bellman(Ns, zmax, nz, na=101):
    z = np.linspace(0.0, zmax, nz)
    A = np.linspace(0.0, 0.25, na)
    v = z ** 2
    out = {}
    for k in range(1, max(Ns) + 1):
        zp = (z[:, None] + A[None, :]) * np.sqrt(1 + A[None, :])
        zm = (z[:, None] + A[None, :]) * np.sqrt(1 - A[None, :])
        # beyond the grid extend v by its last secant (v is convex and asymptotically quadratic)
        slope = (v[-1] - v[-2]) / (z[-1] - z[-2])
        ext = lambda y: np.where(y <= zmax, np.interp(y, z, v), v[-1] + slope * (y - zmax))
        val = 0.5 * (ext(zp) + ext(zm))
        idx = np.argmax(val, axis=1)
        v = val[np.arange(nz), idx]
        if k in Ns:
            out[k] = (v[0], A[idx[0]], A[idx[nz // 2]])
    return out


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else 'identity'
    if mode == 'identity':
        for bias in ('bellman', 'random', 'zero'):
            for N in (3, 4, 5, 6):
                r = identity(N, bias)
                print(f"{bias:8s} N={N}: p(R0)={r['pR0']:.12f} split err={r['split_err']:.1e} commutator err={r['comm_err']:.1e} "
                      f"F_N part err={r['FN_err']:.1e} ||Lf||^2={r['norm2']:.6f} F_N part={r['FN']:.6f}", flush=True)
    elif mode == 'moments':
        for bias in ('bellman', 'max', 'zero'):
            for N in (4, 8, 12, 16, 20):
                r = moments(N, bias)
                print(f"{bias:8s} N={N:2d}: E_P Z^2/N={r['EZ2_over_N']:.4f}  E_a S^2/N={r['ES2_over_N']:.4f}  "
                      f"E_a drift^2/N={r['drift_over_N']:.4f}  F_N part/N^2={r['FN_over_N2']:.4f}  mean a={r['a_mean']:.4f}", flush=True)
    elif mode == 'bellman':
        Ns = [16, 64, 256, 1024, 4096]
        zmax = float(sys.argv[2]) if len(sys.argv) > 2 else 2000.0
        nz = int(sys.argv[3]) if len(sys.argv) > 3 else 20001
        res = bellman(Ns, zmax, nz)
        for N in Ns:
            m, a0, amid = res[N]
            print(f"N={N:5d}: m_N/N={m / N:.4f}  m_N/(N log N)={m / (N * np.log(N)):.4f}  a*(0)={a0:.4f}  a*(zmax/2)={amid:.4f}", flush=True)
