"""Independent cross-check of the certified values in touching_T4.txt / touching_T4R.txt (constructor C).

Method (different from the certified cylinder refinement): replace mu by the point masses
mu_L = sum_{|u|=L} r_u delta_{S_u(c)} (c = barycentre), keep only the cylinders E_u not contained in E_w
(i.e. u does not start with w; for L >= |w|), and sum K(x_w - S_u(c)) r_u.  The first-order Taylor term vanishes
cylinder by cylinder, so the error is O(sum r_u^3 / dist^3) = O(4^{-2L}) here; no rigorous bound is claimed.
Output: crosscheck_T4.txt
"""
import time

import numpy as np


def points(maps, L):
    a = np.array([m[0] for m in maps], dtype=complex)
    b = np.array([m[1] for m in maps], dtype=complex)
    r = np.abs(a)
    c = 0j
    for _ in range(2000):
        c = np.sum(r * (a * c + b))
    A = np.array([1 + 0j])
    B = np.array([0j])
    W = np.zeros((1, 0), dtype=np.int8)
    for _ in range(L):
        A2 = (A[:, None] * a[None, :]).ravel()
        B2 = (A[:, None] * b[None, :] + B[:, None]).ravel()
        W = np.concatenate([np.repeat(W, len(maps), axis=0),
                            np.tile(np.arange(len(maps), dtype=np.int8), len(A))[:, None]], axis=1)
        A, B = A2, B2
    return A * c + B, np.abs(A), W


def phi(maps, w, L):
    pts, wts, W = points(maps, L)
    aw, bw = 1 + 0j, 0j
    for j in w:
        aw, bw = aw * maps[j][0], aw * maps[j][1] + bw
    x = bw / (1 - aw)
    keep = ~np.all(W[:, :len(w)] == np.array(w, dtype=np.int8)[None, :], axis=1)
    d = x - pts[keep]
    return np.sum(wts[keep] * np.conj(d) / d ** 2), np.sum(wts[keep] / d)


def main():
    t0 = time.time()
    T4 = [(0.25, 0), (0.25, 0.25 + 0.25j), (0.25, 0.75 + 0.75j), (0.25, 0.75)]
    T4R = [(0.25, 0), (-0.25, 0.5 + 0.5j), (0.25, 0.75 + 0.75j), (0.25, 0.75)]
    out = ["== cross-check by level-L point masses at cylinder barycentres (no rigorous bound)"]
    for name, maps, words in [("T4", T4, [(1,), (1, 0), (1, 3)]), ("T4R", T4R, [(1, 1), (1, 0, 1), (1, 1, 3)])]:
        for w in words:
            vals = []
            for L in (7, 8, 9):
                PK, PC = phi(maps, w, L)
                vals.append((L, PK, PC))
            s = "; ".join("L=%d: Phi_K=%+.9f%+.9fi" % (L, PK.real, PK.imag) for L, PK, _ in vals)
            out.append("%s w=%s  %s" % (name, ''.join(map(str, w)), s))
    out.append("certified (touching_T4.txt / touching_T4R.txt): T4 w=1 -0.6186663362-0.3996144966i; w=10 -1.1632608914+0.2610892109i;"
               " w=13 +0.6605593094-0.7376051932i; T4R w=11 0; w=101 +0.0783542038-0.2398408415i; w=113 +0.6294925537-0.8476235207i")
    out.append("elapsed %.1f s" % (time.time() - t0))
    with open(__file__.replace('.py', '.txt'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
