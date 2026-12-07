"""Hostile audit of constructor B, Theorem E: independent construction of the DP26 size-two weight (arXiv:2611.29784, Sec. 3.1)
from the mass table, with arbitrary predictable biases, and checks of the identities used in Theorem E:
  (i)   ||L f||_W^2 = int (Lp)^2/p + int q (L(pb) - b Lp)^2,  f = V e1 = (p, p b),  ||f||_W^2 = int p = 1;
  (ii)  on F_N:  L(pb) - b Lp = -sqrt(N) sum_k gamma_k X_k omega_{k+1},  gamma_k = sum_{m<=k} (2s)^{-m};
  (iii) int_{F_N} q (...)^2 = s^N * N * E_a[(sum gamma X omega)^2];
  (iv)  [W]^dy over all dyadic intervals (evidence for DP26 Lemma 11: [W] <= C0 N), and the exact ||L_I||_{L^2(W)}.
Single-threaded; cells of length 4^-N.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import numpy as np


def build(N, bias_fn, seed=0):
    rng = np.random.default_rng(seed)
    s = 1 - 1 / N
    n = 4 ** N
    pm = np.zeros(n); qm = np.zeros(n)     # masses per cell (filled on terminal intervals, spread uniformly)
    b = np.zeros(n)
    act = []                                # (j, lo, size, path signs)
    finals = []                             # (cell, path signs)
    # recursion over active intervals: (lo, j, p-mass, q-mass, B, path)
    stack = [(0, 0, 1.0, 1.0, 0.0, ())]
    while stack:
        lo, j, P, Qm, B, path = stack.pop()
        size = 4 ** (N - j); qq = size // 4
        act.append((j, lo, size, path))
        a = bias_fn(path, rng)
        assert 0 <= a <= 0.25
        pI = P / (size / n); qI = Qm / (size / n)
        dI = np.sqrt(pI * qI)
        inc = np.sqrt(N) / dI
        for om, off in ((-1, 0), (1, 2 * qq)):
            # exit grandchild (left child of the half), continuing grandchild (right child)
            pe, qe = P * (1 - s) / 2, Qm * (1 - s) * (1 + om * a) / 2
            pc, qc = P * s / 2, Qm * s * (1 + om * a) / 2
            sl = slice(lo + off, lo + off + qq)
            pm[sl] = pe / qq; qm[sl] = qe / qq; b[sl] = B + om * inc
            if j + 1 < N:
                stack.append((lo + off + qq, j + 1, pc, qc, B + om * inc, path + (om,)))
            else:
                c0 = lo + off + qq          # final interval = one cell
                pm[c0] = pc; qm[c0] = qc; b[c0] = B + om * inc
                finals.append((c0, path + (om,)))
    p = pm * n; q = qm * n                  # densities
    return dict(N=N, s=s, p=p, q=q, b=b, act=act, finals=finals, bias_fn=bias_fn)


def lerner(F, act):
    out = np.zeros_like(F)
    for j, lo, size, _ in act:
        out[lo:lo + size] += F[lo:lo + size].mean(0)
    return out


def check(N, bias_fn, seed=0, norm=True):
    D = build(N, bias_fn, seed)
    p, q, b, act, s = D['p'], D['q'], D['b'], D['act'], D['s']
    n = len(p)
    W = np.zeros((n, 2, 2)); W[:, 0, 0] = 1 / p + q * b * b; W[:, 0, 1] = W[:, 1, 0] = -q * b; W[:, 1, 1] = q
    V = np.linalg.inv(W)
    f = V[:, :, 0]
    assert np.allclose(f[:, 0], p) and np.allclose(f[:, 1], p * b, rtol=1e-9, atol=1e-9 * np.abs(p * b).max())
    Lf = lerner(f, act)
    norm2 = np.einsum('ci,cij,cj->', Lf, W, Lf) / n
    Lp, Lpb = Lf[:, 0], Lf[:, 1]
    split = ((Lp ** 2 / p) + q * (Lpb - b * Lp) ** 2).mean()
    # path quantities on F_N: recompute Lambda_k, X_k, a_k along each final path with a fresh rng replay
    rng = np.random.default_rng(seed)
    # replay the biases in the same order as build(): reconstruct a dict path -> a
    amap = {}
    stack = [()]
    # build() pops from a stack; replay identically
    st = [(0, 0, ())]
    while st:
        lo, j, path = st.pop()
        amap[path] = bias_fn(path, rng)
        for om in (-1, 1):
            if j + 1 < N:
                st.append((0, j + 1, path + (om,)))
    gam = np.array([sum((2 * s) ** -m for m in range(k + 1)) for k in range(N)])
    comm_err = 0.0; FN = 0.0; EaS2 = 0.0; qF = 0.0
    for c0, path in D['finals']:
        Lam = 1.0; S = 0.0
        for k in range(N):
            a = amap[path[:k]]
            X = Lam ** -0.5
            S += gam[k] * X * path[k]
            Lam *= 1 + path[k] * a
        val = Lpb[c0] - b[c0] * Lp[c0]
        comm_err = max(comm_err, abs(val + np.sqrt(N) * S) / (np.sqrt(N) * abs(S) + 1e-300))
        FN += q[c0] * val ** 2 / n
        qF += q[c0] / n
        EaS2 += 2.0 ** -N * Lam * S ** 2        # P_a(path) = 2^-N Lambda_N
    out = dict(pR0=p.mean(), split_err=abs(norm2 - split) / norm2, comm_err=comm_err,
               FN_err=abs(FN - s ** N * N * EaS2) / FN, qF_err=abs(qF - s ** N) / s ** N, norm2=norm2)
    # characteristic over all dyadic intervals
    Qd = 1.0
    for lev in range(2 * N + 1):
        w = W.reshape(2 ** lev, -1, 2, 2).mean(1); v = V.reshape(2 ** lev, -1, 2, 2).mean(1)
        for k in range(2 ** lev):
            ev, U = np.linalg.eigh(w[k]); sq = (U * np.sqrt(ev)) @ U.T
            Qd = max(Qd, np.linalg.eigvalsh(sq @ v[k] @ sq).max())
    out['Q'] = Qd
    if norm:
        from scipy.sparse.linalg import LinearOperator, eigsh
        ev, U = np.linalg.eigh(W)
        Wh = np.einsum('cij,cj,ckj->cik', U, np.sqrt(ev), U); Wmh = np.einsum('cij,cj,ckj->cik', U, 1 / np.sqrt(ev), U)
        T = lambda x: np.einsum('cij,cj->ci', Wh, lerner(np.einsum('cij,cj->ci', Wmh, x.reshape(n, 2)), act)).ravel()
        TT = lambda x: np.einsum('cij,cj->ci', Wmh, lerner(np.einsum('cij,cj->ci', Wh, x.reshape(n, 2)), act)).ravel()
        op = LinearOperator((2 * n, 2 * n), matvec=lambda x: TT(T(x)), dtype=float)
        out['norm'] = np.sqrt(eigsh(op, k=1, which='LA', tol=1e-10, maxiter=5000)[0][0])
    return out


if __name__ == "__main__":
    biases = {
        'zero': lambda path, rng: 0.0,
        'quarter': lambda path, rng: 0.25,
        'random': lambda path, rng: float(rng.uniform(0, 0.25)),
        'pathdep': lambda path, rng: 0.25 if sum(path) >= 0 else 0.05,
    }
    for name, fn in biases.items():
        for N in (4, 5, 6):
            r = check(N, fn, seed=3, norm=(N <= 6))
            print(f"{name:8s} N={N}: p(R0)={r['pR0']:.12f} split err={r['split_err']:.1e} commutator err={r['comm_err']:.1e} "
                  f"F_N err={r['FN_err']:.1e} q(F_N) err={r['qF_err']:.1e} | [W]^dy={r['Q']:.4f} [W]/N={r['Q']/N:.3f} "
                  f"||L_I||={r.get('norm', float('nan')):.4f} ||Lf||_W={np.sqrt(r['norm2']):.4f}", flush=True)
