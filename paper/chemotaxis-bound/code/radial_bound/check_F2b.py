"""Numerical checks for Section 1 (evidence only), log-space version.

log I_nu(z) by Olver's uniform expansion (DLMF 10.41.3) with u_1..u_4 for nu >= 100, by scipy ive for nu < 100;
both are checked against mpmath.  Then:
  * sqrt(mu) * sup p_1 over all (x,y) and over x > 2(mu+1)   (bound (2 sqrt(2 pi))^{-1} = 0.199471)
  * sup sqrt(y) p_1 over a large range, including the diagonal x = y -> infinity  (bound (2 sqrt e)^{-1} = 0.303265)
"""
import numpy as np
import mpmath as mp
from scipy.special import ive
from scipy.optimize import minimize

mp.mp.dps = 30


def u_polys(t):
    u1 = (3 * t - 5 * t**3) / 24
    u2 = (81 * t**2 - 462 * t**4 + 385 * t**6) / 1152
    u3 = (30375 * t**3 - 369603 * t**5 + 765765 * t**7 - 425425 * t**9) / 414720
    u4 = (4465125 * t**4 - 94121676 * t**6 + 349922430 * t**8 - 446185740 * t**10 + 185910725 * t**12) / 39813120
    return u1, u2, u3, u4


def logI(nu, z):
    z = np.asarray(z, dtype=float)
    if nu < 100:
        with np.errstate(divide="ignore"):
            return np.log(ive(nu, z)) + z
    w = z / nu
    s = np.sqrt(1 + w * w)
    t = 1 / s
    eta = s + np.log(w / (1 + s))
    u1, u2, u3, u4 = u_polys(t)
    corr = 1 + u1 / nu + u2 / nu**2 + u3 / nu**3 + u4 / nu**4
    return -0.5 * np.log(2 * np.pi * nu) - 0.5 * np.log(s) + nu * eta + np.log(corr)


def logp1(mu, x, y):
    z = np.sqrt(x * y)
    return np.log(0.5) + 0.5 * mu * (np.log(x) - np.log(y)) - 0.5 * (x + y) + logI(mu, z)


def logp1_mp(mu, x, y):
    mu, x, y = mp.mpf(mu), mp.mpf(x), mp.mpf(y)
    return mp.log(mp.mpf(1) / 2) + mu / 2 * (mp.log(x) - mp.log(y)) - (x + y) / 2 + mp.log(mp.besseli(mu, mp.sqrt(x * y)))


def main():
    print("check logI against mpmath")
    for nu, z in [(125.0, 3.0), (125.0, 250.0), (1250.0, 10.0), (1250.0, 2600.0), (12500.0, 0.05),
                  (12500.0, 2500.0), (12500.0, 26000.0), (12.5, 0.01), (12.5, 1e4)]:
        a = logI(nu, z)
        try:
            b = float(mp.log(mp.besseli(nu, z, maxterms=10**6)))
        except Exception as exc:
            print(f"  nu={nu:8g} z={z:9g}: approx={a:.12f} mpmath failed ({type(exc).__name__})")
            continue
        print(f"  nu={nu:8g} z={z:9g}: approx={a:.12f} mpmath={b:.12f} diff={a-b:.2e}")

    C2 = 1 / (2 * np.sqrt(2 * np.pi))
    C2p = 1 / (2 * np.sqrt(np.e))
    print(f"bounds: C2 = {C2:.6f}, C2' = {C2p:.6f}, (8 pi)^(-1/2) = {1/np.sqrt(8*np.pi):.6f}")
    for mu in [12.5, 125.0, 1250.0, 12500.0]:
        sd = np.sqrt(2 * mu)
        xs = np.linspace(max(1e-3, 2 * mu - 15 * sd), 2 * mu + 15 * sd, 1501)
        ys = np.concatenate([np.geomspace(1e-10, 1.0, 300), np.linspace(1.0, 30 * np.sqrt(mu) + 60, 900)])
        X, Y = np.meshgrid(xs, ys)
        L = logp1(mu, X, Y)
        v1 = np.sqrt(mu) * np.exp(np.nanmax(L))
        mask = X > 2 * (mu + 1)
        v1b = np.sqrt(mu) * np.exp(np.nanmax(np.where(mask, L, -np.inf)))
        # sup sqrt(y) p1 on a broad log-grid in x and y
        xs2 = np.geomspace(1e-6, 1e9, 1500)
        ys2 = np.geomspace(1e-6, 1e9, 1500)
        X2, Y2 = np.meshgrid(xs2, ys2)
        L2 = logp1(mu, X2, Y2) + 0.5 * np.log(Y2)
        i = np.nanargmax(L2)
        v2 = np.exp(L2.flat[i])
        # restricted to y <= 10^4 and to y <= 10 mu
        v2a = np.exp(np.nanmax(np.where(Y2 <= 1e4, L2, -np.inf)))
        v2b = np.exp(np.nanmax(np.where(Y2 <= 10 * mu, L2, -np.inf)))
        # along the diagonal neighbourhood: for x large, sup_y sqrt(y) p1(x, y)
        diag = []
        for x in [1e2, 1e3, 1e4, 1e5, 1e6, 1e8]:
            if x < 4 * mu:
                continue
            yy = np.linspace(max(1e-6, x - 12 * np.sqrt(4 * x) - 4 * mu), x + 12 * np.sqrt(4 * x), 20001)
            diag.append((x, np.exp(np.nanmax(logp1(mu, x, yy) + 0.5 * np.log(yy)))))
        print(f"mu={mu:8g}: sqrt(mu) sup p1 = {v1:.6f}; on x>2(mu+1): {v1b:.6f}")
        print(f"   sup sqrt(y) p1: global grid {v2:.6f} at (x,y)=({X2.flat[i]:.3g},{Y2.flat[i]:.3g});"
              f" y<=1e4: {v2a:.6f}; y<=10mu: {v2b:.6f}")
        print("   x -> sup_y sqrt(y) p1(x,y): " + ", ".join(f"{x:.0e}: {v:.6f}" for x, v in diag))
    # spot check with mpmath at mu = 12.5 on the diagonal
    for x in [1e3, 1e5]:
        best = max(float(mp.e ** (logp1_mp(12.5, x, y) + mp.log(y) / 2)) for y in np.linspace(x - 30, x + 10, 81))
        print(f"  mpmath, mu=12.5, x={x:g}: max_y sqrt(y) p1 = {best:.6f}")


if __name__ == "__main__":
    main()
