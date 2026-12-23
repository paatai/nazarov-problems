# Curated by Paata Ivanisvili
# Section 5.2, case (A), a = 1/2 (covariance e^{-|x-y|^2/2}), m = 2.
# (i)  (5.6): for V = span{v_{x,l}}, sup_{h in V, |h|=1} |h(z)|^2 = b(z)^* G^{-1} b(z).  We print the maximum over
#      many z of  ( log sup|h(z)| - |Im z|^2/(2a) + |z|^2/(8a) ) / r^2 ; the paper claims that it is <= C_2.
# (ii) one ball: k = 2 r^2 points on a segment or in a tight cluster, (log density - 6 sum l_r)/k^2 (Step 1).
import mpmath as mp, math, random
mp.mp.dps = 260
random.seed(5)
A = mp.mpf(1) / 2

def vfun(x, z):
    """(v_{x,0}, v_{x,1}, v_{x,2})(z) for complex z, covariance e^{-w.w/2}, w = z - x."""
    w = [z[0] - x[0], z[1] - x[1]]
    e = mp.exp(-(w[0] ** 2 + w[1] ** 2) / 2)
    return [e, w[0] * e, w[1] * e]

def gram(pts):
    n = len(pts)
    G = mp.matrix(3 * n, 3 * n)
    for i in range(n):
        for j in range(n):
            d = [pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]]        # E F^{(l)}(x_i) F^{(l')}(x_j)
            e = mp.exp(-(d[0] ** 2 + d[1] ** 2) / 2)
            B = [[e, -d[0] * e, -d[1] * e],
                 [d[0] * e, (1 - d[0] ** 2) * e, -d[0] * d[1] * e],
                 [d[1] * e, -d[0] * d[1] * e, (1 - d[1] ** 2) * e]]
            for p in range(3):
                for q in range(3):
                    G[3 * i + p, 3 * j + q] = B[p][q]
    return G

def solve_low(L, b):
    n = len(b); y = [mp.mpc(0)] * n
    for i in range(n):
        y[i] = (b[i] - mp.fsum(L[i, j] * y[j] for j in range(i))) / L[i, i]
    return y

def config(kind, k, r):
    if kind == "line":
        return [(mp.mpf(-1.9 * r + 3.8 * r * i / max(1, k - 1)), mp.mpf(0)) for i in range(k)]
    if kind == "tight":
        s = mp.mpf("0.01")
        return [(s * mp.mpf(random.random()), s * mp.mpf(random.random())) for _ in range(k)]
    if kind == "edge":                                   # a cluster at the boundary of B(0,2r)
        s = mp.mpf("0.05")
        return [(mp.mpf(1.9 * r) + s * mp.mpf(random.random()), s * mp.mpf(random.random())) for _ in range(k)]
    return [(mp.mpf(1.4 * r * random.uniform(-1, 1)), mp.mpf(1.4 * r * random.uniform(-1, 1))) for _ in range(k)]

print("  r   k  config   max of (log sup|h| - |Im z|^2/(2a) + |z|^2/(8a))/r^2     (log dens - 6 sum l_r)/k^2")
for r in (1, 1.5, 2, 2.5, 3):
    k = int(2 * r * r)
    for kind in ("line", "tight", "edge", "random"):
        P = config(kind, k, r)
        L = mp.cholesky(gram(P))
        best = -1e9
        for _ in range(60):
            v = 10 ** random.uniform(-0.5, 0.9)
            g = [complex(random.gauss(0, 1), random.gauss(0, 1) * random.choice([0, 1])) for _ in range(2)]
            if random.random() < 0.4:
                g = [1.0, 0.0] if random.random() < 0.5 else [1j, 0.0]
            nn = math.sqrt(sum(abs(c) ** 2 for c in g))
            z = [mp.mpc(c) * (v * r / nn) for c in g]
            b = []
            for x in P:
                b += vfun(x, z)
            y = solve_low(L, b)
            s2 = mp.fsum(abs(c) ** 2 for c in y)
            im2 = sum(mp.im(c) ** 2 for c in z); ab2 = sum(abs(c) ** 2 for c in z)
            best = max(best, float((mp.log(s2) / 2 - im2 / (2 * A) + ab2 / (8 * A)) / (r * r)))
        ld = float(-mp.fsum(mp.log(L[i, i]) for i in range(3 * k)) - mp.mpf(3 * k) / 2 * mp.log(2 * mp.pi))
        sing = 6 * float(mp.fsum(mp.log(1 + 3 * r / mp.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1])) for i in range(k) for j in range(i)))
        print(f"{r:4} {k:3}  {kind:7} {best:10.3f} {'':40} {(ld - sing) / k ** 2:8.3f}", flush=True)
