# Curated by Paata Ivanisvili
"""Exact verification of the certificates of blind_reconstruction_A.md, Theorem 1 (odd integers s = 2a-1).

Each certificate file (certificates/*.json) contains s, lo, up, the list of triples (al,be,ga) of integers with al<=be, al+be+ga=-s,
rational coefficients c, and either d0 (all real d >= d0) or a single dimension d, and l0.
B(P,Q,R) = sum_f c_f <al,be;ga>,  <al,be;ga> = (P^al Q^be + P^be Q^al) R^ga / 2.
The program checks, in exact rational arithmetic only:
 (1) the cyclic sum of B is p_s;  (2) the cancellation conditions that give (A2);
 (3) for every integer l >= 0 the multiplier b_l is a positive factor times P_l(T), T = tau^2/4, and P_l has the required signs
     (see check_positivity).  Then, for d > 2K, K = -lo, the pair (s,d) is positive.
The comparison with the Gamma-function formula (floating point, last lines) is only a sanity check of the bookkeeping."""
import sys, os, json, glob, math, random
from fractions import Fraction as F
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx, Ordering
ctx = fmpq_mpoly_ctx.get(("t", "l", "d"), Ordering.lex); t, l, d = ctx.gens(); one = t * 0 + 1
q = lambda x: fmpq(F(x).numerator, F(x).denominator)

# ---------- polynomials in T on [0,inf) ----------
def sturm_count(p):
    """number of roots in (0,inf) of a squarefree p with p(0) != 0"""
    if p.degree() == 0: return 0
    seq = [p, p.derivative()]
    while seq[-1].degree() > 0: seq.append(-(seq[-2] % seq[-1]))
    if seq[-1] == 0: seq.pop()
    sg = lambda x: (x > 0) - (x < 0)
    var = lambda v: sum(1 for a, b in zip(v, v[1:]) if a * b < 0)
    at0 = [sg(r[0]) for r in seq if r[0] != 0]; inf = [sg(r[r.degree()]) for r in seq]
    return var(at0) - var(inf)
def strip(p):
    k = 0
    while p[k] == 0: k += 1
    return fmpq_poly([p[i] for i in range(k, p.degree() + 1)])
def nonneg(p):
    """p >= 0 on [0,inf)"""
    if p == 0: return True
    c, fac = p.factor_squarefree(); odd = fmpq_poly([1])
    for (f, e) in fac:
        if e % 2 == 1: odd = odd * f
    if odd.degree() > 0:
        o = strip(odd)
        if o.degree() > 0 and sturm_count(o) != 0: return False
    # sign is constant on (0,inf) away from roots of even multiplicity: find a point with p != 0
    for x in range(1, p.degree() + 2):
        v = p(fmpq(x))
        if v != 0: return v > 0
    raise ValueError
def positive(p):
    """p > 0 on [0,inf)"""
    return p != 0 and p[0] > 0 and nonneg(p) and sturm_count(p.factor_squarefree()[1][0][0] if False else squarefree(p)) == 0
def squarefree(p):
    c, fac = p.factor_squarefree(); r = fmpq_poly([1])
    for (f, e) in fac: r = r * f
    return r
def groups(D):
    G = {}
    for (i, j, k), v in D.items(): G.setdefault((j, k), {})[i] = v
    return {jk: fmpq_poly([c.get(i, fmpq(0)) for i in range(max(c) + 1)]) for jk, c in G.items()}

# ---------- the form ----------
def check_form(s, F_, c):
    a = (s + 1) // 2; assert s == 2 * a - 1
    cl = {}
    for (al, be, ga), x in zip(F_, c):
        assert al <= be and al + be + ga == -s; cl[tuple(sorted((al, be, ga)))] = cl.get(tuple(sorted((al, be, ga))), fmpq(0)) + x
    # cyclic sum of <al,be;ga> is (1/2) sum over the 6 permutations; p_s = (1/2)S(1-a,-a,0) - (1/4)S(1,-a,-a)
    want = {tuple(sorted((1 - a, -a, 0))): fmpq(1), tuple(sorted((1, -a, -a))): fmpq(-1, 2)}
    assert all(v == want.get(k, 0) for k, v in cl.items()) and all(k in cl for k in want), "cyclic sum"
    # (A2): for every exponent e < 1-a and n < 2(1-a-e) the two moment conditions of Section 2
    for e in sorted({x for f in F_ for x in f if x < 1 - a}):
        for n in range(2 * (1 - a - e)):
            pw = lambda x: fmpq(1) if n == 0 else fmpq(x) ** n
            m1 = sum((x * pw(ga) * ((al == e) + (be == e)) for (al, be, ga), x in zip(F_, c)), fmpq(0))
            m2 = sum((x * (pw(al) + pw(be)) for (al, be, ga), x in zip(F_, c) if ga == e), fmpq(0))
            assert m1 == 0 and m2 == 0, ("A2", e, n)

def multiplier_polynomial(s, lo, F_, c):
    """P(t,l,d) with b_l(tau) = (1/(2 pi)) pi^{d/2} Gamma(d/2-K) |phi_lo(t)|^2 P, t=tau/2, K=-lo"""
    K = -lo; half = fmpq(1, 2); L = (l + s) * half; D = (l + d - s) * half; h = d * half; ph = {lo: (one, t * 0)}
    for e in range(lo + 1, max(max(f) for f in F_) + 1):
        x, y = ph[e - 1]; A = L + (e - 1); B = D - e         # phi_e = phi_{e-1} (A+it)(B-it)
        re = A * B + t * t; im = t * (B - A); ph[e] = (x * re - y * im, x * im + y * re)
    P = t * 0
    for (al, be, ga), x in zip(F_, c):
        if ga >= 0 or x == 0: continue
        k = -ga; kap = one * (x / math.factorial(k - 1))
        for m in range(K - k): kap = kap * (h - K + m)
        P = P + kap * (ph[al][0] * ph[be][0] + ph[al][1] * ph[be][1])
    return P
def in_T(P):
    D = {}
    for (i, j, k), v in P.to_dict().items():
        assert i % 2 == 0; assert i >= 2, "P_l(0) is not identically zero"
        D[(i // 2 - 1, j, k)] = v          # divided by T
    return D
def check_piece(D, pole):
    """all coefficients of lam^j del^k are >= 0 on [0,inf) and the constant one is > 0 (at a pole of Gamma, l != 1: >= 0 with positive derivative at 0)"""
    G = groups(D); p = G.get((0, 0), fmpq_poly([0]))
    ok0 = p != 0 and nonneg(p) and sturm_count(strip(squarefree(p))) == 0 and (p[0] > 0 or (pole and p[0] == 0 and p[1] > 0))
    return ok0 and all(nonneg(g) for g in G.values())
def verify(fn):
    S = json.load(open(fn)); s, lo = S['s'], S['lo']; F_ = [tuple(f) for f in S['forms']]; c = [q(x) for x in S['c']]; a = (s + 1) // 2; K = -lo
    check_form(s, F_, c)
    P = multiplier_polynomial(s, lo, F_, c); l0 = S['l0']
    assert l0 > 1 - 2 * (a + lo); pole = lambda n: n % 2 == 1 and (n - 1) // 2 + a + lo <= 0
    if 'd' in S:
        dd = S['d']; assert dd > 2 * K; P = P.compose(t, l, one * dd); rng = f"d = {dd}"; shift_d = lambda Q: Q
    else:
        d0 = S['d0']; assert d0 > 2 * K; rng = f"all d >= {d0}"; shift_d = lambda Q: Q.compose(t, l, d + d0)
    P = shift_d(P)
    assert check_piece(in_T(P.compose(t, l + l0, d)), False), "uniform piece"
    for n in range(l0): assert check_piece(in_T(P.compose(t, one * n, d)), pole(n) and n != 1), ("l", n)
    return f"s = {s}, exponents in [{lo},{S['up']}], {rng}, l >= {l0} in one piece and l = 0,...,{l0-1} one by one: VERIFIED"

def gamma_check(fn, trials=6):
    """floating point: compare P with sum c_f pi^{d/2} Gamma(d/2+ga)/Gamma(-ga) Re(phi_al conj phi_be)"""
    import mpmath as mp
    S = json.load(open(fn)); s, lo = S['s'], S['lo']; F_ = [tuple(f) for f in S['forms']]; c = [q(x) for x in S['c']]; K = -lo; worst = 0
    P = multiplier_polynomial(s, lo, F_, c)
    for _ in range(trials):
        n = random.randint(0, 12); dd = S.get('d', None) or S['d0'] + random.randint(0, 9); tt = F(random.randint(1, 400), 37)
        val = P.compose(one * q(tt), one * n, one * dd).to_dict().get((0, 0, 0), fmpq(0))
        mp.mp.dps = 60; L = mp.mpf(n + s) / 2; D = mp.mpf(n + dd - s) / 2; T_ = mp.mpf(tt.numerator) / tt.denominator
        phi = lambda e: mp.gamma(L + e + 1j * T_) / mp.gamma(D - e - 1j * T_)
        tot = mp.mpf(0)
        for (al, be, ga), x in zip(F_, c):
            if ga >= 0: continue
            tot += (mp.mpf(int(x.p)) / int(x.q)) * mp.gamma(mp.mpf(dd) / 2 + ga) / mp.gamma(-ga) * mp.re(phi(al) * mp.conj(phi(be)))
        ref = mp.gamma(mp.mpf(dd) / 2 - K) * abs(phi(lo)) ** 2 * mp.mpf(int(val.p)) / int(val.q); worst = max(worst, float(abs(tot - ref) / abs(tot)))
    return worst
if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__)); fs = sys.argv[1:] or sorted(glob.glob(os.path.join(here, "certificates", "*.json")))
    for f in fs: print(os.path.basename(f), "|", verify(f), "| Gamma check, relative error %.1e" % gamma_check(f), flush=True)
