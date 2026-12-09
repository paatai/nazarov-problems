"""Numerical check of the exact bookkeeping identities behind L2, M1 and M3 (they hold for every IFS; no
boundedness hypothesis is involved), on the finite dihedral IFS of twist_cone_check.py:
  S_j(z) = (1/3) L_j z + b_j, L_0 = rot(2pi/3), L_1 = conj, L_2 = rot(pi/2), b_j = exp(2 pi i j/3)  (SSC).

 (i)  L2 decomposition, u in W_0 with L_u = rot(2pi/3) (u = (0)), J = (2,2,2,2) (positive homothety), q_n = x_{u J^n}:
        Phi(u J^n) = int_{E\\E_u} K(q_n - y) dmu + sum_{l=1}^n F_J(S_J^l q_n).
 (ii) M1 recursion  T^(n)1(x) = F(x) + eps_{x_1} T^(n-1)1(sigma x).
 (iii) M3 telescoping, J = (2,2) (chi_J = -1):  sum_{m<l} chi_J^m F_J(S_J^{l-m} z) = int_{E\\E_{J^l}} K(S_J^l z - y) dmu.

Quadrature: mu = self-similar measure with weights r_j (= normalised H^1|E). A cylinder E_v is replaced by its
mass r_v at its barycentre S_v(beta) (beta = barycentre of mu) once diam(E_v) <= eta * dist(point, S_v(beta)),
otherwise it is subdivided.  The barycentre rule kills the first-order term, so the error is O(eta^2) relative.
"""
import numpy as np
from ifs_common import compose, word_map, eps, fixed_point, maps_fin

K = lambda z: np.conj(z) / z ** 2
maps = maps_fin
N = len(maps)


def barycentre(maps):
    # beta = sum_j r_j (r_j L_j beta + b_j); L_j real-linear: solve in R^2
    A = np.eye(2)
    rhs = np.zeros(2)
    for m in maps:
        w = m.omega
        Rot = np.array([[w.real, -w.imag], [w.imag, w.real]])
        Refl = np.array([[1, 0], [0, -1]]) if m.refl else np.eye(2)
        A -= m.r * m.r * Rot @ Refl
        rhs += m.r * np.array([m.b.real, m.b.imag])
    x = np.linalg.solve(A, rhs)
    return x[0] + 1j * x[1]


beta = barycentre(maps)
D = 2 * max(abs(m(beta) - beta) / (1 - m.r) for m in maps) + 2 * abs(beta)  # crude upper bound for diam E
ETA = 0.03


def integrate_cyl(point, m_v):
    """int_{E_v} K(point - y) dmu(y), E_v = m_v(E)."""
    c = m_v(beta)
    if m_v.r * D <= ETA * abs(point - c):
        return m_v.r * K(point - c)
    return sum(integrate_cyl(point, compose(m_v, mj)) for mj in maps)


def integrate_complement(point, u):
    """int_{E \\ E_u} K(point - y) dmu(y)."""
    total = 0j
    for k in range(len(u)):
        pre = word_map(maps, u[:k])
        for j in range(N):
            if j != u[k]:
                total += integrate_cyl(point, compose(pre, maps[j]))
    return total


def Phi(w):
    return integrate_complement(fixed_point(word_map(maps, w)), w)


# (i)
u, J, n = (0,), (2, 2, 2, 2), 3
SJ = word_map(maps, J)
assert not SJ.refl and abs(SJ.omega - 1) < 1e-12
qn = fixed_point(word_map(maps, u + J * n))
lhs = Phi(u + J * n)
rhs = integrate_complement(qn, u) + sum(integrate_complement(word_map(maps, J * l)(qn), J) for l in range(1, n + 1))
print(f"(i)  Phi(uJ^n) = {lhs:.6f};  decomposition = {rhs:.6f};  rel. diff {abs(lhs - rhs) / abs(lhs):.1e}")

# (ii)
x_word = (1, 2, 0, 0, 2, 1, 1, 0, 2, 2, 0, 1) * 3
x = word_map(maps, x_word)(beta)  # a point of (a small neighbourhood of) E with this coding prefix
sx = word_map(maps, x_word[1:])(beta)
for nn in (2, 4, 6):
    Tn = integrate_complement(x, x_word[:nn])
    F = integrate_complement(x, x_word[:1])
    Tn1 = integrate_complement(sx, x_word[1:nn])
    rec = F + eps(maps[x_word[0]], Tn1)
    print(f"(ii) n={nn}: T^(n)1(x) = {Tn:.6f}; F + eps T^(n-1)1(sigma x) = {rec:.6f}; diff {abs(Tn - rec):.1e}")

# (iii)
J = (2, 2)
SJ = word_map(maps, J)
chi = SJ.omega ** (-3)
zpt = word_map(maps, (1, 0, 2, 1, 1, 2, 0, 0, 1, 2))(beta)
for l in (1, 2, 3):
    lhs = sum(chi ** m * integrate_complement(word_map(maps, J * (l - m))(zpt), J) for m in range(l))
    rhs = integrate_complement(word_map(maps, J * l)(zpt), J * l)
    print(f"(iii) l={l}: sum chi^m F_J(S_J^(l-m) z) = {lhs:.6f}; int_(E minus E_J^l) = {rhs:.6f}; diff {abs(lhs - rhs):.1e}")
