# Curated by Paata Ivanisvili
# Paper audit 1 of turan-exact-l2: Theorem 1.2 for n <= 6 by power series, with the formula of Remark 3.1 for all h in L2(0,b):
# Sh = prod_j (D + i lam_j)(e w), w = n-fold integral of h (zero data at 0).  c_k = int_0^b (S L_k) p for the Legendre basis L_k.
# Checks: c_k = 0 for k >= n, q(0) = p(0), q(b) = e(b) p(b), int_a^b |q|^2 <= int_a^b |p|^2 for 42 values of a, ||S L_k|| <= 1,
# prod_j (D + i lam_j) annihilates e(t) t^{n-1}; and the example for Remark 6.3 (Sh does not vanish to the right of the support
# of h if the moment conditions fail).  Evidence only.  Run time: two minutes.
import random
from mpmath import mp, mpf, mpc, factorial, binomial, sqrt, exp, conj, re, quad, cos, sin
mp.dps = 80
random.seed(2024)
D = 110  # truncation degree

def mul(a, b, d=D):
    r = [mpc(0)] * (d + 1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b):
            if i + j > d: break
            r[i + j] += x * y
    return r
def der(a): return [a[i] * i for i in range(1, len(a))] + [mpc(0)]
def add(a, b, s=1):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + s * (b[i] if i < len(b) else 0) for i in range(n)]
def integ(a): return [mpc(0)] + [a[i] / (i + 1) for i in range(len(a))]
def defint(a, x0, x1): return sum(a[i] * (x1 ** (i + 1) - x0 ** (i + 1)) / (i + 1) for i in range(len(a)))
def hom(lams, L):
    # complete homogeneous symmetric polynomials
    h = [mpc(1)] + [mpc(0)] * L
    for l in lams:
        for k in range(1, L + 1): h[k] += l * h[k - 1]
    return h
def legendre01(k):
    # shifted Legendre on (0,1), coefficients
    return [mpc((-1) ** (k + i) * binomial(k, i) * binomial(k + i, i)) for i in range(k + 1)]

worst = mpf(0); worst_c = mpf(0); worst_q0 = mpf(0); worst_norm = mpf(0); worst_qb = mpf(0); worst_an = mpf(0)
for n in (1, 2, 3, 4, 5, 6):
    for trial in range(12):
        b = mpf(1)
        sc = random.choice([1, 4, 9])
        mode = random.choice([0, 1, 2])
        lams = [mpc(random.uniform(-sc, sc), 0 if mode == 0 else -random.uniform(0, sc)) for _ in range(n)]
        if mode == 2 and n > 1: lams[1] = lams[0]
        # p in H_Lambda: for the double frequency use t e^{i lam t}
        co = [mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
        if random.random() < 0.5 and n > 1:
            co[-1] = -sum(co[:-1]) + mpf('0.01')
        p = [mpc(0)] * (D + 1)
        for j in range(n):
            ex = [(1j * lams[j]) ** i / factorial(i) for i in range(D + 1)]
            if mode == 2 and j == 1: ex = [mpc(0)] + ex[:-1]
            p = add(p, [co[j] * x for x in ex])
        h = hom(lams, D)
        e = [(-1j) ** l * factorial(n - 1) * h[l] / factorial(n - 1 + l) for l in range(D + 1)]
        def S(hh):
            w = hh
            for _ in range(n): w = integ(w)
            u = mul(e, w)
            for l in lams: u = add(der(u), [1j * l * x for x in u])
            return u[:D - 20]
        cs = []
        for k in range(n + 4):
            L = [x * sqrt(mpf(2 * k + 1)) for x in legendre01(k)]
            Su = S(L)
            cs.append(defint(mul(Su, p), 0, b))
            nn = re(defint(mul(Su, [conj(x) for x in Su]), 0, b))
            worst_norm = max(worst_norm, nn)
        worst_c = max([worst_c] + [abs(c) for c in cs[n:]])
        q = [mpc(0)]
        for k in range(n):
            q = add(q, [cs[k] * x * sqrt(mpf(2 * k + 1)) for x in legendre01(k)])
        worst_q0 = max(worst_q0, abs(q[0] - p[0]))
        worst_qb = max(worst_qb, abs(sum(q) - sum(e) * sum(p)) / (1 + abs(sum(p))))
        u = [mpc(0)] * (n - 1) + e
        for l in lams: u = add(der(u), [1j * l * x for x in u])
        worst_an = max([worst_an] + [abs(x) for x in u[:60]])
        P2 = mul(p, [conj(x) for x in p]); Q2 = mul(q, [conj(x) for x in q])
        for i in list(range(0, 40)) + [39.9, 39.99]:
            a = mpf(i) / 40
            r = re(defint(Q2, a, b)) / re(defint(P2, a, b))
            worst = max(worst, r)
print("largest |c_k|, k >= n (must be 0):", mp.nstr(worst_c, 5))
print("largest |q(0)-p(0)|:", mp.nstr(worst_q0, 5))
print("largest ratio int_a^b|q|^2 / int_a^b|p|^2:", mp.nstr(worst, 12))
print("largest ||S L_k||^2 on (0,b):", mp.nstr(worst_norm, 12))
print("largest |q(b)-e(b)p(b)| (relative):", mp.nstr(worst_qb, 5))
print("largest coefficient of prod(D + i lam_j)(e(t) t^(n-1)):", mp.nstr(worst_an, 5))
mp.dps = 20
for s in (mpc(0.3, 1), mpc(-1, 0.7)):
    lhs = quad(lambda t: cos(t) * exp(1j * s * t), [0, 1]) + quad(lambda t: (cos(t) / t ** 2 - sin(t) / t ** 3) * exp(1j * s * t), [1, 3, 6, 10, 20, 40, 80])
    hh = lambda z: (exp(1j * z) - 1) / (1j * z)
    rhs = quad(lambda x: hh(1 / (x / (s - 1) + (1 - x) / (s + 1))), [0, 1])
    print("example n = 2, lam = 1, -1, h = 1 on (0,1): transform of Sh minus mean of h^(m_theta):", mp.nstr(abs(lhs - rhs), 3))
