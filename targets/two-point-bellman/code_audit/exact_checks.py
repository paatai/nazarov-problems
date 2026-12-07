"""Hostile audit, two-point-bellman: exact (symbolic) re-derivations, independent of code_A.

1. Theorem D(i): the split/dyadic tree S(m,k) from (0,0), evaluated node by node with x exact rationals and y exact
   algebraic numbers (sympy), for symbolic Lambda.  Expect value (m-1)(1-2^-k) + 1 - Lambda*sqrt(m).
2. Theorem B(ii)/(iii): E Otilde_K(f,|grad f|) for f = 1{x1=x2=1} on {-1,1}^2 (expect 0) and the dyadic value of
   g = 1_[0,1/4) (expect 1/16), exactly.
3. TP6: rank-3 dyadic g_* = (1,1,1,-1,-1,-1,-1,1): mean 0, int S(g_*) = cos 15 deg, exactly.
4. Theorem A(ii): the rank-3 dyadic family g = p + N(1_[0,1/8) - 1/8), exact quadratic in N.
"""
import itertools
from fractions import Fraction as Fr

import sympy as sp

Lam = sp.Symbol("Lambda", positive=True)


def tree_value(m, k):
    """Recursive evaluation of E[Otilde(leaf)] for Otilde = |x| - Lam*y; returns sympy expression."""
    moves = [("d", 1)]
    for j in range(1, m):
        moves += [("s", None)] * k
        moves.append(("d", 2 ** (k * j)))

    def val(i, x, y):
        if i == len(moves):
            return sp.Abs(x) - Lam * y
        kind, a = moves[i]
        if kind == "d":
            y2 = sp.sqrt(sp.Integer(a) ** 2 + y ** 2)
            return sp.Rational(1, 2) * (val(i + 1, x + a, y2) + val(i + 1, x - a, y2))
        # split: (29) with a = 0, b = y: children (x, 2y) and (x, 0); (x,0) is a leaf
        return sp.Rational(1, 2) * (val(i + 1, x, 2 * y) + (sp.Abs(x) - Lam * 0))

    return sp.nsimplify(sp.simplify(val(0, sp.Integer(0), sp.Integer(0))))


def check_D():
    for m, k in [(4, 2), (3, 3), (2, 1), (5, 2), (6, 1)]:
        v = sp.simplify(tree_value(m, k))
        closed = (m - 1) * (1 - sp.Rational(1, 2 ** k)) + 1 - Lam * sp.sqrt(m)
        print(f"D: m={m}, k={k}: tree value = {v};  closed form - tree = {sp.simplify(v - closed)}")
    v = tree_value(4, 2).subs(Lam, sp.pi / 2)
    print(f"D: (m,k)=(4,2), Lambda=pi/2: value = {sp.simplify(v)} = {sp.N(v, 30)}  (> 0 iff pi < 13/4)")


def grad_sq_cube(f, n):
    """f: dict on {-1,1}^n -> Fraction; returns dict |grad f|^2 with d_j f = (f - f o S_j)/2."""
    out = {}
    for x in f:
        s = Fr(0)
        for j in range(n):
            y = list(x)
            y[j] = -y[j]
            s += ((f[x] - f[tuple(y)]) / 2) ** 2
        out[x] = s
    return out


def check_B():
    n = 2
    f = {x: Fr(1 if x == (1, 1) else 0) for x in itertools.product([-1, 1], repeat=n)}
    g2 = grad_sq_cube(f, n)
    E = lambda h: sum(h.values(), Fr(0)) / len(h)
    d = lambda t: min(abs(t), abs(t - 1))
    val = E({x: f[x] ** 2 - g2[x] - 7 * d(f[x]) for x in f})  # K irrelevant since d(f) = 0
    print(f"B(ii): E f = {E(f)}, E f^2 = {E({x: f[x]**2 for x in f})}, E|grad f|^2 = {E(g2)}, E Otilde_K = {val}")
    # dyadic g = 1_[0,1/4): rank 2, values on quarters (1,0,0,0)
    vals = [Fr(1), Fr(0), Fr(0), Fr(0)]
    S2 = dyadic_S2(vals)
    m = sum(vals) / 4
    dy = sum(v ** 2 - s for v, s in zip(vals, S2)) / 4
    print(f"B(iii): dyadic g=1_[0,1/4): int g = {m}, int S^2 = {sum(S2)/4}, int Otilde_K(g,S(g)) = {dy}")


def dyadic_S2(vals):
    """vals: values of g on the 2^N dyadic intervals of rank N (left to right). Returns S(g)^2 per interval."""
    N = len(vals).bit_length() - 1
    assert 2 ** N == len(vals)
    levels = [list(vals)]
    while len(levels[-1]) > 1:
        v = levels[-1]
        levels.append([(v[2 * i] + v[2 * i + 1]) / 2 for i in range(len(v) // 2)])
    levels = levels[::-1]  # levels[k] has 2^k entries: g_k
    S2 = []
    for t in range(len(vals)):
        s = 0
        for k in range(N):
            gk = levels[k][t >> (N - k)]
            gk1 = levels[k + 1][t >> (N - k - 1)]
            s += (gk1 - gk) ** 2
        S2.append(s)
    return S2


def check_TP6():
    vals = [Fr(v) for v in (1, 1, 1, -1, -1, -1, -1, 1)]
    S2 = dyadic_S2(vals)
    intS = sum(sp.sqrt(sp.Rational(s.numerator, s.denominator)) for s in S2) / 8
    print(f"TP6: int g* = {sum(vals)/8}, S^2 per eighth = {[str(s) for s in S2]}, int S = {sp.nsimplify(intS)}"
          f" = {sp.N(intS, 20)}; cos(15deg) = {sp.N(sp.cos(sp.pi/12), 20)}; diff = {sp.simplify(intS - sp.cos(sp.pi/12))}")


def check_A_ii():
    p, N = sp.symbols("p N", real=True)
    mu = sp.Rational(1, 8)
    # g = p + N(1_[0,mu) - mu): on [0,mu) value p + N(1-mu), elsewhere p - N mu; for large N only [0,mu) is positive
    # and the negative part contributes 0 to (5/4) g_+^2.  int S^2 = int (g-p)^2.
    intS2 = mu * (N * (1 - mu)) ** 2 + (1 - mu) * (N * mu) ** 2
    val = sp.Rational(5, 4) * mu * (p + N * (1 - mu)) ** 2 - intS2
    print(f"A(ii): int Otilde(g,S(g)) for N > |p|/(1-mu), p - N mu < 0: {sp.expand(val)}; N^2 coefficient = "
          f"{sp.Poly(sp.expand(val), N).coeffs()[0]} (claimed 21/2048 = {sp.Rational(21, 2048)})")


if __name__ == "__main__":
    check_D()
    check_B()
    check_TP6()
    check_A_ii()
