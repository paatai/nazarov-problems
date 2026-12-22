"""Curated by Paata Ivanisvili

Independent check of the explicit example of Section 2 (Proposition 2.1, formulas (1.7), (2.5)-(2.10)).
It is a sanity check, not a proof.

 A. Symbolic: W_tau = -W_yy, Y' = 1/b, (2.7), and the formula (2.9) for q on S.
 B. High precision: u is evaluated from (1.7) only.  u_t and (b d_x)^2 u are computed by numerical
    differentiation of u itself (complex contour / central differences), so that the formula for q is not used.
    Then q := (u_t - (b d_x)^2 u)/u is compared with (2.9), its reflection, and 0.
 C. u has no zeros: min over x of |u| / max(|first term|, |second term|).
 D. Size of q and of its derivatives as t_* -> 0 and as t -> t_*.
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 110


# ---------------------------------------------------------------- A. symbolic identities
def symbolic():
    x, tau, y, s = sp.symbols("x tau y s", real=True)
    kap, a = sp.symbols("kappa a", positive=True)
    W = tau ** sp.Rational(-1, 2) * sp.exp((y + sp.I * a) ** 2 / (4 * tau))
    print("A1  W_tau + W_yy            =", sp.simplify(sp.diff(W, tau) + sp.diff(W, y, 2)))
    Y = x + sp.I * kap * (1 - sp.cos(x))
    b = 1 / (1 + sp.I * kap * sp.sin(x))
    print("A2  Y' b - 1                =", sp.simplify(sp.diff(Y, x) * b - 1))
    # (2.7): |x| = pi/2 + s, x^flat = pi - x (x > 0)
    g = (Y + sp.I * a) ** 2 - (Y.subs(x, sp.pi - x) + sp.I * a) ** 2
    reg = sp.re(sp.expand(g.subs(x, sp.pi / 2 + s)))
    print("A3  Re g - (2 pi s - 4 kappa (a+kappa) sin s) =",
          sp.simplify(sp.expand_trig(reg - (2 * sp.pi * s - 4 * kap * (a + kap) * sp.sin(s)))))
    # (2.8)-(2.9): F = U_t - (b d)^2 U for U = zeta(x) W(tau, Y(x)), d/dt = -d/dtau
    z = sp.Function("zeta")(x)
    w = W.subs(y, Y)
    U = z * w
    F = -sp.diff(U, tau) - b * sp.diff(b * sp.diff(U, x), x)
    beta0 = b * sp.diff(b * sp.diff(z, x), x)
    beta1 = b * sp.diff(z, x) * (Y + sp.I * a)
    print("A4  F/W + beta0 + beta1/tau =", sp.simplify(sp.expand(sp.simplify(F / w) + beta0 + beta1 / tau)))


# ---------------------------------------------------------------- B. numerical, from (1.7) only
PI = mp.pi


def step(r):                         # C^infty step: 0 for r <= 0, 1 for r >= 1
    if r <= 0:
        return mp.mpf(0)
    if r >= 1:
        return mp.mpf(1)
    f0, f1 = mp.exp(-1 / r), mp.exp(-1 / (1 - r))
    return f0 / (f0 + f1)


def zeta(x):
    return 1 - step((abs(x) - 2 * PI / 3) / (5 * PI / 6 - 2 * PI / 3))


def wrap(x):                         # to (-pi, pi]
    return x - 2 * PI * mp.ceil((x - PI) / (2 * PI))


class Example:
    def __init__(self, kappa):
        self.k = mp.mpf(kappa)
        self.a = PI ** 2 / self.k

    def Y(self, x):
        return x + 1j * self.k * (1 - mp.cos(x))

    def b(self, x):
        return 1 / (1 + 1j * self.k * mp.sin(x))

    def W(self, tau, y):
        return tau ** (-mp.mpf(1) / 2) * mp.exp((y + 1j * self.a) ** 2 / (4 * tau))

    def U(self, tau, x):
        x = wrap(x)
        return zeta(x) * self.W(tau, self.Y(x))

    def u(self, tau, x):
        return self.U(tau, x) + self.U(tau, PI - x)

    def q_direct(self, tau, x):
        """(u_t - (b d_x)^2 u)/u with 7-point differences of u; no use of (2.9)."""
        c1 = {-3: -mp.mpf(1) / 60, -2: mp.mpf(3) / 20, -1: -mp.mpf(3) / 4, 1: mp.mpf(3) / 4, 2: -mp.mpf(3) / 20,
              3: mp.mpf(1) / 60}
        c2 = {-3: mp.mpf(1) / 90, -2: -mp.mpf(3) / 20, -1: mp.mpf(3) / 2, 0: -mp.mpf(49) / 18, 1: mp.mpf(3) / 2,
              2: -mp.mpf(3) / 20, 3: mp.mpf(1) / 90}
        # The phase of W is (Y+ia)^2/(4 tau): its derivatives are about a^2/(4 tau^2) in tau and a/(2 tau) in x.
        # The steps are 1e-13 of these scales (with 110 digits: truncation 1e-78, rounding 1e-84, relative).
        ht = mp.mpf(10) ** (-13) * 4 * tau ** 2 / self.a ** 2
        hx = mp.mpf(10) ** (-13) * 2 * tau / self.a
        u0 = self.u(tau, x)
        ut = -sum(c * self.u(tau + j * ht, x) for j, c in c1.items()) / ht
        ux = sum(c * self.u(tau, x + j * hx) for j, c in c1.items()) / hx
        uxx = sum(c * self.u(tau, x + j * hx) for j, c in c2.items()) / hx ** 2
        b = self.b(x)
        bp = -1j * self.k * mp.cos(x) * b ** 2
        return (ut - (b ** 2 * uxx + b * bp * ux)) / u0

    def q_formula(self, tau, x):
        """(2.9) on S, reflected for pi/6 <= |x| <= pi/3, and 0 elsewhere."""
        x = wrap(x)
        if PI / 6 <= abs(x) <= PI / 3:
            x = wrap(PI - x)
        if not (2 * PI / 3 <= abs(x) <= 5 * PI / 6):
            return mp.mpc(0)
        xf = wrap(PI - x)
        z1, z2 = mp.diff(zeta, x, 1), mp.diff(zeta, x, 2)
        b = self.b(x)
        bp = -1j * self.k * mp.cos(x) * b ** 2
        beta0 = b ** 2 * z2 + b * bp * z1
        beta1 = b * z1 * (self.Y(x) + 1j * self.a)
        E = mp.exp(((self.Y(x) + 1j * self.a) ** 2 - (self.Y(xf) + 1j * self.a) ** 2) / (4 * tau))
        return -(beta0 + beta1 / tau) * E / (1 + zeta(x) * E)


def numeric():
    for kappa in ("0.9", "0.1", "0.005"):
        ex = Example(kappa)
        worst, big, zero, small = mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.inf
        for tau in ("0.5", "0.2", "0.05"):
            tau = mp.mpf(tau)
            for i in range(-23, 25):
                x = i * PI / 24 + mp.mpf("0.0123")
                qd, qf = ex.q_direct(tau, x), ex.q_formula(tau, x)
                zero = max(zero, abs(qd - qf))
                if abs(qf) > mp.mpf(10) ** (-50):          # far above the noise of the differences (about 1e-69)
                    worst = max(worst, abs(qd - qf) / abs(qf))
                    small = min(small, abs(qf))
                big = max(big, abs(qf))
        print(f"B   kappa={kappa:>6}: max |q_direct - q| over all points = {mp.nstr(zero, 3)};"
              f"  max |q_direct - q|/|q| where |q| > 1e-50: {mp.nstr(worst, 3)}   (max |q| = {mp.nstr(big, 3)})")
        low = mp.inf
        for tau in ("1", "0.3", "0.03", "0.001"):
            tau = mp.mpf(tau)
            for i in range(-300, 301):
                x = i * PI / 300
                t1, t2 = abs(ex.U(tau, x)), abs(ex.U(tau, PI - x))
                low = min(low, abs(ex.u(tau, x)) / max(t1, t2))
        print(f"C   kappa={kappa:>6}: min |u|/max(two terms) = {mp.nstr(low, 5)}   (must be > 0)")


def sizes():
    """D: sup over x of |d_t^m d_x^n q| for small t_* (tau in (0, 2 t_*]), n + m <= 3, by Cauchy integrals in tau."""
    ex = Example("0.1")
    xs = [2 * PI / 3 + (PI / 6) * mp.mpf(j) / 24 for j in range(1, 24)]
    print("D   kappa=0.1; sup of |d_t^m d_x^n q| over tau = t_*-t in (0, t_*], x in S")
    print("     t_*      m=0,n=0      m=1,n=0      m=2,n=0      m=0,n=1      m=1,n=1")
    for ts in ("0.5", "0.2", "0.1", "0.05", "0.02"):
        ts = mp.mpf(ts)
        out = {}
        for tau in [ts * mp.mpf(j) / 8 for j in range(1, 9)]:
            for x in xs:
                for (m, n) in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1)):
                    if n == 0:
                        f = lambda t_: ex.q_formula(t_, x)
                    else:
                        f = lambda t_: mp.diff(lambda x_: ex.q_formula(t_, x_), x)
                    v = abs(f(tau)) if m == 0 else abs(mp.diff(f, tau, m, h=tau * mp.mpf(10) ** (-10)))
                    out[(m, n)] = max(out.get((m, n), mp.mpf(0)), v)
        print("   ", mp.nstr(ts, 3).rjust(6), "  ".join(mp.nstr(out[k], 4).rjust(11)
                                                       for k in ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1))))


if __name__ == "__main__":
    symbolic()
    numeric()
    mp.mp.dps = 40
    sizes()
