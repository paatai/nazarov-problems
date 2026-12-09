"""Heuristic model of Section 9.1 at finite gamma, compared with the solver (I) peaks of Table 1. Evidence only.
Arrival times ~ N(T, s^2), s^2 = 8 T^2 / gamma, density g; arrival angles ~ N(0, V), V = (4/gamma) log ell^2,
ell^2 = 1 + T (gamma - 8) / 2; r1 = 2^(-1/2).
  ring : rho(r1, t)    ~ (2 pi r1)^-1 int_0^inf g(t-u) (pi u)^(-1/2) du = c_rad gamma^(1/4) T^(-1/2) at its maximum,
  point: rho(r1 e1, t) ~ int_0^inf g(t-u) (2 pi u)^-1 (1 + r1^2 V / (2u))^(-1/2) du
                       = pi^-1 int_0^inf g(t - w^2) (w^2 + a)^(-1/2) dw,   a = r1^2 V / 2   (u = w^2).
Usage: python3 model_check.py"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

R1 = 2.0 ** -0.5
PHI = lambda x: np.exp(-0.5 * x * x) / np.sqrt(2.0 * np.pi)


def F(tau):
    # F(tau) = int_0^inf phi(tau - v) v^(-1/2) dv = 2 int_0^inf phi(tau - w^2) dw
    hi = np.sqrt(max(tau, 0.0) + 12.0)
    return 2.0 * quad(lambda w: PHI(tau - w * w), 0.0, hi, limit=400, epsabs=0, epsrel=1e-13)[0]


def max_on(f, lo, hi, n=400):
    xs = np.linspace(lo, hi, n)
    vals = [f(x) for x in xs]
    i = int(np.argmax(vals))
    res = minimize_scalar(lambda x: -f(x), bounds=(xs[max(i - 1, 0)], xs[min(i + 1, n - 1)]), method="bounded",
                          options={"xatol": 1e-12})
    return -res.fun, res.x


def ring_model_max(g, T=1.0):
    s = np.sqrt(8.0 / g) * T

    def rho(t):
        tau = (t - T) / s
        return F(tau) / (2.0 * np.pi * R1 * np.sqrt(np.pi * s))

    return max_on(rho, T - 2 * s, T + 4 * s)[0]


def point_model_max(g, T=1.0):
    s = np.sqrt(8.0 / g) * T
    ell2 = 1.0 + T * (g - 8.0) / 2.0
    V = 4.0 / g * np.log(ell2)
    a = R1 ** 2 * V / 2.0

    def rho(t):
        hi2 = t - T + 12.0 * s
        if hi2 <= 0:
            return 0.0
        lo2 = max(t - T - 12.0 * s, 0.0)
        f = lambda w: PHI((t - w * w - T) / s) / s / np.sqrt(w * w + a)
        pts = [np.sqrt(max(t - T, 0.0))] if 0 < t - T else None
        return quad(f, np.sqrt(lo2), np.sqrt(hi2), points=pts, limit=800, epsabs=0, epsrel=1e-12)[0] / np.pi

    return max_on(rho, T - 2 * s, T + 4 * s)[0]


if __name__ == "__main__":
    mF, tauF = max_on(F, 0.0, 2.0)
    c_rad = mF / (2 ** 1.25 * np.pi ** 1.5)
    print(f"max F = {mF:.6f} at tau = {tauF:.5f};  c_rad = max F / (2^(5/4) pi^(3/2)) = {c_rad:.6f};  "
          f"1/(16 pi^(3/2)) = {1 / (16 * np.pi ** 1.5):.6f}")
    ring = {1e3: 0.5892, 1e4: 0.8842, 1e5: 1.4736, 1e6: 2.5364}          # Table 1, ring (I)
    point = {1e3: 2.770, 3e3: 5.152, 1e4: 10.225, 3e4: 19.14, 1e5: 38.02, 3e5: 70.98, 1e6: 140.3}  # point (I)
    print("ring data, T = 1:  gamma | model max | c_rad gamma^(1/4) | computed (I) | computed/model")
    for g, v in ring.items():
        m = ring_model_max(g)
        print(f"   {g:.0e} | {m:.5f} | {c_rad * g ** 0.25:.5f} | {v:.4f} | {v / m:.4f}")
    print("point data, T = 1: gamma | model max | computed (I) | computed/model | model/computed | "
          "computed / (gamma^(1/2) log gamma / (16 pi^(3/2)))")
    for g, v in point.items():
        m = point_model_max(g)
        asym = np.sqrt(g) * np.log(g) / (16 * np.pi ** 1.5)
        print(f"   {g:.0e} | {m:.4f} | {v:.4f} | {v / m:.4f} | {m / v:.4f} | {v / asym:.4f}")
    print("point data, gamma = 1e5: T | model max * T / gamma^(1/2) | computed (I) * T / gamma^(1/2)")
    for T, v in [(1.0, 38.02), (4.0, 12.05), (16.0, 3.762)]:
        m = point_model_max(1e5, T)
        print(f"   {T:g} | {m * T / np.sqrt(1e5):.4f} | {v * T / np.sqrt(1e5):.4f}")
