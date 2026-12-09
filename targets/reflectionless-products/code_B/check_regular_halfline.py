"""Checks for the half-line measures of constructor_B.md (numerical evidence only).

k(t) = sign(t)|t|^{-beta}.
(1) N(gamma) = int_0^inf [k(1-u) + u^{-beta}] u^gamma du  vs  closed form
    Gamma(1-b)[Gamma(g+1)/Gamma(g+2-b) - Gamma(b-g-1)/Gamma(-g)]; zero at gamma = beta/2.
(2) field differences of t_+^{beta/2}: W(t) - W(t') = int [k(t-tau) - k(t'-tau)] tau^{beta/2} dtau.
(3) screening identity: (sin(pi b/2)/pi) int_0^inf k(t-tau) tau^{b/2}/(1+tau) dtau = -(1+t)^{-b}.
(4) mixed measure nu = delta_{-1} + rho, rho = (sin(pi b/2)/pi) tau^{b/2} [1/(1+tau) + (2-b)/(2b)]:
    field difference Delta(-1, q) for q > 0.
Quadrature: every finite piece [a,b] is split at its midpoint and integrated in the offset variable
from the nearer endpoint (so |t - tau|^{-beta} at a breakpoint is evaluated exactly); the tail
(T, inf) uses tau = T e^x and cancellation-free differences (expm1/log1p).
"""
import mpmath as mp

mp.mp.dps = 40
BETA = None


def kk(x):
    if x > 0:
        return x ** (-BETA)
    if x < 0:
        return -((-x) ** (-BETA))
    return mp.mpf(0)


def kdiff_far(t, tp, tau):
    """k(t-tau) - k(tp-tau) for tau > max(t, tp), without cancellation."""
    a = mp.log1p(-mp.mpf(tp) / tau) - mp.log1p(-mp.mpf(t) / tau)
    return (tau - t) ** (-BETA) * mp.expm1(-BETA * a)


def integrate_pieces(F, pts):
    """sum over consecutive pts [a,b] of int_a^b F(base, sgn, s) with tau = base + sgn*s.
    The offset is desingularized by s = w^m, m = 2/(1-beta), so s^{-beta} ds = m w^{(1+beta)/(1-beta)} dw."""
    total = mp.mpf(0)
    m = 2 / (1 - BETA)
    for a, b in zip(pts[:-1], pts[1:]):
        h = (b - a) / 2
        wmax = h ** (1 / m)
        for base, sgn in ((a, 1), (b, -1)):
            total += mp.quad(lambda w: F(base, sgn, w ** m) * m * w ** (m - 1), [0, wmax])
    return total


def N_numeric(g):
    def F(base, sgn, s):
        u = base + sgn * s
        one_minus_u = (1 - base) - sgn * s
        return (kk(one_minus_u) + u ** (-BETA)) * u ** g
    head = integrate_pieces(F, [mp.mpf(0), mp.mpf(1), mp.mpf(2)])
    tail = mp.quad(lambda x: kdiff_far(1, 0, 2 * mp.exp(x)) * (2 * mp.exp(x)) ** g * 2 * mp.exp(x), [0, 1, 4, 16, mp.inf])
    return head + tail


def N_closed(g):
    b = BETA
    return mp.gamma(1 - b) * (mp.gamma(g + 1) / mp.gamma(g + 2 - b) - mp.gamma(b - g - 1) / mp.gamma(-g))


def field_diff(dens, t, tp):
    """int_0^inf [k(t-tau)-k(tp-tau)] dens(tau) dtau (dens lives on (0, inf))."""
    t, tp = mp.mpf(t), mp.mpf(tp)
    pts = sorted(set([mp.mpf(0)] + [x for x in (t, tp) if x > 0]))
    T = max(pts) + 1
    pts = pts + [T]

    def F(base, sgn, s):
        tau = base + sgn * s
        return (kk((t - base) - sgn * s) - kk((tp - base) - sgn * s)) * dens(tau)
    head = integrate_pieces(F, pts)
    tail = mp.quad(lambda x: kdiff_far(t, tp, T * mp.exp(x)) * dens(T * mp.exp(x)) * T * mp.exp(x), [0, 1, 4, 16, mp.inf])
    return head + tail


def screening_lhs(t):
    t = mp.mpf(t)
    c = mp.sin(mp.pi * BETA / 2) / mp.pi
    dens = lambda tau: tau ** (BETA / 2) / (1 + tau)
    T = t + 1

    def F(base, sgn, s):
        return kk((t - base) - sgn * s) * dens(base + sgn * s)
    head = integrate_pieces(F, [mp.mpf(0), t, T])
    tail = mp.quad(lambda x: kk(t - T * mp.exp(x)) * dens(T * mp.exp(x)) * T * mp.exp(x), [0, 1, 4, 16, mp.inf])
    return c * (head + tail)


def mixed_rho(tau):
    b = BETA
    return mp.sin(mp.pi * b / 2) / mp.pi * tau ** (b / 2) * (1 / (1 + tau) + (2 - b) / (2 * b))


if __name__ == "__main__":
    for BETA in [mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf("0.95")]:
        b = BETA
        print(f"=== beta = {b}")
        for g in [b / 2 - mp.mpf("0.1"), b / 2, b / 2 + mp.mpf("0.04")]:
            print(f"  N({mp.nstr(g, 4)}): numeric {mp.nstr(N_numeric(g), 20)}  closed {mp.nstr(N_closed(g), 20)}")
        reg = lambda tau: tau ** (b / 2)
        for (t, tp) in [(1, "2.5"), ("0.2", 7)]:
            print(f"  t_+^(b/2): W({t}) - W({tp}) = {mp.nstr(field_diff(reg, t, tp), 10)}")
        print(f"  t_+^(b/2): W(-1) - W(1) = {mp.nstr(field_diff(reg, -1, 1), 20)}  (gap: > 0;"
              f" closed form -B(1+b/2,b/2-1) = {mp.nstr(-mp.beta(1 + b / 2, b / 2 - 1), 20)})")
        for t in ["0.3", 1, "4.7"]:
            lhs = screening_lhs(t)
            print(f"  screening at t={t}: lhs={mp.nstr(lhs, 20)}  diff from -(1+t)^-b: {mp.nstr(lhs + (1 + mp.mpf(t)) ** (-b), 5)}")
        for q in ["0.5", 2, 10]:
            q = mp.mpf(q)
            d = field_diff(mixed_rho, -1, q) - kk(q + 1)
            print(f"  mixed: W(-1) - W({q}) = {mp.nstr(d, 10)}")
        part = lambda tau: mp.sin(mp.pi * b / 2) / mp.pi * tau ** (b / 2) / (1 + tau)
        d0 = field_diff(part, -1, 2) - kk(3)
        m0 = mp.sin(mp.pi * b / 2) / mp.pi * mp.beta(1 + b / 2, b / 2)
        print(f"  atom+screening only: W(-1) - W(2) = {mp.nstr(d0, 20)}  (predicted -m0 = {mp.nstr(-m0, 20)})")
