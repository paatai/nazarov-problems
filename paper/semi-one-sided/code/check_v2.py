"""Numerical checks of the constants and identities added in version 2 (Section 9 of main.tex).

Single-threaded, standard library only. Run:  python3 check_v2.py
Each line prints the checked statement, the computed value(s) and PASS/FAIL.
These checks are evidence for the hand proofs, not proofs.
"""

import cmath
import math
import random

E = math.e
PI = math.pi
results = []


def check(label, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label}  {detail}")


def annihilating_measure(N, ms, ell):
    """The measure of Lemma 9.1 as a dict atom -> coefficient."""
    n = len(ms)
    mu = {0.0: 1.0 + 0j}
    for m in ms:
        k = N - m
        eps = min(1 / (2 * m), ell / (2 * n))
        new = {}
        for t, c in mu.items():
            new[t] = new.get(t, 0) + 0.5 * c
            t2 = t + eps
            new[t2] = new.get(t2, 0) - 0.5 * cmath.exp(-2j * PI * k * eps) * c
        mu = new
    return mu


def mu_hat(mu, k):
    return sum(c * cmath.exp(2j * PI * k * t) for t, c in mu.items())


def simpson(f, a, b, n=20000):
    if n % 2:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3


def K(s):
    if s == 0:
        return 2 / PI ** 2
    return math.log(abs((1 + s) / (1 - s))) / (PI ** 2 * s)


def main():
    rng = random.Random(20261208)

    # Lemma 9.1.
    worst_ratio = math.inf
    ok_atoms = ok_norm = ok_zero = True
    cases = 0
    for ell in (1.0, 0.5, 0.25, 0.1):
        for n in range(1, 9):
            pools = [list(range(1, n + 1)), list(range(1, 4 * n + 1)), list(range(1, 200))]
            for pool in pools:
                for _ in range(15):
                    ms = rng.sample(pool, n)
                    N = rng.randint(0, 500)
                    mu = annihilating_measure(N, ms, ell)
                    cases += 1
                    if len(mu) > 2 ** n or min(mu) < -1e-15 or max(mu) > ell / 2 + 1e-12:
                        ok_atoms = False
                    if sum(abs(c) for c in mu.values()) > 1 + 1e-12:
                        ok_norm = False
                    if max(abs(mu_hat(mu, N - m)) for m in ms) > 1e-10:
                        ok_zero = False
                    worst_ratio = min(worst_ratio, abs(mu_hat(mu, N)) / (ell / E) ** n)
    check(f"Lemma 9.1: at most 2^n atoms, all in [0, l/2] ({cases} random cases)", ok_atoms)
    check("Lemma 9.1: ||mu|| <= 1", ok_norm)
    check("Lemma 9.1: mu^(k_j) = 0", ok_zero)
    check("Lemma 9.1: |mu^(N)| >= (l/e)^n", worst_ratio >= 1 - 1e-9, f"min |mu^(N)|/(l/e)^n = {worst_ratio:.4f}")

    # T_mu multiplies the k-th Taylor coefficient by mu^(k).
    coeffs = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(40)]
    mu = annihilating_measure(30, [1, 3, 7, 12], 0.5)
    err = 0.0
    for _ in range(20):
        z = cmath.rect(rng.random(), 2 * PI * rng.random())
        lhs = sum(c * sum(a * (cmath.exp(2j * PI * t) * z) ** k for k, a in enumerate(coeffs)) for t, c in mu.items())
        rhs = sum(mu_hat(mu, k) * a * z ** k for k, a in enumerate(coeffs))
        err = max(err, abs(lhs - rhs))
    check("Section 9.1: (T_mu h)^(k) = mu^(k) h^(k)", err < 1e-9, f"max error {err:.2e}")

    # Proof of Theorem E(i): the entropy bound used with nu = l/2.
    worst = max(nu * math.log(1 / nu) + (1 - nu) * math.log(1 / (1 - nu)) for nu in (i / 1000 for i in range(1, 1000)))
    check("Theorem E(i): nu log(1/nu) + (1-nu) log(1/(1-nu)) <= log 2", worst <= math.log(2) + 1e-12, f"max {worst:.6f}")

    # Proof of Theorem E(ii): residue classes.
    err = 0.0
    for M in (2, 3, 5):
        for r in range(M):
            for _ in range(5):
                z = cmath.rect(1.0, 2 * PI * rng.random())
                h = lambda w: sum(a * w ** k for k, a in enumerate(coeffs))
                hs = lambda w: sum(coeffs[r + k * M] * w ** k for k in range((len(coeffs) - r + M - 1) // M))
                lhs = z ** r * hs(z ** M)
                rhs = sum(cmath.exp(-2j * PI * j * r / M) * h(cmath.exp(2j * PI * j / M) * z) for j in range(M)) / M
                err = max(err, abs(lhs - rhs))
    check("Theorem E(ii): z^r h#(z^M) = M^{-1} sum_zeta zeta^{-r} h(zeta z)", err < 1e-9, f"max error {err:.2e}")
    ok = True
    for M in (1, 2, 3, 7):
        for alpha in (0.0, 0.13, 0.5):
            for i in range(2000):
                s = (i + 0.5) / 2000
                a = math.cos(2 * PI * (M * s - alpha)) > 0
                w = cmath.exp(2j * PI * M * s)
                b = (cmath.exp(-2j * PI * alpha) * w).real > 0
                ok = ok and (a == b)
    check("Theorem E(ii): A_{M,alpha} is the preimage of A_{1,alpha} under z -> z^M (grid)", ok)

    # Theorems E, F: comparison with the constants of the first proofs.
    check("Theorem E(ii) implies the bound sqrt2 51200^n rho^{1/32}: 2e < 51200", 2 * E < 51200)
    ok = all(E * m <= 100 * 8 ** (m * m) and 1 / (2 * m) >= 1 / (8 * m) for m in range(1, 50))
    check("Theorem E(i), l = 1/m: e/l <= 100 8^{m^2} and l/2 >= 1/(8m), 1 <= m < 50", ok)
    cF = 128 * math.log(2 * E)
    check("Theorem F, q = 1: 128 log(2e) < 216.8", cF < 216.8, f"{cF:.4f}")
    check("Theorem F, q = 1: 128 log(2e) < 1024 log 51200", cF < 1024 * math.log(51200), f"{1024 * math.log(51200):.1f}")
    ok = all(128 * q * math.log(2 * E * q) < 6144 * q * q * (math.log(100) + 576 * q ** 4 * math.log(8)) for q in range(1, 30))
    check("Theorem F: 128 q log(2eq) < 6144 q^2 log(100 8^{576 q^4}), 1 <= q < 30", ok)
    for q in (2, 3, 5):
        print(f"      Theorem F threshold 128 q log(2eq) for q = {q}: {128 * q * math.log(2 * E * q):.2f}")

    # Remark 9.3.
    cC = 96 * 2 * math.log(2) + 384 * math.log(192 / 0.5)
    check("Remark 9.3: Theorem C with kappa = 2, eta = 1/2 gives 192 log 2 + 384 log 384",
          abs(cC - (192 * math.log(2) + 384 * math.log(384))) < 1e-9, f"{cC:.2f}")

    # Remark 9.4 with the constants of Egidi and Veselic.
    kap = 2 * math.log2(72)
    print(f"      Remark 9.4: kappa = 2 log2 72 = {kap:.4f}, 24 pi (1 + kappa) = {24 * PI * (1 + kap):.1f}")

    # Proposition 9.5.
    avg_sin = simpson(lambda t: abs(math.sin(t)), 0, 2 * PI) / (2 * PI)
    check("Prop 9.5: (1/2pi) int |sin t| dt = 2/pi", abs(avg_sin - 2 / PI) < 1e-8, f"{avg_sin:.10f}")
    n = 400000
    avg_log = sum(math.log(abs(math.sin(2 * PI * (i + 0.5) / n))) for i in range(n)) / n
    check("Prop 9.5: (1/2pi) int log|sin t| dt = -log 2", abs(avg_log + math.log(2)) < 1e-4, f"{avg_log:.6f}")
    err = 0.0
    for s in (0.05, 0.3, 0.7, 0.95, 1.2, 2.0, 5.0, 30.0):
        k1 = simpson(lambda t: abs(math.sin(t)) / (PI * abs(s - cmath.exp(1j * t)) ** 2), 0, 2 * PI) / (2 * PI)
        k2 = simpson(lambda u: 1 / (1 + s * s - 2 * s * u), -1, 1) / PI ** 2
        err = max(err, abs(k1 - K(s)), abs(k2 - K(s)))
    check("Prop 9.5: the two integral formulas for K agree with the closed form", err < 1e-6, f"max error {err:.2e}")
    half = simpson(lambda x: 2 * x / math.sinh(2 * x) if x > 0 else 1.0, 0, 40) * 2 / PI ** 2
    check("Prop 9.5: int_0^1 K = int_1^infty K = 1/4, so int_R K = 1", abs(half - 0.25) < 1e-8, f"{half:.10f}")
    i1 = simpson(lambda x: x * x / math.sinh(x) ** 2 if x > 0 else 1.0, 0, 60)
    i2 = simpson(lambda x: x * x / math.cosh(x) ** 2, 0, 60)
    check("Prop 9.5: int_0^infty x^2/sinh^2 = pi^2/6", abs(i1 - PI ** 2 / 6) < 1e-8, f"{i1:.10f}")
    check("Prop 9.5: int_0^infty x^2/cosh^2 = pi^2/12", abs(i2 - PI ** 2 / 12) < 1e-8, f"{i2:.10f}")
    nk = 2 / PI ** 4 * (4 * i1 + 4 * i2)
    check("Prop 9.5: ||K||_2^2 = 2/pi^2", abs(nk - 2 / PI ** 2) < 1e-8, f"{nk:.10f}")
    direct = 2 * (simpson(lambda x: K(math.tanh(x)) ** 2 / math.cosh(x) ** 2, 0, 15)
                  + simpson(lambda x: K(1 / math.tanh(x)) ** 2 / math.sinh(x) ** 2, 1e-9, 15))
    check("Prop 9.5: ||K||_2^2 by direct quadrature", abs(direct - 2 / PI ** 2) < 1e-6, f"{direct:.8f}")
    lam, R = 0.3, 2.0
    for S in ((-1.5, -0.5), (-8.0, -4.0)):

        def w(xi):
            y = abs(xi.imag)
            return (math.atan((S[1] - xi.real) / y) - math.atan((S[0] - xi.real) / y)) / PI

        wbar = simpson(lambda t: w(complex(lam + R * math.cos(t), R * math.sin(t))) if abs(math.sin(t)) > 1e-12 else 0.0,
                       0, 2 * PI, 200000) / (2 * PI)
        rhs = simpson(lambda s: K((s - lam) / R) / R, S[0], S[1])
        check(f"Prop 9.5: Fubini identity for w-bar (S = [{S[0]},{S[1]}], lambda = 0.3, R = 2)", abs(wbar - rhs) < 1e-5,
              f"{wbar:.7f} vs {rhs:.7f}")
    b = 1.0
    Rk = 32 * b / PI ** 2
    check("Prop 9.5: (1/pi)(2b/R)^{1/2} = 1/4 for R = 32b/pi^2", abs(math.sqrt(2 * b / Rk) / PI - 0.25) < 1e-12)
    check("Prop 9.5: threshold 512/pi^2 < 51.9", 512 / PI ** 2 < 51.9, f"{512 / PI ** 2:.4f}")

    # Section 9.4: the half-circle weight.
    ok1 = all(abs(((1 + cmath.exp(1j * t)) ** 2).real - 2 * math.cos(t) * (1 + math.cos(t))) < 1e-12
              for t in (2 * PI * i / 997 for i in range(997)))
    check("Section 9.4: Re(1+e^{it})^2 = 2 cos t (1 + cos t)", ok1)
    mn = min(((1 + cmath.rect(r / 200, 2 * PI * j / 720)) ** 2).real for r in range(101) for j in range(720))
    check("Section 9.4: min of Re(1+w)^2 over |w| <= 1/2 is 1/4 (grid)", abs(mn - 0.25) < 1e-9, f"{mn:.10f}")

    print(f"\n{sum(results)} of {len(results)} checks passed.")


if __name__ == "__main__":
    main()
