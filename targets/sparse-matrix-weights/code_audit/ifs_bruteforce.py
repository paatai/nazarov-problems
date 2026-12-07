"""Validation of ifs_testing.py: realize the self-similar weight to depth k on a dyadic grid (deepest S-intervals completed
by DPTV Lemma 3.4 with the exact infinite-depth averages), then compute by brute force
  [W]^dy over all dyadic intervals,  ||L_{S<=k}||_{L^2(W)},  and the testing value at I0, and compare with ifs_testing.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ifs_testing import analyse, truncated_testing, gadget, msqrt, herm
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_audit'))
from bruteforce_check import stop_completion


def realize(A1, A2, g1, g2, k):
    r = analyse(A1, A2, g1, g2)
    w, v = r['w'], r['v']
    D = 2 * k + 1
    cells = np.zeros((2 ** D, 2, 2))
    S = []

    def fill(lev, i, val):
        sh = D - lev
        cells[i << sh:(i + 1) << sh] = val

    def rec(lev, i, C, depth):
        S.append((lev, i))
        Ci = np.linalg.inv(C)
        if depth == k:
            Wp, Wm = stop_completion(C.T @ w @ C, Ci @ v @ Ci.T)
            fill(lev + 1, 2 * i + 1, Wp); fill(lev + 1, 2 * i, Wm)
            return
        for q, (g, a) in enumerate(((g1, A1), (g2, A2))):
            # gadget quarter index 4i + 2q, S-child quarter 4i + 2q + 1
            gw, gv = C.T @ g[0] @ C, Ci @ g[1] @ Ci.T
            Wp, Wm = stop_completion(gw, gv)
            gi = 4 * i + 2 * q
            fill(lev + 3, 2 * gi + 1, Wp); fill(lev + 3, 2 * gi, Wm)
            rec(lev + 2, 4 * i + 2 * q + 1, a @ C, depth + 1)
    rec(0, 0, np.eye(2), 0)
    return cells, S, r


def brute(cells, S):
    D = int(np.log2(len(cells)))
    a2 = 0.0
    for lev in range(D + 1):
        for i in range(2 ** lev):
            sh = D - lev
            blk = cells[i << sh:(i + 1) << sh]
            w = blk.mean(axis=0); v = np.linalg.inv(blk).mean(axis=0)
            s = msqrt(w)
            a2 = max(a2, np.linalg.eigvalsh(herm(s @ v @ s)).max())
    n = 2 ** D
    T = np.zeros((n, n))
    for (lev, i) in S:
        sh = D - lev
        T[i << sh:(i + 1) << sh, i << sh:(i + 1) << sh] += 1.0 / (2 ** sh)
    Wh = np.zeros((2 * n, 2 * n)); Wmh = np.zeros((2 * n, 2 * n))
    for c in range(n):
        ev, U = np.linalg.eigh(cells[c])
        Wh[2*c:2*c+2, 2*c:2*c+2] = (U * np.sqrt(ev)) @ U.T
        Wmh[2*c:2*c+2, 2*c:2*c+2] = (U / np.sqrt(ev)) @ U.T
    TT = np.kron(T, np.eye(2))
    nrm = np.linalg.norm(Wh @ TT @ Wmh, 2)
    # testing at I0: f = V 1_{I0} e, ratio ||L f||_W^2 / ||1_{I0} e||_V^2, maximized over e (2x2 gen. eigenproblem)
    V = np.linalg.inv(cells)
    F = np.zeros((2 * n, 2))
    for c in range(n):
        F[2*c:2*c+2, :] = V[c]
    LF = TT @ F
    Wb = np.zeros((2 * n, 2 * n))
    for c in range(n):
        Wb[2*c:2*c+2, 2*c:2*c+2] = cells[c] / n
    num = LF.T @ Wb @ LF
    den = V.mean(axis=0)
    test = np.sqrt(np.linalg.eigvals(np.linalg.solve(den, num)).real.max())
    return a2, nrm, test


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    A1 = np.eye(2) * 1.2 + 0.3 * rng.standard_normal((2, 2))
    A2 = np.eye(2) * 1.1 + 0.3 * rng.standard_normal((2, 2))
    g1 = gadget(np.eye(2) + 0.3 * rng.standard_normal((2, 2)), 1.0, 5.0, 0.7)
    g2 = gadget(np.eye(2) + 0.3 * rng.standard_normal((2, 2)), 2.0, 3.0, -0.4)
    for k in (2, 3, 4):
        cells, S, r = realize(A1, A2, g1, g2, k)
        a2, nrm, test = brute(cells, S)
        print(f"k={k}: [W]^dy brute={a2:.6f} formula={r['a2']:.6f} | testing at I0 brute={test:.6f} recursion={truncated_testing(A1, A2, g1, g2, k):.6f} | ||L_S|| brute={nrm:.6f}")
