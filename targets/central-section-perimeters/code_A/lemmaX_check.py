"""Lemma X check: X-ray transform on the unit tangent bundle SS^2 = SO(3).

Identification g -> (theta, tau) = (g e1, g e2); geodesic flow = right multiplication by R_z(t)
(rotation about e3), fibre rotation = right multiplication by R_x(alpha) (rotation about e1).
For F(g) = <pi_l(g) v, w> with v = e_q^{(1)} (J_x-eigenvector, eigenvalue q),
  (IF)(g) = int_0^{2pi} F(g R_z(t)) dt = 2pi <v, e_0^{(3)}> <pi_l(g) e_0^{(3)}, w>.
Checks:
 (1) |<e_q^{(1)}, e_0^{(3)}>|^2 = beta_a beta_b, a=(l-|q|)/2, b=(l+|q|)/2 (0 if l-q odd), beta_j = C(2j,j)/4^j;
 (2) sup_l (l+1) |d^l_{q0}(pi/2)|^2 <= (4/pi) sqrt(1+|q|)  (the constant used in Lemma X), the central
     binomial bounds behind it, and the Funk inversion constant C1;
 (3) a direct numerical X-ray transform of F (quadrature in t) agrees with (IF) above, for random g, w;
 (4) the geometric meaning: right multiplication by R_z(t) moves g e1 along the great circle C_{g e3}
     with velocity g R_z(t) e2, and R_x(alpha) rotates g e2 in T_{g e1} S^2.
"""
import numpy as np
from math import comb, pi
from scipy.linalg import expm, eigh

rng = np.random.default_rng(1)


def spin_mats(l):
    m = np.arange(l, -l - 1, -1, dtype=float)
    jz = np.diag(m)
    jp = np.zeros((2 * l + 1, 2 * l + 1))
    for i in range(1, 2 * l + 1):
        mm = m[i]
        jp[i - 1, i] = np.sqrt(l * (l + 1) - mm * (mm + 1))
    jm = jp.T
    jx = (jp + jm) / 2
    jy = (jp - jm) / (2j)
    return jx, jy, jz


def beta(j):
    j = int(j)
    return comb(2 * j, j) / 4 ** j


def rot(axis, ang):
    c, s = np.cos(ang), np.sin(ang)
    if axis == 'x':
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 'y':
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def pil(J, g):
    """pi_l(g) via ZYZ Euler angles of the 3x3 rotation g: g = Rz(a) Ry(b) Rz(c)."""
    jx, jy, jz = J
    b = np.arccos(np.clip(g[2, 2], -1, 1))
    if abs(np.sin(b)) > 1e-12:
        a = np.arctan2(g[1, 2], g[0, 2])
        c = np.arctan2(g[2, 1], -g[2, 0])
    else:
        a = np.arctan2(g[1, 0], g[0, 0])
        c = 0.0
    G = rot('z', a) @ rot('y', b) @ rot('z', c)
    assert np.allclose(G, g, atol=1e-10)
    return expm(-1j * a * jz) @ expm(-1j * b * jy) @ expm(-1j * c * jz)


def random_rotation():
    q, r = np.linalg.qr(rng.standard_normal((3, 3)))
    q = q @ np.diag(np.sign(np.diag(r)))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q


print("(1)-(2): |<e_q^(1), e_0^(3)>|^2 vs beta_a beta_b, and sup_l (l+1)|d|^2 / sqrt(1+|q|)")
maxerr = 0.0
ratio = {}
for l in range(0, 41):
    J = spin_mats(l)
    wx, vx = eigh(J[0])          # J_x eigenvectors, eigenvalues -l..l
    m = np.arange(l, -l - 1, -1)
    e03 = np.zeros(2 * l + 1)
    e03[l] = 1.0                 # J_z eigenvalue 0
    for idx, q in enumerate(np.rint(wx).astype(int)):
        ov2 = abs(np.vdot(vx[:, idx], e03)) ** 2
        if (l - q) % 2:
            pred = 0.0
        else:
            pred = beta((l - abs(q)) // 2) * beta((l + abs(q)) // 2)
        maxerr = max(maxerr, abs(ov2 - pred))
        val = (l + 1) * ov2 / np.sqrt(1 + abs(q))
        ratio[abs(q)] = max(ratio.get(abs(q), 0.0), val)
print("  max |overlap^2 - beta_a beta_b| over l<=40, all q:", f"{maxerr:.2e}")
worst = max(ratio.values())
print("  max over q<=40 of sup_l (l+1)|d|^2/sqrt(1+|q|) =", f"{worst:.4f}", " (claimed bound 4/pi =", f"{4/pi:.4f})")
print("  sample q -> sup_l (l+1)|d^l_q0|^2 :", {q: round(ratio[q] * np.sqrt(1 + q), 4) for q in [0, 1, 2, 4, 8, 16, 32, 40]})
# the bound itself uses 1/sqrt(pi(j+1/2)) <= beta_j <= 1/sqrt(pi(j+1/4)); check on a range, then over all
# l <= 400 directly from beta_a beta_b
js = np.arange(0, 2001)
bj = np.array([float(comb(2 * j, j)) / 4.0 ** j if j < 500 else np.exp(
    np.sum(np.log1p(-1.0 / (2.0 * np.arange(1, j + 1))))) for j in js])
print("  beta_j bounds hold for j<=2000:", bool(np.all(bj <= 1 / np.sqrt(pi * (js + 0.25)) + 1e-15)),
      bool(np.all(bj >= 1 / np.sqrt(pi * (js + 0.5)) - 1e-15)))
worst2 = 0.0
for l in range(0, 401):
    for q in range(-l, l + 1):
        if (l - q) % 2 == 0:
            worst2 = max(worst2, (l + 1) * bj[(l - abs(q)) // 2] * bj[(l + abs(q)) // 2] / np.sqrt(1 + abs(q)))
print("  max over l<=400 of (l+1) beta_a beta_b / sqrt(1+|q|) =", f"{worst2:.4f}", "<= 4/pi:", worst2 <= 4 / pi)
C1 = max(1 / (2 * pi * bj[k // 2] * (1 + k * (k + 1)) ** 0.25) for k in range(0, 4001, 2))
print("  Funk inversion constant C1 = sup_k 1/(2pi|P_k(0)|(1+k(k+1))^(1/4)) over even k<=4000:", f"{C1:.4f}",
      " (limit 1/(2 sqrt(2pi)) =", f"{1/(2*np.sqrt(2*pi)):.4f})")

print("(3): direct quadrature of the X-ray transform vs 2pi <v,e0> <pi(g) e0, w>")
err3 = 0.0
for l in [3, 6, 9]:
    J = spin_mats(l)
    wx, vx = eigh(J[0])
    e03 = np.zeros(2 * l + 1); e03[l] = 1.0
    for trial in range(3):
        idx = rng.integers(0, 2 * l + 1)
        v = vx[:, idx]
        w = rng.standard_normal(2 * l + 1) + 1j * rng.standard_normal(2 * l + 1)
        g = random_rotation()
        M = 64
        ts = 2 * pi * np.arange(M) / M
        vals = [np.vdot(w, pil(J, g @ rot('z', t)) @ v) for t in ts]
        IF = 2 * pi * np.mean(vals)
        pred = 2 * pi * np.vdot(e03, v) * np.vdot(w, pil(J, g) @ e03)
        err3 = max(err3, abs(IF - pred))
        # fibre-mode check: F(g Rx(alpha)) = e^{-i q alpha} F(g)
        al = 0.7
        F0 = np.vdot(w, pil(J, g) @ v)
        F1 = np.vdot(w, pil(J, g @ rot('x', al)) @ v)
        err3 = max(err3, abs(F1 - np.exp(-1j * wx[idx] * al) * F0))
print("  max error:", f"{err3:.2e}")

print("(4): geometry of right multiplications")
g = random_rotation()
t, al = 0.37, 1.1
th, ta, u = g[:, 0], g[:, 1], g[:, 2]
gt = g @ rot('z', t)
ok1 = np.allclose(gt[:, 0], np.cos(t) * th + np.sin(t) * ta) and np.allclose(gt[:, 2], u)
ok2 = np.allclose(gt[:, 1], -np.sin(t) * th + np.cos(t) * ta)
ga = g @ rot('x', al)
ok3 = np.allclose(ga[:, 0], th) and np.allclose(ga[:, 1], np.cos(al) * ta + np.sin(al) * u)
ok4 = np.allclose(np.cross(th, ta), u) and np.allclose(np.cross(u, th), ta)
print("  geodesic flow:", ok1 and ok2, " fibre rotation:", ok3, " u = theta x tau, tau = u x theta:", ok4)
