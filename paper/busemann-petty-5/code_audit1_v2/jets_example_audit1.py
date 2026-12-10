"""Paper audit 1 (version 2): independent exact recomputation of the jet example after Theorem 5.10.

n = 2k+2. The support function near the equatorial normal is h = sum_j E_j cos^{2j}(alpha), near the polar
normal h = sum_j P_j sin^{2j}(alpha); the boundary point with outer normal n = (sin a, cos a) is h n + h' n'.
From these the radial coefficients e_j (g = rho^{n-1} in z = sine of the elevation, at the equator) and p_j
(g in y = sin psi, at the pole) are computed by truncated power series in exact rational arithmetic, written
here from scratch (series reversion by undetermined coefficients). The relations
   (i)_j   beta_{k,j} e_j = C' [1/H]_{2j},       (ii)_m  (k-1)! p_m = 2 C' [P_k(delta)(1/H)]_{q^m},
with delta = -(1-q) d/dq and C' = N_n Z R^{n-1}, are then solved in the order (i)_1..(i)_{k-1}, then (ii)_m for
E_{m+k} and (i)_{m+k} for P_{m+k}, m = 0, 1, ... . Each pivot is solved as an affine equation in one symbol, and
its coefficient is compared with -(-1)^k (m+k)!/(m! R^2) (Theorem 5.10(a)).

Run: python3 jets_example_audit1.py > jets_example_audit1.txt
"""
from math import factorial

import sympy as sp

X = sp.Symbol("X")  # the one unknown pivot coefficient at each step


def trunc(a, D):
    return [sp.expand(c) for c in (a + [0] * (D + 1))[: D + 1]]


def mul(a, b, D):
    c = [0] * (D + 1)
    for i, ai in enumerate(a[: D + 1]):
        if ai == 0:
            continue
        for j, bj in enumerate(b[: D + 1 - i]):
            c[i + j] += ai * bj
    return [sp.expand(x) for x in c]


def add(a, b, D):
    a, b = trunc(a, D), trunc(b, D)
    return [sp.expand(x + y) for x, y in zip(a, b)]


def scal(c, a):
    return [sp.expand(c * x) for x in a]


def powr(a, r, D):
    """(a)^r for a series with a[0] a nonzero constant (free of X); r rational."""
    a0 = a[0]
    u = [0] + [sp.expand(x / a0) for x in a[1 : D + 1]]
    res = [sp.Integer(1)] + [0] * D
    term = [sp.Integer(1)] + [0] * D
    for i in range(1, D + 1):
        term = mul(term, u, D)
        res = add(res, scal(sp.binomial(r, i), term), D)
    return scal(a0**r, res)


def deriv(a):
    return [sp.expand(i * a[i]) for i in range(1, len(a))] + [0]


def compose(f, b, D):
    """f(b(x)) with b[0] = 0."""
    res = [0] * (D + 1)
    p = [sp.Integer(1)] + [0] * D
    for i, fi in enumerate(f[: D + 1]):
        if i > 0:
            p = mul(p, b, D)
        res = add(res, scal(fi, p), D)
    return res


def revert(zs, D):
    """Inverse series of z(b) = zs (zs[0] = 0, zs[1] != 0 free of X), by undetermined coefficients."""
    bs = [0, sp.expand(1 / zs[1])] + [0] * (D - 1)
    for i in range(2, D + 1):
        c = compose(zs, bs, D)[i]
        bs[i] = sp.expand(-c / zs[1])
    return bs


def sin_series(D):
    return [sp.Integer(0) if i % 2 == 0 else sp.Integer((-1) ** ((i - 1) // 2)) / factorial(i) for i in range(D + 1)]


def cos_series(D):
    return [sp.Integer((-1) ** (i // 2)) / factorial(i) if i % 2 == 0 else sp.Integer(0) for i in range(D + 1)]


def radial_jets(coeffs, n, D):
    """Even coefficients of rho^{n-1} as a series in sin(angle of the boundary point) at the equator (z) or pole (y).

    coeffs: h = sum_j coeffs[j] * (sin b)^{2j}, b = pi/2 - alpha at the equator, b = alpha at the pole.
    """
    S, C = sin_series(D), cos_series(D)
    S2 = mul(S, S, D)
    h = [0] * (D + 1)
    p = [sp.Integer(1)] + [0] * D
    for j, cj in enumerate(coeffs):
        if j > 0:
            p = mul(p, S2, D)
        h = add(h, scal(cj, p), D)
    hb = deriv(h)
    # equator: X = (h cos b - h_b sin b, h sin b + h_b cos b), and z is the 2nd coordinate / rho;
    # pole: X = (h sin a + h_a cos a, h cos a - h_a sin a), and y = sin psi is the 1st coordinate / rho.
    num = add(mul(h, S, D), mul(hb, C, D), D)
    rho2 = add(mul(h, h, D), mul(hb, hb, D), D)
    zs = mul(num, powr(rho2, sp.Rational(-1, 2), D), D)
    bs = revert(zs, D)
    g = compose(powr(rho2, sp.Rational(n - 1, 2), D), bs, D)
    return [g[2 * j] for j in range(D // 2 + 1)]


def Pk_delta(series_q, k, D):
    """P_k(delta) applied to a q-series, delta = -(1-q) d/dq, P_k(x) = prod_{i<k} (x + i + 1/2)."""
    def delta(a):
        da = deriv(a)
        return add(scal(-1, da), [0] + da[:-1], D)

    res = trunc(series_q, D)
    for i in range(k):
        res = add(delta(res), scal(sp.Rational(2 * i + 1, 2), res), D)
    return res


def beta(k, j):
    P = sp.Integer(1)
    for i in range(k):
        P *= sp.Rational(2 * j + 2 * i + 1, 2)
    return sp.Integer(factorial(k - 1)) / (2 * P)


def solve_example(k, R, Z, free, order):
    n = 2 * k + 2
    Cp = beta(k, 0) * Z * R ** (n - 1)
    E = [R] + list(free)
    P = [Z]
    log = []
    D = 2 * (order + k) + 2

    def inv_H_s(Pl, J):
        Hs = [0] * (2 * J + 1)
        for j, pj in enumerate(Pl):
            if 2 * j <= 2 * J:
                Hs[2 * j] = pj
        return powr(Hs, -1, 2 * J)

    def inv_H_q(El, M):
        Hq = (El + [0] * (M + 1))[: M + 1]
        return powr(Hq, -1, M)

    def step_i(j):
        Pl = P + [X]
        e = radial_jets(E[: j + 1], n, 2 * j + 2)[j]
        rel = sp.expand(beta(k, j) * e - Cp * inv_H_s(Pl, j)[2 * j])
        sol = sp.solve(rel, X)
        assert len(sol) == 1
        P.append(sol[0])

    def step_ii(m):
        El = E + [X]
        M = m + k
        p = radial_jets(P[: m + 1], n, 2 * m + 2)[m]
        rhs = 2 * Cp * Pk_delta(inv_H_q(El, M + 1), k, M + 1)[m]
        rel = sp.expand(factorial(k - 1) * p - rhs)
        coeffX = sp.expand(Pk_delta(inv_H_q(El, M + 1), k, M + 1)[m]).coeff(X)
        expect = -sp.Integer((-1) ** k) * sp.Integer(factorial(M)) / (factorial(m) * R**2)
        sol = sp.solve(rel, X)
        assert len(sol) == 1
        E.append(sol[0])
        log.append((m, coeffX, expect))

    for j in range(1, k):
        step_i(j)
    for m in range(0, order + 1):
        step_ii(m)
        step_i(m + k)
    return E, P, log


R, Z = sp.Integer(1), sp.Rational(3, 5)
print("k = 2 (n = 6), (R, Z) = (1, 3/5)")
for E1 in (sp.Rational(-11, 50), sp.Rational(-8, 25)):
    E, P, log = solve_example(2, R, Z, [E1], 2)
    print(f"  E_1 = {E1}: E_2, E_3, E_4 = {E[2]}, {E[3]}, {E[4]};  P_1, P_2 = {P[1]}, {P[2]};"
          f"  r_e = R + 2E_1 = {R + 2 * E1}, r_p = Z + 2P_1 = {Z + 2 * P[1]}, RZ/r_e = {R * Z / (R + 2 * E1)}")
    print("    pivot coefficients of E_{m+k} in [P_k(delta)(1/H)]_{q^m}: "
          + "; ".join(f"m={m}: {c} (expected {x}, {'ok' if c == x else 'MISMATCH'})" for m, c, x in log))
ell = sp.series(sp.sqrt(R**2 + (Z**2 - R**2) * sp.Symbol("q")), sp.Symbol("q"), 0, 5).removeO()
print("  E_{R,Z}: Taylor coefficients of sqrt(R^2 + (Z^2 - R^2) q):",
      [ell.coeff(sp.Symbol("q"), i) for i in range(5)])

print("\nk = 3 (n = 8), (R, Z) = (2, 3): the ellipsoid's free data reproduce the ellipsoid's E_3, E_4")
R, Z = sp.Integer(2), sp.Integer(3)
qq = sp.Symbol("q")
ell = sp.series(sp.sqrt(R**2 + (Z**2 - R**2) * qq), qq, 0, 6).removeO()
Eell = [ell.coeff(qq, i) for i in range(6)]
E, P, log = solve_example(3, R, Z, [Eell[1], Eell[2]], 1)
print(f"  computed E_3, E_4 = {E[3]}, {E[4]}; ellipsoid E_3, E_4 = {Eell[3]}, {Eell[4]}: "
      f"{'ok' if (E[3], E[4]) == (Eell[3], Eell[4]) else 'MISMATCH'}")
print("  pivot coefficients: " + "; ".join(f"m={m}: {c} (expected {x})" for m, c, x in log))
