"""Evidence only: the logarithm in the s=2 cut lemma (K1(a)) is attained.

nu = (Lam/pi) * area measure on the planar sector S = {L <= r <= 2L, 0 <= phi <= w/L}
(p = origin of the plane), s = 2.  We compute Y(t) at t = 1.5 L by quadrature:
  Y(t) = (Lam/pi)^2 * int_{r1<=t<r2} r1 r2 * Phi(r1,r2) dr1 dr2,
  Phi(r1,r2) = int_0^W int_0^W dphi1 dphi2 / (r1^2+r2^2-2 r1 r2 cos(phi1-phi2)),  W = w/L,
and compare Y / (m^2/L^2) with log(Lam L^2/m); m = (3/(2 pi)) Lam L w.
The proof's lower bound is Y >= (2/9)(m^2/L^2) log(L/(16 w)).
"""
import numpy as np
from scipy import integrate

Lam, L = 1.0, 1.0


def Phi(r1, r2, W):
    # int_{-W}^{W} (W-|u|) / (r1^2+r2^2-2 r1 r2 cos u) du ; integrand peaks at u=0 when r1~r2
    A = r1 * r1 + r2 * r2
    B = 2 * r1 * r2
    f = lambda u: (W - u) / (A - B * np.cos(u))
    h = abs(r2 - r1)
    pts = [min(W, h / max(r1, r2))] if h > 0 else None
    val, _ = integrate.quad(f, 0.0, W, points=pts, limit=200)
    return 2 * val


def Y(t, w):
    W = w / L
    # inner variable h = r2 - r1 > 0, r1 in [max(L, t-h), t], r2 = r1 + h <= 2L
    def inner(h):
        lo, hi = max(L, t - h), min(t, 2 * L - h)
        if hi <= lo:
            return 0.0
        g = lambda r1: r1 * (r1 + h) * Phi(r1, r1 + h, W)
        v, _ = integrate.quad(g, lo, hi, limit=50)
        return v
    # singular-ish near h=0 (integrable, ~ const); use log-spaced breakpoints
    hs = np.concatenate(([0.0], np.geomspace(w * 1e-3, L, 40)))
    tot = 0.0
    for a, b in zip(hs[:-1], hs[1:]):
        v, _ = integrate.quad(inner, a, b, limit=50)
        tot += v
    return (Lam / np.pi) ** 2 * tot


if __name__ == "__main__":
    t = 1.5 * L
    print(" w/L      log(Lam L^2/m)   Y/(m^2/L^2)   proof lower bound (2/9)log(L/16w)")
    for w in [1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4]:
        m = 1.5 / np.pi * Lam * L * w
        y = Y(t, w)
        ratio = y / (m * m / L ** 2)
        lb = (2 / 9) * np.log(L / (16 * w)) if L / (16 * w) > 1 else float('nan')
        print(f"{w:8.1e}  {np.log(Lam*L*L/m):12.4f}   {ratio:12.4f}   {lb:10.4f}")
