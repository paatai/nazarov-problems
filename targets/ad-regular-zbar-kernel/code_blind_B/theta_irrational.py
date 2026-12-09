"""Computer-assisted check of the irrational-rotation criterion (Lemma A / Corollary in blind_reconstruction_B.md).

IFS: S_i(z) = (1/3) e^{i alpha} z + b_i, b_i = e^{2 pi i i/3}, alpha = 1 (radian): SSC (pieces in disjoint discs
B(b_i, 1/2) inside B(0, 3/2)), sum r_i = 1, and no word w has K o L_w = K (3|w| alpha not in 2 pi Z).
lambda = Lambda_j = e^{-3 i alpha}.  For j = 0, k != j, p = S_k(v_j):
   Xi(k) = f(p) - f(v_j) + sum_{m>=1} lambda^{-m} (f(S_j^m p) - f(v_j)),
   f(x) = int_{E \\ S_{x_1}E} K(x-y) dmu(y)   (mu normalized, x_1 = first letter of x).
If Xi(k) != 0 then T_K is unbounded on L^2(H^1|E) (Theta(k) = lambda^{-1} Xi(k) != 0).
All error terms are bounded rigorously (floating-point rounding aside, ~1e-13 relative).
"""
import numpy as np
from phi_fixed import apply, fixed_point, cylinders, K

ALPHA = 1.0
R0 = 1.5            # B(0, R0) is mapped into itself by every S_i, so E is inside it
DIAM_E = 2 * R0


def make_maps(alpha=ALPHA):
    return [(1 / 3, alpha, False, np.exp(2j * np.pi * i / 3)) for i in range(3)]


def f_with_err(maps, x, letter, depth):
    zE = fixed_point(maps, [0])
    tot, err = 0j, 0.0
    for i in range(len(maps)):
        if i == letter:
            continue
        pts, wts = cylinders(maps, [maps[i]], depth, zE)
        dist = np.abs(x - pts)
        dC = wts * DIAM_E
        assert np.all(dist > dC)
        tot += np.sum(wts * K(x - pts))
        err += np.sum(wts * 3 * dC / (dist - dC) ** 2)
    return tot, err


def xi(maps, j, k, depth=8, M=25):
    lam = np.exp(-3j * maps[j][1])
    vj = fixed_point(maps, [j])
    p = apply(maps[k], vj)
    fv, ev = f_with_err(maps, vj, j, depth)
    fp, ep = f_with_err(maps, p, k, depth)
    total = fp - fv
    err = ep + ev
    q = p
    for m in range(1, M + 1):
        q = apply(maps[j], q)
        fq, eq = f_with_err(maps, q, j, depth)
        total += lam ** (-m) * (fq - fv)
        err += eq + ev
    # tail m > M: |f(S_j^m p) - f(v_j)| <= Lip * |S_j^m p - v_j|, segment inside S_j(B(0,R0)) = B(b_j, R0/3);
    # dist(B(b_j, R0/3), B(b_i, R0/3)) >= sqrt(3) - 2 R0/3 for i != j, and mu(E \ S_j E) = 2/3.
    gap = np.sqrt(3) - 2 * R0 / 3
    lip = 3 * (2 / 3) / gap**2
    tail = sum(lip * (1 / 3) ** m * DIAM_E for m in range(M + 1, M + 200))
    return total, err + tail


if __name__ == "__main__":
    maps = make_maps()
    for depth in (6, 8):
        for k in (1, 2):
            val, err = xi(maps, 0, k, depth=depth)
            print(f"depth={depth} j=0 k={k}: Xi = {val:.8f}   |err| <= {err:.2e}   certified nonzero: {abs(val) > err}")
