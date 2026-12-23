# Curated by Paata Ivanisvili
"""Second, independent decision of the sign conditions (V4), (V5): certified isolation of all complex roots (ball arithmetic)
instead of Sturm sequences, plus exact evaluation on a grid.  The multiplier polynomial is rebuilt here from scratch in the variables T, lam, del
by a different recursion (explicit products of (A+it) with real and imaginary parts as polynomials in T)."""
import sys, os, json, glob, math
from fractions import Fraction as F
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx, Ordering
ctx = fmpq_mpoly_ctx.get(("T", "x", "y"), Ordering.lex); T, x, y = ctx.gens(); one = T * 0 + 1
q = lambda z: fmpq(F(z).numerator, F(z).denominator)
def prod_linear(factors):
    """prod (A_i + sg_i it) = U + it V with U, V polynomials in T = t^2"""
    U, V = one, T * 0
    for A, sg in factors: U, V = U * A - T * V * sg, V * A + U * sg
    return U, V
def poly(S, lval, dval):
    """P~ = P/T as {(j,k): polynomial in T}; lval, dval are polynomials (shifted variables or constants)"""
    s, K = S['s'], -S['lo']; L = (lval + s) * fmpq(1, 2); D = (lval + dval - s) * fmpq(1, 2); h = dval * fmpq(1, 2); P = T * 0; cache = {}
    def ph(e):
        if e not in cache: cache[e] = prod_linear([(L + i, 1) for i in range(-K, e)] + [(D - 1 - i, -1) for i in range(-K, e)])
        return cache[e]
    for (al, be, ga), c in zip(S['forms'], S['c']):
        c = q(F(c))
        if ga >= 0 or c == 0: continue
        w = one * (c / math.factorial(-ga - 1))
        for i in range(K + ga): w = w * (h - K + i)
        (U1, V1), (U2, V2) = ph(al), ph(be); P = P + w * (U1 * U2 + T * V1 * V2)
    G = {}
    for (i, j, k), v in P.to_dict().items():
        assert i >= 1; G.setdefault((j, k), {})[i - 1] = v
    return {jk: fmpq_poly([d.get(i, fmpq(0)) for i in range(max(d) + 1)]) for jk, d in G.items()}
def sign_ok(p, strict, pole=False):
    if p[p.degree()] <= 0: return False
    if strict and not (p[0] > 0 or (pole and p[0] == 0 and p[1] > 0)): return False
    k = 0
    while p[k] == 0: k += 1
    r = fmpq_poly([p[i] for i in range(k, p.degree() + 1)])
    if r[0] <= 0: return False
    if r.degree() > 0:
        for z, mult in r.complex_roots():
            if z.imag.contains(0) and not (z.real < 0) and (mult % 2 == 1 or strict): return False      # possible positive root
    return all(p(fmpq(n, 8) ** 3) >= 0 for n in range(0, 60))
for fn in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "certificates", "*.json"))):
    S = json.load(open(fn)); a = (S['s'] + 1) // 2; dv = one * S['d'] if 'd' in S else y + S['d0']; ok = True; cnt = 0
    for n in [None] + list(range(S['l0'])):
        G = poly(S, x + S['l0'] if n is None else one * n, dv); pole = n is not None and n % 2 == 1 and n != 1 and (n - 1) // 2 + a + S['lo'] <= 0
        assert (0, 0) in G; cnt += len(G); ok = ok and all(sign_ok(p, jk == (0, 0), pole) for jk, p in G.items())
    print(os.path.basename(fn), "| polynomials checked:", cnt, "| all sign conditions hold:", ok, flush=True)
