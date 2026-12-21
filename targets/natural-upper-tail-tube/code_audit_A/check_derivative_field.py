"""Curated by Paata Ivanisvili.
Evidence only, for Theorem 7 (zeros of hat q allowed): the field G = d_1 F in the plane, F with covariance (4+|x|^2)^(-3/2), so that the
spectral density of G is const*xi_1^2 exp(-2|xi|), which vanishes on a line.  Checks:
 (a) det Cov(G, grad G) at n points stays positive, and its exponent in the scale eps of a collinear cluster (direction e_1 or e_2) is
     compared with the exponent 2E n(n-1)/2 = 27 n(n-1) of Theorem 7 (m=2, g=1, E=(m+1)(g+2)^2=27 for the density, 2E for det);
 (b) points on a long line in the direction e_1 (where G is a derivative, so sums of G telescope): log det/n stays bounded below.
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 150
x, y = sp.symbols("x y", real=True)
K = (4 + x**2 + y**2) ** sp.Rational(-3, 2)
base = -sp.diff(K, x, 2)                      # E G(p) G(q) = -K_11(p-q)
ops = [lambda f: f, lambda f: sp.diff(f, x), lambda f: sp.diff(f, y)]
fun = {}
for a in range(3):
    for b in range(3):
        e = ops[b](ops[a](base)) * (-1 if b else 1)   # derivative in the second variable gives a sign
        fun[a, b] = sp.lambdify((x, y), sp.simplify(e), "mpmath")


def logdet(pts):
    N = 3 * len(pts)
    M = mp.matrix(N, N)
    for i, p in enumerate(pts):
        for j, q in enumerate(pts):
            for a in range(3):
                for b in range(3):
                    M[3 * i + a, 3 * j + b] = fun[a, b](p[0] - q[0], p[1] - q[1])
    L = mp.cholesky(M)
    return 2 * sum(mp.log(L[i, i]) for i in range(N))


print("(a) exponent of eps: n, measured (dir e1), measured (dir e2), generic value 5n(n-1), Theorem 7: 27 n(n-1)")
for n in (2, 3, 4):
    out = []
    for d in ((1, 0), (0, 1)):
        v = []
        for e in (mp.mpf(10) ** -5, mp.mpf(10) ** -6):
            v.append(logdet([(e * d[0] * (i + mp.mpf(i * i) / 10), e * d[1] * (i + mp.mpf(i * i) / 10)) for i in range(n)]))
        out.append(float((v[0] - v[1]) / mp.log(10)))
    print("   %d  %10.4f  %10.4f  %6d  %6d" % (n, out[0], out[1], 5 * n * (n - 1), 27 * n * (n - 1)))
print("(b) n points on the line R e_1 with step 1/2 and step 2: logdet/n")
for step in (mp.mpf(1) / 2, mp.mpf(2)):
    print("   step", step, [round(float(logdet([(step * i, mp.mpf(0)) for i in range(n)]) / n), 3) for n in (2, 4, 8, 16, 24)])
