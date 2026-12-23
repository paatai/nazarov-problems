"""Numerical evidence for P1 (not used in any proof).

(a) Lemma 1: growth bound for solutions of -psi'' - V psi = E psi with random complex step potentials |V| <= p, random complex E.
(b) Optimality example of Section 3.1 (n = 2): residual of the equation and the weighted sup.
(c) Two-sided decaying solutions g'' + (V - mu) g = 0 for complex step potentials |V| <= p (all complex mu):
    the best two-sided decay rate found is compared with sqrt(2p).
"""
import cmath
import math

import numpy as np

rng = np.random.default_rng(12345)


def step(y, q, h):
    """Propagate (psi, psi') over length h for psi'' = -q psi, q complex constant."""
    w = cmath.sqrt(q)
    c = cmath.cos(w * h)
    s = h if abs(w * h) < 1e-12 else cmath.sin(w * h) / w
    return np.array([c * y[0] + s * y[1], -q * s * y[0] + c * y[1]])


def check_growth(trials=4000):
    worst = 0.0
    for _ in range(trials):
        p = 10 ** rng.uniform(-1, 1)
        E = complex(rng.normal(0, 3 * p), rng.normal(0, 3 * p))
        tau = abs(cmath.sqrt(E).imag)
        nu = math.sqrt(p + tau * tau)
        y = np.array([complex(*rng.normal(size=2)), complex(*rng.normal(size=2))])
        a, b = abs(y[0]), abs(y[1])
        s = 0.0
        for _ in range(40):
            h = rng.exponential(0.3 / math.sqrt(p))
            v = p * math.sqrt(rng.uniform()) * cmath.exp(2j * math.pi * rng.uniform()) if rng.uniform() < 0.5 else -p
            y = step(y, v + E, h)
            s += h
            bound = a * math.cosh(nu * s) + b * math.sinh(nu * s) / nu
            worst = max(worst, abs(y[0]) / bound)
    return worst


def check_optimality(p=1.0, kappa=1.3):
    assert kappa < math.sqrt(2 * p)
    mu = kappa**2 - p
    th = math.sqrt(2 * p - kappa**2)
    a = math.atan(kappa / th) / th
    g = lambda s: np.where(np.abs(s) <= a, np.cos(th * s), math.cos(th * a) * np.exp(-kappa * (np.abs(s) - a)))
    V1 = lambda s: np.where(np.abs(s) <= a, p, -p)
    h = lambda y: np.exp(-np.sqrt(1 + y * y))
    jy = lambda y: np.sqrt(1 + y * y)
    lap_h_over_h = lambda y: (y / jy(y)) ** 2 - 1 / jy(y) ** 3
    V2 = lambda y: -mu - lap_h_over_h(y)
    d = 1e-3
    X, Y = np.meshgrid(np.linspace(-8, 8, 1601) + 1e-4, np.linspace(-8, 8, 401))
    ok = np.abs(np.abs(X) - a) > 3 * d
    u = lambda x, y: g(x) * h(y)
    lap = (u(X + d, Y) + u(X - d, Y) + u(X, Y + d) + u(X, Y - d) - 4 * u(X, Y)) / d**2
    res = np.abs(lap + (V1(X) + V2(Y)) * u(X, Y)) / u(X, Y)
    jump = abs((g(a + 1e-7) - g(a)) - (g(a) - g(a - 1e-7))) / 1e-7
    weighted = u(X, Y) * np.exp(kappa * np.abs(X) + np.abs(Y))
    return res[ok].max(), jump, weighted.max(), float(np.abs(V2(Y)).max())


def wronskian_mu(mu, vals, lens, vL, vR):
    """Zero iff g'' + (V - mu) g = 0 has a solution decaying at both ends (V = vL, steps, vR)."""
    kL, kR = cmath.sqrt(mu - vL), cmath.sqrt(mu - vR)
    y = np.array([1.0 + 0j, kL])
    for v, l in zip(vals, lens):
        y = step(y, v - mu, l)
    return (y[1] + kR * y[0]) / (abs(y[0]) + abs(y[1]) + 1e-300), min(kL.real, kR.real)


def search_complex_wells(p=1.0, trials=6000):
    best, arg = 0.0, None
    for t in range(trials):
        m = rng.integers(1, 5)
        disc = lambda: p * cmath.exp(2j * math.pi * rng.uniform()) * (1.0 if rng.uniform() < 0.7 else math.sqrt(rng.uniform()))
        vals = [disc() for _ in range(m)]
        lens = [rng.exponential(2.0) for _ in range(m)]
        vL, vR = disc(), disc()
        if t % 3 == 0:  # close to the extremal configuration
            vals = [p * cmath.exp(1j * rng.normal(0, 0.3)) for _ in range(m)]
            vL = -p * cmath.exp(1j * rng.normal(0, 0.3))
            vR = -p * cmath.exp(1j * rng.normal(0, 0.3))
            lens = [rng.exponential(6.0) for _ in range(m)]
        mu = complex(rng.uniform(-p, 1.2 * p), rng.normal(0, 0.5 * p))
        mu2 = mu + 1e-3 * (1 + 1j)
        f1, f2 = wronskian_mu(mu, vals, lens, vL, vR)[0], wronskian_mu(mu2, vals, lens, vL, vR)[0]
        for _ in range(60):
            if abs(f2 - f1) < 1e-300:
                break
            mu3 = mu2 - f2 * (mu2 - mu) / (f2 - f1)
            if not (abs(mu3) < 50):
                break
            mu, f1 = mu2, f2
            mu2 = mu3
            f2 = wronskian_mu(mu2, vals, lens, vL, vR)[0]
            if abs(f2) < 1e-13:
                break
        if abs(f2) < 1e-10:
            rate = wronskian_mu(mu2, vals, lens, vL, vR)[1]
            if rate > best:
                best, arg = rate, (mu2, vL, vR, vals, lens)
    return best, arg


if __name__ == "__main__":
    print("(a) sup |psi| / bound of Lemma 1 (must be <= 1):", check_growth())
    for kap in (0.4, 1.0, 1.3, 1.41):
        r, j, w, v2 = check_optimality(1.0, kap)
        print(f"(b) p=1 kappa={kap}: rel. residual {r:.2e}, jump of g' {j:.1e}, sup u*exp(kappa|x1|+|x'|) {w:.3f}, sup|V2| {v2:.3f}")
    b, arg = search_complex_wells()
    print(f"(c) best two-sided rate over complex wells, p=1: {b:.5f}  vs sqrt(2p) = {math.sqrt(2):.5f}")
    print("    at mu =", arg[0], " vL =", arg[1], " vR =", arg[2])
