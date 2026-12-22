# Curated by Paata Ivanisvili
# Sanity checks for constructor_A.md (evidence only; the proofs do not use this file).
# 1. second-difference inequality (2.1), (2.2) for g(x) = phi(|x|), real and complex.
# 2. Lemma A: random coefficient vectors V and random f with the property (D) on S.
# 3. the bound for rho^{2T(j)} in Section 2.5.
import cmath
import math
import random

random.seed(1)


def make_phi(c):
    kappa = c * c / 8
    rho = 2 + 2 / kappa

    def phi(r):
        if r <= 2:
            return -r * r / 2
        if r >= rho:
            return -rho
        s = r - 2
        return -2 - 2 * s + kappa * s * s / 2

    return phi, kappa, rho


def check_second_differences(c, trials=100000):
    phi, kappa, rho = make_phi(c)
    assert abs(phi(rho * (1 - 1e-12)) + rho) < 1e-6
    worst = -1e9
    for _ in range(trials):
        scale = 10 ** random.uniform(-2, math.log10(3 * rho))
        x = random.uniform(0, 1.2 * rho) * cmath.exp(1j * random.uniform(0, 2 * math.pi))
        y = scale * cmath.exp(1j * random.uniform(0, 2 * math.pi))
        if random.random() < 0.5:
            x, y = complex(x.real), complex(y.real)
        lhs = phi(abs(x + y)) + phi(abs(x - y)) - 2 * phi(abs(x))
        worst = max(worst, (lhs - kappa * abs(y) ** 2) / max(1.0, abs(y) ** 2))
        if abs(x) <= 1 and abs(y) <= 1:
            assert abs(lhs + abs(y) ** 2) < 1e-9
    return worst


def check_lemma_a(c, trials=3000):
    phi, kappa, rho = make_phi(c)
    worst = -1e9
    for _ in range(trials):
        m = random.randint(2, 40)
        alpha = [10 ** random.uniform(-2, 0) for _ in range(m)]
        k = random.randint(1, m)
        S = random.sample(range(m), k)
        inS = set(S)
        V = [random.uniform(-1, 1) * alpha[j] * (0.999 if j in inS else rho * 1.2) for j in range(m)]
        mass = sum(alpha[j] ** 2 for j in S)
        # f with |f|_2 = 1 and sum_S alpha_j |f_j| = c' mass^{1/2}, c' >= c, otherwise as harmful as possible
        g_in = [random.random() ** random.choice([1, 8]) * alpha[j] if j in inS else 0.0 for j in range(m)]
        n_in = math.sqrt(sum(t * t for t in g_in))
        g_out = [0.0 if j in inS else -V[j] * random.choice([0, 1]) + 1e-9 for j in range(m)]
        n_out = math.sqrt(sum(t * t for t in g_out)) or 1.0
        w = random.uniform(c, 1)
        f = [w * a / n_in * random.choice([-1, 1]) + math.sqrt(1 - w * w) * b / n_out for a, b in zip(g_in, g_out)]
        if sum(alpha[j] * abs(f[j]) for j in S) < c * math.sqrt(mass):
            continue
        y = [c / 2 * math.sqrt(mass) * t for t in f]

        def Psi(W):
            return sum(alpha[j] ** 2 * phi(abs(W[j]) / alpha[j]) for j in range(m))

        best = min(Psi([p + q for p, q in zip(V, y)]), Psi([p - q for p, q in zip(V, y)]))
        worst = max(worst, (best - Psi(V)) / mass + c ** 4 / 64)
    return worst


def check_T(c):
    rho = 2 + 16 / c ** 2
    gamma = 2 * math.log(rho) / math.log(1.5)
    lam = math.log2(24 / c)
    worst = 0.0
    for i in range(0, 4000):
        a = math.exp(-i / 20)
        T = 0
        while (24 / c) * 2.0 ** (-(1.5 ** T)) > a:
            T += 1
        lhs = 2 * T * math.log(rho)
        rhs = gamma * math.log(1.5 * lam * math.log(math.e / a))
        worst = max(worst, lhs - rhs)
    return worst


for c in (1.0, 0.7, 0.3, 0.1):
    print("c=%.1f  max excess (2.1): %.2e   Lemma A: %.3e   T-bound: %.3e"
          % (c, check_second_differences(c), check_lemma_a(c), check_T(c)))
print("all three columns must be <= 0 (up to rounding)")
