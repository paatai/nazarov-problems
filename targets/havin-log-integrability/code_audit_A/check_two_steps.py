# Curated by Paata Ivanisvili
# Independent run of the construction with other primes than the constructor's test: p_1 = 31 (M_1 = 8), p_2 = least prime > 4 D_1.
# Arbitrary precision through python-flint (arb balls: every printed bound is rigorous for the listed points x).
import sys, time, math
from flint import arb, acb, ctx, fmpq, fmpz

ctx.prec = 7000
F0 = {0: 5, 1: -8, 4: 5, 6: -2}


def isprime(n):
    return n > 1 and all(n % i for i in range(2, int(n ** .5) + 1))


def block(p, D):
    M = (p + 1) // 4
    return M, [4 * p * k + pow(k, 2, p) + D + 1 for k in range(-(2 * M - 1), 2 * M, 2)]


def step(v, F):
    """g^(n) = - sum_t v^(t) l_n(t), through the barycentric form"""
    full = {}
    for t in v:
        z = arb(1)
        for l in F:
            z *= (t - l)
        full[t] = z
    g = {}
    for n in F:
        d = arb(1)
        for l in F:
            if l != n:
                d *= (n - l)
        s = arb(0)
        for t, c in v.items():
            s += c * full[t] / (t - n)
        g[n] = -s / d
    return g


def value(f, x):
    s = acb(0)
    for n, c in f.items():
        th = x * n
        s += acb(c * th.cos(), c * th.sin())
    return abs(s)


def is_B2(S):
    S = sorted(S)
    seen = set()
    for i in range(len(S)):
        for j in range(i):
            d = S[i] - S[j]
            if d in seen:
                return False
            seen.add(d)
    return True


t0 = time.time()
print("Curated by Paata Ivanisvili")
v = {t: arb(c) for t, c in F0.items()}
p1 = 31
M1, B1 = block(p1, 6)
g1 = step(v, B1)
f1 = dict(v); f1.update(g1)
D1 = max(abs(n) for n in f1)
p2 = 4 * D1 + 1
while not isprime(p2):
    p2 += 1
M2, B2 = block(p2, D1)
print("p1", p1, "M1", M1, "D1", D1, "p2", p2, "M2", M2, "#Lambda_2", len(f1) + len(B2))
assert is_B2(list(f1) + B2)
g2 = step(f1, B2)
f2 = dict(f1); f2.update(g2)
n1 = sum((abs(c) for c in g1.values()), arb(0)); n2 = sum((abs(c) for c in g2.values()), arb(0))
print("A-norm of g1: %.3e;  A-norm of g2: %.3e  (2^-3 e^-M1 = %.3e)" % (float(n1), float(n2), 2 ** -3 * math.exp(-M1)))
S2 = sum(1.0 / abs(n) for n in B2)
q = 2 * M1
lb = math.log(4) + 2 * math.log(M2) + math.log(21) + q * math.log(D1 * S2) + D1 * S2 - math.lgamma(q + 1)
print("bound of Lemma 2(i) for g2: %.3e" % math.exp(lb))
for nm, p, M in (("J1", p1, M1), ("J2", p2, M2)):
    X = 1 / (4 * arb(1).exp() * p)
    vals = [value(f2, X * j / 10) for j in range(-10, 11)]
    mx = max(vals, key=lambda a: float(a.log()) if a > 0 else -1e9)
    print(nm, "max log|f2| on the grid = %.4f,  -M = %d" % (float(mx.log()), -M), " bound log(21(2M+1)) - 2M = %.3f" % (math.log(21 * (2 * M + 1)) - 2 * M))
    assert float(mx.log()) <= -M
print("f2^(0) =", float(f2[0]))
print("time %.1f s" % (time.time() - t0))
