"""Characteristic of the DP size-three weight for large N via an exact 3x3 recursion (self-similarity).

model(n, N): root with n remaining steps, p = P/sqrt(N), b = beta (local coordinates).
Self-similarity used (checked in model.py against brute force):
  W(p, s + t) = M(s)^T W(p, t) M(s),   W(2p, t/sqrt2) = (1/2) K^{-1} W(p, t) K^{-1},  K = diag(1, 2^{-1/2}, 1/2),
  V(p, s + t) = M(s)^{-1} V(p, t) M(s)^{-T}, V(2p, t/sqrt2) = 2 K V(p, t) K.
Averages: <X>_n = (1/4) sum_s X(1/sqrt N, s) + (1/4) sum_s [continuing quarter average], s = +-1.
Characteristic of an active interval at step j = char of root of model(N-j, N); halves likewise.
"""
import numpy as np
import sys


def Mmat(t):
    return np.array([[1.0, 0.0, 0.0], [-t, 1.0, 0.0], [t * t / 2.0, -t, 1.0]])


def Wpt(p, t):
    M = Mmat(t)
    return M.T @ np.diag([1 / p, 1.0, p]) @ M


def Vpt(p, t):
    Mi = Mmat(-t)
    return Mi @ np.diag([p, 1.0, 1 / p]) @ Mi.T


def lam_max(Wa, Va):
    ew, U = np.linalg.eigh(Wa)
    R = U @ np.diag(np.sqrt(ew)) @ U.T
    return np.linalg.eigvalsh(R @ Va @ R).max()


K = np.diag([1.0, 2 ** -0.5, 0.5])
Ki = np.diag([1.0, 2 ** 0.5, 2.0])


def run(N, verbose=False):
    p0 = 1 / np.sqrt(N)
    Wn = Wpt(p0, 0.0)  # model(0): constant p0, b=0
    Vn = Vpt(p0, 0.0)
    best = 1.0
    besttr = 3.0
    where = None
    for n in range(1, N + 1):
        Wc = 0.5 * Ki @ Wn @ Ki  # average over a continuing quarter, before the shift by s
        Vc = 2.0 * K @ Vn @ K
        Wq = {}
        Vq = {}
        for s in (-1.0, 1.0):
            M = Mmat(s)
            Mi = Mmat(-s)
            Wq[s] = M.T @ Wc @ M
            Vq[s] = Mi @ Vc @ Mi.T
        We = {s: Wpt(p0, s) for s in (-1.0, 1.0)}
        Ve = {s: Vpt(p0, s) for s in (-1.0, 1.0)}
        Wnew = 0.25 * (We[-1] + We[1] + Wq[-1] + Wq[1])
        Vnew = 0.25 * (Ve[-1] + Ve[1] + Vq[-1] + Vq[1])
        lr = lam_max(Wnew, Vnew)
        tr = np.trace(Wnew @ Vnew)
        if lr > best:
            best, where = lr, ('active', N - n)
        besttr = max(besttr, tr)
        for s in (-1.0, 1.0):
            Wh = 0.5 * (We[s] + Wq[s])
            Vh = 0.5 * (Ve[s] + Vq[s])
            lh = lam_max(Wh, Vh)
            besttr = max(besttr, np.trace(Wh @ Vh))
            if lh > best:
                best, where = lh, ('half', N - n, s)
        Wn, Vn = Wnew, Vnew
    return best, besttr, where


if __name__ == "__main__":
    Ns = [2, 3, 4, 5, 6, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000]
    for N in Ns:
        best, besttr, where = run(N)
        print(f"N={N}: [W]^dy={best:.6f}  [W]/N={best / N:.6f}  max tr={besttr:.4f} tr/N={besttr / N:.4f}  at {where}")
        sys.stdout.flush()
