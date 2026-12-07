#!/usr/bin/env python3
"""Exact-arithmetic checks for paper/two-point-bellman/main.tex.

Run:   python3 exact_checks.py > exact_checks.txt
Single process.  Exact rational arithmetic (fractions), exact arithmetic in
Q(sqrt2, sqrt3), sympy for symbolic Lambda; mpmath only where a real number
(pi, square roots of rationals, a zero of 1F1) is evaluated, and such lines
are marked "numerical".

Sections:
  1. Theorem D(a): values of the split trees T(m,k), symbolic in Lambda;
     1b. the self-similar trees of the second proof, built move by move from
     rule (29), against their recursion.
  2. Theorems C and D: the tree T(4,2) as a relaxed pair of dimension 10,
     built by the concatenation in the proof of Theorem C(i); all constraints
     checked exactly; relaxed value versus cube value of the same f.
  3. Theorem A: dyadic spikes, the examples x1+x2+x1x2/2 and 1+(5/3)x1,
     the quadratic-form identities, and a small exhaustive search.
  4. Theorem B: the extremal function, the dyadic value 1/16, and a grid
     check of the Huber-type minimisation at x = 1/4.
  5. Identities (2.1), (2.2) and Lemma 3.1(a) on random integer functions.
  6. Davis's constant s_1 (numerical).
"""
from fractions import Fraction as Fr
from itertools import product
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 40
random.seed(20261207)


# ----------------------------------------------------------------------------
# exact arithmetic in Q(sqrt2, sqrt3), basis (1, sqrt2, sqrt3, sqrt6)
# ----------------------------------------------------------------------------
class Q23:
    __slots__ = ("c",)

    def __init__(self, c0=0, c1=0, c2=0, c3=0):
        self.c = (Fr(c0), Fr(c1), Fr(c2), Fr(c3))

    @staticmethod
    def lift(v):
        return v if isinstance(v, Q23) else Q23(v)

    def __add__(self, o):
        o = Q23.lift(o)
        return Q23(*[a + b for a, b in zip(self.c, o.c)])

    __radd__ = __add__

    def __neg__(self):
        return Q23(*[-a for a in self.c])

    def __sub__(self, o):
        return self + (-Q23.lift(o))

    def __rsub__(self, o):
        return Q23.lift(o) - self

    def __mul__(self, o):
        o = Q23.lift(o)
        a0, a1, a2, a3 = self.c
        b0, b1, b2, b3 = o.c
        return Q23(
            a0 * b0 + 2 * a1 * b1 + 3 * a2 * b2 + 6 * a3 * b3,
            a0 * b1 + a1 * b0 + 3 * (a2 * b3 + a3 * b2),
            a0 * b2 + a2 * b0 + 2 * (a1 * b3 + a3 * b1),
            a0 * b3 + a3 * b0 + a1 * b2 + a2 * b1,
        )

    __rmul__ = __mul__

    def conj2(self):  # sqrt2 -> -sqrt2
        a0, a1, a2, a3 = self.c
        return Q23(a0, -a1, a2, -a3)

    def conj3(self):  # sqrt3 -> -sqrt3
        a0, a1, a2, a3 = self.c
        return Q23(a0, a1, -a2, -a3)

    def inv(self):
        r = self * self.conj2()
        assert r.c[1] == 0 and r.c[3] == 0
        n = r * r.conj3()
        assert n.c[1] == n.c[2] == n.c[3] == 0 and n.c[0] != 0
        return self.conj2() * r.conj3() * Q23(1 / n.c[0])

    def __truediv__(self, o):
        return self * Q23.lift(o).inv()

    def is_zero(self):
        return all(a == 0 for a in self.c)

    def rational(self):
        assert self.c[1] == self.c[2] == self.c[3] == 0, self.c
        return self.c[0]

    def __eq__(self, o):
        return (self - Q23.lift(o)).is_zero()

    def __hash__(self):
        return hash(self.c)

    def to_mp(self):
        a0, a1, a2, a3 = self.c
        f = lambda q: mp.mpf(q.numerator) / q.denominator
        return f(a0) + f(a1) * mp.sqrt(2) + f(a2) * mp.sqrt(3) + f(a3) * mp.sqrt(6)

    def __repr__(self):
        names = ["", "*sqrt2", "*sqrt3", "*sqrt6"]
        parts = [f"{a}{n}" for a, n in zip(self.c, names) if a != 0]
        return " + ".join(parts) if parts else "0"


def squarefree_split(n):
    """n = s^2 * m with m squarefree; returns (s, m)."""
    s, m, p = 1, 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        s *= p ** (e // 2)
        if e % 2:
            m *= p
        p += 1
    return s, m * n


def sqrt_rational(q):
    """Exact square root of a nonnegative rational, as an element of Q23."""
    q = Fr(q)
    assert q >= 0
    if q == 0:
        return Q23(0)
    s, m = squarefree_split(q.numerator * q.denominator)
    coeff = Fr(s, q.denominator)
    idx = {1: 0, 2: 1, 3: 2, 6: 3}[m]
    c = [0, 0, 0, 0]
    c[idx] = coeff
    return Q23(*c)


# ----------------------------------------------------------------------------
# functions on {-1,1}^n as dicts point -> value
# ----------------------------------------------------------------------------
def points(n):
    return list(product((1, -1), repeat=n))


def flip(x, j):
    return x[:j] + (-x[j],) + x[j + 1:]


def avg(vals):
    vals = list(vals)
    tot = vals[0]
    for v in vals[1:]:
        tot = tot + v
    return tot * Fr(1, len(vals))


def cond_exp(f, n, k):
    """E[f | x_1..x_k] as a dict on {-1,1}^n."""
    groups = {}
    for x in points(n):
        groups.setdefault(x[:k], []).append(f[x])
    means = {key: avg(vals) for key, vals in groups.items()}
    return {x: means[x[:k]] for x in points(n)}


def partial(f, n, j):  # j = 0..n-1 (coordinate j+1)
    return {x: (f[x] - f[flip(x, j)]) * Fr(1, 2) for x in points(n)}


def grad_sq(f, n):
    parts = [partial(f, n, j) for j in range(n)]
    return {x: sum((p[x] * p[x] for p in parts), Fr(0)) for x in points(n)}


def mart_diffs(f, n):
    ce = [cond_exp(f, n, k) for k in range(n + 1)]
    return [{x: ce[k][x] - ce[k - 1][x] for x in points(n)} for k in range(1, n + 1)]


def square_fn_sq(f, n):
    ds = mart_diffs(f, n)
    return {x: sum((d[x] * d[x] for d in ds), Fr(0)) for x in points(n)}


def walsh(f, n):
    out = {}
    for S in product((0, 1), repeat=n):
        out[S] = avg([f[x] * prod_w(x, S) for x in points(n)])
    return out


def prod_w(x, S):
    r = 1
    for xi, s in zip(x, S):
        if s:
            r *= xi
    return r


def line(s=""):
    print(s)


def fl(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


# ----------------------------------------------------------------------------
# 1. Theorem D(a): the split trees T(m,k)
# ----------------------------------------------------------------------------
Lam = sp.Symbol("Lambda", positive=True)


def tree_moves(m, k):
    moves = [("d", 1)]
    for j in range(1, m):
        moves += [("s", None)] * k + [("d", 2 ** (k * j))]
    return moves


def tree_value(x, y, moves):
    """Value of the tree for the obstacle |x| - Lambda*y (sympy, exact)."""
    if not moves:
        return sp.Abs(x) - Lam * y
    kind, a = moves[0]
    rest = moves[1:]
    if kind == "s":  # (a,b) = (0,y): children (x,2y) continuing, (x,0) stopped
        return sp.Rational(1, 2) * (tree_value(x, 2 * y, rest) + sp.Abs(x))
    ynew = sp.sqrt(a ** 2 + y ** 2)
    return sp.Rational(1, 2) * (tree_value(x + a, ynew, rest) + tree_value(x - a, ynew, rest))


def section1():
    line("== 1. Theorem D(a): values of the trees T(m,k) for |x| - Lambda*y ==")
    line("formula: V(m,k) = (m-1)(1-2^-k) + 1 - Lambda*sqrt(m)")
    for (m, k) in [(1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 2), (5, 2), (3, 3), (4, 3), (6, 1)]:
        v = sp.nsimplify(sp.expand(tree_value(sp.Integer(0), sp.Integer(0), tree_moves(m, k))))
        formula = (m - 1) * (1 - sp.Rational(1, 2 ** k)) + 1 - Lam * sp.sqrt(m)
        ok = sp.simplify(v - formula) == 0
        depth = len(tree_moves(m, k))
        line(f"(m,k)=({m},{k}) depth {depth:2d}: value = {sp.simplify(v)}   matches formula: {ok}")
        assert ok
    v42 = 13 * sp.Rational(1, 4) - sp.pi
    line(f"Lambda = pi/2, (m,k)=(4,2): value 13/4 - pi = {sp.N(v42, 20)} (numerical) > 0")
    assert v42 > 0
    for (m, k) in [(2, 2), (3, 2), (2, 3), (2, 9)]:
        val = (m - 1) * (1 - sp.Rational(1, 2 ** k)) + 1 - sp.pi / 2 * sp.sqrt(m)
        line(f"  for comparison (m,k)=({m},{k}) at Lambda=pi/2: {sp.N(val, 12)} (numerical)")
    line()
    section1b()


def move(x, y, a, b):
    """The two children of the move (a,b) at (x,y) in rule (29)."""
    return [(x + a, sp.sqrt(a ** 2 + (y + b) ** 2)), (x - a, sp.sqrt(a ** 2 + (y - b) ** 2))]


def obstacle_D(x, y):
    return sp.Abs(x) - Lam * y


def selfsimilar_value(x, y, N, tau, k):
    """Value of the self-similar tree: N cycles from (x,y) = (0,Y), then stop."""
    assert x == 0
    if N == 0:
        return obstacle_D(x, y)
    total = 0
    for (x1, y1) in move(x, y, tau * y, 0):
        prob, part, yy = sp.Rational(1, 2), 0, y1
        for _ in range(k):
            stay, leaf = move(x1, yy, 0, yy)
            assert stay == (x1, 2 * yy) and leaf == (x1, 0)
            part += prob / 2 * obstacle_D(*leaf)
            prob, yy = prob / 2, 2 * yy
        leaf, cont = move(x1, yy, x1, -yy)
        assert sp.simplify(leaf[0] - 2 * x1) == 0 and sp.simplify(leaf[1] - sp.Abs(x1)) == 0
        part += prob / 2 * obstacle_D(*leaf)
        part += prob / 2 * selfsimilar_value(cont[0], cont[1], N - 1, tau, k)
        total += part
    return total


def section1b():
    line("== 1b. Theorem D(a), second proof: the self-similar trees ==")
    line("trees built move by move from rule (29); recursion T_0 = -Lambda, T_N = alpha + rho*T_(N-1),")
    line("alpha = tau(1 - 2^(-k-1) Lambda), rho = sqrt(1 + tau^2 + 4^(-k-1) tau^2)")
    for tau in [sp.Rational(3, 4), sp.Rational(1, 3)]:
        for k in [0, 1, 2]:
            alpha = tau * (1 - Lam / 2 ** (k + 1))
            rho = sp.sqrt(1 + tau ** 2 + tau ** 2 / 4 ** (k + 1))
            T = -Lam
            for N in [1, 2, 3]:
                T = alpha + rho * T
                v = selfsimilar_value(sp.Integer(0), sp.Integer(1), N, tau, k)
                ok = sp.simplify(sp.expand(v - T)) == 0
                assert ok
            line(f"tau = {tau}, k = {k}: tree values for N = 1, 2, 3 equal the recursion exactly: {ok}")
    line("parameter choice tau = 1/(2 Lambda), 2^(k+1) >= 4 Lambda (k minimal):")
    for L in [sp.Rational(1, 2), sp.Integer(1), sp.Integer(5), sp.Integer(50)]:
        tau = 1 / (2 * L)
        k = 0
        while 2 ** (k + 1) < 4 * L:
            k += 1
        alpha = tau * (1 - L / 2 ** (k + 1))
        rho = sp.sqrt(1 + tau ** 2 + tau ** 2 / 4 ** (k + 1))
        rho2 = 1 + tau ** 2 + tau ** 2 / 4 ** (k + 1)
        assert sp.simplify(rho ** 2 - rho2) == 0 and rho2.is_Rational
        assert alpha >= sp.Rational(3, 4) * tau
        assert (1 + sp.Rational(5, 8) * tau ** 2) ** 2 >= rho2  # rho - 1 <= (5/8) tau^2
        assert (alpha / (sp.Rational(12, 5) * L) + 1) ** 2 > rho2  # alpha/(rho-1) > (12/5) Lambda
        q = alpha / (rho - 1)
        line(f"  Lambda = {L}: k = {k}; alpha >= (3/4)tau, rho - 1 <= (5/8)tau^2, "
             f"alpha/(rho-1) > (12/5)Lambda (exact); alpha/(rho-1) = {sp.N(q, 8)} (numerical)")
    L = mp.pi / 2
    tau, k = 1 / (2 * L), 2
    alpha = tau * (1 - L / 2 ** (k + 1))
    rho = mp.sqrt(1 + tau ** 2 + tau ** 2 / 4 ** (k + 1))
    T = -L
    vals = {}
    for N in range(1, 101):
        T = alpha + rho * T
        vals[N] = T
    line(f"  Lambda = pi/2: k = 2, alpha/(rho-1) = {mp.nstr(alpha / (rho - 1), 12)}, "
         f"T_10 = {mp.nstr(vals[10], 12)}, T_100 = {mp.nstr(vals[100], 12)} (numerical)")
    assert vals[10] > 0
    line()


# ----------------------------------------------------------------------------
# 2. The tree T(4,2) as a relaxed pair (proof of Theorem C(i))
# ----------------------------------------------------------------------------
def pad(pair, n_from, n_to):
    f, G = pair
    for n in range(n_from, n_to):
        f = {x + (e,): v for x, v in f.items() for e in (1, -1)}
        G = {x + (e,): g + [Q23(0)] for x, g in G.items() for e in (1, -1)}
    return f, G


def build_pair(x, y, moves):
    """Relaxed pair realising the tree from (x, y); returns (f, G, n).
    x is rational, y is an element of Q23 equal to a nonnegative real."""
    if not moves:
        return {(): Q23(x)}, {(): [y]}, 0
    kind, a = moves[0]
    rest = moves[1:]
    if kind == "s":
        a, b = 0, y
        children = [build_pair(x, y + y, rest), ({(): Q23(x)}, {(): [Q23(0)]}, 0)]
        ys = [y + y, Q23(0)]
    else:
        b = Q23(0)
        y2 = (Q23(a * a) + y * y).rational()
        ynew = sqrt_rational(y2)
        children = [build_pair(x + a, ynew, rest), build_pair(x - a, ynew, rest)]
        ys = [ynew, ynew]
    n = max(c[2] for c in children)
    padded = [pad((c[0], c[1]), c[2], n) for c in children]
    f, G = {}, {}
    for eps, (fe, Ge), ye in zip((1, -1), padded, ys):
        for z in points(n):
            g = Ge[z]
            if ye.is_zero():
                g0, g1 = g[0], Q23(0)
            else:
                g0 = g[0] / ye * (y + b * eps)
                g1 = g[0] / ye * Q23(eps * a)
            f[(eps,) + z] = fe[z]
            G[(eps,) + z] = [g0, g1] + g[1:]
    return f, G, n + 1


def section2():
    line("== 2. Theorems C and D: T(4,2) as a relaxed pair (concatenation of Theorem C(i)) ==")
    f, G, n = build_pair(Fr(0), Q23(0), tree_moves(4, 2))
    P = points(n)
    line(f"dimension n = {n}, number of points = {len(P)}")
    assert all(len(G[x]) == n + 1 for x in P)
    # constraints E[G_j | F_j] = E[partial_j f | F_j], j = 1..n
    for j in range(1, n + 1):
        pj = partial(f, n, j - 1)
        lhs = cond_exp({x: G[x][j] for x in P}, n, j)
        rhs = cond_exp(pj, n, j)
        assert all(lhs[x] == rhs[x] for x in P), j
    line("constraints E[G_j|F_j] = E[partial_j f|F_j] for j = 1..10: all hold exactly")
    Ef = avg([f[x] for x in P])
    line(f"E f = {Ef}")
    assert Ef.is_zero()
    assert all(G[x][0].is_zero() for x in P)
    line("G_0 = 0 identically (so E G_0 = 0)")
    normsq = {x: sum((g * g for g in G[x]), Q23(0)).rational() for x in P}
    vals = sorted(set(normsq.values()))
    line(f"|G|^2 takes the values {fl(vals)}")
    absf = {x: abs(f[x].rational()) for x in P}
    E_absf = avg([absf[x] for x in P])
    E_absG = avg([sqrt_rational(normsq[x]) for x in P]).rational()
    line(f"E|f| = {E_absf},  E|G| = {E_absG}")
    line(f"relaxed value E[|f| - Lambda|G|] = {E_absf} - {E_absG}*Lambda")
    assert E_absf == Fr(13, 4) and E_absG == 2
    rel = mp.mpf(13) / 4 - mp.pi
    line(f"at Lambda = pi/2: 13/4 - pi = {mp.nstr(rel, 20)} (numerical)")
    fr = {x: f[x].rational() for x in P}
    gs = grad_sq(fr, n)
    E_grad = sum(mp.sqrt(mp.mpf(v.numerator) / v.denominator) for v in gs.values()) / len(P)
    cube = mp.mpf(E_absf.numerator) / E_absf.denominator - mp.pi / 2 * E_grad
    line(f"cube functional of the same f: E|grad f| = {mp.nstr(E_grad, 20)} (numerical)")
    line(f"E[|f| - (pi/2)|grad f|] = {mp.nstr(cube, 20)} (numerical)")
    sq = square_fn_sq(fr, n)
    E_S = sum(mp.sqrt(mp.mpf(v.numerator) / v.denominator) for v in sq.values()) / len(P)
    line(f"dyadic functional of the same f: E[|f| - (pi/2) S(f)] = {mp.nstr(mp.mpf(13)/4 - mp.pi/2*E_S, 20)} (numerical)")
    xs = sorted(set(abs(v) for v in fr.values()))
    line(f"max |f| = {xs[-1]} (all states of the tree satisfy |x| <= 1+4+16+64 = 85)")
    line()


# ----------------------------------------------------------------------------
# 3. Theorem A
# ----------------------------------------------------------------------------
def section3():
    line("== 3. Theorem A ==")
    U, W = sp.symbols("U W", nonnegative=True)
    e1 = sp.expand((sp.Rational(5, 4) - sp.Rational(3, 2)) * U**2 + U*W - sp.Rational(3, 2)*W**2
                   + (U/2 - W)**2 + W**2/2)
    e2 = sp.expand(-sp.Rational(1, 6)*U**2 + U*W - sp.Rational(3, 2)*W**2 + (U - 3*W)**2/6)
    line(f"(5/4-3/2)U^2+UW-(3/2)W^2 = -(U/2-W)^2 - W^2/2 : {e1 == 0}")
    line(f"(4/3-3/2)U^2+UW-(3/2)W^2 = -(U-3W)^2/6       : {e2 == 0}")
    assert e1 == 0 and e2 == 0
    # dyadic spikes g = p + R(2^k 1_{A_k} - 1), R = |p| + 1
    for c in (Fr(5, 4), Fr(4, 3)):
        for p in (Fr(-1), Fr(0), Fr(1, 2), Fr(2)):
            R = abs(p) + 1
            row = []
            for k in range(2, 9):
                P = points(k)
                g = {x: p + R * ((2 ** k if all(v == 1 for v in x) else 0) - 1) for x in P}
                S2 = square_fn_sq(g, k)
                assert avg([g[x] for x in P]) == p
                val = avg([c * max(g[x], 0) ** 2 - S2[x] for x in P])
                gp = avg([max(g[x], 0) ** 2 for x in P])
                gm = avg([max(-g[x], 0) ** 2 for x in P])
                assert val == (c - 1) * gp - gm + p * p
                assert val >= (c - 1) * R * R * 2 ** (k - 2) - (2 * abs(p) + 1) ** 2
                row.append(str(val))
            line(f"c={c}, p={p}: E[c g_+^2 - S(g)^2] for k=2..8: " + ", ".join(row))
    # cube examples
    f = {x: Fr(x[0] + x[1]) + Fr(1, 2) * x[0] * x[1] for x in points(2)}
    Ef = avg(f.values())
    Ep = avg([max(v, 0) ** 2 for v in f.values()])
    Eg = avg(grad_sq(f, 2).values())
    line(f"f = x1+x2+x1x2/2: E f = {Ef}, E f_+^2 = {Ep}, E|grad f|^2 = {Eg}, ratio = {Eg / Ep}")
    assert Ef == 0 and Eg / Ep == Fr(8, 5)
    f = {x: 1 + Fr(5, 3) * x[0] for x in points(1)}
    val = avg([Fr(5, 4) * max(f[x], 0) ** 2 - grad_sq(f, 1)[x] for x in points(1)])
    line(f"f = 1+(5/3)x1: E f = {avg(f.values())}, E[(5/4)f_+^2 - |grad f|^2] = {val}  (bound 2)")
    assert val == Fr(5, 3)
    # exhaustive search, mean-zero integer functions
    for n, R in ((2, 6), (3, 2)):
        best = None
        P = points(n)
        for values in product(range(-R, R + 1), repeat=len(P)):
            if sum(values) != 0 or max(values) <= 0:
                continue
            f = dict(zip(P, map(Fr, values)))
            r = avg(grad_sq(f, n).values()) / avg([max(v, 0) ** 2 for v in f.values()])
            if best is None or r < best[0]:
                best = (r, values)
        line(f"search n={n}, integer values in [-{R},{R}], mean 0: min E|grad f|^2/E f_+^2 = {best[0]} at {best[1]}")
        assert best[0] >= Fr(4, 3)
    line()


# ----------------------------------------------------------------------------
# 4. Theorem B
# ----------------------------------------------------------------------------
def d01(x):
    return min(abs(x), abs(x - 1))


def huber(K, dl):
    return dl * dl if dl <= K / 2 else K * dl - K * K / 4


def section4():
    line("== 4. Theorem B ==")
    for n in (2, 3, 4):
        P = points(n)
        f = {x: Fr(1 if (x[0] == 1 and x[1] == 1) else 0) for x in P}
        Ef = avg(f.values())
        Ef2 = avg([v * v for v in f.values()])
        Eg = avg(grad_sq(f, n).values())
        line(f"n={n}: f = 1{{x1=x2=1}}: E f = {Ef}, E f^2 = {Ef2}, E|grad f|^2 = {Eg}, "
             f"E[f^2 - |grad f|^2] = {Ef2 - Eg}")
        assert Ef == Fr(1, 4) and Ef2 - Eg == 0
    P = points(2)
    g = {x: Fr(1 if (x[0] == 1 and x[1] == 1) else 0) for x in P}
    S2 = square_fn_sq(g, 2)
    line(f"dyadic g = 1_{{A_2}}: values of S(g)^2 = {fl(sorted(set(S2.values())))}, "
         f"E S(g)^2 = {avg(S2.values())}, E[g^2 - S(g)^2] = {avg([g[x]**2 - S2[x] for x in P])}")
    assert avg(S2.values()) == Fr(3, 16)
    for K in (Fr(1), Fr(2), Fr(5)):
        best = None
        for i in range(0, 2401):
            v = Fr(i, 800)
            s = huber(K, d01(Fr(1, 4) + v)) + huber(K, d01(Fr(1, 4) - v))
            if best is None or s < best[0]:
                best = (s, [v])
            elif s == best[0]:
                best[1].append(v)
        line(f"K={K}: min over v in [0,3] (step 1/800) of H_K(d(1/4+v))+H_K(d(1/4-v)) = {best[0]} at v = {fl(best[1])}")
        assert best[0] == Fr(1, 8)
    line()


# ----------------------------------------------------------------------------
# 5. identities on random functions
# ----------------------------------------------------------------------------
def section5():
    line("== 5. identities (2.1), (2.2), Lemma 3.1(a) on random integer functions ==")
    for trial in range(30):
        n = random.randint(1, 5)
        P = points(n)
        f = {x: Fr(random.randint(-9, 9)) for x in P}
        ds = mart_diffs(f, n)
        for k in range(1, n + 1):
            lhs = cond_exp(partial(f, n, k - 1), n, k)
            assert all(lhs[x] == ds[k - 1][x] for x in P)
        Ef = avg(f.values())
        assert avg(square_fn_sq(f, n).values()) == avg([v * v for v in f.values()]) - Ef * Ef
        fh = walsh(f, n)
        assert avg(grad_sq(f, n).values()) == sum(sum(S) * c * c for S, c in fh.items())
    line("30 random functions (n <= 5): E[d_k f | F_k] = d_k f, E S(f)^2 = Var f, "
         "E|grad f|^2 = sum |S| fhat(S)^2: all hold exactly")
    line()


# ----------------------------------------------------------------------------
# 6. Davis's constant
# ----------------------------------------------------------------------------
def section6():
    line("== 6. Davis's constant (numerical) ==")
    s1 = mp.findroot(lambda t: mp.hyp1f1(-0.5, 0.5, t * t / 2), 1.3)
    line(f"s_1 = smallest positive zero of 1F1(-1/2,1/2,x^2/2) = {mp.nstr(s1, 25)}")
    assert all(mp.hyp1f1(-0.5, 0.5, (mp.mpf(i) / 100) ** 2 / 2) > 0 for i in range(0, 131))
    line("1F1(-1/2,1/2,x^2/2) > 0 at x = 0, 0.01, ..., 1.30 (grid check)")
    line()


if __name__ == "__main__":
    section1()
    section2()
    section3()
    section4()
    section5()
    section6()
    line("all assertions passed")
