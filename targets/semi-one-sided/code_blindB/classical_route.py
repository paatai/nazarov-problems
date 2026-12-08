"""Constant of the classical route (Proposition 7 / Corollary 8 of blind_reconstruction_B.md).

K_1(s) = (2 pi)^{-1} int_0^{2pi} |sin t| / (pi |s - e^{it}|^2) dt = (pi^2 s)^{-1} log|(1+s)/(1-s)|
is the circle average of the half-plane Poisson kernel. We
  (1) check the closed form against direct quadrature and check int K_1 = 1;
  (2) compute T(eps) = int_0^eps K_1^* (largest K_1-mass of a set of measure eps) with the
      antiderivative int_0^x K_1 = pi^{-2} Re[Li_2(x) - Li_2(-x)];
  (3) compute C_cl = min_kappa 4 kappa / (1/2 - T(1/kappa)).
Single-threaded (mpmath + scipy).
"""
import numpy as np
import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

PI = np.pi


def K1(s):
    s = abs(s)
    if s == 0:
        return 2 / PI ** 2
    return np.log(abs((1 + s) / (1 - s))) / (PI ** 2 * s)


def K1_direct(s):
    f = lambda t: abs(np.sin(t)) / (PI * ((s - np.cos(t)) ** 2 + np.sin(t) ** 2))
    val, _ = quad(f, 0, 2 * PI, limit=400, points=[0.0, PI, 2 * PI] if abs(abs(s) - 1) > 1e-9 else None)
    return val / (2 * PI)


def primitive(x):
    """int_0^x K_1 for x >= 0."""
    x = mp.mpf(x)
    return float(mp.re(mp.polylog(2, x) - mp.polylog(2, -x)) / mp.pi ** 2)


def level_set(y):
    """Return (measure, mass) of {K_1 > y} (both sides of 0)."""
    if y > 2 / PI ** 2:
        s1 = brentq(lambda s: K1(s) - y, 1e-12, 1 - 1e-15)
        s2 = brentq(lambda s: K1(s) - y, 1 + 1e-15, 1e8)
        return 2 * (s2 - s1), 2 * (primitive(s2) - primitive(s1))
    s2 = brentq(lambda s: K1(s) - y, 1 + 1e-15, 1e12)
    return 2 * s2, 2 * primitive(s2)


def T(eps):
    """int_0^eps K_1^* : find level y with |{K_1 > y}| = eps."""
    g = lambda ly: level_set(np.exp(ly))[0] - eps
    lo, hi = np.log(1e-8), np.log(3.0)
    ly = brentq(g, lo, hi, xtol=1e-13)
    return level_set(np.exp(ly))[1]


if __name__ == "__main__":
    print("(1) closed form vs quadrature:")
    for s in [0.0, 0.3, 0.9, 0.999, 1.001, 1.5, 3.0, 10.0]:
        print(f"  s={s:7.3f}  K1={K1(s):.10f}  direct={K1_direct(s):.10f}")
    tot = 2 * float(mp.limit(lambda x: mp.re(mp.polylog(2, x) - mp.polylog(2, -x)), mp.inf) / mp.pi ** 2) \
        if False else 2 * primitive(1e12)
    print(f"  int_R K_1 = {tot:.8f} (limit 1; truncation at 1e12)")
    print("(2) T(eps) = int_0^eps K_1^*:")
    for eps in [0.01, 0.1, 0.25, 0.5, 1.0, 2.0]:
        print(f"  eps={eps:5.2f}  T={T(eps):.6f}")
    print("(3) C_cl(kappa) = 4 kappa / (1/2 - T(1/kappa)):")
    for kappa in [0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0]:
        den = 0.5 - T(1 / kappa)
        print(f"  kappa={kappa:4.2f}  1/2-T={den:.5f}  C={4 * kappa / den if den > 0 else float('inf'):.4f}")
    res = minimize_scalar(lambda k: 4 * k / (0.5 - T(1 / k)), bounds=(0.6, 3.0), method="bounded",
                          options={"xatol": 1e-6})
    print(f"  minimum: kappa*={res.x:.5f}  C_cl={res.fun:.5f}")


def K1_L2_squared():
    """||K_1||_2^2 = (2/pi^4) [ int_0^1 s^{-2} log^2((1+s)/(1-s)) ds + int_0^1 log^2((1+u)/(1-u)) du ]."""
    f1 = lambda s: (mp.log((1 + s) / (1 - s)) / s) ** 2
    f2 = lambda u: mp.log((1 + u) / (1 - u)) ** 2
    I1 = mp.quad(f1, [0, 0.5, 0.9, 0.99, 1])
    I2 = mp.quad(f2, [0, 0.5, 0.9, 0.99, 1])
    return float(2 * (I1 + I2) / mp.pi ** 4), float(I1), float(I2)


if __name__ == "__main__":
    s2, I1, I2 = K1_L2_squared()
    print(f"(4) ||K_1||_2^2 = {s2:.6f}  (I1={I1:.6f}, I2={I2:.6f}, pi^2/3={float(mp.pi**2/3):.6f})")
    # Hoelder: int_Sigma' K_1 <= ||K_1||_2 |Sigma'|^{1/2} <= ||K_1||_2 kappa^{-1/2}; choose kappa = 16 ||K_1||_2^2
    kap = 16 * s2
    print(f"    crude rigorous choice kappa = 16||K_1||^2 = {kap:.4f}: omega-bar >= 1/4, threshold C > 16 kappa = {16*kap:.3f}")
