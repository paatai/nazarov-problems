"""Explicit constants used in blind_reconstruction_B.md (Lemmas 3-7, R2, R3).  Plain float arithmetic
plus quadrature checks of the analytic upper bounds; evidence for the arithmetic, the bounds are proved
analytically in the .md file."""
import numpy as np
from scipy.integrate import quad
from scipy.special import dawsn

R1 = 2 ** -0.5
SQ2 = np.sqrt(2.0)


def h(y, g):
    if y <= R1:
        return 0.0
    if y <= 1:
        return g / 4 * (y * y - 0.5 - np.log(y * SQ2))
    return g / 8 * (1 - np.log(2)) + g / 4 * np.log(y)


def e1_bound(g):
    kap = g * (1 + R1) / 2
    X = (1 - R1) * np.sqrt(kap / 2)
    assert X >= 1
    return 2 * SQ2 / kap * (0.5 + np.log(X)) + 2 * SQ2 / ((1 - R1) * kap * (g / 4 - 2))


def e1_exact(g):
    """u(1) = int_{r1}^1 sigma(y) y e^{-h(y)} dy + sigma(1) int_1^inf y e^{-h} dy  (Green function)."""
    sig = lambda y: quad(lambda v: np.exp(h(v, g) - h(y, g)) / v, R1, y, limit=200)[0]  # sigma(y) e^{-h(y)}
    a1 = quad(lambda y: sig(y) * y, R1, 1, limit=200)[0]
    s1 = quad(lambda v: np.exp(h(v, g) - h(1, g)) / v, R1, 1, limit=200)[0]
    return a1 + s1 / (g / 4 - 2)


def D_coef(g):
    th = np.linspace(0.55, 0.62, 2001)
    return np.max(np.exp(th / 2 + th / g - 0.5) / (np.sqrt(2 * np.pi) * th * np.sqrt(1 - th)))


I_F = quad(lambda x: np.exp(-x * x / 2) * np.sqrt(dawsn(x)), 0, np.inf, limit=400)[0]


def Mout_bound(g):
    kap = g * (1 + R1) / 2
    return np.sqrt(np.pi / (2 * kap)) + np.exp(-h(1.0, g)) / (g / 4 - 2)


def Sout_bound(g):
    kap = g * (1 + R1) / 2
    h1 = h(1.0, g)
    sig1 = 2 * SQ2 / ((1 - R1) * kap)  # bound for sigma(1) e^{-h(1)}
    tail = np.sqrt(sig1) * np.exp(-h1 / 2) / (g / 4 - 2) + 2 * np.exp(-h1 / 2) / np.sqrt(g) / (g / 8 - 2)
    return 2 ** 0.25 * (2 / kap) ** 0.75 * I_F + tail


def Mout_exact(g):
    return quad(lambda y: y * np.exp(-h(y, g)), R1, 1, limit=200)[0] + np.exp(-h(1.0, g)) / (g / 4 - 2)


def Sout_exact(g):
    sig = lambda y: quad(lambda v: np.exp(h(v, g) - h(y, g)) / v, R1, y, limit=200)[0]
    f = lambda y: np.sqrt(sig(y)) * y * np.exp(-h(y, g) / 2)
    return quad(f, R1, 1, limit=200, points=[R1 + 3 / np.sqrt(g)])[0]  # y>1 part is < 1e-30 for g>=1e4


def K_bounds(g):
    D = D_coef(g) * g
    a = g / 8
    J = 1 / (np.sqrt(a) * (a - 4))
    B = 4 / 3 * np.sqrt(g / np.pi)
    e1 = e1_bound(g)
    p = 2 * e1
    Kout = 2 * np.sqrt(B) + 2 * np.sqrt(D * (p + B * J))
    Kin = SQ2 * (1 + p) + 2 * np.sqrt(p * D)
    return D, B, J, e1, Kout, Kin


if __name__ == "__main__":
    print(f"I_F = int_0^inf e^(-x^2/2) sqrt(F(x)) dx = {I_F:.6f}")
    print("\n gamma     e1_bound    e1_exact   D/gamma  K_out   K_in   K/g^0.25  R2const  R2bound  uncond  2.6sqrt(g)")
    for g in [100, 200, 1e3, 1e4, 1e5, 1e6, 1e8, 1e12, 1e16, 1e20, 1e24]:
        D, B, J, e1, Ko, Ki = K_bounds(g)
        ex = e1_exact(g) if g <= 1e6 else float("nan")
        K = max(Ko, Ki)
        r2 = max(320.0, (32 + 6 * SQ2 * K) / (2 * np.pi))
        unc = max(320.0, (32 + 6 * SQ2 * 2 * np.sqrt(D)) / (2 * np.pi))
        print(f"{g:8.1e}  {e1:.4e}  {ex:.4e}  {D/g:.4f}  {Ko:6.2f} {Ki:6.2f}  {K/g**0.25:7.3f}  {r2:8.1f}"
              f"  {320+34*g**0.25:8.1f}  {unc:8.1f}  {320+2.6*np.sqrt(g):9.1f}")
    print("\n gamma   Mout_bd   Mout_ex   Sout_bd   Sout_ex    eps_out(T=1)  R3 const")
    for g in [1e4, 1e6, 1e8, 1e12, 4e20]:
        v = 0.6 / np.sqrt(g)
        a = 16 + 4 * SQ2 / np.sqrt(v)
        Mb, Sb = Mout_bound(g), Sout_bound(g)
        Me = Mout_exact(g)
        Se = Sout_exact(g) if g <= 1e8 else float("nan")
        psi = a * Mb + np.sqrt(a / v) * Sb
        eps = e1_bound(g) / v + psi
        PG = 1 - 8.000002 / 23.04
        lam = PG * (1 - 2 * np.exp(-49 / 14.4) - eps)
        print(f"{g:8.1e}  {Mb:.4e}  {Me:.4e}  {Sb:.4e}  {Se:.4e}   {eps:.4f}   "
              f"P>= {lam:.4f}  const {lam/(np.sqrt(2)*np.pi*7*np.sqrt(12)):.5f}")
