"""Hostile audit: independent derivation of the reduced functional J(s,t,c) of constructor_A (formula (4.1)).

Route 1 (geometry): the pentagon P_ell(s,t,c) with vertices (-1,0), (-t,0), (0, s ell t), (0, s ell t + ell),
(-1, ell(1 - s(1-t) - c)) lies in the class Q (strip slope s*ell, upper side slope (s+c) ell).  We compute c_p - c_a
exactly for finite ell (sympy), and take ell -> oo.
Route 2 (moments): Psi(n) for the two-atom measure n = s delta_{1-t} + c delta_1 with Psi built from the definitions of
section 4 (A = 1 - m2/2, M = -1/2 + (3 m2 - m3)/6, H = m0 - m1, X = -(m0 - 2 m1 + m2)/2).
Both are compared with the printed formula (4.1).  Also checks the analytic bound used for the region st >= 8.
"""
import sympy as sp

s, t, c, L, x = sp.symbols('s t c L x', positive=True)

# ---------------- Route 1: geometry ----------------
a = 1 - s * (1 - t) - c
I = sp.Integer
V = [(I(-1), I(0)), (-t, I(0)), (I(0), s * L * t), (I(0), s * L * t + L), (I(-1), L * a)]
n = len(V)
A2 = 0
Mx = 0
for i in range(n):
    (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
    cr = x0 * y1 - x1 * y0
    A2 += cr
    Mx += (x0 + x1) * cr
ca = sp.simplify(Mx / (3 * A2))
# edge lengths, written explicitly (all slopes known):
lens = [1 - t, t * sp.sqrt(1 + s ** 2 * L ** 2), L, sp.sqrt(1 + (s + c) ** 2 * L ** 2), L * a]
mids = [-(1 + t) / 2, -t / 2, 0, -sp.Rational(1, 2), -1]
for i in range(n):  # sanity: the listed lengths are the true edge lengths
    (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
    assert sp.simplify(lens[i] ** 2 - ((x1 - x0) ** 2 + (y1 - y0) ** 2)) == 0
    assert sp.simplify(mids[i] - (x0 + x1) / 2) == 0
cp = sum(l * m for l, m in zip(lens, mids)) / sum(lens)
cp_inf = sp.limit(cp, L, sp.oo)
J_geom = sp.simplify(cp_inf - ca)
print("c_a (exact, independent of ell) =", sp.factor(ca))
print("c_p (ell -> oo) =", sp.factor(cp_inf))

# ---------------- Route 2: moments ----------------
m = [s * (1 - t) ** k + c for k in range(4)]
Am = 1 - m[2] / 2
Mm = -sp.Rational(1, 2) + (3 * m[2] - m[3]) / 6
Hm = m[0] - m[1]
Xm = -(m[0] - 2 * m[1] + m[2]) / 2
J_mom = (-Am + 2 * Xm) / (2 + 2 * Hm) - Mm / Am

# ---------------- printed formula (4.1) ----------------
J_41 = -(3 * c ** 2 - 4 * c * s * t + 6 * c * s - 4 * c + s ** 2 * t ** 4 - 4 * s ** 2 * t + 3 * s ** 2 + 4 * s * t ** 3 - 4 * s) / (
    12 * (1 + s * t) * (2 - c - s * (1 - t) ** 2))
print("geometry == (4.1):", sp.simplify(J_geom - J_41) == 0)
print("moments  == (4.1):", sp.simplify(J_mom - J_41) == 0)

# pentagon face c = 0 as printed in section 5
J_face = s * (1 - t) * (4 * (1 + t + t ** 2) - s * (1 - t) * (3 + 2 * t + t ** 2)) / (12 * (1 + s * t) * (2 - s * (1 - t) ** 2))
print("face c=0 formula of section 5 correct:", sp.simplify(J_41.subs(c, 0) - J_face) == 0)
# face t = 1 formula of F(i)
print("face t=1 formula of F(i) correct:", sp.simplify(J_41.subs(t, 1) - c * (4 - 3 * c - 2 * s) / (12 * (1 + s) * (2 - c))) == 0)

# ---------------- region st >= 8 (F(ii)) ----------------
# c_a >= -1/2  <=>  M + A/2 >= 0
print("M + A/2 =", sp.factor(sp.expand(Mm + Am / 2)), "(>= 0 on F)")
# c_p + 1/2 = ((1-A) + H + 2X) / (2(1+H))
cp_m = (-Am + 2 * Xm) / (2 + 2 * Hm)
print("c_p + 1/2 == ((1-A)+t*s*(1-t))/(2(1+st)):",
      sp.simplify(cp_m + sp.Rational(1, 2) - ((1 - Am) + t * s * (1 - t)) / (2 * (1 + s * t))) == 0)
print("1 - A =", sp.factor(1 - Am), "<= (s(1-t)+c)/2 <= 1/2 on F")
