"""Paper audit 2 (version 3): numerical sanity checks for Section 11 of main.tex (evidence only).

(1) Lemma 11.2(a) on the diamond R = R^diamond_N (N = 64): for random spatial centres v and frequency
    centres theta, compare the piece Pi_{a,b}(R; v, theta) (Gauss-Legendre quadrature on theta + D_{a,b},
    exact finite sum over R) with the right side
        (int_{theta_1+S_a} rho_{L1}) (int_{theta_2+S_b} |G_B|) + delta_{a,b}(R triangle (Z x B), v)^{1/2},
    and check the bound of Lemma 11.5 on that delta, 28 Lambda L1/L2 with Lambda = 1.
(2) Theorem 11.17, Step 2, combinatorics: for random rectilinear sets (random cuts whose gaps are either
    <= g or >= G, random union of bounded cell products containing a square), build the clusters, the
    effective cells and the corner v as in (2a)-(2d), and check by brute force on a large box the inclusion
    of (2e): R triangle S lies in (Sigma x Z) u (Z x Sigma') u {|k1-v1| >= G} u {|k2-v2| >= G},
    with G playing the role of M L_1 = M L_2.
usage: python3 numeric_sanity.py > numeric_sanity.txt
"""
import numpy as np

rng = np.random.default_rng(20261209)


def bh(x):
    y = np.pi * np.asarray(x, dtype=float) / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def rho_int(L, lo, hi, n=4000):
    # int_lo^hi rho_L(s) ds, rho_L(s) = 8L(1 - 8L||s||)_+ (periodized triangle)
    s = np.linspace(lo, hi, n + 1)
    d = np.abs(s - np.round(s))
    f = 8 * L * np.clip(1 - 8 * L * d, 0, None)
    return np.trapezoid(f, s)


def shell_nodes(L, theta, n):
    x, w = np.polynomial.legendre.leggauss(n)
    lo, hi = 1.0 / (2 * L), 1.0 / L
    t = (hi - lo) / 2 * x + (hi + lo) / 2
    ww = (hi - lo) / 2 * w
    return np.concatenate([theta + t, theta - t]), np.concatenate([ww, ww])


def diamond(N):
    ks = np.arange(-N, 2 * N + 1)
    k1, k2 = np.meshgrid(ks, ks, indexing="ij")
    R = np.abs(2 * k1 - (N - 1)) + np.abs(2 * k2 - (N - 1)) <= 2 * (N - 1)
    return k1[R], k2[R]


def test_frozen(N=64, trials=40, n=24):
    K1, K2 = diamond(N)
    worst_gap = np.inf
    worst_delta_ratio = 0.0
    for _ in range(trials):
        a = int(rng.integers(3, 5))
        b = int(rng.integers(a + 1, 8))
        L1, L2 = 2.0 ** a, 2.0 ** b
        v = (int(rng.integers(-N // 2, 3 * N // 2)), int(rng.integers(-N // 2, 3 * N // 2)))
        th = rng.random(2)
        w = bh((K1 - v[0]) / L1) * bh((K2 - v[1]) / L2)
        t1, w1 = shell_nodes(L1, th[0], n)
        t2, w2 = shell_nodes(L2, th[1], n)
        E1 = np.exp(2j * np.pi * np.outer(t1, K1))
        E2 = np.exp(2j * np.pi * np.outer(t2, K2))
        F = (E1 * w) @ E2.T
        piece = float(w1 @ np.abs(F) @ w2)
        B = K2[K1 == v[0]]
        gB = bh((B - v[1]) / L2)
        GB = np.exp(2j * np.pi * np.outer(t2, B)) @ gB
        intG = float(w2 @ np.abs(GB))
        r1 = sum(rho_int(L1, th[0] + s * 1 / (2 * L1), th[0] + s * 1 / L1) for s in (1,)) + \
            rho_int(L1, th[0] - 1 / L1, th[0] - 1 / (2 * L1))
        # delta(R triangle (Z x B)) = delta(Z x B) + delta(R) - 2 delta(R cap (Z x B))
        inZB = np.isin(K2, B) if B.size else np.zeros_like(K2, dtype=bool)
        dZB = (16 / 3) * L1 * float((gB ** 2).sum()) / (L1 * L2)
        dR = float((w ** 2).sum()) / (L1 * L2)
        dRZB = float((w[inZB] ** 2).sum()) / (L1 * L2)
        delta = dZB + dR - 2 * dRZB
        rhs = r1 * intG + max(delta, 0.0) ** 0.5
        worst_gap = min(worst_gap, rhs - piece)
        worst_delta_ratio = max(worst_delta_ratio, delta / (28 * L1 / L2))
    print(f"(1) Lemma 11.2(a) on the diamond N={N}, {trials} random (a,b,v,theta): "
          f"min(rhs - piece) = {worst_gap:.4e} (must be >= 0 up to quadrature error); "
          f"max delta/(28 L1/L2) = {worst_delta_ratio:.4f} (must be <= 1)")


def clusters(cuts, g):
    cl = [[cuts[0]]]
    for x in cuts[1:]:
        if x - cl[-1][-1] <= g:
            cl[-1].append(x)
        else:
            cl.append([x])
    return cl


def test_rect(trials=300):
    fails = 0
    for _ in range(trials):
        g, G = int(rng.integers(1, 4)), int(rng.integers(6, 12))
        def cuts():
            p = int(rng.integers(2, 7))
            xs = [int(rng.integers(-30, -10)) + 0.5]
            for _ in range(p - 1):
                xs.append(xs[-1] + (int(rng.integers(1, g + 1)) if rng.random() < 0.4 else int(rng.integers(G, G + 8))))
            return xs
        X, Y = cuts(), cuts()
        cellsX = [(int(X[i] + 0.5), int(X[i + 1] - 0.5)) for i in range(len(X) - 1)]
        cellsY = [(int(Y[i] + 0.5), int(Y[i + 1] - 0.5)) for i in range(len(Y) - 1)]
        lo = int(min(X[0], Y[0])) - 4 * G - 10
        hi = int(max(X[-1], Y[-1])) + 4 * G + 10
        ks = np.arange(lo, hi + 1)
        k1, k2 = np.meshgrid(ks, ks, indexing="ij")
        R = np.zeros_like(k1, dtype=bool)
        for (x0, x1) in cellsX:
            for (y0, y1) in cellsY:
                if rng.random() < 0.5:
                    R |= (k1 >= x0) & (k1 <= x1) & (k2 >= y0) & (k2 <= y1)
        # make sure some long-interval x long-interval cell is in R (the role of Q_N in (2c))
        cx, cy = clusters(X, g), clusters(Y, g)
        if len(cx) < 2 or len(cy) < 2:
            continue
        ix = int(rng.integers(1, len(cx)))
        iy = int(rng.integers(1, len(cy)))
        R |= (k1 > cx[ix - 1][-1]) & (k1 < cx[ix][0]) & (k2 > cy[iy - 1][-1]) & (k2 < cy[iy][0])
        # (2a)-(2d)
        P, Q = len(cx), len(cy)
        Ix = [(-10 ** 9, cx[0][0])] + [(cx[i][-1], cx[i + 1][0]) for i in range(P - 1)] + [(cx[-1][-1], 10 ** 9)]
        Iy = [(-10 ** 9, cy[0][0])] + [(cy[j][-1], cy[j + 1][0]) for j in range(Q - 1)] + [(cy[-1][-1], 10 ** 9)]
        def chi(i, j):
            if i in (0, P) or j in (0, Q):
                return 0
            x = int(Ix[i][0] + 0.5)
            y = int(Iy[j][0] + 0.5)
            return int(R[x - lo, y - lo])
        best = None
        for j in range(Q + 1):
            for i in range(P + 1):
                if chi(i, j):
                    best = (i, j)
                    break
            if best:
                break
        i_s, j_s = best
        v1, v2 = int(Ix[i_s][0] + 0.5), int(Iy[j_s][0] + 0.5)
        S = (k1 >= v1) & (k2 >= v2)
        Sig = (k1 > cx[i_s - 1][0]) & (k1 < cx[i_s - 1][-1])   # strip of the cluster left of I_{i*}
        Sigp = (k2 > cy[j_s - 1][0]) & (k2 < cy[j_s - 1][-1])
        # minimal size of the bounded long intervals used: I_{i*} and I_{i*-1} (if bounded)
        Gx = min([Ix[i][1] - Ix[i][0] for i in (i_s - 1, i_s) if 1 <= i <= P - 1])
        Gy = min([Iy[j][1] - Iy[j][0] for j in (j_s - 1, j_s) if 1 <= j <= Q - 1])
        far = (np.abs(k1 - v1) >= Gx) | (np.abs(k2 - v2) >= Gy)
        bad = (R ^ S) & ~(Sig | Sigp | far)
        fails += int(bad.any())
    print(f"(2) Theorem 11.17 Step (2e) inclusion, {trials} random rectilinear sets: {fails} failures")


if __name__ == "__main__":
    test_frozen()
    test_rect()
