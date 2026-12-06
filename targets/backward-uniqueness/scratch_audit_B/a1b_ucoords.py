"""Numeric confirmation (mpmath, 40 digits) of formula (3.2): U x(t) = b0 e^{-tau} T_l Psi, U g(t) = b0 e^{-tau} T_l Gamma,
with the explicit psi = cos^2(pi w/2) and random (t,u)."""
import mpmath as mp
import random

mp.mp.dps = 40
random.seed(1)


def psi(w):
    return mp.cos(mp.pi * w / 2)**2 if abs(w) <= 1 else mp.mpf(0)


def dpsi(w):
    return -(mp.pi / 2) * mp.sin(mp.pi * w) if abs(w) <= 1 else mp.mpf(0)


worst = 0
for trial in range(2000):
    gam = mp.mpf(random.choice([1, 0.5, 0.25, 0.1]))
    d = gam / 16
    mu = d**2
    lam0 = mp.e**-1
    tp = lam0 / mu
    b0 = mp.mpf(0.3) / mp.sqrt(d)
    t = tp * mp.mpf(random.random()) * mp.mpf(0.999)
    lam = lam0 * (1 - t / tp)
    ell = mp.log(lam)
    # pick u inside or near the support
    uu = ell + d * mp.mpf(random.uniform(-1.3, 1.3))
    sv = mp.e**uu
    W = mp.log(sv / lam) / d
    E = (1 - t / tp)**(1 / mu)
    x = b0 * sv**-0.5 * E * psi(W)
    g = b0 * sv**-0.5 * E * ((1 - sv / lam) * psi(W) + d * (sv / lam) * dpsi(W))
    Ux = mp.e**(uu / 2) * x
    Ug = mp.e**(uu / 2) * g
    tau = -mp.log(1 - t / tp) / mu
    vv = uu - ell
    Psi = psi(vv / d)
    dPsi = dpsi(vv / d) / d
    Gam = (1 - mp.e**vv) * Psi + mu * mp.e**vv * dPsi
    sc = b0 * mp.e**-tau
    err = max(abs(Ux - sc * Psi), abs(Ug - sc * Gam)) / (sc + mp.mpf(10)**-300)
    worst = max(worst, err)
    # also check ell(tau) = -1 - mu tau
    worst = max(worst, abs(ell - (-1 - mu * tau)))
print("max relative discrepancy in (3.2) and ell(tau) over 2000 random points:", mp.nstr(worst, 5))
