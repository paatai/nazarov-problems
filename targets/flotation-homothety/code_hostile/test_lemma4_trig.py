"""Lemma 1(c) (Cavalieri vs Green cap area), Lemma 4 (expansion, Psi_2 formula), Lemma 5(ii) (F' = det(x, y'))
on a non-elliptic, non-Radon C^2_+ symmetric trigonometric body.  Independent code."""
import numpy as np
from geom import TrigBody, e, ep, det

K = TrigBody({0: (1.0, 0.0), 2: (0.08, 0.0), 4: (0.015, 0.0), 6: (0.0, 0.004), 8: (0.0015, 0.0)})
ts = np.linspace(0, 2 * np.pi, 2001)
print("min r =", min(K.r(t) for t in ts))

# area by Green: |K| = 1/2 int h r
xg, wg = np.polynomial.legendre.leggauss(400)


def gl(f, a, b):
    x = 0.5 * (b - a) * (xg + 1) + a
    return 0.5 * (b - a) * sum(wi * f(xi) for xi, wi in zip(x, wg))


area = gl(lambda t: K.hh(t) * K.r(t), 0, 2 * np.pi) / 2
print("area =", area)


def cap_area_green(th, t):
    sb = K.endpoint(th, t, +1)      # normal angle in (th, th+pi)
    sa = K.endpoint(th, t, -1) - 2 * np.pi  # normal angle in (th-pi, th)
    arc = gl(lambda p: K.hh(p) * K.r(p), sa, sb) / 2
    return arc + 0.5 * det(K.X(sb), K.X(sa))


print("\nLemma 1(c): Phi_lambda via Cavalieri vs via (|K|/2 - A)/(2 lam) with Green cap area")
for th in (0.1, 0.7, 1.3, 2.9):
    for lam in (0.3, 0.05):
        H = K.h(th)
        A = cap_area_green(th, lam * H)
        print(f"th={th:4.1f} lam={lam:5.2f}  Cav={K.Phi(th, lam):.14f}  Green={(area / 2 - A) / (2 * lam):.14f}")

print("\nLemma 4: (Phi_lam - Phi_0)/lam^2 -> Psi2 ; remainder/lam^4 should stabilise")
for th in (0.1, 0.7, 1.3, 2.9):
    P0 = K.Phi0(th)
    P2 = K.Psi2(th)
    row = []
    for lam in (0.2, 0.1, 0.05, 0.025, 0.0125):
        El = K.Phi(th, lam) - P0
        row.append((lam, El / lam ** 2, (El - lam ** 2 * P2) / lam ** 4))
    print(f"th={th}: Psi2={P2:.10f}")
    for lam, q, rem in row:
        print(f"   lam={lam:7.4f}  E/lam^2={q:.10f}  (E-lam^2 Psi2)/lam^4={rem:.6f}")

print("\nLemma 5(ii): F' (finite diff) vs det(x, y')")
for th in (0.1, 0.7, 1.3, 2.9):
    d = 1e-5
    Fp = (K.Phi0(th + d) - K.Phi0(th - d)) / (2 * d)
    yv = lambda t: K.X(K.y_param(t))
    yp = (yv(th + d) - yv(th - d)) / (2 * d)
    print(f"th={th}: F'={Fp:.10f}  det(x,y')={det(K.X(th), yp):.10f}")
