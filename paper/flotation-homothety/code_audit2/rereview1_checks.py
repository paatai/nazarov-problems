"""Re-review of revision 1 (evidence only).

1. §6.4: series of the two expressions for h_K at the junctions 0 and pi/2 for h_1 = 1 + 0.05 sin^4(2s)(1 + 0.7 cos 2s),
   including the inverse series of phi_1 needed for 1/rho_1.
2. §6.5, proof after Problem 6.3: the identity h_{T^-1 K}(theta) - 1 = |T^-1 e(theta)| (h_K - h_E)(theta_T), E = TB, checked
   numerically for a random symmetric positive definite T and a smooth non-elliptic body.
"""
import numpy as np
import sympy as sp

s, t, u = sp.symbols('s t u', real=True)
N = 8
h1 = 1 + sp.Rational(1, 20) * sp.sin(2 * s) ** 4 * (1 + sp.Rational(7, 10) * sp.cos(2 * s))


def ser(expr, var, n=N):
    return sp.series(expr, var, 0, n).removeO()


def inv_rho_series(h, sign):
    """1/rho_1 as a series in the distance tt to the junction, from the arc end where h = h(u) (u = distance in s)."""
    hu = ser(h, u)
    dhu = ser(sp.diff(h, u), u)
    # polar angle measured from the junction: phi_rel(u) = u - sign*atan(h'/h) (sign = +1 at s = 0, -1 at s = pi/2)
    phi_rel = ser(u + sign * sp.atan(dhu / hu), u)
    inv_r = ser(1 / sp.sqrt(hu ** 2 + dhu ** 2), u)
    tt = sp.symbols('tt', real=True)
    sol = tt
    for _ in range(4):
        sol = sp.expand(tt - (phi_rel.subs(u, sol) - sol))
        sol = sp.series(sol, tt, 0, N).removeO()
    return sp.expand(sp.series(inv_r.subs(u, sol), tt, 0, N).removeO()), tt


out = []
h_at0 = sp.expand(ser(h1.subs(s, u), u))
h_atpi2 = sp.expand(ser(h1.subs(s, sp.pi / 2 - u), u))
out.append(f"h_1 near s=0 (u = s):          {sp.nsimplify(h_at0)}")
out.append(f"h_1 near s=pi/2 (u = pi/2-s):  {sp.nsimplify(h_atpi2)}")
# near s = 0: d/du h(u) = h'(s); phi_1 = s + atan(h'/h): sign +1
r0, tt = inv_rho_series(h1.subs(s, u), +1)
# near s = pi/2 with u = pi/2 - s: h'(s) = -d/du h; pi/2 - phi_1 = u - atan(h'(s)/h) = u + atan(dh/du / h): sign +1 as well
rpi2, tt2 = inv_rho_series(h1.subs(s, sp.pi / 2 - u), +1)
out.append(f"1/rho_1 near phi=0 (tt = phi):          {sp.nsimplify(r0)}")
out.append(f"1/rho_1 near phi=pi/2 (tt = pi/2-phi):  {sp.nsimplify(rpi2)}")
out.append("junction 0:    h_K = h_1(t) on the right, 1/rho_1(pi/2 - t) on the left")
out.append(f"   right: {[sp.nsimplify(h_at0.coeff(u, k)) for k in range(1, 6)]} (coefficients of t^1..t^5)")
out.append(f"   left:  {[sp.nsimplify(rpi2.coeff(tt2, k)) for k in range(1, 6)]}")
out.append("junction pi/2: h_K = h_1(pi/2 - t) on the left, 1/rho_1(t) on the right")
out.append(f"   left:  {[sp.nsimplify(h_atpi2.coeff(u, k)) for k in range(1, 6)]}")
out.append(f"   right: {[sp.nsimplify(r0.coeff(tt, k)) for k in range(1, 6)]}")

# numerical cross-check of 1/rho_1 near phi = 0 (direct inversion of phi_1)
hf = sp.lambdify(s, h1, 'numpy')
dhf = sp.lambdify(s, sp.diff(h1, s), 'numpy')
from scipy.optimize import brentq
for phi in (0.05, 0.1):
    sv = brentq(lambda x: x + np.arctan(dhf(x) / hf(x)) - phi, 0, 0.5, xtol=1e-15)
    direct = 1 / np.hypot(hf(sv), dhf(sv))
    out.append(f"   check 1/rho_1({phi}) direct {direct:.12f}  series {float(r0.subs(tt, phi)):.12f}")

# 2. identity of the added proof
rng = np.random.default_rng(3)
Q, _ = np.linalg.qr(rng.normal(size=(2, 2)))
T = Q @ np.diag([0.7, 1.6]) @ Q.T
Ti = np.linalg.inv(T)
coef = [(0, 1.0, 0.0), (2, 0.05, 0.0), (4, 0.02, 0.0), (6, 0.0, 0.01)]


def hK(th, d=0):
    th = np.asarray(th, float)
    v = np.zeros_like(th)
    for k, a, b in coef:
        c, sn = np.cos(k * th), np.sin(k * th)
        v = v + [a * c + b * sn, k * (-a * sn + b * c)][d]
    return v


beta = np.linspace(0, 2 * np.pi, 400001)
X = (hK(beta)[:, None] * np.stack([np.cos(beta), np.sin(beta)], 1)
     + hK(beta, 1)[:, None] * np.stack([-np.sin(beta), np.cos(beta)], 1))
worst = 0.0
for th in np.linspace(0, 2 * np.pi, 41)[:-1]:
    e = np.array([np.cos(th), np.sin(th)])
    lhs = np.max((X @ Ti.T) @ e) - 1
    v = Ti @ e
    thT = np.arctan2(v[1], v[0])
    hE = np.linalg.norm(T @ np.array([np.cos(thT), np.sin(thT)]))
    rhs = np.linalg.norm(v) * (float(hK(thT)) - hE)
    worst = max(worst, abs(lhs - rhs))
out.append("")
out.append(f"identity h_(T^-1 K)(theta) - 1 = |T^-1 e(theta)|(h_K - h_E)(theta_T), E = TB, T spd with eigenvalues 0.7, 1.6:")
out.append(f"   max |lhs - rhs| over 40 angles = {worst:.2e} (h_(T^-1 K) by maximisation over 400001 boundary points)")
print("\n".join(out))
