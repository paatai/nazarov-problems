# Curated by Paata Ivanisvili
"""Hostile check of Sections 8.1 and 8.2 of blind_reconstruction_A2.md (improvement of Theorem E, "mirror pairs").

f_1(z) = lam*w*z, f_2(z) = lam*conj(w)*z + t, w = e^{i gamma}, weights 1/2, 1/2; Pi_e(z) = <z,e>, e orthogonal to (lam*w-1)t.
Claim 8.1: D_q^+(Pi_e mu) <= log(2^q-1)/(2(q-1)log(1/lam)) for all q > 1.
Claim 8.2: for q = 2, lam <= 1/40 and almost every gamma this is the exact value.

Parts 1 and 2 are exact: w is a Pythagorean number a+bi with rational a, b, which is not a root of unity, so gamma/pi is
irrational, and all positions are rational. Independent of code_blind_A2/ (which uses 60-digit floating point numbers).
Run: nice -n 10 python3 check_mirror_pairs.py > check_mirror_pairs.out"""
import itertools
import math
import random
from collections import defaultdict
from fractions import Fraction as F
from math import comb

OK = {True: "ok", False: "FAILED"}


# ---- exact arithmetic in Q(i): pairs (x, y) ----
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def conj(a): return (a[0], -a[1])
def scal(c, a): return (c * a[0], c * a[1])
def inv(a):
    n = a[0] ** 2 + a[1] ** 2
    return (a[0] / n, -a[1] / n)
def dot(a, b): return a[0] * b[0] + a[1] * b[1]


PARAMS = [  # lam, w, t
    (F(1, 4), (F(3, 5), F(4, 5)), (F(1), F(0))),
    (F(3, 10), (F(5, 13), F(12, 13)), (F(2), F(-1))),
    (F(1, 40), (F(-7, 25), F(24, 25)), (F(1), F(3))),
]

print("== Part 1 (exact): the mirror symmetry")
for lam, w, t in PARAMS:
    assert w[0] ** 2 + w[1] ** 2 == 1 and w[0].denominator > 2   # w is not an algebraic integer, hence not a root of unity
    f1 = lambda z: mul(scal(lam, w), z)
    f2 = lambda z: add(mul(scal(lam, conj(w)), z), t)
    one = (F(1), F(0))
    z2 = mul(t, inv(sub(one, scal(lam, conj(w)))))               # fixed point of f_2
    u = mul(z2, inv(conj(z2)))
    sigma = lambda z: sub(z2, mul(u, conj(z)))                    # reflection exchanging 0 and z2
    d = mul(sub(scal(lam, w), one), t)                            # f_1f_2(0) - f_2f_1(0) = (lam w - 1) t
    e = (-d[1], d[0])                                             # orthogonal to d, not normalized
    pts = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1)), (F(7, 3), F(-2, 5))]
    ok = (f2(z2) == z2 and sigma((F(0), F(0))) == z2 and sigma(z2) == (F(0), F(0))
          and sub(f1(f2((F(0), F(0)))), f2(f1((F(0), F(0))))) == d
          and z2[0] * d[1] - z2[1] * d[0] == 0
          and all(sigma(sigma(z)) == z and sigma(f1(sigma(z))) == f2(z) and dot(sigma(z), e) == dot(z, e) for z in pts))
    print(" lam=%s w=%s+%si t=%s: f_2 = sigma f_1 sigma, z_2 parallel to (lam w-1)t, Pi_e sigma = Pi_e: %s" % (lam, w[0], w[1], t, OK[ok]))


def cat(k): return comb(2 * k, k) // (k + 1)


print("== Part 2 (exact): all words of length n with n/2 letters of each kind; classes of equal maps x -> lam^n x + c_w")
for lam, w, t in PARAMS:
    one = (F(1), F(0))
    d = mul(sub(scal(lam, w), one), t)
    e = (-d[1], d[0])
    N = 14
    pw = {0: one}
    for k in range(1, N + 1):
        pw[k] = mul(pw[k - 1], w)
        pw[-k] = conj(pw[k])
    c = {k: dot(mul(pw[k], t), e) for k in pw}                    # <w^k t, e>, rational
    line = []
    for n in range(2, N + 1, 2):
        den = 1
        for k in range(-n, n + 1):
            den = math.lcm(den, c[k].denominator)
        den *= lam.denominator ** n
        ci = {k: [int(c[k] * lam ** j * den) for j in range(n)] for k in range(-n, n + 1)}
        cls = defaultdict(set)                                    # position -> set of |S|-paths
        cnt = defaultdict(int)
        for ones in itertools.combinations(range(n), n // 2):
            o = set(ones)
            S, x, path = 0, 0, []
            for j in range(n):
                if j in o:
                    S += 1
                else:
                    x += ci[S][j]
                    S -= 1
                path.append(abs(S))
            cls[x].add(tuple(path))
            cnt[x] += 1
        good = all(len(p) == 1 for p in cls.values())             # one |S|-path per class: no other coincidence
        good &= all(cnt[x] == 2 ** next(iter(cls[x])).count(0) for x in cls)   # multiplicity 2^L, L = number of returns to 0
        good &= len(cls) == cat(n // 2)
        line.append((n, len(cls), good))
    print(" lam=%s w=%s+%si: (n, classes, 'one class per path |S|, 2^L words in it')=%s" % (lam, w[0], w[1], [(a, b, OK[g]) for a, b, g in line]))

print("== Part 3: bound (A) of the sheet with the merged weights 2^L 2^-n against the closed form (times log(1/lam))")


def normalized(q, kmax):
    """a_k = (2^q-1)^k 4^{-qk} A_{2k}, A_{2k} = sum of 2^{qL} over the paths >= 0 from 0 to 0 of length 2k with L returns to 0.
    Generating function of A: 1/(1-2^{q-1}(1-sqrt(1-4t))), simple pole at t_0 = 4^{-q}(2^q-1) < 1/4, so a_k -> (2^q-2)/(2^q-1).
    Bound (A) for words of length n = 2k: log(1/(4^{-qk}A_{2k}))/(n(q-1)) = closed form + log(1/a_k)/(2k(q-1))."""
    t0 = 4.0 ** (-q) * (2.0 ** q - 1)
    g = [0.0] * (kmax + 1)
    b = 0.0                                                       # Cat(k-1) t0^k
    for k in range(1, kmax + 1):
        b = t0 if k == 1 else b * t0 * 2 * (2 * k - 3) / k
        g[k] = 2.0 ** q * b
    a = [1.0] + [0.0] * kmax
    for k in range(1, kmax + 1):
        a[k] = sum(g[j] * a[k - j] for j in range(1, k + 1))
    return a


for q, kmax in ((1.1, 3000), (1.5, 600), (2.0, 300), (3.0, 300), (10.0, 300)):
    a = normalized(q, kmax)
    limit = (2 ** q - 2) / (2 ** q - 1)
    closed = math.log(2 ** q - 1) / (2 * (q - 1))
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if 1 - math.sqrt(1 - m * m) + (2 ** q - 2) * m * m / 4 < 1:
            lo = m
        else:
            hi = m
    old = math.log(2) - math.log(1 / lo) / (q - 1)
    ks = (1, 2, 5, 20, 100, kmax)
    b = [closed + math.log(1 / a[k]) / (2 * k * (q - 1)) for k in ks]
    print(" q=%4.1f: bounds for n=%s: %s -> closed form %.6f < bound of Theorem E %.6f < log 2 = %.6f: %s; a_kmax=%.8f, limit %.8f: %s"
          % (q, [2 * k for k in ks], ["%.6f" % v for v in b], closed, old, math.log(2), OK[closed < old < math.log(2)], a[kmax], limit, OK[abs(a[kmax] - limit) < 1e-6]))
print(" closed form < log 2 for all q>1 because 4(2^q-1) < 4^q iff (2^q-2)^2 > 0; q -> oo: closed form -> (log 2)/2")

print("== Part 4: Section 8.2, exact parts")
st = {0: F(1)}
mx = 0.0
for n in range(1, 121):
    new = defaultdict(F)
    for k, m in st.items():
        if k == 0:
            new[1] += m
        else:
            new[k - 1] += m / 4
            new[k + 1] += m / 4
    st = new
    tot = sum(st.values())
    mx = max(mx, float(tot) * 3 ** (n / 2))
    if n in (2, 10, 40, 120):
        print(" n=%3d: rho_n 3^{n/2} = %.6f, part with S_n=0 times 3^{n/2} = %.6f (claim <= 1)" % (n, float(tot) * 3 ** (n / 2), float(st.get(0, 0)) * 3 ** (n / 2)))
print(" sup over n <= 120 of rho_n 3^{n/2} = %.4f" % mx)
lam = F(1, 40)
G0 = 1 + 2 * (1 + lam) / (1 - lam)                                # |G| <= G0*lam
G1 = 1 + 2 * (1 + lam) * (3 - 2 * lam) / (1 - lam) ** 2           # |G'| <= G1*lam*k; sum_{j>=2}(j+1)lam^{j-2} = (3-2lam)/(1-lam)^2
print(" lam=1/40 (both constants increase with lam): |G| <= %.4f lam (claimed 5), |G'| <= %.4f lam k (claimed 11): %s" % (float(G0), float(G1), OK[G0 <= 5 and G1 <= 11]))
print(" sqrt(1-36 lam^2) - 11 lam >= 1/2 at lam=1/40 (exact):", OK[(F(1, 2) + 11 * lam) ** 2 <= 1 - 36 * lam ** 2])

print("== Part 5: Section 8.2, numerical falsification tests")
random.seed(20261221)


def Fg(lam, k, v, vp, g):
    """Im[(lam e^{-ig}-1) e^{ikg} (kappa(v)-kappa(v'))]"""
    s = 0j
    for word, sg in ((v, 1), (vp, -1)):
        S = 0
        for j, a in enumerate(word):
            if a == 2:
                s += sg * lam ** j * complex(math.cos(S * g), math.sin(S * g))
                S -= 1
            else:
                S += 1
    z = (lam * complex(math.cos(g), -math.sin(g)) - 1) * complex(math.cos(k * g), math.sin(k * g)) * s
    return z.imag


worst = 0.0
for _ in range(60):
    k = random.randint(1, 9)
    v = [2] + [random.randint(1, 2) for _ in range(7)]
    vp = [1] + [random.randint(1, 2) for _ in range(7)]
    M = 20000
    vals = [abs(Fg(1 / 40, k, v, vp, 2 * math.pi * (i + 0.5) / M)) for i in range(M)]
    for rho in (1 / 40, 1 / 80, 1 / 160):
        meas = 2 * math.pi * sum(x <= rho for x in vals) / M
        worst = max(worst, meas / rho)
print(" lam=1/40, 60 random (k,v,v'): max of |{gamma: |F| <= rho}|/rho = %.3f (claim <= 8; 4 is the value for sin(k gamma))" % worst)

from mpmath import mp, mpf, cos, sin, sqrt as msqrt, floor as mfloor
mp.dps = 70
SC = 2 ** 200


def exponents(lam, gam, m, ns):
    """correlation integral of the projection in the direction e at the scales lam^n, from all |S|-paths of length m"""
    lam, gam = mpf(lam.numerator) / lam.denominator, mpf(gam)
    dx, dy = lam * cos(gam) - 1, lam * sin(gam)
    nd = msqrt(dx * dx + dy * dy)
    ex, ey = -dy / nd, dx / nd
    cc = [[int(mfloor(lam ** j * (cos(k * gam) * ex + sin(k * gam) * ey) * SC)) for j in range(m)] for k in range(m + 1)]
    states = [(0, 0, 1.0)]
    for j in range(m):
        new = []
        for S, x, p in states:
            if S == 0:
                new.append((1, x, p))                             # letter 1; letter 2 gives the mirror image
            else:
                new.append((S + 1, x, p / 2))
                new.append((S - 1, x + cc[S][j], p / 2))
        states = new
    states.sort(key=lambda a: a[1])
    xs = [a[1] for a in states]
    pre = [0.0]
    for a in states:
        pre.append(pre[-1] + a[2])
    res = []
    for n in ns:
        r = int(mfloor(lam ** n * SC))
        lo = hi = 0
        tot = 0.0
        for i, x in enumerate(xs):
            while xs[lo] < x - r:
                lo += 1
            while hi < len(xs) and xs[hi] <= x + r:
                hi += 1
            tot += states[i][2] * (pre[hi] - pre[lo])
        res.append(tot)
    return res, len(states)


for lam in (F(1, 40), F(1, 100)):
    L = math.log(1 / float(lam))
    Dstar, s = math.log(3) / (2 * L), math.log(2) / L
    ns = [2, 4, 6, 8, 10, 12]
    for _ in range(4):
        gam = random.uniform(0.1, 3.0)
        C, size = exponents(lam, gam, 16, ns)
        ex = [math.log(C[i] / C[i + 1]) / (2 * L) for i in range(len(ns) - 1)]
        print(" lam=%s gamma=%.6f (%d paths): exponents over lam^2: %s; log3/(2log(1/lam))=%.4f, s=%.4f" % (lam, gam, size, ["%.4f" % v for v in ex], Dstar, s))
        print("     C(lam^n) 3^{n/2} for n=%s: %s" % (ns, ["%.4f" % (C[i] * 3 ** (ns[i] / 2)) for i in range(len(ns))]))
print(" The exponents tend to log3/(2log(1/lam)) only at the rate of the spectral gap: on the paths that avoid 0 the transfer operator has norm 1/2,")
print(" the eigenvalue is 3^{-1/2}, so the relative error per two steps decreases by the factor (3/4) (times a power of n). C(lam^n) 3^{n/2} converges.")
st, r = {0: 1.0}, [1.0]
for n in range(1, 31):
    new = defaultdict(float)
    for k, m in st.items():
        if k == 0:
            new[1] += m
        else:
            new[k - 1] += m / 4
            new[k + 1] += m / 4
    st = new
    r.append(sum(st.values()))
print(" same exponents for rho_n itself, lam=1/40, n=2,4,...,28: %s" % ["%.4f" % (math.log(r[n] / r[n + 2]) / (2 * math.log(40))) for n in range(2, 29, 2)])
