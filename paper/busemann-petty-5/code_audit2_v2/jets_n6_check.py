"""Independent check of the example after Theorem thm:jets (Paper 95, version 2): n = 6 (k = 2), (R, Z) = (1, 3/5).

Own implementation in exact rational arithmetic (truncated power series over Fraction):
  * Legendre transform from the support function: the boundary point with outer normal (sin a, cos a) is h n + h' n',
    so rho^2 = h^2 + h'^2;
    equator: h = sum E_j sin^{2j} b (a = pi/2 - b), z = (axial coordinate)/rho, e_j = [rho^{n-1}]_{z^{2j}};
    pole:    h = sum P_j sin^{2j} a,              y = (radial coordinate)/rho, p_m = [rho^{n-1}]_{y^{2m}};
  * relation (i)_j:  beta_{k,j} e_j = C' [1/H]_{s^{2j}},  H(s) = sum_j P_j s^{2j};
  * relation (ii)_m written with D_k = 2s (d/dt)^k, t = s^2 = 1 - q (not with P_k(delta)):
        (k-1)! sum_m p_m q^m = C' 2 (1-q)^{1/2} (-1)^k (d/dq)^k [ (1-q)^{k-1/2} / sum_j E_j q^j ];
  * C' = N_n Z R^{n-1}, N_n = beta_{k,0}.
The unknowns are solved one at a time in the order of the proof of Theorem thm:jets(b). Each relation is evaluated
with the not yet determined coefficients set to random rationals (two independent fillings, which must agree), and
it is checked to be affine in the unknown being solved for.
Run: python3 jets_n6_check.py > jets_n6_check.txt
"""
from fractions import Fraction as F
from math import factorial, isqrt
import random

n, k = 6, 2
R, Z = F(1), F(3, 5)
J = 5                      # equatorial coefficients E_0..E_J are solved for
N = 2 * J + 4              # truncation order of the series in the angle variable
random.seed(12345)


def beta(j):
    """int_0^1 x^{2j} (1-x^2)^{k-1} dx"""
    return sum(F((-1) ** i * factorial(k - 1), factorial(i) * factorial(k - 1 - i) * (2 * j + 2 * i + 1)) for i in range(k))


Cp = beta(0) * Z * R ** (n - 1)


def mul(a, b, m=N):
    c = [F(0)] * m
    for i, x in enumerate(a[:m]):
        if x:
            for j, y in enumerate(b[:m - i]):
                c[i + j] += x * y
    return c


def add(a, b):
    m = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)]


def scal(c, a):
    return [c * x for x in a]


def deriv(a):
    return [i * a[i] for i in range(1, len(a))] + [F(0)]


def rat_pow(c, r):
    """c^r for rational c > 0 and r in (1/2) Z, exact (requires c to be a square of a rational if r is a half-integer)"""
    if r.denominator == 1:
        return c ** int(r)
    num, den = isqrt(c.numerator), isqrt(c.denominator)
    assert num * num == c.numerator and den * den == c.denominator
    return F(num, den) ** int(2 * r)


def powr(a, r, m=N):
    """a^r for a series with a[0] > 0, by the binomial series"""
    a0 = a[0]
    x = [F(0)] + [ai / a0 for ai in a[1:m]]
    out, term, coef = [F(0)] * m, [F(1)] + [F(0)] * (m - 1), F(1)
    for i in range(m):
        out = add(out, scal(coef, term))
        coef = coef * (r - i) / (i + 1)
        term = mul(term, x, m)
    return scal(rat_pow(a0, r), out[:m])


def sin_s(m=N):
    return [F((-1) ** ((i - 1) // 2), factorial(i)) if i % 2 else F(0) for i in range(m)]


def cos_s(m=N):
    return [F((-1) ** (i // 2), factorial(i)) if i % 2 == 0 else F(0) for i in range(m)]


def poly_in(coeffs, base, m=N):
    """sum_j coeffs[j] base^j"""
    out, p = [F(0)] * m, [F(1)] + [F(0)] * (m - 1)
    for c in coeffs:
        out = add(out, scal(c, p))
        p = mul(p, base, m)
    return out


def revert_odd(zs, m=N):
    """zs = c1 b + c3 b^3 + ...; return b(z) as a series in z"""
    c1 = zs[1]
    b = [F(0), 1 / c1] + [F(0)] * (m - 2)
    for _ in range(m):
        hi = [F(0), F(0)] + zs[2:m]
        b = add([F(0), F(1)] + [F(0)] * (m - 2), scal(F(-1), poly_in(hi, b, m)))
        b = scal(1 / c1, b)
    return b


def even_coeffs_of_rho_power(hcoef, count):
    """h = sum hcoef[j] sin^{2j} x; coefficients of rho^{n-1} in (coordinate/rho)^{2j}, j < count, where the
    coordinate is h sin x + h_x cos x: the axial one at the equator (x = b = pi/2 - a), the radial one at the pole
    (x = a)"""
    s2 = mul(sin_s(), sin_s())
    h = poly_in(hcoef, s2)
    hd = deriv(h)
    rho2 = add(mul(h, h), mul(hd, hd))
    coord = add(mul(h, sin_s()), mul(hd, cos_s()))
    zs = mul(coord, powr(rho2, F(-1, 2)))
    g = powr(rho2, F(n - 1, 2))
    gz = poly_in(g, revert_odd(zs))
    assert all(gz[2 * j + 1] == 0 for j in range(count - 1))
    return [gz[2 * j] for j in range(count)]


def rel_i(j, E, P):
    e = even_coeffs_of_rho_power(E, j + 1)
    invH = powr(poly_in(P, [F(0), F(0), F(1)] + [F(0)] * (N - 3)), F(-1))
    return beta(j) * e[j] - Cp * invH[2 * j]


def rel_ii(m, E, P):
    p = even_coeffs_of_rho_power(P, m + 1)
    M = m + k + 2
    q = [F(0), F(1)] + [F(0)] * (M - 2)
    one_minus_q = [F(1), F(-1)] + [F(0)] * (M - 2)
    inner = mul(powr(one_minus_q, F(2 * k - 1, 2), M), powr(poly_in(E, q, M), F(-1), M), M)
    for _ in range(k):
        inner = deriv(inner)
    rhs = scal(Cp * 2 * (-1) ** k, mul(powr(one_minus_q, F(1, 2), M), inner, M))
    return factorial(k - 1) * p[m] - rhs[m]


def solve_one(rel, idx, E, P, which):
    """solve the affine relation for E[idx] or P[idx]; undetermined entries are None"""
    vals = []
    for trial in range(2):
        fill = lambda L: [x if x is not None else F(random.randint(-99, 99), random.randint(1, 99)) for x in L]
        Ef, Pf = fill(E), fill(P)
        f = []
        for x in (F(0), F(1), F(2)):
            (Ef if which == "E" else Pf)[idx] = x
            f.append(rel(Ef, Pf))
        assert f[2] - f[1] == f[1] - f[0] != 0, "not affine or zero pivot"
        vals.append(-f[0] / (f[1] - f[0]))
    assert vals[0] == vals[1], "depends on undetermined coefficients"
    return vals[0]


def solve(E1):
    E = [R, E1] + [None] * (J - 1)
    P = [Z] + [None] * (J - 1)
    P[1] = solve_one(lambda Ef, Pf: rel_i(1, Ef, Pf), 1, E, P, "P")
    for m in range(0, J - k + 1):
        E[m + k] = solve_one(lambda Ef, Pf: rel_ii(m, Ef, Pf), m + k, E, P, "E")
        if m + k < J:
            P[m + k] = solve_one(lambda Ef, Pf: rel_i(m + k, Ef, Pf), m + k, E, P, "P")
    return E, P


def main():
    print(f"n = {n}, k = {k}, (R, Z) = ({R}, {Z}), C' = N_n Z R^(n-1) = {Cp}")
    ell, c = [], F(1)
    for j in range(J + 1):   # sqrt(R^2 + (Z^2 - R^2) q) = R sum binom(1/2, j) ((Z^2-R^2)/R^2)^j q^j
        ell.append(R * c * ((Z * Z - R * R) / (R * R)) ** j)
        c = c * (F(1, 2) - j) / (j + 1)
    print(f"ellipse E_0..E_{J}: {[str(x) for x in ell]}")
    for E1 in (ell[1], F(-11, 50)):
        E, P = solve(E1)
        re, rp = R + 2 * E[1], Z + 2 * P[1]
        print(f"\nfree value E_1 = {E1}:")
        print(f"  E_0..E_{J} = {[str(x) for x in E]}")
        print(f"  P_0..P_{J-1} = {[str(x) for x in P]}")
        print(f"  r_e = R + 2E_1 = {re}, r_p = Z + 2P_1 = {rp}, r_e r_p - RZ = {re * rp - R * Z}")
        if E1 == ell[1]:
            print(f"  coincides with the ellipse: {E == ell}")
    print("\npaper, example after Theorem thm:jets: E_1 = -11/50 gives E_2, E_3, E_4 = 28/625, 13077/125000, 1292511/8750000,")
    print("  r_e = 14/25, r_p = 15/14; the ellipse has E_1 = -8/25, E_2 = -32/625, E_3 = -256/15625.")


if __name__ == "__main__":
    main()
