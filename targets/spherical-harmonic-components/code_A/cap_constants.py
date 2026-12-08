"""Constants of the two-scale cap construction (constructor_A.md, Theorem 4).

S(theta) = int_theta^{pi/6} sqrt(1/(4 sin^2 u) - 1) du   (decay exponent of Y_{2m,m} per unit n)
theta1 : S(theta1) = log 2                                 (cap boundary)
c0(mu) = (2 mu/pi) int_{arcsin mu}^{theta1} sqrt(1 - mu^2/sin^2 t) dt   (two caps, mu = m'/n)
Also checks log(1/sin t) - S(t) >= log 2 on (0, pi/6] (E is 2^{-n}-dominated by Y in the forbidden zone).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

def S(th):
    f = lambda u: np.sqrt(max(1.0 / (4 * np.sin(u) ** 2) - 1.0, 0.0))
    return quad(f, th, np.pi / 6, limit=200)[0]

theta1 = brentq(lambda t: S(t) - np.log(2), 1e-6, np.pi / 6 - 1e-9, xtol=1e-14)

def c0(mu):
    a = np.arcsin(mu)
    if a >= theta1:
        return 0.0
    f = lambda t: np.sqrt(max(1 - mu ** 2 / np.sin(t) ** 2, 0.0))
    return 2 * mu / np.pi * quad(f, a, theta1, limit=200)[0]

if __name__ == "__main__":
    print(f"theta1 = {theta1:.6f}  (sin theta1 = {np.sin(theta1):.6f}); cap area fraction (2 caps) = {1-np.cos(theta1):.6f}")
    ts = np.linspace(1e-4, np.pi / 6, 2000)
    print("min_t [log(1/sin t) - S(t)] =", min(np.log(1 / np.sin(t)) - S(t) for t in ts), "(should be >= log 2 = 0.693147)")
    r = minimize_scalar(lambda mu: -c0(mu), bounds=(1e-3, np.sin(theta1) - 1e-6), method="bounded")
    print(f"sup_mu c0 = {-r.fun:.6f} at mu = {r.x:.5f}")
    print(" k   mu=1/(4k)   c0(mu)     n-condition")
    for k in range(2, 11):
        mu = 1 / (4 * k)
        print(f"{k:2d}   {mu:.5f}    {c0(mu):.6f}   n = 0 mod {4*k}")
