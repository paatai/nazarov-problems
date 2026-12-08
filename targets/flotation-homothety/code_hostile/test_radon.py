"""Exact (quadrature-free) non-elliptic C^2_+ Radon body built from a quarter arc and rotated polarity
(independent of code_A's Gauss-Newton Radon bodies).  Tests Lemma 5(iii), Lemma 7 (k(x)k(x*) = c^-4, X(sigma)=cX'),
the Psi_2 formulas on Radon bodies, Lemma 4 on a Radon body, and the size of the obstruction Psi2 - Psi2 o psi."""
import numpy as np
import sympy as sp
from geom import RadonQuarter, e, ep, det

t = sp.symbols('t')
EPS = 0.05
g = sp.sin(2 * t) ** 4 * (1 + sp.Rational(7, 10) * sp.cos(2 * t))
hG_s = 1 + EPS * g
hG = sp.lambdify(t, hG_s, 'numpy')
dhG = sp.lambdify(t, sp.diff(hG_s, t), 'numpy')
rG = sp.lambdify(t, hG_s + sp.diff(hG_s, t, 2), 'numpy')
ss = np.linspace(0, np.pi / 2, 2001)
print("quarter arc: min r =", rG(ss).min(), " r(0)*r(pi/2) =", rG(0.0) * rG(np.pi / 2))

K = RadonQuarter(hG, dhG)
c = 1.0
thetas = np.linspace(0.05, np.pi - 0.05, 23)

print("\n[Radon] max |Phi_0 - 1| over grid:", max(abs(K.Phi0(th) - 1) for th in thetas))

print("\n[Lemma 5(iii)] psi(psi(th)) - th - pi ; <normal at y, x>")
m1 = m2 = 0
for th in thetas:
    p = K.psi(th)
    pp = K.psi(p)
    m1 = max(m1, abs(((pp - th - np.pi) + np.pi) % (2 * np.pi) - np.pi))
    m2 = max(m2, abs(e(p) @ K.X(K.s_of_nu(th))))
print("   max|psi o psi - id - pi| =", m1, "  max|<e(psi), x>| =", m2)

print("\n[Lemma 7] k(x)k(x*)c^4 ; x* vs c X'(t) = c T/h_pt ; Psi2 forms")
rows = []
for th in thetas:
    sx = K.s_of_nu(th)
    sy = K.y_param(th)
    x, y = K.X(sx), K.X(sy)
    kx, ky = K.kca(sx), K.kca(sy)
    T = ep(K.nu(sx))
    Xp = T / K.hpt(sx)
    P2 = K.Psi2(th)
    P2psi = K.Psi2(K.psi(th))
    rows.append((th, kx * ky * c ** 4 - 1, np.linalg.norm(y - c * Xp), P2 + np.linalg.norm(x) ** 3 * K.kappa(sy) / 6,
                 P2 + c ** 3 * ky / 6, P2psi + c ** 3 * kx / 6, P2 - P2psi, (c ** 3 / 6) * (kx - ky)))
r = np.array(rows)
print("   max|k k* c^4 - 1|          =", abs(r[:, 1]).max())
print("   max|x* - c X'|             =", abs(r[:, 2]).max())
print("   max|Psi2 + |x|^3 kappa_y/6| =", abs(r[:, 3]).max())
print("   max|Psi2 + c^3 k(y)/6|     =", abs(r[:, 4]).max())
print("   max|Psi2(psi) + c^3 k(x)/6|=", abs(r[:, 5]).max())
print("   obstruction G = Psi2 - Psi2 o psi vs (c^3/6)(k(x)-k(y)): max diff =", abs(r[:, 6] - r[:, 7]).max(),
      "  max|G| =", abs(r[:, 6]).max())
kk = [K.kca(K.s_of_nu(th)) for th in np.linspace(0, np.pi, 200)]
print("   k on boundary: min %.6f max %.6f (constant iff ellipse)" % (min(kk), max(kk)))

print("\n[Lemma 4 on the Radon body] (Phi_lam - 1)/lam^2 vs Psi2")
for th in (0.3, 0.9, 1.4, 2.2, 2.8):
    P2 = K.Psi2(th)
    out = []
    for lam in (0.1, 0.05, 0.025, 0.0125):
        El = K.Phi(th, lam) - K.Phi0(th)
        out.append("%.8f" % (El / lam ** 2))
    print(f"   th={th}: Psi2={P2:.8f}  E/lam^2 at lam=.1,.05,.025,.0125: {out}")
