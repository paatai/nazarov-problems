# Curated by Paata Ivanisvili
# Adversarial test of Lemmas 3.2, 3.3, 4.3(B), 4.1 and Corollary 4.2 on explicit functions (evidence only).
# f(x,y) = eps * (T_D(x/s) T_D(y/s) + lev) with the Chebyshev polynomial T_D: about D^2/2 ovals per sign in the
# square |x|,|y| < s; f is a polynomial, so all its peaks are known exactly.  eps is chosen as large as the growth
# condition of Lemma 4.3 allows: |f| <= 1 on the complex polydisc of radius about r0 = 1.
# For each configuration: (1) property (H) with constant 1/16 and rho_0 = 3r, r = 1/48;
# (2) avg G / (K^{1/2} max(1, avg l)); (3) the existence of X in Corollary 4.2, in the mean over random subsets.
import math
import numpy as np

rng = np.random.default_rng(3)
LOG2 = math.log(2)


def log_cheb(D, R):
    """log T_D(R) for R >= 1 (upper bound for |T_D| on the disc of radius R uses T_D(iR) <= cosh(D arcsinh R))."""
    return D * math.asinh(R) - LOG2 + math.log1p(math.exp(-2 * D * math.asinh(R)))


def peaks(D, s, center):
    # critical points of T_D(x)T_D(y) with |value| = 1: x, y in {cos(j pi/D)}, 1 <= j <= D-1
    c = np.cos(np.arange(1, D) * math.pi / D) * s
    X, Y = np.meshgrid(c, c)
    return np.stack([X.ravel() + center[0], Y.ravel() + center[1]], 1)


def check(clusters, r=1 / 48):
    """clusters: list of (D, s, center).  Far clusters are combined by taking, at each peak, the value that a product
    of the local factors would have; G = log(1/|f|) at the peaks of cluster c is
    log_growth(c) + (cost of the other clusters at distance), the least that Lemma 4.3 can see."""
    pts, G = [], []
    for D, s, cen in clusters:
        P = peaks(D, s, cen)
        g = 2 * log_cheb(D, 1.0 / s)  # |f| <= 1 on the polydisc of radius 1, value eps at the peaks
        pts.append(P)
        G.append(np.full(len(P), g))
    P = np.concatenate(pts)
    G = np.concatenate(G)
    # a single analytic function that carries all clusters is at most as large as each single one, so G only grows
    if len(clusters) > 1:
        tot = sum(2 * log_cheb(D, 1.0 / s) for D, s, _ in clusters)
        for i, (D, s, cen) in enumerate(clusters):
            far = sum(2 * log_cheb(D2, max(1.0, np.linalg.norm(np.subtract(cen, c2)) / s2)) for j, (D2, s2, c2) in enumerate(clusters) if j != i)
            a = sum((c[0] - 1) ** 2 for c in clusters[:i])
            b = a + (D - 1) ** 2
            G[a:b] = tot - far
    K = len(P)
    d = np.sqrt(((P[:, None, :] - P[None, :, :]) ** 2).sum(-1))
    rho0 = 3 * r
    assert d.max() < rho0
    worst = 1e9
    dmin = d[d > 0].min()
    for t in range(0, int(math.log2(rho0 / dmin)) + 2):
        near = d < rho0 * 2.0 ** (-t)
        n = near.sum(1)
        for i in range(K):
            if n[i] >= max(2, math.exp(-t / 2) * K):
                g = np.sort(G[near[i]])[::-1]
                med = g[math.ceil(n[i] / 2) - 1]  # at least half of the points have G >= med
                worst = min(worst, med / ((1 + t) * math.sqrt(n[i]) / 16))
    l = np.log(1 + rho0 / d[~np.eye(K, dtype=bool)])
    ratio = G.mean() / (math.sqrt(K) * max(1, l.mean()))
    return K, worst, ratio


print("clusters (D, s)                    K   (H): least G/needed   avgG/(sqrt K max(1,avg l))")
tests = [
    [(6, 0.01, (0, 0))], [(20, 0.01, (0, 0))], [(30, 1e-3, (0, 0))], [(20, 1e-8, (0, 0))],
    [(20, 0.004, (0, 0)), (10, 1e-5, (0.012, 0))],
    [(12, 1e-3, (0.01, 0)), (12, 1e-6, (-0.01, 0)), (12, 1e-10, (0, 0.01))],
    [(25, 0.005, (0, 0)), (5, 1e-12, (0.01, 0.01))],
    [(8, 10.0 ** (-j), (0.018 * math.cos(j), 0.018 * math.sin(j))) for j in range(3, 11)],
]
for T in tests:
    K, w, q = check(T)
    print("%-34s %5d %12.2f %22.3f" % (str([(D, s) for D, s, _ in T])[:34], K, w, q))
