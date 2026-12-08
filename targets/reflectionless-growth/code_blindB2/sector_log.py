"""Evidence only: the logarithm in the s=2 cut lemma (K1(a)) is attained.

nu = (Lam/pi) * area measure on the planar sector S = {L <= r <= 2L, 0 <= phi <= W}, W = w/L,
p = origin of the plane, s = 2.  With r1 <= t < r2, h = r2 - r1, c^2 = r1 r2, and
|x-y|^2 = h^2 + 4 r1 r2 sin^2((phi1-phi2)/2) ~ h^2 + c^2 u^2 (relative error <= W^2/12),
  int int dphi1 dphi2 |x-y|^{-2} = (2/c^2) [ (W/k) arctan(W/k) - 0.5 log(1 + W^2/k^2) ],  k = h/c.
So Y(t) = (Lam/pi)^2 * int int_{r1<=t<r2} 2[(W/k)arctan(W/k) - 0.5 log(1+W^2/k^2)] dr1 dr2.
We integrate in a = t - r1, b = r2 - t on log grids and compare Y/(m^2/L^2) with log(Lam L^2/m),
m = (3/(2 pi)) Lam L w.  Proof's rigorous lower bound: Y >= (2/9)(m^2/L^2) log(L/(16 w)).
"""
import numpy as np

Lam, L = 1.0, 1.0


def Y(t, w, n=2500):
    W = w / L
    amax, bmax = t - L, 2 * L - t
    la = np.linspace(np.log(1e-12), np.log(amax), n)
    lb = np.linspace(np.log(1e-12), np.log(bmax), n)
    dla, dlb = la[1] - la[0], lb[1] - lb[0]
    a = np.exp(la)[:, None]
    b = np.exp(lb)[None, :]
    r1, r2 = t - a, t + b
    k = (a + b) / np.sqrt(r1 * r2)
    q = W / k
    g = 2 * (q * np.arctan(q) - 0.5 * np.log1p(q * q))
    # trapezoid weights in log variables
    wa = np.full(n, dla); wa[0] = wa[-1] = dla / 2
    wb = np.full(n, dlb); wb[0] = wb[-1] = dlb / 2
    val = np.sum(g * a * b * wa[:, None] * wb[None, :])
    return (Lam / np.pi) ** 2 * val


if __name__ == "__main__":
    t = 1.5 * L
    print(" w/L      log(Lam L^2/m)   Y/(m^2/L^2)   Y/(m^2/L^2)/log   proof LB (2/9)log(L/16w)")
    for w in [1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 1e-5]:
        m = 1.5 / np.pi * Lam * L * w
        y = Y(t, w)
        ratio = y / (m * m / L ** 2)
        lg = np.log(Lam * L * L / m)
        lbd = (2 / 9) * np.log(L / (16 * w)) if L / (16 * w) > 1 else float('nan')
        print(f"{w:8.1e}  {lg:12.4f}   {ratio:12.4f}   {ratio/lg:10.4f}      {lbd:10.4f}")
    # convergence check of the quadrature
    for n in [1000, 2500, 5000]:
        print("n =", n, " Y(1.5L, w=1e-3) =", Y(t, 1e-3, n))
