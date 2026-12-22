# Curated by Paata Ivanisvili
# Lemma 2 for random polynomials with a zero of prescribed order (exact coefficients, ball arithmetic for the values), and one step of the
# construction of Theorem 3 for s = 3, 4 (blocks with digits).
import random, math
from fractions import Fraction as Fr
from flint import arb, acb, ctx
ctx.prec = 600
random.seed(7)
print("Curated by Paata Ivanisvili")

def nodes(M): return range(-(2*M-1), 2*M, 2)

def correction(v, F):
    g = {}
    for n in F:
        d = 1
        for l in F:
            if l != n: d *= n-l
        s = 0
        for t, c in v.items():
            z = 1
            for l in F:
                if l != n: z *= t-l
            s += c*z
        g[n] = Fr(-s, d)
    return g

def val(f, x):
    s = acb(0)
    for n, c in f.items():
        cc = arb(c.numerator)/arb(c.denominator) if isinstance(c, Fr) else arb(c)
        s += acb(cc*(x*n).cos(), cc*(x*n).sin())
    return abs(s)

def check(v, q, D, F, Q, M):
    A = sum(abs(c) for c in v.values())
    S = sum(Fr(1, abs(n)) for n in F)
    g = correction(v, F)
    assert set(g) == set(F)
    gn = sum(abs(c) for c in g.values())
    DS = float(D*S)
    bound = 4*M*M*A*DS**q*math.exp(DS)/math.factorial(q)
    assert float(gn) <= bound*(1+1e-9)
    f = {n: Fr(c) for n, c in v.items()}
    for n, c in g.items(): f[n] = f.get(n, Fr(0)) + c
    for j in range(2*M):
        assert sum(c*n**j for n, c in f.items()) == 0
    X = 1/(arb(1).exp()*Q)
    w = max(float(val(f, X*j/6)) for j in range(-6, 7))
    assert w <= A*(2*M+1)*math.exp(-2*M)
    return float(gn)/bound, w/(A*(2*M+1)*math.exp(-2*M))

r1 = r2 = 0
cnt = 0
for trial in range(120):
    M = random.randint(1, 9); q = random.randint(1, 6)
    d = random.randint(0, 5)
    # v = (1 - z)^q * random polynomial, shifted into [-D, D]
    base = [random.randint(-4, 4) for _ in range(d+1)]
    if not any(base): base[0] = 1
    c = base[:]
    for _ in range(q):
        c = [(c[i] if i < len(c) else 0) - (c[i-1] if i > 0 else 0) for i in range(len(c)+1)]
    sh = random.randint(-len(c)+1, 0)
    v = {i+sh: x for i, x in enumerate(c) if x}
    D = max(1, max(abs(t) for t in v))
    Q = random.choice((2*D, 2*D+1, 3*D, 7*D+3)); Q = max(Q, 2)
    rm = (Q-1)//2
    F = [Q*k+random.choice((0, rm, random.randint(0, rm))) for k in nodes(M)]
    a, b = check(v, q, D, F, Q, M)
    r1 = max(r1, a); r2 = max(r2, b); cnt += 1
print("Lemma 2: (i), (ii) exact, (iii) hold in", cnt, "random cases, Q = 2D included; largest quotients: (i) %.3f, (iii) %.3f" % (r1, r2))

F0 = {0: 5, 1: -8, 4: 5, 6: -2}
for s, p in ((3, 29), (3, 53), (4, 29)):
    M = (p+1)//4; b = 4*s*p; Q = b**(s-1)
    F = [Q*k+sum(pow(k, j, p)*b**(s-j) for j in range(2, s+1)) for k in nodes(M)]
    a, w = check(F0, 3, 6, F, Q, M)
    print("Theorem 3, s = %d, P = %d, M = %d, Q = %d: one step ok; M^(s-1)/Q = %.2e" % (s, p, M, Q, M**(s-1)/Q))
print("ALL OK")
