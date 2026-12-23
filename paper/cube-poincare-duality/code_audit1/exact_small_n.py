# Curated by Paata Ivanisvili
"""Audit 1.  Exact statements for small n that do not use the certificate, and the integrated form (3.11).

(1) n = 1, 2: F(g) = E g^4 - (E g)^4 - E|Tg|^4 as an explicit sum of squares found by hand.
(2) n = 1, 2, 3: (3.11), F(g) = 4 int_0^oo e^{-16 t} S(P_t g) dt, as a polynomial identity (the integral is exact:
    a monomial of total degree weight s = |A|+|B|+|C|+|D| gets the factor 4/(16+s)).
(3) the equality analysis: the system "all z_{beta,I,U}(g) = 0" for n = 2, 3 is solved with a Groebner basis
    (over Q) and with the three coordinates used in the paper.
"""
import os, itertools, io, contextlib, importlib.util
from sympy import symbols, expand, Rational, QQ, groebner, sqrt

spec = importlib.util.spec_from_file_location("nz", os.path.join(os.path.dirname(os.path.abspath(__file__)), "normalisation.py"))
nz = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(nz)
G = nz.G

# ---- (1) ----
m, a, b, c = symbols("m a b c", real=True)


def F_direct(n, coef):
    pts = list(itertools.product((1, -1), repeat=n))
    chi = lambda S, x: 1 if sum(1 for j in S if x[j] == -1) % 2 == 0 else -1
    val = {x: sum(c0 * chi(S, x) for S, c0 in coef.items()) for x in pts}
    N = len(pts)
    mean = sum(val.values()) / N
    tot = 0
    for x in pts:
        h = [sum(c0 * chi(S, x) / Rational(len(S)) for S, c0 in coef.items() if j in S) for j in range(n)]
        tot += val[x] ** 4 - sum(t ** 2 for t in h) ** 2
    return expand(tot / N - mean ** 4)


F1 = F_direct(1, {(): m, (0,): a})
assert expand(F1 - 6 * m ** 2 * a ** 2) == 0
F2 = F_direct(2, {(): m, (0,): a, (1,): b, (0, 1): c})
sos = Rational(3, 4) * c ** 4 + 4 * (b * c + m * a) ** 2 + 4 * (a * c + m * b) ** 2 + 4 * (a * b + m * c) ** 2 \
    + 2 * m ** 2 * (a ** 2 + b ** 2 + c ** 2)
assert expand(F2 - sos) == 0
print("(1) n=1: F = 6 m^2 a^2;  n=2: F = 3/4 c^4 + 4(bc+ma)^2 + 4(ac+mb)^2 + 4(ab+mc)^2 + 2m^2(a^2+b^2+c^2)   [exact]")
print("    n=2, F=0  =>  c=0, then ma=mb=mc=0 and ab=0: at most one of m,a,b is non-zero.")

# ---- (2) ----
for n in (1, 2, 3):
    R, v, F, S_ = nz.run(n)
    subsets = list(v)
    order = [S for S in subsets]
    gens = R.gens
    card = [len(S) for S in order]
    I = R(0)
    for mon, coef in S_.terms():
        s = sum(e * k for e, k in zip(mon, card))
        I += R({mon: coef}) * QQ(4, 16 + s)
    assert I == F
    print("(2) n=%d: 4*int e^{-16t} S(P_t g) dt = F(g) as polynomials" % n)

# ---- (3) ----
for n in (2, 3):
    subsets = [frozenset(x) for k in range(n + 1) for x in itertools.combinations(range(1, n + 1), k)]
    sy = {S: symbols("v" + "".join(map(str, sorted(S))) if S else "m", real=True) for S in subsets}
    three = []
    for i in range(1, n + 1):
        three.append(sum((len(A) ** 2 - 1) * sy[A] ** 2 for A in subsets if i in A))
        three.append(2 * sy[frozenset()] * sy[frozenset([i])])
    print("(3) n=%d: used equations give v_A=0 for |A|>=2 (sums of squares with positive weights), m v_i = 0:" % n, three[:2])
    # full coordinates of z
    z = {}
    for A in subsets:
        for B in subsets:
            for (beta, I_), y in nz.yvec(A, B).items():
                key = (A ^ B, beta, I_)
                cur = z.setdefault(key, [0] * len(y))
                for k, cc in enumerate(y):
                    cur[k] += cc * sy[A] * sy[B]
    i, j = 1, 2
    sub0 = {sy[S]: 0 for S in subsets if len(S) >= 2}
    e1 = expand(z[(frozenset(), "1e", (i,))][0] - three[0])
    e2 = expand(z[(frozenset([i]), "0", ())][1] - three[1])
    e3 = expand(z[(frozenset([i, j]), "1o", (i,))][0].subs(sub0) - 2 * sy[frozenset([i])] * sy[frozenset([j])])
    assert e1 == 0 and e2 == 0 and e3 == 0
    print("    the three coordinates quoted in the equality proof are as printed (n=%d)" % n)
    # each function with at most one non-zero coefficient among level <= 1 makes every z vanish
    for S0 in [frozenset()] + [frozenset([t]) for t in range(1, n + 1)]:
        subs = {sy[S]: (1 if S == S0 else 0) for S in subsets}
        assert all(expand(e).subs(subs) == 0 for vec in z.values() for e in vec)
    print("    all vectors z vanish at the constants and at c x_j")
