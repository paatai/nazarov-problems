"""Second check of Section 7.4 (Theorem 7.6, Lemma 7.7, Proposition 7.9). Independent of code_audit2_v2/.
Floating point; evidence only, not used in the proofs. One process, a few seconds.

A  Lemma 7.7: P(sqrt(n) d(x,Y) >= s) <= 2 exp(-s^2) at every atom, n <= 40, binomial and hypergeometric laws.
B  Barrier inequality (7.3): E Phi_n(Y) - Phi_2n(x) >= theta Phi_n(x) for random arrays e_m(y) with few nonzero entries.
C  Inequality (7.4): the factor 9 in 1 + |z-x|/Delta_m(x) <= 9 (1 + |z-y|/Delta_n(y)), by random search near the extremes.
D  Profile inequality (7.5) with c_* = 1/2, the largest value allowed; all k, n <= 128, i <= 11.
E  One bump, unresolved degrees n < N_b: (S2) for 2n < N_b, and B_n Phi_n >= b on the bump (a = 1, A = 2, c_* = 1/2).
F  The sum over i in the proof of Proposition 7.9 divided by Omega(v), for v = e^0, ..., e^20000, in logarithms."""
import math
import random
from math import asin, comb, exp, log, pi, sin, sqrt

random.seed(20261222)
POWERS = (1, 2, 4, 8, 16, 32, 64, 128)


def angle(x):
    return asin(sqrt(min(1.0, max(0.0, x))))


def dist(x, y):
    return abs(angle(x) - angle(y))


def hypergeometric(n, k):
    """Law H_{2n,n}(k, .)."""
    total = comb(2 * n, n)
    return {j: comb(k, j) * comb(2 * n - k, n - j) / total for j in range(max(0, k - n), min(k, n) + 1)}


def binomial(n, x):
    return {j: comb(n, j) * x ** j * (1 - x) ** (n - j) for j in range(n + 1)}


H = {(n, k): hypergeometric(n, k) for n in POWERS for k in range(2 * n + 1)}


def part_a():
    worst = mean = 0.0
    for n in range(1, 41):
        laws = [(k / (2 * n), hypergeometric(n, k)) for k in range(2 * n + 1)]
        laws += [(x, binomial(n, x)) for x in [i / 37 for i in range(1, 37)] + [1e-3, 1e-6, 0.999]]
        for x, law in laws:
            atoms = sorted(((sqrt(n) * dist(x, j / n), p) for j, p in law.items()), reverse=True)
            tail = 0.0
            for i, (s, p) in enumerate(atoms):
                tail += p
                if i + 1 == len(atoms) or atoms[i + 1][0] < s - 1e-12:
                    worst = max(worst, tail / (2 * exp(-s * s)))
            mean = max(mean, sum(s * p for s, p in atoms))
    print(f"A  max of P/(2 exp(-s^2)) = {worst:.4f} (<= 1); max mean = {mean:.4f} (<= sqrt(pi) = {sqrt(pi):.4f})")
    assert worst <= 1 + 1e-9 and mean <= sqrt(pi)


def part_b():
    low = math.inf
    for _ in range(600):
        alpha = random.choice([0.2, 0.5, 1, 2, 3.3])
        kappa = random.uniform(0, 0.999) * 2 * alpha
        sigma = (2 * alpha - kappa) / 4
        c_kappa = max(1, 4 * kappa / (1 - 2 ** -sigma))
        theta = (1 - 2 ** -sigma) / 2
        entries = [(2 ** random.randint(0, 9), angle(random.choice([0, 1, random.random(), random.random() ** 6])),
                    random.random()) for _ in range(random.choice([1, 2, 5]))]

        def phi(n, x):
            sup = {}
            for m, a, v in entries:
                if m >= n:
                    sup[m] = max(sup.get(m, 0), v * (1 + sqrt(n) * abs(angle(x) - a) / c_kappa) ** -kappa)
            return sum((m / n) ** sigma * v for m, v in sup.items())

        n = random.choice([1, 2, 4, 8, 16, 32])
        values = [phi(n, j / n) for j in range(n + 1)]
        for k in range(2 * n + 1):
            x = k / (2 * n)
            right = theta * phi(n, x)
            if right > 1e-300:
                low = min(low, (sum(p * values[j] for j, p in H[n, k].items()) - phi(2 * n, x)) / right)
    print(f"B  min of (E Phi_n(Y) - Phi_2n(x))/(theta Phi_n(x)) = {low:.4f} (>= 1)")
    assert low >= 1 - 1e-12


def part_c():
    def delta(n, x):
        return max(sqrt(x * (1 - x) / n), 1 / n)

    top = 0.0
    for _ in range(200000):
        m = 2 ** random.randint(0, 16)
        n = m * 2 ** random.randint(0, 6)
        s = random.random() ** random.choice([1, 5]) * pi / 2
        t = min(pi / 2, max(0, s + random.choice([-1, 1, random.uniform(-1, 1)]) * 2 / sqrt(m)))
        x, y = sin(s) ** 2, sin(t) ** 2
        z = min(1, max(0, random.choice([y, y + random.uniform(-5, 5) * delta(n, y), random.random()])))
        top = max(top, (1 + abs(z - x) / delta(m, x)) / (1 + abs(z - y) / delta(n, y)))
    print(f"C  largest ratio = {top:.3f} (<= 9)")
    assert top <= 9


C_STAR = 0.5


def nu(i):
    return 4 / C_STAR * sqrt(log(i + 2))


def psi(r, beta):
    return max(1, abs(r)) ** -beta


RHO = [1.0, 1.0]
for _i in range(1, 6000):
    RHO.append(RHO[-1] / (1 - 2 / (_i + 2) ** 2))


def part_d():
    low = math.inf
    for n in POWERS[:7]:
        for k in range(2 * n + 1):
            x = k / (2 * n)
            for xi in (0.25, 0.4, 0.5, 0.75):
                for beta in (2, 3, 7):
                    for i in range(12):
                        left = sum(p * psi(sqrt(n) * (j / n - xi) / nu(i + 1), beta) for j, p in H[n, k].items())
                        low = min(low, left - (1 - 2 / (i + 2) ** 2) * psi(sqrt(2 * n) * (x - xi) / nu(i), beta))
    print(f"D  min of left side minus right side = {low:.3e} (>= 0); rho_6000 = {RHO[-1]:.4f} (< 3)")
    assert low >= 0 and max(RHO) < 3


def part_e():
    height, xi = 2.0, 0.5
    for beta in (2, 4):
        for ex in (6, 8):
            n_b = 2 ** ex
            w = 1 / (C_STAR * sqrt(n_b))

            def phi(n, y):
                i = int(math.log2(n_b // n))
                return height * RHO[i] * psi(sqrt(n) * (y - xi) / nu(i), beta)

            step = cover = math.inf
            for n in POWERS:
                if 2 * n < n_b:
                    for k in range(2 * n + 1):
                        step = min(step, sum(p * phi(n, j / n) for j, p in H[n, k].items()) - phi(2 * n, k / (2 * n)))
                if n < n_b:
                    for y in [xi + w * t / 10 for t in range(-10, 11)]:
                        cover = min(cover, sum(p * phi(n, j / n) for j, p in binomial(n, y).items()) - 1)
            print(f"E  beta = {beta}, N_b = {n_b}: min margin in (S2) {step:.3f}, min of B_n Phi_n - 1 on the bump {cover:.3f}")
            assert step >= 0 and cover >= 0


def part_f():
    for alpha in (0.3, 1, 2.5):
        beta = max(1, math.floor(2 * alpha)) + 1
        out = []
        for lv in (0, 1, 5, 20, 100, 1000, 20000):
            terms = [-i * alpha * log(2) - beta * max(0, lv - i / 2 * log(2) - log(nu(i)))
                     for i in range(1, int(2 * lv / log(2)) + 400)]
            top = max(terms)
            total = top + log(sum(exp(t - top) for t in terms))
            l1 = lv + math.log1p(exp(-lv))
            out.append(exp(total - (-2 * alpha * l1 + alpha * log(1 + log(1 + l1)))))
        print(f"F  alpha = {alpha}: " + " ".join(f"{o:.4g}" for o in out) + " (bounded)")
        assert out[-1] <= 1.02 * out[-2]


for part in (part_a, part_b, part_c, part_d, part_e, part_f):
    part()
