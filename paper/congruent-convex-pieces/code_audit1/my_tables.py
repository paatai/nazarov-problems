"""Curated by Paata Ivanisvili
Paper audit 1, check 2: the two tables of Section 10, own exact arithmetic (python-flint, no use of the program of the paper).
Section 10.2: Q(c), c = 2 cos 20, c^3 = 3c+1.  Section 10.3: K tensor Q(zeta_8), K = Q(r2, r3), as polynomials reduced modulo r2^2-2, r3^2-3, z^4+1."""
from fractions import Fraction as Fr
import itertools
from sympy import symbols, Rational as R, expand, Poly, sqrt, simplify, I, cos, sin, pi, nsimplify, Matrix, N
ok = True
def say(c, *t):
    global ok; ok &= bool(c); print("ok   " if c else "FAILS", *t)
# ---------- Q(c)
c = symbols('c')
def red(p): return Poly(expand(p), c).rem(Poly(c ** 3 - 3 * c - 1, c)).as_expr()
def C(m):                                                                          # 2 cos(20 m)
    a, b = 2, c
    m = abs(m) % 18
    for _ in range(m): a, b = b, red(c * b - a)
    return a
def S(m):                                                                          # sin(20 m)/sin 20
    a, b = 0, 1
    for _ in range(m % 18): a, b = b, red(c * b - a)
    return a
# 1/(c^2-1): solve (c^2-1)(x+yc+zc^2) = 1
x, y, z = symbols('x y z'); from sympy import solve
sol = solve(Poly(red((c ** 2 - 1) * (x + y * c + z * c ** 2)) - 1, c).all_coeffs(), [x, y, z], dict=True)[0]; INV = (x + y * c + z * c ** 2).subs(sol)
say(red(INV * (c ** 2 - 1)) == 1 and abs(N(INV.subs(c, 2 * cos(pi / 9)) - sin(pi / 9) / sin(pi / 3))) < 1e-12, "sin 20/sin 60 = 1/(c^2-1) =", INV)
nm = 1
for k in (1, 5, 7): nm *= N((2 * cos(k * pi / 9)) ** 2 - 1)
say(abs(nm + 3) < 1e-9, "norm of 4cos^2 20 - 1 is -3")
def dirs(angles):                                                                  # directions of the sides in units of 20 degrees
    d = [0]
    for a in angles[1:]: d.append((d[-1] + 9 - a // 20) % 18)
    return d
def eta_signs(angles, chi):
    e = [1]
    for a in angles[1:]: e.append(-e[-1] * chi(a))
    return e
for ang, eta0, v in [((20, 80, 120, 140), (1, -1, 1, 1), (1 - c, 2 - c ** 2, c, 1 - c ** 2)), ((20, 80, 140, 120), (1, -1, -1, 1), (c - 1, c ** 2 - c - 3, c, c ** 2 - c - 2))]:
    d = dirs(ang); eta = eta_signs(ang, lambda a: (-1) ** (a // 20))
    say(sum(ang) == 360 and tuple(eta) == eta0 and (d[-1] + 9 - ang[0] // 20) % 18 == 0, ang, "eta =", eta)
    re = [R(1, 2) * C(k) for k in d]; im = [red(S(k) * INV) for k in d]; rows = [re, im, list(eta)]
    zero = [red(sum(a * b for a, b in zip(r, v))) for r in rows]
    A = red(sum(v[i] * v[j] * S((d[j] - d[i]) % 18) * INV for i in range(4) for j in range(i + 1, 4)))     # (2/sqrt3) sin = sin/sin60
    say(zero == [0, 0, 0] and simplify(A) == -2, "   v solves the system; A(v) =", A)
    minors = [red((-1) ** j * Matrix([[r[i] for i in range(4) if i != j] for r in rows]).det()) for j in range(4)]
    q = [red(m * v[2] - w * minors[2]) for m, w in zip(minors, v)]
    say(q == [0] * 4, "   the vector of the 3x3 minors is proportional to v; minor 3 =", minors[2], "(v_3 = c, a unit)")
# ---------- K tensor Q(zeta_8)
from flint import fmpq, fmpq_mat
class E:                                                                           # element of K (x) Q(zeta_8): dict (a,b,k) -> fmpq, r2^a r3^b z^k
    def __init__(s, d=None): s.d = {k: v for k, v in (d or {}).items() if v != 0}
    def __add__(s, o): r = dict(s.d); [r.__setitem__(k, r.get(k, fmpq(0)) + v) for k, v in o.d.items()]; return E(r)
    def __neg__(s): return E({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        r = {}
        for (a, b, k), v in s.d.items():
            for (e, f, l), w in o.d.items():
                t = v * w; aa, bb, kk = a + e, b + f, k + l
                if aa == 2: aa = 0; t *= 2
                if bb == 2: bb = 0; t *= 3
                if kk >= 4: kk -= 4; t = -t
                r[(aa, bb, kk)] = r.get((aa, bb, kk), fmpq(0)) + t
        return E(r)
    def conj(s): return E({(a, b, 0 if k == 0 else 4 - k): (v if k == 0 else -v) for (a, b, k), v in s.d.items()})
    def part(s, a, b): return {k: v for (e, f, k), v in s.d.items() if (e, f) == (a, b)}
q = lambda *t: E({(a, b, k): fmpq(n, m) for a, b, k, n, m in t}); one = q((0, 0, 0, 1, 1)); zro = E()
cos15 = {0: one, 1: q((1, 1, 0, 1, 4), (1, 0, 0, 1, 4)), 2: q((0, 1, 0, 1, 2)), 3: q((1, 0, 0, 1, 2)), 4: q((0, 0, 0, 1, 2)), 5: q((1, 1, 0, 1, 4), (1, 0, 0, -1, 4)), 6: zro}
def cosK(m):
    m = m % 24; m = min(m, 24 - m); return cos15[m] if m <= 6 else -cos15[12 - m]
sinK = lambda m: cosK(m - 6); zpow = lambda k: (lambda k: q((0, 0, k % 4, 1 if k < 4 else -1, 1)))(k % 8)
def inverse(u):                                                                    # inverse of an element of K
    B = [(0, 0), (1, 0), (0, 1), (1, 1)]; M = [[(u * q((a, b, 0, 1, 1))).d.get((e, f, 0), fmpq(0)) for a, b in B] for e, f in B]
    s = fmpq_mat(M).solve(fmpq_mat(4, 1, [fmpq(1), 0, 0, 0])); return E({(a, b, 0): s[i, 0] for i, (a, b) in enumerate(B)})
TWO3 = q((0, 1, 0, 2, 3))                                                            # 2/sqrt3
r2 = zpow(1) - zpow(3); i_ = zpow(2)
def lin(a): return a
for ang in [(15, 90, 120, 135), (15, 90, 135, 120), (30, 45, 120, 165), (30, 45, 165, 120)]:
    d = [0]
    for a in ang[1:]: d.append((d[-1] + 12 - a // 15) % 24)
    assert (d[-1] + 12 - ang[0] // 15) % 24 == 0 and sum(ang) == 360
    co, si = [cosK(k) for k in d], [sinK(k) for k in d]; eta = [one]
    for a in ang[1:]: eta.append(-(zpow(-(a // 15)) * eta[-1]))
    def vec(v3, v4):
        v2 = -(inverse(si[1]) * (si[2] * v3 + si[3] * v4)); v1 = -(co[1] * v2 + co[2] * v3 + co[3] * v4); return [v1, v2, v3, v4]
    q0, q1 = vec(one, zro), vec(zro, one)
    say(all((sum((a * b for a, b in zip(q_, r)), zro)).d == {} for q_ in (q0, q1) for r in (co, si)), ang, "q_0, q_1 solve the closing equations")
    MP = [sum((a * e for a, e in zip(q_, eta)), zro) for q_ in (q0, q1)]; MR = [sum((a * e.conj() for a, e in zip(q_, eta)), zro) for q_ in (q0, q1)]     # M(q) = P*MP + R*MR
    form = lambda u, v: TWO3 * sum((u[a] * v[b] * sinK(d[b] - d[a]) for a in range(4) for b in range(a + 1, 4)), zro)
    uP = [MP[1] * a - MP[0] * b for a, b in zip(q0, q1)]; uR = [MR[1] * a - MR[0] * b for a, b in zip(q0, q1)]
    G = {'PP': form(uP, uP), 'PR': form(uP, uR) + form(uR, uP), 'RR': form(uR, uR)}
    comp = {(a, b): {k: E({(0, 0, l): v for l, v in g.part(a, b).items()}) for k, g in G.items()} for a in (0, 1) for b in (0, 1)}
    primes = {p for g in G.values() for v in g.d.values() for p in (2, 3, 5, 7, 11, 13) if int(v.q) % p == 0}; other = {int(v.q) for g in G.values() for v in g.d.values()}
    G26 = {k: comp[(1, 0)][k] - comp[(1, 1)][k] for k in G}
    say(all((G26[k] - w).d == {} for k, w in (('PP', r2), ('PR', zro), ('RR', r2))), "   G_2-G_6 = sqrt2 (P^2+R^2); denominators:", sorted(other))
    h = lambda n, m=1: q((0, 0, 0, n, m))
    want = {(15, 90, 120, 135): ((0, 0), -(h(3, 2) + i_), one, -(h(3, 2) - i_)), (15, 90, 135, 120): ((0, 1), h(-1, 2), -one, h(-1, 2)), (30, 45, 120, 165): ((0, 1), h(-1, 2) * (one - i_), zro, h(-1, 2) * (one + i_)), (30, 45, 165, 120): ((0, 1), i_, zro, -i_)}[ang]
    g = comp[want[0]]; say(all((g[k] - w).d == {} for k, w in zip(('PP', 'PR', 'RR'), want[1:])), "   the other form", {(0, 0): 'G_1', (0, 1): 'G_3'}[want[0]], "agrees with the table")
    # conclusion for the table: common zeros of the two forms with R^2 = -P^2
    print("      eta =", [next(k for k in range(8) if (e - zpow(k)).d == {}) for e in eta], "(exponents of zeta_8)")
print("ALL OK" if ok else "SOMETHING FAILS")
