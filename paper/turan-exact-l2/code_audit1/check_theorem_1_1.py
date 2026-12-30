# Curated by Paata Ivanisvili
# Paper audit 1 of turan-exact-l2: Lemma 2.1 (quadrature, n = 3), Theorem 1.1 (Gram matrices, 400 digits), two controls
# (Remark 3.3), Theorem 1.2 for n = 2 with the explicit q of Remark 3.1. Evidence only. Run time: half a minute.
import random
from mpmath import mp, mpf, mpc, matrix, exp, legendre, quad, lu_solve, pi
mp.dps = 400
random.seed(12345)

def kappa(n, a, b):
    a, b = mpf(a), mpf(b)
    x = (b + a) / (b - a)
    return sum((2 * k + 1) * legendre(k, x) ** 2 for k in range(n)) / (b - a)

def ker_int(z, a, b):
    # int_a^b e^{z t} dt
    if abs(z) < mpf(10) ** (-40):
        return b - a
    return (exp(z * b) - exp(z * a)) / z

def sup_ratio(lams, a, b):
    n = len(lams)
    G = matrix(n, n)
    for j in range(n):
        for k in range(n):
            # <e_k, e_j> = int e^{i lam_k t} conj(e^{i lam_j t})
            G[j, k] = ker_int(1j * lams[k] - 1j * mp.conj(lams[j]), a, b)
    v = matrix(n, 1)
    for j in range(n):
        v[j] = 1
    x = lu_solve(G, v)
    return mp.re(sum(x[j] for j in range(n)))

print("Lemma 2.1, n=3, quadrature over the simplex")
def simplex3(f):
    # uniform probability on the simplex: theta=(x, y(1-x), (1-y)(1-x)), density 2(1-x) dx dy
    return quad(lambda x: quad(lambda y: 2 * (1 - x) * f((x, y * (1 - x), (1 - y) * (1 - x))), [0, 1]), [0, 1])
mp.dps = 20
for trial in range(2):
    c = exp(1j * random.uniform(0, 6))
    z = [c * mpc(random.uniform(0.3, 2), random.uniform(-2, 2)) for _ in range(3)]
    W = lambda u: exp(u / 3) + u ** 2
    m = lambda th: 1 / sum(th[j] / z[j] for j in range(3))
    lhs = simplex3(lambda th: m(th) ** 3 * W(m(th)))
    rhs = z[0] * z[1] * z[2] * simplex3(lambda th: W(sum(th[j] * z[j] for j in range(3))))
    print("  rel. error", mp.nstr(abs(lhs - rhs) / abs(rhs), 5))
mp.dps = 400

print("Theorem 1.1: max of (sup ratio)/kappa over random frequencies")
worst = 0
for n in range(1, 8):
    w = mpf(0)
    for trial in range(60):
        a = random.choice([0, random.uniform(0, 0.3), random.uniform(0, 5)])
        b = a + random.uniform(0.2, 3)
        scale = 10 ** random.uniform(-0.5, 1.5)
        mode = random.choice(["real", "complex", "realexp"])
        if mode == "real":
            lams = [mpc(random.uniform(-scale, scale), 0) for _ in range(n)]
        elif mode == "complex":
            lams = [mpc(random.uniform(-scale, scale), -random.uniform(0, scale)) for _ in range(n)]
        else:
            lams = [mpc(0, -random.uniform(0, scale)) for _ in range(n)]
        r = sup_ratio(lams, mpf(a), mpf(b)) / kappa(n, a, b)
        w = max(w, r)
    # nearly coinciding
    lams = [mpc(mpf(j) / 10 ** 4, 0) for j in range(n)]
    r2 = sup_ratio(lams, mpf(1) / 3, mpf(1)) / kappa(n, mpf(1) / 3, mpf(1))
    print("  n =", n, " max ratio", mp.nstr(w, 8), " nearly coinciding:", mp.nstr(r2, 12))

print("control: one frequency with Im>0, and evaluation at an interior point")
print("  ", mp.nstr(sup_ratio([mpc(1, 0.5), mpc(0, 0)], mpf(0), mpf(1)) / 4, 8))
print("  ", mp.nstr(sup_ratio([mpc(pi / 2, 0), mpc(-pi / 2, 0)], mpf(-1), mpf(1)) * 2, 8), "(cos(pi t/2) on [-1,1], center; > 1 means that the comparison fails)")

print("Theorem 1.2 for n = 2 with the explicit q of Remark 3.1")
mp.dps = 30
bad = 0; mn = mpf(10)
for trial in range(200):
    b = mpf(random.uniform(0.3, 3))
    l1 = mpc(random.uniform(-6, 6), -random.choice([0, random.uniform(0, 3)]))
    l2 = mpc(random.uniform(-6, 6), -random.choice([0, random.uniform(0, 3)]))
    c1 = mpc(random.gauss(0, 1), random.gauss(0, 1)); c2 = mpc(random.gauss(0, 1), random.gauss(0, 1))
    p0 = c1 + c2
    pb = c1 * exp(1j * l1 * b) + c2 * exp(1j * l2 * b)
    eb = ker_int(-1j * b * (l1 - l2), mpf(0), mpf(1)) * exp(-1j * b * l2)
    q0, qb = p0, eb * pb
    def Ip(a):
        s = 0
        L = [l1, l2]; C = [c1, c2]
        for j in range(2):
            for k in range(2):
                s += C[k] * mp.conj(C[j]) * ker_int(1j * L[k] - 1j * mp.conj(L[j]), a, b)
        return mp.re(s)
    def Iq(a):
        s = (qb - q0) / b
        # int_a^b |q0 + s t|^2
        return mp.re(abs(q0) ** 2 * (b - a) + 2 * mp.re(q0 * mp.conj(s)) * (b * b - a * a) / 2 + abs(s) ** 2 * (b ** 3 - a ** 3) / 3)
    for i in range(20):
        a = b * i / 20
        d = Ip(a) - Iq(a)
        mn = min(mn, d / Ip(a))
        if d < -mpf(10) ** (-20):
            bad += 1
print("  violations:", bad, " smallest (int|p|^2 - int|q|^2)/int|p|^2:", mp.nstr(mn, 5))
