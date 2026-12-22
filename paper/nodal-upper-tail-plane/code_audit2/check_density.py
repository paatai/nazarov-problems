# Curated by Paata Ivanisvili
# Proposition 5.1 against the exact determinants (one core).
# (B) covariance (1+|x-y|^2)^(-3/2), m=2, p = e^{-|xi|}/(2 pi): (1.2) holds for every b>1.
# (A) covariance e^{-|x-y|^2/2} (a = 1/2).
# For random clusters we print log(density sup) minus the singular term, divided by k and by k^2.
# For (B) we use (5.1): the bound is n log C + 2(m+1) sum log 1/tanh(alpha d), with one explicit C.
import mpmath as mp, random, math, sys

mp.mp.dps = 120
random.seed(2)

def blocks(kind, d):
    """E of (F,F_1,F_2)(x) times (F,F_1,F_2)(y), d = x - y."""
    a, b = mp.mpf(d[0]), mp.mpf(d[1])
    s = a * a + b * b
    if kind == "B":
        w = 1 + s
        k0, k1, k2 = w ** mp.mpf("-1.5"), -3 * w ** mp.mpf("-2.5"), 15 * w ** mp.mpf("-3.5")
    else:
        e = mp.e ** (-s / 2)
        k0, k1, k2 = e, -e, e
    # K(d)=k0, grad K = k1 d, Hess K = k1 I + k2 d d^T ; E dF(x) F(y) = grad K, E F(x) dF(y) = -grad K
    v = [a, b]
    M = mp.matrix(3, 3)
    M[0, 0] = k0
    for i in range(2):
        M[i + 1, 0] = k1 * v[i]
        M[0, i + 1] = -k1 * v[i]
        for j in range(2):
            M[i + 1, j + 1] = -(k1 * (1 if i == j else 0) + k2 * v[i] * v[j])
    return M

def logdens(kind, pts):
    n = len(pts)
    G = mp.matrix(3 * n, 3 * n)
    for i in range(n):
        for j in range(n):
            B = blocks(kind, (pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]))
            for p in range(3):
                for q in range(3):
                    G[3 * i + p, 3 * j + q] = B[p, q]
    L = mp.cholesky(G)
    ld = 2 * mp.fsum(mp.log(L[i, i]) for i in range(3 * n))
    return float(-ld / 2 - mp.mpf(3 * n) / 2 * mp.log(2 * mp.pi))

def dist(p, q):
    return mp.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)

def cloud(n, R, scale):
    out, c = [], [(random.uniform(-R, R), random.uniform(-R, R)) for _ in range(max(1, n // 4))]
    for _ in range(n):
        x = random.choice(c)
        out.append((mp.mpf(x[0] + scale * random.gauss(0, 1)), mp.mpf(x[1] + scale * random.gauss(0, 1))))
    return out

# (B): constant of (5.1) from the norms: |h^| <= (2pi)^-2 e^{-b|xi|/2} sup int |h|, 1/p = 2 pi e^{|xi|}
b = 2.0
alpha = math.pi / (2 * b)
intp = 2 * math.pi * 2 * math.pi / (b - 1) ** 2            # int e^{-b|xi|}/p
I0 = math.exp(b * b / 4) * math.pi                          # sup_y int |e^{-z.z}| dx
I1 = math.exp(b * b / 4) * (math.pi ** 0.5 * 1.0 + b / 2 * math.pi)  # with factor |z_l| <= |x_l|+b/2
n0 = (2 * math.pi) ** -2 * math.sqrt(intp) * I0
n1 = (2 * math.pi) ** -2 * math.sqrt(intp) * I1
logC = sum(math.log(max(1, v)) for v in (n0, n1, n1))
worst = -1e9
print("(B) log C =", round(logC, 3))
for n in (2, 4, 8, 12, 16, 24):
    for scale in (1.0, 0.1, 0.01):
        for R in (0.02, 0.5, 3):
            P = cloud(n, R, scale)
            ld = logdens("B", P)
            sing = 6 * float(mp.fsum(-mp.log(mp.tanh(alpha * dist(P[i], P[j]))) for i in range(n) for j in range(i)))
            worst = max(worst, (ld - sing) / n - logC)
print("(B) max of (log density - singular term)/n - log C (must be <= 0):", round(worst, 3))

# (A): one ball of radius 2r, k <= 2 r^2: (log density - 6 sum l_r)/k^2 must stay bounded
for r in (1, 1.5, 2, 3):
    k = int(2 * r * r)
    mx = -1e9
    for scale in (2 * r, 0.3, 0.03, 0.003):
        for _ in range(2):
            P = [p for p in cloud(k, 1.2 * r, scale)]
            P = [(max(min(p[0], 1.4 * r), -1.4 * r), max(min(p[1], 1.4 * r), -1.4 * r)) for p in P]
            if len(set(P)) < k:
                P = [(p[0] + mp.mpf(random.random()) * mp.mpf("1e-6"), p[1] + mp.mpf(random.random()) * mp.mpf("1e-6")) for p in P]
            ld = logdens("A", P)
            sing = 6 * float(mp.fsum(mp.log(1 + 3 * r / dist(P[i], P[j])) for i in range(k) for j in range(i)))
            mx = max(mx, (ld - sing) / k ** 2)
    print("(A) r =", r, "k =", k, " max (log density - 6 sum l_r)/k^2 =", round(mx, 3))
