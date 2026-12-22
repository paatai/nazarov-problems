"""Hostile audit A: direct tests of the two lemmas on which everything rests.

(1) Lemma 7.1 for abstract Markov operators: T a random (sub)stochastic matrix, M h = max(h, T h, T' h) with a second random
    kernel T'.  Claim: M^N 1_E >= V_N / max_E V_N with V_N = sum_{j<=N} T^j 1_E.  Worst slack over many random instances.
(2) Lemma (sets) in R^3 for non-radial sets, by FFT on a grid: E = union of small cubes scattered in a ball of density m = 1/M.
    Reported: the largest c with |{M_0^N 1_E >= c M^{-1/3}}| >= c M |E| (it must stay away from 0 when M grows).
    M_0 is replaced by a maximum over finitely many radii (lower bound for M_0).
(3) Lemma 6.2 for random symmetric polygons in normal position in the plane: j k^{(j)}(0), and min of j k^{(j)} on |z| <= c2 sqrt(j),
    compared with the constants of the lemma.
"""
import sys
import numpy as np
from scipy import fft as sfft

def test_markov(rng, trials=4000):
    worst = np.inf
    for _ in range(trials):
        n = rng.integers(3, 9)
        conc = 10**rng.uniform(-1.5, 1)
        T = rng.dirichlet(np.full(n, conc), size=n)
        S = rng.dirichlet(np.full(n, conc), size=n)
        if rng.random() < 0.3:
            T *= rng.uniform(0.5, 1)           # substochastic
        E = rng.random(n) < rng.uniform(0.1, 0.7)
        if not E.any():
            continue
        N = int(rng.integers(1, 25))
        h = E.astype(float); V = h.copy(); P = h.copy()
        for _ in range(N):
            P = T @ P; V = V + P
            h = np.maximum(h, np.maximum(T @ h, S @ h))
        D = V[E].max()
        worst = min(worst, (h - V/D).min())
    return worst

def test_sets(rng, L=96, cases=None, workers=2):
    x = np.fft.fftfreq(L, 1/L)
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    R = np.sqrt(X**2 + Y**2 + Z**2)
    radii = [1.01, 1.5, 2.3, 3.2, 4.5, 6.2, 8.7, 12, 17, 24, 33]
    ker = []
    for r in radii:
        k = (R <= r).astype(np.float32); k /= k.sum()
        ker.append(sfft.rfftn(k, workers=workers))
    out = []
    for (R0, a, frac) in cases:
        # small cubes of side a, on a coarse lattice inside the ball of radius R0, kept with probability frac
        E = np.zeros((L, L, L), np.float32)
        step = 2*a
        for i in range(-int(R0//step), int(R0//step)+1):
            for j in range(-int(R0//step), int(R0//step)+1):
                for k in range(-int(R0//step), int(R0//step)+1):
                    c = np.array([i, j, k])*step
                    if np.linalg.norm(c) + a < R0 and rng.random() < frac:
                        c = c + rng.integers(0, a+1, 3)
                        E[c[0] % L:, :, :][:0]
                        ii = [(c[d] + np.arange(a)) % L for d in range(3)]
                        E[np.ix_(*ii)] = 1
        vol = E.sum()
        if vol == 0:
            continue
        ball = (R <= R0).sum()
        M = ball/vol
        h = E.copy()
        row = [R0, a, frac, round(float(M), 1)]
        for N in range(1, 13):
            H = sfft.rfftn(h, workers=workers)
            new = h.copy()
            for kf in ker:
                new = np.maximum(new, sfft.irfftn(H*kf, s=(L, L, L), workers=workers))
            h = new
            if N in (1, 2, 4, 8, 12):
                v = np.sort(h.ravel())[::-1]
                # largest c with #{h >= c M^{-1/3}} >= c M |E|
                c = np.minimum(v*M**(1/3), np.arange(1, v.size+1)/(M*vol)).max()
                row.append(round(float(c), 3))
        out.append(row)
        print("   R0=%g cube side=%d keep=%.2f  M=%6.1f   c(N=1,2,4,8,12) = %s" % (row[0], row[1], row[2], row[3], row[4:]), flush=True)
    return out

def hull_contains(V, P):
    # symmetric polygon with vertices +-V: gauge = max over facet normals; use support by brute force
    ang = np.sort(np.arctan2(np.r_[V[:, 1], -V[:, 1]], np.r_[V[:, 0], -V[:, 0]]))
    pts = np.r_[V, -V]
    from scipy.spatial import ConvexHull
    h = ConvexHull(pts)
    A = h.equations[:, :2]; b = -h.equations[:, 2]
    return np.all(P @ A.T <= b + 1e-12, axis=1)

def test_logconcave(rng, L=512, box=40.0, bodies=6):
    n = 2
    a_n = n**(-n-1)/(n+2)
    from math import factorial, e, pi
    c2 = (a_n/(e*(1+n*factorial(n+1))))**0.5
    C1 = e/(pi*c2**n); c1 = 1/(2*e*pi*(2*n)**(n/2))
    print("   constants of Lemma 6.2 for n = 2: c1 = %.4g, c2 = %.4g, C1 = %.4g" % (c1, c2, C1))
    dx = box/L
    g = (np.arange(L) - L//2)*dx
    X, Y = np.meshgrid(g, g, indexing="ij")
    P = np.c_[X.ravel(), Y.ravel()]
    for b in range(bodies):
        m = rng.integers(0, 6)
        V = np.r_[np.eye(2), rng.uniform(-1, 1, size=(m, 2))]     # contains +-e_i, inside the unit square: normal position
        k = hull_contains(V, P).reshape(L, L).astype(float)
        k /= k.sum()*dx*dx
        F = sfft.fft2(sfft.ifftshift(k))*dx*dx
        res = []
        for j in (1, 2, 4, 8, 16, 32):
            kj = np.real(sfft.fftshift(sfft.ifft2(F**j)))/dx/dx
            rr = np.sqrt(X**2+Y**2)
            res.append((round(float(j*kj.max()), 3), round(float(j*kj[rr <= max(c2*j**0.5, dx)].min()), 3)))
        print("   polygon with", len(V), "+- vertices: (j max k^(j), j min over |z|<=c2 sqrt j) =", res)

if __name__ == "__main__":
    rng = np.random.default_rng(20261221)
    print("(1) Lemma 7.1, random Markov kernels: min over instances of  M^N 1_E - V_N/D  =", test_markov(rng))
    print("(3) Lemma 6.2 in the plane")
    test_logconcave(rng)
    print("(2) Lemma (sets) in R^3, FFT")
    test_sets(rng, L=int(sys.argv[1]) if len(sys.argv) > 1 else 96,
              cases=[(20, 2, 1.0), (20, 2, 0.4), (20, 2, 0.15), (20, 2, 0.05), (20, 4, 0.3), (20, 6, 0.1), (20, 1, 0.2), (20, 1, 0.05)])
