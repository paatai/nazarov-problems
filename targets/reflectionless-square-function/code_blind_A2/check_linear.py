"""Curated by Paata Ivanisvili.  Checks of the linear algebra in blind_reconstruction_A2.md, 3.12 (evidence only; no proof depends on it).

For a polynomial height function h on R^k (degree <= N) and q homogeneous of degree l-1 let
   A_q(y,r) = (1/r) int_{S^{k-1}} q(theta) (h(y+r theta) - h(y)) dtheta .
The linearized equation for the degree l says: A_q(y,r) does not depend on r.  We compute, in exact rational arithmetic (up to the common
factor of the sphere integrals), the dimension of the space of all h of degree <= N that satisfy it for
   l = 1: q = 1;   l = 2: q = theta_e;   l = 3: q = theta_e theta_e', theta_e^2 - theta_e'^2.
Expected: l = 1 (and l <= 2): all harmonic polynomials;  l <= 3: affine functions, dimension k+1.
Same for the density p with q = theta_e: int q(theta) p(y+r theta) dtheta independent of r  =>  constants, dimension 1.
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb
import sympy as sp


def sph(a):
    """integral of theta^a over S^{k-1} divided by the area: prod (a_i-1)!! / (k (k+2) ... (k+|a|-2)), all a_i even"""
    if any(x % 2 for x in a): return Fr(0)
    v = Fr(1); n = sum(a); k = len(a)
    for x in a:
        for j in range(1, x, 2): v *= j
    for j in range(0, n, 2): v /= (k + j)
    return v


def monos(k, N): return [a for a in product(range(N + 1), repeat=k) if sum(a) <= N]


def conditions(k, N, qs, skip):
    """rows of the linear system: coefficient of y^b r^m (m not in skip) of int q(theta) h(y+r theta) dtheta, for h = sum c_a y^a"""
    M = monos(k, N); col = {a: i for i, a in enumerate(M)}; rows = {}
    for iq, q in enumerate(qs):
        for a in M:
            for g in product(*[range(x + 1) for x in a]):                         # theta^g r^|g| y^(a-g)
                m = sum(g)
                if m in skip: continue
                c = 1
                for x, z in zip(a, g): c *= comb(x, z)
                v = sum((cq * sph(tuple(z + w for z, w in zip(g, mq))) for mq, cq in q.items()), Fr(0)) * c
                if v:
                    key = (iq, tuple(x - z for x, z in zip(a, g)), m)
                    rows.setdefault(key, {}); rows[key][col[a]] = rows[key].get(col[a], Fr(0)) + v
    A = sp.zeros(max(1, len(rows)), len(M))
    for i, r in enumerate(rows.values()):
        for j, v in r.items(): A[i, j] = sp.Rational(v.numerator, v.denominator)
    return len(M) - A.rank()


def e(k, *idx):
    v = [0] * k
    for i in idx: v[i] += 1
    return tuple(v)


for k, N in ((2, 6), (3, 5), (4, 4)):
    one = [{e(k): Fr(1)}]; lin = [{e(k, i): Fr(1)} for i in range(k)]
    quad = [{e(k, i, j): Fr(1)} for i in range(k) for j in range(i)] + [{e(k, 0, 0): Fr(1), e(k, i, i): Fr(-1)} for i in range(1, k)]
    har = sum(comb(k + m - 1, k - 1) - (comb(k + m - 3, k - 1) if m >= 2 else 0) for m in range(N + 1))
    # A_q = (1/r) int q (h(y+r th) - h(y)): the power r^1 gives the constant; r^0 cancels for q=1 and has zero mean for the other q
    d1 = conditions(k, N, one, {0, 1}); d2 = conditions(k, N, one + lin, {0, 1}); d3 = conditions(k, N, one + lin + quad, {0, 1})
    p1 = conditions(k, N, lin, {0})
    print(f"k={k}, degree<={N}: heights: l=1: {d1}, l<=2: {d2} (harmonic polynomials: {har}); l<=3: {d3} (affine: {k + 1});  density, q=theta_e: {p1} (constants: 1)")

print("harmonicity of the test polynomials:", [sp.simplify(sum(sp.diff(P, v, 2) for v in sp.symbols('n a b'))) for P in
      (lambda n, a, b: (n, n * a * b, n * (a ** 2 - b ** 2)))(*sp.symbols('n a b'))])
t, k = sp.symbols('t k', positive=True); Om = sp.Function('Om')
print("psi_0 admissible: (k Om + t Om') t^(k-1) - (t^k Om)' =", sp.simplify((k * Om(t) + t * sp.diff(Om(t), t)) * t ** (k - 1) - sp.diff(t ** k * Om(t), t)))
s = sp.symbols('s')
kk = sp.symbols('K'); kc = 2 * (kk - s); g = 2 * kk / 3
print("exponents: 3g-2s-kappa_c =", sp.simplify(3 * g - 2 * s - kc), ";  3g-3s-(2(K-s)-s) =", sp.simplify(3 * g - 3 * s - (2 * (kk - s) - s)))
