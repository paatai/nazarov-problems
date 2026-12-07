"""Numerical sanity checks of explicit formulas and constants in the paper (not proofs).

Each check prints PASS or FAIL together with the worst margin found.  Run single-threaded:
    OMP_NUM_THREADS=1 python3 check_numbers.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

rng = np.random.default_rng(0)
results = []


def report(name, ok, detail=""):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


# Constants in Proposition C(c).
v = np.log(1 - np.exp(-2))
report("log(1-e^-2) > -0.1455", v > -0.1455, f"(value {v:.6f})")
report("1-e^-2 >= 0.85", 1 - np.exp(-2) >= 0.85, f"(value {1 - np.exp(-2):.6f})")


# Proposition C, computed in logarithms from (6.1).
def log_cap_level(t_over_m, a2, beta):
    # log cap A_t = -t/m + log beta - log(1 - e^{-2t/m} a^2)
    return -t_over_m + np.log(beta) - np.log1p(-np.exp(-2 * t_over_m) * a2)


worst = {"a_up": np.inf, "a_low": np.inf, "b": np.inf, "c_lam": np.inf, "c_q": np.inf, "beta": np.inf}
for m in np.geomspace(1e-7, 0.99, 60):
    a = (1 - m) / (1 + m)
    a2 = a * a
    beta = 1 - a2
    worst["beta"] = min(worst["beta"], abs(beta - 4 * m / (1 + m) ** 2) / m, beta - m, 4 * m - beta)
    ell = np.log(1 / beta)
    for delta in np.geomspace(1e-3, 1e2, 50):
        L = delta / m
        if L > 1e6:
            continue
        lcapE = log_cap_level(L, a2, beta)
        Lam = -lcapE
        for c in np.linspace(0.05, 0.95, 10):
            lcapAc = log_cap_level(c * L, a2, beta)
            for gam in [c, (c + 1) / 2, 1.0]:
                lhs = lcapAc - gam * lcapE
                rhs = (gam - c) * L + (1 - gam) * np.log(4 * m) - np.log1p(-np.exp(-2 * c * L))
                worst["a_up"] = min(worst["a_up"], rhs - lhs)
            lr = lcapAc - c * lcapE
            worst["a_low"] = min(worst["a_low"], lr - ((1 - c) * np.log(beta) + c * np.log1p(-np.exp(-2 * L))))
            rb = (1 - c) * (np.log(4 * delta / Lam) + np.log1p((m / delta) * np.log((1 + m) ** 2 / (4 * m)))) - np.log1p(-np.exp(-2 * c * delta / m))
            worst["b"] = min(worst["b"], rb - lr)
            if L >= 1:
                worst["c_lam"] = min(worst["c_lam"], Lam - 0.85 * (L + ell), (L + ell) - Lam)
                q = lr - (1 - c) * (np.log(delta / Lam) + np.log1p(ell / L))
                worst["c_q"] = min(worst["c_q"], q - np.log(0.85), np.log(4 ** (1 - c) / (1 - np.exp(-2 * c))) - q)
report("Prop C: beta = 4m/(1+m)^2 in [m,4m]", worst["beta"] >= -1e-12, f"(min margin {worst['beta']:.2e})")
for k, name in [("a_up", "Prop C(a) upper bound"), ("a_low", "Prop C(a) lower bound"), ("b", "Prop C(b)"),
                ("c_lam", "Prop C(c) bounds for Lambda"), ("c_q", "Prop C(c) two-sided quotient")]:
    report(name, worst[k] >= -1e-9, f"(min log-margin {worst[k]:.3e})")

# The explicit example m = 0.01, delta = 0.1, c = 1/2 for Prop C(b) versus the exact ratio.
m, delta, c = 0.01, 0.1, 0.5
a = (1 - m) / (1 + m); a2 = a * a; beta = 1 - a2; L = delta / m
lcapE = log_cap_level(L, a2, beta); Lam = -lcapE
ratio = np.exp(log_cap_level(c * L, a2, beta) - c * lcapE)
bound = (4 * delta / Lam * (1 + (m / delta) * np.log((1 + m) ** 2 / (4 * m)))) ** (1 - c) / (1 - np.exp(-2 * c * L))
report("Prop C(b) at m=0.01, delta=0.1, c=1/2", ratio <= bound, f"(ratio {ratio:.4f} <= bound {bound:.4f})")

# Lemma 2.3: pseudo-hyperbolic discs.
ok_i, ok_ii = True, True
for _ in range(2000):
    a = rng.uniform(0, 0.999) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    rho = rng.uniform(0.001, 0.999)
    C = (1 - rho ** 2) * a / (1 - rho ** 2 * abs(a) ** 2)
    R = rho * (1 - abs(a) ** 2) / (1 - rho ** 2 * abs(a) ** 2)
    th = np.linspace(0, 2 * np.pi, 64)
    zeta = rho * np.exp(1j * th) * rng.uniform(0, 1, 64) ** 0.5
    zb = (rho * np.exp(1j * th) + a) / (1 + np.conj(a) * rho * np.exp(1j * th))
    z = (zeta + a) / (1 + np.conj(a) * zeta)
    ok_i &= np.max(np.abs(np.abs(zb - C) - R)) < 1e-9 and abs(C) + R < 1
    ok_ii &= np.all(np.abs(z - a) <= rho * (1 - abs(a) ** 2) / (1 - rho * abs(a)) + 1e-12)
report("Lemma 2.3(i) centre and radius", bool(ok_i))
report("Lemma 2.3(ii) |z-a| bound", bool(ok_ii))

# Lemma C0: U_nu(z) = -m log|1 - conj(a) z| on the disc, nu = m(q - P(a,.)) sigma.
N = 200000
th = (np.arange(N) + 0.5) * 2 * np.pi / N
zeta = np.exp(1j * th)
err = 0.0
for _ in range(20):
    m = rng.uniform(0.01, 1)
    a = rng.uniform(0, 0.9) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    q = (1 + abs(a)) / (1 - abs(a))
    f = m * (q - (1 - abs(a) ** 2) / np.abs(zeta - a) ** 2)
    err = max(err, -f.min() if f.min() < 0 else 0.0, abs(f.mean() - m * (q - 1)))
    for _ in range(5):
        z = rng.uniform(0, 0.9) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        U = np.mean(np.log(np.abs(z - zeta)) * f)
        err = max(err, abs(U + m * np.log(abs(1 - np.conj(a) * z))))
report("Lemma C0 (f >= 0, mass, potential)", err < 1e-6, f"(max error {err:.2e})")

# Lemma 6.1: Phi_b(zeta) >= (1-|b|)/(1+|b|) for |zeta| >= 1.
mn = np.inf
for _ in range(20000):
    b = rng.uniform(0, 0.999) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    zeta = rng.uniform(1, 5) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    mn = min(mn, ((zeta + b) / (zeta - b)).real - (1 - abs(b)) / (1 + abs(b)))
report("Lemma 6.1 lower bound for Phi_b", mn >= -1e-12, f"(min margin {mn:.2e})")

# Lemma 7.1: sup_zeta (log|zeta-a| - U_tau_t(zeta)) = log((1+a)/(1+t)).
mx = -np.inf
for _ in range(300):
    a = rng.uniform(0, 0.999); t = rng.uniform(0, a)
    target = np.log((1 + a) / (1 + t))
    r = np.concatenate([rng.uniform(0, 1, 400), 1 / rng.uniform(1e-3, 1, 400)])
    zeta = r * np.exp(1j * rng.uniform(0, 2 * np.pi, 800))
    U = np.where(np.abs(zeta) >= 1, np.log(np.abs(zeta - t)), np.log(np.abs(1 - t * zeta)))
    mx = max(mx, np.max(np.log(np.abs(zeta - a)) - U) - target)
    mx = max(mx, abs(np.log(np.abs(-1 - a)) - np.log(np.abs(-1 - t)) - target))
report("Lemma 7.1 supremum", mx <= 1e-12, f"(max excess {mx:.2e})")

# Lemma S and Remark 7.2(a) on the Mobius configuration.
ok = True
for m in np.geomspace(1e-6, 1, 200):
    a = (1 - m) / (1 + m)
    lhs = m * np.log(1 / (1 - a * a))
    ok &= lhs <= m * np.log(np.e / m) + 1e-15
    ok &= lhs >= m * np.log(np.e / m) - (1 + np.log(4)) * m - 1e-15
report("Lemma S(ii) and Remark 7.2(a) on the Mobius family", bool(ok))

# Corollary B1: |1 - conj(w) z| <= 3 eta and 1 - r^{2c} >= c eta / 2.
mn = np.inf
for _ in range(20000):
    eta = rng.uniform(1e-4, 1)
    a = (1 - eta) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    z = a + rng.uniform(0, eta / 2) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    w = a + rng.uniform(0, eta / 2) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    c = rng.uniform(0.01, 0.99)
    r = abs(a) + eta / 2
    mn = min(mn, 3 * eta - abs(1 - np.conj(w) * z), (1 - r ** (2 * c)) - c * eta / 2)
report("Corollary B1 inequalities", mn >= -1e-12, f"(min margin {mn:.2e})")

# Remark 6.3: E is contained in D(a, eta/2) and the ratio bound, for small eta.
ok = True
for c in [0.1, 0.5, 0.9]:
    for delta in [0.05, 1.0, 5.0]:
        for eta in np.geomspace(1e-4, 0.5, 40):
            a = 1 - eta; m = eta / (2 - eta); rho = np.exp(-delta / m)
            if rho > 0.2:
                continue
            ok &= abs(m * (1 + a) / (1 - a) - 1) < 1e-12
            ok &= 2 * eta * rho / (1 - rho) <= eta / 2
            ok &= rho * (1 - a * a) / (1 - rho * a) <= 2 * eta * rho / (1 - rho) + 1e-15
            ratio = (1 - a * a) ** (1 - c) * (1 - rho ** 2 * a * a) ** c / (1 - rho ** (2 * c) * a * a)
            ok &= ratio <= (2 * eta) ** (1 - c) / (1 - rho ** (2 * c)) + 1e-15
report("Remark 6.3 inclusion and ratio bound", bool(ok))

# Example 8.1.
ok = True
for eta in np.geomspace(1e-6, 0.49, 50):
    delta = np.log(4 / (3 * eta))
    for c in [0.1, 0.5, 0.9]:
        r = 2 * np.exp(-c * delta)
        ok &= delta > 0 and r < 2 and abs(r / 2 - (3 * eta / 4) ** c) < 1e-12
        ok &= abs((r / 2) / (eta / 2) ** c - 1.5 ** c) < 1e-9
report("Example 8.1 numbers", bool(ok))

# Proposition 3.4: the harmonic-polynomial construction, checked on a grid of the closed disc.
ok = True
for (R, delta, c) in [(0.5, 1.0, 0.5), (0.2, 0.3, 0.3)]:
    eps = R / 2; H = 2 * delta * R; etap = c * delta / 4
    Nterms = int(np.ceil(np.log(H / (eps * etap)) / np.log(1 + eps))) + 1
    k = np.arange(Nterms)
    coef = (1 + eps) ** (-k - 1.0)
    xs = np.linspace(-1, 1, 801)
    X, Y = np.meshgrid(xs, xs)
    Z = (X + 1j * Y)[np.abs(X + 1j * Y) <= 1]
    Z = np.concatenate([Z, np.exp(1j * np.linspace(0, 2 * np.pi, 4000))])
    g = H * (1 / (1 + eps - Z)).real
    qz = np.polyval(coef[::-1], Z)
    ok &= np.max(np.abs(H * qz.real - g)) <= etap
    h = -H * qz.real - etap
    inside = np.abs(Z) < 1
    E = inside & (h <= -delta)
    Ac = inside & (h <= -c * delta)
    small = np.abs(Z - (1 - R / 2)) <= R / 2
    ok &= np.all(E[small & inside])
    rad_E = delta * R / (delta - 2 * etap)
    ok &= np.all(np.abs(Z[E] - (1 + eps - rad_E)) <= rad_E + 1e-12) and rad_E <= 2 * R
    rad_A = delta * R / (c * delta - 2 * etap)
    ok &= np.all(np.abs(Z[Ac] - (1 + eps - rad_A)) <= rad_A + 1e-12) and rad_A <= 2 * R / c + 1e-12
    ok &= np.all(h[inside] < 0)
report("Proposition 3.4 construction (grid check)", bool(ok))

print("ALL PASS" if all(results) else "SOME CHECKS FAILED")
