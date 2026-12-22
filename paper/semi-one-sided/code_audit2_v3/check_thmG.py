# Curated by Paata Ivanisvili
# Paper audit 2 of version 3: numerical test of Section 10 (Theorem G, its lemma and remarks) for small heads.
# F is a union of cells of a grid.  For a head {N-k_1,...,N-k_n} and rho the script computes, in ball
# arithmetic, max |hat h(N)| and max |a_j| over h = sum a_j z^{N-k_j} + z^N B, deg B <= M, with
# (1/2)(||h||^2 + rho^{-2} int_F |h|^2) <= 1/2.  Every such h is admissible in Theorem G, so the
# maxima must obey (10.2)-(10.5), (i), (ii) and the remarks.  Nothing here is used in a proof.
import math
import random
from fractions import Fraction as Q
from math import gcd

from flint import acb, acb_mat, arb, ctx

random.seed(20261221)
FAIL = 0
COUNT = 0


def check(name, ok, info=""):
    global FAIL, COUNT
    COUNT += 1
    if not ok:
        FAIL += 1
        print("  FAILED:", name, info)


def D_list(k):
    n = len(k)
    out = []
    for j in range(n):
        g = 0
        for x in k[j:]:
            g = gcd(g, x)
        out.append(g)
    return out            # out[j] = D_j = gcd(k_{j+1},...,k_n), 0 <= j < n


def cond(k):
    D = D_list(k)
    return all(k[j - 1] % D[j] != 0 for j in range(1, len(k)))


class Set:
    def __init__(self, G, cells):
        self.G = G
        self.c = sorted(set(cells))
        s = set(self.c)
        self.V = [Q(sum(1 for x in s if (x + i) % G in s), G) for i in range(G)]
        self.nu = Q(len(self.c), G)

    def v(self, t):        # |F cap (F - t)|, exact, t a Fraction
        tau = (t * self.G) % self.G
        i = tau.numerator // tau.denominator
        fr = tau - i
        return (1 - fr) * self.V[i] + fr * self.V[(i + 1) % self.G]

    def coef(self, m):     # c_m = int_F e(-mx) dx
        if m == 0:
            return acb(len(self.c)) / self.G
        z = acb(0)
        for c in self.c:
            z += (acb(arb(-2 * m * c) / self.G).exp_pi_i() - acb(arb(-2 * m * (c + 1)) / self.G).exp_pi_i())
        return z / (2 * acb.pi() * acb(0, 1) * m)


def energies(F, k):
    D = D_list(k)
    u = []
    for d in D:
        u.append(sum(F.v(Q(s, d)) for s in range(d)) / d)
    return D, u


def combinatorics(F, k):
    """Steps 2 and 3 with exact rational v(t)."""
    n = len(k)
    D, u = energies(F, k)
    nu = F.nu
    check("(10.3)", all(u[j] <= u[j - 1] for j in range(1, n)) and nu * nu <= u[n - 1] and u[0] <= nu, (k, F.c))
    exc = []
    for j in range(1, n):
        d = D[j]
        w = [(4 * math.sin(math.pi * ((k[j - 1] * s) % d) / d) ** 2, float(F.v(Q(s, d)))) for s in range(d)]
        mean = sum(a * b for a, b in w) / d
        check("mean value in Step 2", mean >= 4 * float(u[j]) - 2 * float(u[j - 1]) - 1e-12, (k, j))
        if u[j - 1] > Q(3, 2) * u[j]:
            exc.append(j)
        else:
            best = max(a * b for a, b in w)
            check("rotation in Step 3", best >= float(nu) ** 2 - 1e-12, (k, j, best))
    J = math.floor(math.log(1 / float(nu)) / math.log(1.5) + 1e-12)
    check("number of exceptional indices", len(exc) <= J, (k, len(exc), J))
    return D, u, exc, J


def extremal(F, k, logrho10, M):
    """log10 of sqrt([W^{-1}]_{ii}/2), W = (I + rho^{-2} G_F)/2, for the head positions and for N."""
    n = len(k)
    idx = [-x for x in reversed(k)] + list(range(M + 1))
    co = {}
    size = len(idx)
    for a in idx:
        for b in idx:
            if a - b not in co:
                co[a - b] = F.coef(a - b)
    r2 = arb(10) ** (-2 * logrho10)
    W = acb_mat(size, size)
    for i, a in enumerate(idx):
        for j, b in enumerate(idx):
            # int_F e(bx) conj(e(ax)) dx = c_{a-b}
            W[i, j] = (co[a - b] * r2 + (1 if i == j else 0)) / 2
    inv = W.inv()
    val = {}
    for i, a in enumerate(idx[:n + 1]):
        val[-a] = float(((inv[i, i].real / 2).sqrt().log() / arb(10).log()).mid())
    return val            # val[k_j], val[0]


def bounds(F, k, L, M, stats):
    n = len(k)
    nu = float(F.nu)
    D, u, exc, J = combinatorics(F, k)
    val = extremal(F, k, L, M)
    lg = math.log10
    # (10.2)
    for j in range(1, n):
        for s in range(1, D[j]):
            e = 2 * math.sin(math.pi * ((k[j - 1] * s) % D[j]) / D[j])
            if e > 1e-12:
                check("(10.2)", lg(e) + val[k[j - 1]] <= lg(2 * math.sqrt(2)) + L * float(F.v(Q(s, D[j]))) + 1e-9, (k, j, s))
    check("|a_n|", val[k[-1]] <= lg(math.sqrt(2)) + L * nu + 1e-9)
    for j in range(1, n + 1):
        if j not in exc:
            check("(10.4)", val[k[j - 1]] <= lg(2 * math.sqrt(2 / nu)) + L * nu ** 2 / 4 + 1e-9, (k, j))
    s0 = lg(4 * math.sqrt(n / nu)) + L * nu ** 2 / 4
    sb = s0
    for _ in exc:
        sb = lg(1 + math.sqrt(2)) + nu * sb
    check("(10.5)", val[0] <= max(lg(math.sqrt(2)) + nu * sb, 0) + 1e-9, (k, F.c))
    if nu >= 0.5:
        check("Theorem G(i)", val[0] <= lg(4 * n ** 0.125) + L / 64 + 1e-9, (k, F.c, val[0]))
    th = nu ** (J + 3) / 4
    check("Theorem G(ii)", val[0] <= lg(6 * (1 + math.sqrt(2)) ** J * math.sqrt(n / nu)) + L * th + 1e-9, (k, F.c))
    if nu > 0.5:
        check("Remark 10.2, a_j", all(val[x] <= lg(2 * math.sqrt(2 / 3)) + L * (2 * nu - 1) + 1e-9 for x in k), (k,))
        check("Remark 10.2", val[0] <= lg(math.sqrt(2)) + nu * (lg(3 * math.sqrt(n)) + L * (2 * nu - 1)) + 1e-9, (k,))
    for m in (2, 3, 4, 5, 7):
        if all(x % m for x in k) and nu > 1 - 1 / m:
            check("Remark 10.3", val[0] <= lg(math.sqrt(2)) + L * (1 - m * (1 - nu)) + 1e-9, (k, m))
    ex = val[0] / L
    if ex < stats[0]:
        stats[0], stats[1] = ex, (k, F.G, F.c, float(nu), exc)
    if exc:
        stats[2] += 1


def random_set(G, size, blocks):
    if blocks:
        s = set()
        while len(s) < size:
            a = random.randrange(G)
            for i in range(random.choice([1, 2, 3])):
                if len(s) < size:
                    s.add((a + i) % G)
        return Set(G, s)
    return Set(G, random.sample(range(G), size))


def comb(i, G):            # {x : cos(2 pi 2^i x) > 0} for 2^{i+2} | G
    per = G // 2 ** i
    q = per // 4
    return Set(G, [c for c in range(G) if (c % per) < q or (c % per) >= per - q])


heads = [[1], [1, 2], [2, 4], [1, 2, 4], [2, 4, 8], [1, 2, 4, 8], [1, 3, 9], [3, 6, 12], [6, 10, 15], [4, 6, 9],
         [3, 4, 6], [2, 6, 12], [5, 10, 20]]
assert all(cond(k) for k in heads)
assert not cond([1, 2, 3]) and not cond([2, 3, 4])


def main():
    print("A. exact test of Steps 2 and 3 for random sets")
    tot = 0
    for _ in range(4000):
        G = random.choice([12, 24, 30, 36, 60])
        size = random.randrange(1, G + 1)
        combinatorics(random_set(G, size, random.random() < 0.5), random.choice(heads))
        tot += 1
    # random heads that satisfy the condition
    got = 0
    while got < 1500:
        n = random.randrange(2, 6)
        k = sorted(random.sample(range(1, 61), n))
        if cond(k):
            got += 1
            check("k_n >= 2^{n-1}", k[-1] >= 2 ** (n - 1))
            combinatorics(random_set(24, random.randrange(4, 20), True), k)
    print("  sets:", tot, " random heads:", got, " failures:", FAIL)

    print("B. extremal functions")
    for nu_num, nu_den in ((1, 2), (1, 3), (1, 4), (7, 12), (3, 4)):
        for L, prec, M in ((-10, 300, 24), (-40, 700, 30), (-120, 1500, 36)):
            ctx.prec = prec
            stats = [9.0, None, 0]
            for rep in range(6):
                for k in random.sample(heads, 5):
                    G = random.choice([12, 24])
                    bounds(random_set(G, G * nu_num // nu_den, rep % 2 == 0), k, L, M, stats)
            print(f"  |F|={nu_num}/{nu_den} rho=1e{L}: smallest log|h^(N)|/log rho = {stats[0]:.4f}; instances with exceptional index: {stats[2]}")

    print("C. combs with an exceptional index (Remark 10.4(b))")
    for i, k in ((1, [2, 4]), (1, [2, 4, 8]), (2, [2, 4, 8]), (1, [1, 2, 4]), (2, [1, 2, 4, 8]), (0, [1, 2, 4])):
        F = comb(i, 32)
        for L, prec, M in ((-40, 700, 32), (-120, 1500, 40)):
            ctx.prec = prec
            stats = [9.0, None, 0]
            D, u, exc, J = combinatorics(F, k)
            bounds(F, k, L, M, stats)
            # Remark 10.4(b): the head term at distance 2^i is not controlled by any rotation of Step 1
            if 2 ** i in k[:-1]:
                j = k.index(2 ** i) + 1
                check("Remark 10.4(b)", j in exc and all(F.v(Q(s, D[j])) == 0 for s in range(D[j]) if (k[j - 1] * s) % D[j]), (i, k))
            print(f"  comb 2^{i}, head {k}, rho=1e{L}: exponent {stats[0]:.4f}, exceptional {exc}")

    print("D. exceptional index for |F| slightly above 1/2 (definition of Step 3)")
    F = comb(1, 32)
    F2 = Set(32, F.c + [next(c for c in range(32) if c not in F.c)])
    D, u, exc, J = combinatorics(F2, [2, 4])
    print(f"  |F| = {F2.nu}, u_0/u_1 = {float(u[0]/u[1]):.3f} > 3/2, exceptional {exc}, min v(t) over t in (1/D_1)Z = {min(F2.v(Q(s, D[1])) for s in range(D[1]))}")

    print(f"checks: {COUNT}, failures: {FAIL}")


if __name__ == "__main__":
    main()
