# Curated by Paata Ivanisvili
"""A sufficient plan whose needles MUST cross (audit, section 13).

Gap G1 = (0,1)^2 (rescaled).  The plan gives information only on the horizontal needles
[(0,y),(1,y)], 0<=y<=c, and on the vertical needles [(x,0),(x,1)], 0<=x<=c, and on their initial pieces.
Claim: P = W = (1-c)^2 + 2 delta c  for delta <= 1-c, but every decomposition whose needles are
pairwise disjoint has value >= (1-c) + delta c, which is larger if delta < 1-c.

Linear program on an N x N grid (cells with constant beta): primal value with both families, and with
only one of them.  Then the parameters of the full example for the uniform measure on a square, kappa=1/2.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def lp(N, c, delta, horiz=True, vert=True):
    m = int(round(c * N))
    ncon = (int(horiz) + int(vert)) * m * N
    A = lil_matrix((ncon, N * N))
    rhs = np.zeros(ncon)
    k = 0
    for fam, on in (("h", horiz), ("v", vert)):
        if not on:
            continue
        for j in range(m):
            for t in range(1, N + 1):            # initial piece of length t/N
                for i in range(t):
                    A[k, i * N + j if fam == "h" else j * N + i] = 1.0 / N
                rhs[k] = delta * t / N
                k += 1
    res = linprog(-np.ones(N * N) / N ** 2, A_ub=A.tocsr(), b_ub=rhs, bounds=(0, 1))
    return -res.fun


if __name__ == "__main__":
    for c, delta in ((0.5, 0.25), (0.5, 0.4), (0.25, 0.6), (0.125, 0.8)):
        both, one = lp(16, c, delta), lp(16, c, delta, vert=False)
        print(f"c={c}, delta={delta}: both families {both:.6f} (formula {(1-c)**2+2*delta*c:.6f}); "
              f"one family {one:.6f} (formula {1-c+delta*c:.6f})")
    print("uniform measure on a square, kappa=1/2 (its best exponent): u=mu(C), v=1-u, v1=mu(G1), v2=mu(G2)")
    for delta in (0.25, 0.4, 0.6, 0.8):
        c = (1 - delta) / 2
        for v in (0.05, 0.2):
            b = (delta * np.sqrt(1 - v) + 1 - delta) ** 2
            w1, wd = (1 - c) ** 2 + 2 * delta * c, 1 - c + delta * c
            v1 = (1 - b - delta * v) / (w1 - delta)
            print(f"  delta={delta}, v={v}: 1-phi = {1-b:.8f}, v1 = {v1:.3e} (<= v: {v1 <= v}), "
                  f"value of the plan = {delta*(v-v1)+w1*v1:.8f}, with disjoint needles >= {delta*(v-v1)+wd*v1:.8f}")
