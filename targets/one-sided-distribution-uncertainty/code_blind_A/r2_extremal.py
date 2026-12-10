"""Sharpness example for R2(i) (blind reconstruction A).

F(zeta) = exp( i mu e^{i pi/q} (-zeta)^q ),  principal branch, arg(-zeta) in [0, pi] on the closed lower half-plane.
With -zeta = r e^{i theta}:  log|F| = -mu r^q sin(q theta + pi/q).
 * On R_- (theta = 0):  |F(xi)| = exp(-mu sin(pi/q) |xi|^q),  so B' = mu sin(pi/q).
 * On the line Im zeta = -eta:  log|F| = mu eta^q H(theta),  H(theta) = -sin(q theta + pi/q)/sin(theta)^q.
   Claim: for 1 < q <= (3+sqrt5)/2, max_{(0,pi)} H = H(pi/q) = sin(pi/q)^{1-q}, because
   H'(theta) = q sin((q-1) theta + pi/q) / sin(theta)^{q+1}  (sign change only at theta = pi/q).
 * f = inverse Fourier transform of F; for x<0, |f(x)| <= C(1+eta) exp(mu H* eta^q - 2 pi |x| eta), optimised:
   B_* = (2 pi)^p / (p (q mu H*)^{p/q}),  and B_*^{1/p} B'^{1/q} = b_2(p).
We check: (a) the angular inequality on a grid; (b) the identity for H'; (c) the true decay rate of f on R_-
computed by high-precision quadrature through the saddle point, against B_* and the saddle-point prefactor;
(d) the threshold example F_1 = F/(zeta - i): |F_1| <= exp(-B'|xi|^q) on R_- and |f_1(x)| <= C exp(-B_*|x|^p) on R_-.
"""
import numpy as np
import mpmath as mp


def b2(p):
    q = p / (p - 1)
    return 2 * np.pi * np.sin(np.pi / q) / (p ** (1 / p) * q ** (1 / q))


def check_angular():
    print("== (a) max of H(theta) on (0, pi) vs H(pi/q) ==")
    th = np.linspace(1e-4, np.pi - 1e-4, 400001)
    golden = (3 + np.sqrt(5)) / 2
    for q in [1.01, 1.1, 1.25, 1.5, 1.75, 2.0, 2.3, 2.6, golden - 1e-3, 2.7, 3.0]:
        H = -np.sin(q * th + np.pi / q) / np.sin(th) ** q
        i = np.argmax(H)
        Hstar = np.sin(np.pi / q) ** (1 - q)
        right_end = -np.sin(q * np.pi + np.pi / q)
        print(f"  q={q:.4f}: argmax={th[i]:.5f} (pi/q={np.pi/q:.5f}), max H={H[i]:.6f}, H(pi/q)={Hstar:.6f}, "
              f"log|F| on R_+ coefficient -sin(q pi+pi/q)={right_end:+.4f}")
    print("  (for q > (3+sqrt5)/2 = %.4f the maximum moves to theta -> pi, the construction is used only for q <= 2)" % golden)


def check_derivative_identity():
    print("== (b) H'(theta) = q sin((q-1)theta + pi/q)/sin^{q+1}(theta) ==")
    err = 0.0
    for q in [1.2, 1.7, 2.0, 2.4]:
        for th in np.linspace(0.1, 3.0, 30):
            h = 1e-6
            H = lambda t: -np.sin(q * t + np.pi / q) / np.sin(t) ** q
            num = (H(th + h) - H(th - h)) / (2 * h)
            ana = q * np.sin((q - 1) * th + np.pi / q) / np.sin(th) ** (q + 1)
            err = max(err, abs(num - ana) / (1 + abs(ana)))
    print(f"  max relative error {err:.2e}")


def f_negative_x(x, q, mu, dps=40):
    """f(x) = int F(xi) e^{2 pi i x xi} d xi for x<0, along the horizontal line through the saddle point."""
    mp.mp.dps = dps
    q = mp.mpf(q)
    mu = mp.mpf(mu)
    kappa = -1j * mu * mp.e ** (1j * mp.pi / q)  # F = exp(-kappa (-zeta)^q)
    ax = -mp.mpf(x)
    rho = (2 * mp.pi * ax / (mu * q)) ** (1 / (q - 1))
    zs = -rho * mp.e ** (1j * mp.pi / q)
    eta = -zs.imag

    def integrand(xi):
        z = xi - 1j * eta
        w = -z
        val = -kappa * (abs(w) ** q) * mp.e ** (1j * q * mp.arg(w)) + 2j * mp.pi * mp.mpf(x) * z
        return mp.e ** val

    c = zs.real
    width = max(mp.mpf(1), rho)
    pts = [c - 60 * width, c - 8 * width, c - 2 * width, c - width / 2, c, c + width / 2, c + 2 * width, c + 8 * width,
           c + 60 * width]
    val = mp.quad(integrand, [-mp.inf] + pts + [mp.inf], maxdegree=10)
    # saddle-point prediction
    phi_s = (q - 1) * kappa * (rho ** q) * mp.e ** (1j * mp.pi)
    d2 = abs(kappa) * q * (q - 1) * rho ** (q - 2)
    pred = mp.sqrt(2 * mp.pi / d2) * mp.e ** (phi_s.real)
    return val, pred


def check_decay():
    print("== (c) decay of f on R_-: -log|f(x)|/|x|^p -> B_* and B_*^{1/p} B'^{1/q} = b_2(p) ==")
    for q in [1.25, 1.5, 2.0, 2.5]:
        p = q / (q - 1)
        mu = 1.0
        Hs = np.sin(np.pi / q) ** (1 - q)
        Bstar = (2 * np.pi) ** p / (p * (q * mu * Hs) ** (p / q))
        Bp = mu * np.sin(np.pi / q)
        print(f"  q={q} (p={p:.4f}): B_*={Bstar:.6f}, B'={Bp:.6f}, B_*^(1/p) B'^(1/q)={Bstar**(1/p)*Bp**(1/q):.6f}, "
              f"b_2(p)={b2(p):.6f}")
        for x in [-0.5, -1.0, -1.5, -2.0, -3.0]:
            val, pred = f_negative_x(x, q, mu)
            lv = float(mp.log(abs(val)))
            print(f"     x={x:5.2f}: log|f|={lv:12.4f}, -log|f|/|x|^p={-lv/abs(x)**p:9.5f}, "
                  f"|f|/saddle-prediction={float(abs(val)/pred):.5f}")


def f1_negative_x(x, q, mu, dps=40):
    """Critical example: F_1(zeta) = F(zeta)/(zeta - i); returns log|f_1(x)| for x < 0 (horizontal line through the saddle)."""
    mp.mp.dps = dps
    q = mp.mpf(q)
    mu = mp.mpf(mu)
    kappa = -1j * mu * mp.e ** (1j * mp.pi / q)
    ax = -mp.mpf(x)
    rho = (2 * mp.pi * ax / (mu * q)) ** (1 / (q - 1))
    zs = -rho * mp.e ** (1j * mp.pi / q)
    eta = -zs.imag

    def integrand(xi):
        z = xi - 1j * eta
        w = -z
        val = -kappa * (abs(w) ** q) * mp.e ** (1j * q * mp.arg(w)) + 2j * mp.pi * mp.mpf(x) * z
        return mp.e ** val / (z - 1j)

    c = zs.real
    width = max(mp.mpf(1), rho)
    pts = [c - 60 * width, c - 8 * width, c - 2 * width, c - width / 2, c, c + width / 2, c + 2 * width, c + 8 * width,
           c + 60 * width]
    return float(mp.log(abs(mp.quad(integrand, [-mp.inf] + pts + [mp.inf], maxdegree=10))))


def check_critical():
    print("== (d) critical example F_1 = F/(zeta - i): log|f_1(x)| + B_*|x|^p stays bounded above on R_- ==")
    print("   (and |F_1(xi)| <= |F(xi)| = exp(-B'|xi|^q) on R_-, so B_*^{1/p} B'^{1/q} = b_2(p) exactly)")
    for q in [1.25, 1.5, 2.0]:
        p = q / (q - 1)
        mu = 1.0
        Hs = np.sin(np.pi / q) ** (1 - q)
        Bstar = (2 * np.pi) ** p / (p * (q * mu * Hs) ** (p / q))
        vals = [f1_negative_x(x, q, mu) + Bstar * abs(x) ** p for x in [-0.5, -1.0, -2.0, -3.0]]
        print(f"  q={q}: log|f_1(x)| + B_* |x|^p at x=-0.5,-1,-2,-3: " + ", ".join(f"{v:.4f}" for v in vals))


if __name__ == "__main__":
    check_angular()
    check_derivative_identity()
    check_decay()
    check_critical()
