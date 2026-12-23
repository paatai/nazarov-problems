# Curated by Paata Ivanisvili
# Numerical checks for constructor_A.md (N012). Nothing here is used in the proofs.
import math, random
import numpy as np
from mpmath import mp, mpf, findroot, log, exp, sqrt

# 1. Theorem B (ii): the comb. Value iteration on a grid of step 1/8 with all grid chords.
n = 8; h = 1.0 / n; W = 6 * n + 1; H = 2 * n + 1
D = np.zeros((W, H), bool); g = np.full((W, H), -np.inf)
for i in range(-3 * n, 3 * n + 1):
    for j in range(H):
        if j >= n or abs(i) <= n // 2 or abs(i) >= 2 * n:
            D[i + 3 * n, j] = True
            inO = abs(i) >= 2 * n and j <= n
            g[i + 3 * n, j] = -((i * h) ** 2 + (j * h) ** 2) if inO else -20.0
shifts = [(a, b) for a in range(-3 * n, 3 * n + 1) for b in range(-n, n + 1) if a > 0 or (a == 0 and b > 0)]
B = g.copy()
for sweep in range(400):
    N = B.copy()
    for a, b in shifts:
        ia, ib = abs(a), abs(b)
        c = (slice(ia, W - ia), slice(ib, H - ib))
        p = (slice(ia + a, W - ia + a), slice(ib + b, H - ib + b))
        m = (slice(ia - a, W - ia - a), slice(ib - b, H - ib - b))
        N[c] = np.where(D[c], np.maximum(N[c], 0.5 * (B[p] + B[m])), N[c])
    change = np.max(N[D] - B[D]); B = N
    if change < 1e-12: break
gaps = [(-4 - (j * h) ** 2 - (1 - j * h) ** 2 * abs(i * h)) - B[i + 3 * n, j] for i in range(-n // 2, n // 2 + 1) for j in range(n)]
print("comb: min of bound - B on M:", min(gaps), " B(0,y)=-4-y^2:", all(abs(B[3 * n, j] + 4 + (j * h) ** 2) < 1e-12 for j in range(n)))

# 2. Theorem B (i): moments of the step functions phi_n and the value of b_eps.
eps = 0.99; a = 0.5 * (math.log(2) + eps / math.sqrt(2))
for nn in (5, 20, 60):
    vals = [(2.0 ** (-k - 1), a * k) for k in range(nn)] + [(2.0 ** (-nn - 1), a * (nn + 1) + sg * math.sqrt(2) * a) for sg in (1, -1)]
    print("BMO: n", nn, "moments", sum(w * v for w, v in vals) - a, sum(w * v * v for w, v in vals) - 3 * a * a, "<e^phi>", sum(w * math.exp(v) for w, v in vals))
r = math.sqrt(eps ** 2 - 2 * a * a); print("BMO: b_eps at (a,3a^2):", (1 - r) / (1 - eps) * math.exp(a + r - eps))

# 3. Theorem C (b): discrete inequality for 16 sqrt(uv) - 4uv.
random.seed(1); W0 = lambda u, v: 16 * math.sqrt(u * v) - 4 * u * v; worst = 1e9
for _ in range(200000):
    u = math.exp(random.uniform(-3, 3)); v = random.random() / u; x = random.uniform(-u, u); y = random.uniform(-v, v)
    if (u + x) * (v + y) <= 1 and (u - x) * (v - y) <= 1:
        worst = min(worst, W0(u, v) - 0.5 * (W0(u + x, v + y) + W0(u - x, v - y)) - 4 * abs(x * y))
print("two weights: min slack", worst)

# 4. Theorem C (d): exponents, Hessian of V_p by finite differences, bounds, staircase.
mp.dps = 40
for C in (mpf('1.05'), mpf(4) / 3, mpf(3), mpf(50)):
    a = findroot(lambda t: (1 - t) * exp(t) - 1 / C, (mpf('0.01'), mpf('0.9999')), solver='anderson', maxsteps=200)
    lam = 1 + sqrt(1 - 1 / C); p = (log(2) / log(lam) + 1 / a) / 2; A = exp(-p * a) / (1 - p * a)
    sig = lambda q: findroot(lambda s: C * (1 + s) * exp(-s) - q, (-a, mpf('-1e-12')), solver='anderson', maxsteps=300, tol=1e-50)
    def V(x1, x2):
        s = sig(x1 * exp(-x2)); return A * exp(p * (x2 - s)) * (1 + p * s)
    x2 = mpf('0.3'); q = 1 + (C - 1) * mpf('0.6'); x1 = q * exp(x2); s0 = sig(q); d = mpf('1e-8')
    V11 = (V(x1 + d, x2) - 2 * V(x1, x2) + V(x1 - d, x2)) / d ** 2; V22 = (V(x1, x2 + d) - 2 * V(x1, x2) + V(x1, x2 - d)) / d ** 2
    K = A * p * p * (p - 1) * exp(p * (x2 - s0)) / s0; e = exp(s0 - x2) / C
    k = [A * C ** (-p) * (1 + p * s) / (1 + s) ** p for s in [-a + a * mpf(i) / 200 for i in range(201)]]
    mu = mpf(2) ** (1 / p); nn = 30; m = mu ** nn / (2 - mu); dd = sqrt(m * m - mu ** (2 * nn + 2))
    wp = sum(mpf(2) ** (-j - 1) * mu ** (p * j) for j in range(nn)) + mpf(2) ** (-nn) * ((m + dd) ** p + (m - dd) ** p) / 2
    print("inverse Hoelder: C", float(C), "p_d", float(log(2) / log(lam)), "< p", float(p), "< 1/a", float(1 / a), "Hessian errors", float(abs(V11 / (K * e * e) - 1)), float(abs(V22 / K - 1)),
          "V/x1^p from", float(k[0]), "to", float(k[-1]), "monotone", all(k[i] < k[i + 1] for i in range(200)), "<w_30^p>", float(wp))

# 5. Theorem A on D=[-1,1], f(x,a)=k(x)a^2, F(x,a)=int(1-|t|)k(x+ta)dt a^2, bonus g:
#    value iteration for B against the solution of the obstacle problem (V+P = concave envelope of g+P, P''=2k).
n = 80; x = np.linspace(-1, 1, 2 * n + 1); h = x[1] - x[0]
k = lambda t: 1.5 + np.sin(5 * t); g = 0.8 * np.cos(7 * x) - 0.5 * x
F = np.zeros((2 * n + 1, n + 1))
for m in range(1, n + 1):
    al = m * h; t = (np.arange(-20 * m, 20 * m) + 0.5) / (20.0 * m)
    for i in range(m, 2 * n + 1 - m):
        F[i, m] = np.mean((1 - abs(t)) * k(x[i] + t * al)) * 2 * al * al
B = g.copy()
for it in range(20000):
    N = B.copy()
    for m in range(1, n + 1):
        N[m:2 * n + 1 - m] = np.maximum(N[m:2 * n + 1 - m], 0.5 * (B[2 * m:] + B[:2 * n + 1 - 2 * m]) + F[m:2 * n + 1 - m, m])
    change = np.max(N - B); B = N
    if change < 1e-12: break
xs = np.linspace(-1, 1, 200001); dx = xs[1] - xs[0]; kk = 2 * k(xs)
I1 = np.concatenate([[0], np.cumsum((kk[1:] + kk[:-1]) / 2) * dx]); I2 = np.concatenate([[0], np.cumsum((I1[1:] + I1[:-1]) / 2) * dx])
P = np.interp(x, xs, I2); G = g + P; hull = []
for i in range(2 * n + 1):
    while len(hull) >= 2 and (G[hull[-1]] - G[hull[-2]]) * (x[i] - x[hull[-1]]) <= (G[i] - G[hull[-1]]) * (x[hull[-1]] - x[hull[-2]]):
        hull.pop()
    hull.append(i)
V = np.interp(x, x[hull], G[hull]) - P
print("Theorem A test: max|B-V| =", np.max(abs(B - V)))
