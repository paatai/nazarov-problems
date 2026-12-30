# Curated by Paata Ivanisvili
# Paper audit 1: numerical test of the inequalities of the paper for random functions on {-1,1}^n, n <= 7 (no proof value).
# Every printed "excess" must be <= 0; the last number of a line is the smallest quotient (actual)/(claimed) in Theorem 1.1(c), it must be >= 1.
import math
import numpy as np

rng = np.random.default_rng(3)


def test(n, d, trials):
    N = 1 << n
    X = np.array([[1 - 2 * ((i >> j) & 1) for j in range(n)] for i in range(N)])
    level = np.array([bin(i).count("1") for i in range(N)])
    H = np.array([[(-1) ** bin(i & s).count("1") for s in range(N)] for i in range(N)], float)
    P = lambda t: (H * np.exp(-t * level)) @ H.T / N
    D = (H * level) @ H.T / N
    flips = [np.array([i ^ (1 << j) for i in range(N)]) for j in range(n)]
    dj = lambda u, j: 0.5 * X[:, j] * (u - u[flips[j]])
    lem31 = lem32 = thm12 = lem51 = -9e9
    quot = 9e9
    for _ in range(trials):
        c = rng.normal(size=N) * (level >= d) * rng.choice([1, rng.exponential() ** 3], N)
        if rng.random() < 0.4:
            c *= rng.random(N) < 0.2
        f = H @ c
        if np.abs(f).max() < 1e-12:
            continue
        p = rng.uniform(2.0001, 4)
        q, be = p / 2, p / 2 - 1
        T, L, t = 10 ** rng.uniform(-3, 0.5), 10 ** rng.uniform(-1, 1.3), rng.uniform(0, 0.7)
        h = P(t) @ f
        G1 = sum(dj(h, j) ** 2 for j in range(n))
        G2 = sum(dj(dj(h, j), i) ** 2 for i in range(n) for j in range(n) if i != j)
        u, g, k = P(T) @ (h * h), P(T) @ G1, P(T) @ G2
        sig, a = 1 - math.exp(-2 * T), 1 + L
        lem32 = max(lem32, ((g * g - u * (k + g / sig)) / (u * (k + g / sig) + 1e-300)).max())
        v = np.exp(rng.normal(size=N) * rng.uniform(0.1, 4))
        A1 = be * np.mean(v ** (be - 1) * (D @ v) ** 2)
        A3 = np.mean(v ** (1 - be) * (D @ v**be) ** 2)
        lem31 = max(lem31, -(A1 + (1 - be) * np.mean((D @ v) * (D @ v**be)) - A3) / (A1 + A3))
        F = np.mean(u**q)
        F1 = -q * np.mean(u**be * (a * (D @ u) + 2 * g))
        F2 = q * be * np.mean(u ** (be - 1) * (a * (D @ u) + 2 * g) ** 2)
        F2 += q * np.mean(u**be * (a * a * (D @ (D @ u)) + 4 * a * (D @ g) + 4 * g + 4 * k))
        chi = 2 / (math.exp(2 * T) - 1)
        thm12 = max(thm12, (chi * F1 / F - (F2 / F - (F1 / F) ** 2)) / (abs(F2 / F) + 1e-300))
        lem51 = max(lem51, d * sig ** (1 / L) / (-F1 / (2 * q * F)) - 1)
        A = np.mean(np.abs(f) ** (p - 2) * f * (D @ f)) / np.mean(np.abs(f) ** p)
        quot = min(quot, A * 75 * math.log(math.e * d) / d)
    print(f"n={n} d={d} trials={trials} | excess: Lemma 3.1 {lem31:.1e}, Lemma 3.2 {lem32:.1e}, "
          f"Theorem 1.2 (differential form) {thm12:.1e}, Lemma 5.1 {lem51:.1e} | quotient {quot:.1f}")


print("Curated by Paata Ivanisvili")
for n, d, trials in [(3, 1, 6000), (3, 2, 6000), (5, 2, 3000), (5, 4, 3000), (6, 3, 1200), (7, 5, 250)]:
    test(n, d, trials)
