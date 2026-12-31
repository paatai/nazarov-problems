# Curated by Paata Ivanisvili
# Independent tests: largest eigenvalues (Theorems 1.3, 1.4), weighted inequality, example in Section 6(a),
# Corollary 1.9, the case n <= 2 of the question, asymptotics quoted in Section 1.3.
import numpy as np
from mpmath import mp, mpf, quad, sqrt, sin, pi, coth, cot, exp, tanh, besseli, log
import mpmath

mp.dps = 40


# ---------- 1. prolate eigenvalue for one interval, high precision (Legendre-Galerkin with the differential operator)
def lam0(c, K=40):
    """largest eigenvalue of sin c(x-y)/(pi (x-y)) on (-1,1), by the first even eigenfunction of the prolate ODE"""
    c = mpf(c)
    K = max(K, int(3 * c) + 30)
    A = mp.matrix(K, K)
    for i in range(K):
        n = 2 * i
        A[i, i] = n * (n + 1) + c * c * mpf(2 * n * (n + 1) - 1) / ((2 * n + 3) * (2 * n - 1))
        if i + 1 < K:
            o = c * c * mpf((n + 2) * (n + 1)) / ((2 * n + 3) * sqrt(mpf((2 * n + 1) * (2 * n + 5))))
            A[i, i + 1] = A[i + 1, i] = o
    # inverse iteration for the smallest eigenvalue
    An = np.array([[float(A[i, j]) for j in range(K)] for i in range(K)])
    w, V = np.linalg.eigh(An)
    sh = mpf(w[0]) - mpf(10) ** -9
    x = mp.matrix([mpf(t) for t in V[:, 0]])
    B = A.copy()
    for i in range(K):
        B[i, i] -= sh
    for _ in range(6):
        x = mp.lu_solve(B, x)
        nn = sqrt(sum(t * t for t in x))
        x = x / nn
    # psi = sum x_i Pbar_{2i}; eigenvalue mu of int_{-1}^1 e^{icxt} psi(t) dt at x=0: mu psi(0) = int psi = sqrt(2) x_0
    psi0 = mpf(0)
    P = mpf(1)
    for i in range(K):
        n = 2 * i
        psi0 += x[i] * P * sqrt(mpf(2 * n + 1) / 2)
        P *= -mpf(n + 1) / (n + 2)
    mu = sqrt(mpf(2)) * x[0] / psi0
    return c / (2 * pi) * mu ** 2


print("1. lambda_0(c), bound tanh c of Theorem 1.3, the second bound of the 1985 report, and 4 sqrt(pi c) e^{-2c}")
print("   c      1-lambda_0     1-tanh c      report bound   ratio to 4sqrt(pi c)e^{-2c}   Mori's bound")
for c in ['0.05', '0.5', '1', '2', '5', '10', '20']:
    c = mpf(c)
    d = 1 - lam0(c)
    t = 2 / (1 + exp(2 * c))
    rep = (1 + 2 / pi * quad(lambda u: exp(-2 * c * sin(u)), [0, pi / 4, pi / 2])) / (1 + besseli(0, 2 * c))
    mori = exp(-2 * (c + 1)) / (4 * (c + 1) * (c + 4))
    assert d > t and d > rep and t > mori
    print("  ", mp.nstr(c, 4).ljust(6), mp.nstr(d, 8).ljust(14), mp.nstr(t, 8).ljust(13), mp.nstr(rep, 8).ljust(14), mp.nstr(d / (4 * sqrt(pi * c) * exp(-2 * c)), 6).ljust(28), mp.nstr(mori, 5))

# ---------- 2. polynomials: smallest eigenvalue of the Gram matrix on A
def gram(freq, arcs):
    n = len(freq)
    G = np.zeros((n, n), complex)
    for i in range(n):
        for j in range(n):
            k = freq[i] - freq[j]
            for a, b in arcs:
                G[i, j] += (b - a) / (2 * np.pi) if k == 0 else (np.exp(1j * k * b) - np.exp(1j * k * a)) / (2j * np.pi * k)
    return G


rng = np.random.default_rng(5)
worst = 0
for trial in range(20000):
    n = int(rng.integers(1, 9))
    m = int(rng.integers(1, 5))
    e = np.sort(rng.uniform(0, 2 * np.pi, 2 * m))
    arcs = [(e[2 * i], e[2 * i + 1]) for i in range(m)]
    if rng.random() < 0.3:
        arcs = [(0, 2 * np.pi * rng.uniform(0.05, 1))]
    g = sum(b - a for a, b in arcs) / (2 * np.pi)
    lo = np.linalg.eigvalsh(gram(list(range(n)), arcs))[0]
    bd = 2 / (1 + (1 / np.tan(np.pi * g / 4)) ** (2 * n))
    if bd > 1e-11:
        worst = max(worst, bd / lo)
print("2. Theorem 1.4 (1.10): 20000 random sets, n<=8: max of (bound for the smallest eigenvalue)/(smallest eigenvalue) = %.6f (must be <= 1)" % worst)

# ---------- 3. rate in the discrete case (Slepian 1978)
mp.dps = 60
print("3. arc with |A|=gamma=0.8 and 0.3: (1/n) log 1/lambda_min compared with 2 log cot(pi gamma/4)")
for g in ['0.8', '0.3']:
    g = mpf(g)
    row = []
    for n in (4, 8, 16, 32):
        G = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                G[i, j] = g if i == j else sin(pi * g * (i - j)) / (pi * (i - j))
        x = mp.matrix([mpf((-1) ** i) * mp.binomial(n - 1, i) for i in range(n)])
        for _ in range(12):
            x = mp.lu_solve(G, x)
            nn = sqrt(sum(t * t for t in x)); x = x / nn
        lam = (x.T * G * x)[0]
        row.append((n, lam))
    r0 = 2 * log(cot(pi * g / 4))
    print("   gamma=%s: limit %s; " % (mp.nstr(g, 2), mp.nstr(r0, 8)) + ", ".join(
        "n=%d: %s, 1/lambda / cot^{2n} = %s" % (n, mp.nstr(-log(l) / n, 6), mp.nstr(1 / l / cot(pi * g / 4) ** (2 * n), 5)) for n, l in row))

# ---------- 4. example in Section 6(a)
mp.dps = 25
al, be = mpf('0.04'), mpf('0.54')
def J(f, p0, p1):
    """int_{p0}^{p1} f(t)/sqrt((t^2-al^2)(be^2-t^2)) dt with t^2 = m - h cos s"""
    m, h = (al ** 2 + be ** 2) / 2, (be ** 2 - al ** 2) / 2
    s0, s1 = mp.acos((m - p0 ** 2) / h), mp.acos((m - p1 ** 2) / h)
    # dt = h sin s ds/(2t), sqrt(...) = h sin s
    return quad(lambda s: f(sqrt(m - h * mp.cos(s))) / (2 * sqrt(m - h * mp.cos(s))), mp.linspace(s0, s1, 5))
c2 = J(lambda t: t * t, al, be) / J(lambda t: mpf(1), al, be)
uE = lambda x: J(lambda t: c2 - t * t, al, x)
def vv(x):
    q = (x + al) * (x - be) / ((x + be) * (x - al))
    s = sqrt(abs(q)); return 2 * (be - al) * s / (1 + s * s)
F2 = lambda x: (sin(pi * x) / (pi * x)) ** 2
m, h = (al + be) / 2, (be - al) / 2
def I(w):
    e = pi / 2 * (1 - mpf(10) ** -9)
    return 2 * quad(lambda t: coth(pi * w(m + h * sin(t))) * F2(m + h * sin(t)) * h * mp.cos(t), mp.linspace(-e, e, 9))
print("4. example 6(a): critical point c = %s, int coth(pi u_E)|F|^2 = %s, int coth(pi v)|F|^2 = %s" % (mp.nstr(sqrt(c2), 8), mp.nstr(I(uE), 10), mp.nstr(I(vv), 10)))
mx = max((uE(al + (be - al) * mpf(k) / 40) / vv(al + (be - al) * mpf(k) / 40)) for k in range(1, 40))
# difference of the real parts of H_E on the two components = int over the gap of (c^2-t^2)/sqrt((al^2-t^2)(be^2-t^2))
gap = 2 * quad(lambda s: (c2 - (al * sin(s)) ** 2) / sqrt(be ** 2 - (al * sin(s)) ** 2), [0, pi / 2])
print("   max u_E/v on E = %s (must be <= 1); theta_2-theta_1 = %s" % (mp.nstr(mx, 8), mp.nstr(gap, 8)))
