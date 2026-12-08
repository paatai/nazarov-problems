"""Sanity checks for blind_reconstruction_B.md (evidence only; no proof depends on this).

1. Lemma 1: |c_j| <= T R^{-j} ((R+r)/(R-r))^m for f = p*g with m zeros of p in the closed disc of radius r.
2. Constants: c_1 = prod_{i>=1} (1 - exp(-4^i/9)); sum_{i>=0} exp(-((9/4)^i - 1)); eps_3; the B-constant for L = 3.
3. (E3) bounds on sum_{i<=m} i log i.
4. Lemma 2 algebra: the exact exponent Lambda versus the closed-form upper bound.
5. Lemma 3: S(j) <= 0 and the Rouche domination inequalities at the extreme admissible coefficient sizes.
"""
import math
import numpy as np
import mpmath as mp

rng = np.random.default_rng(20261208)


def check_lemma1(trials=3000):
    worst = 0.0
    for _ in range(trials):
        m = int(rng.integers(1, 9))
        d = int(rng.integers(0, 8))
        r = float(rng.uniform(0.2, 2.0))
        R = r * float(rng.uniform(1.05, 5.0))
        rad = r * np.sqrt(rng.uniform(0, 1, m))
        rad[rng.uniform(size=m) < 0.3] = r  # some zeros on the boundary circle
        zeros = rad * np.exp(2j * np.pi * rng.uniform(size=m))
        if rng.uniform() < 0.3 and m >= 2:  # repeated zero
            zeros[1] = zeros[0]
        p = np.poly(zeros)[::-1]  # ascending coefficients
        g = rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1)
        g *= np.exp(rng.normal(size=d + 1))
        c = np.convolve(p, g)  # coefficients of f = p g, ascending
        w = R * np.exp(2j * np.pi * np.arange(4096) / 4096)
        tail = np.zeros_like(w)
        for j in range(m, len(c)):
            tail += c[j] * w ** j
        T = np.abs(tail).max()  # grid max <= true max, so the check below is at least as strict
        Q = (R + r) / (R - r)
        for j in range(m):
            bound = T * R ** (-j) * Q ** m
            worst = max(worst, abs(c[j]) / bound)
    return worst


def constants():
    c1 = 1.0
    for i in range(1, 30):
        c1 *= 1 - math.exp(-(4 ** i) / 9)
    s = sum(math.exp(-((9 / 4) ** i - 1)) for i in range(0, 60))
    a = 4.5
    theta = 1 + 2 * sum(math.exp(-a * j * j) for j in range(1, 20))
    eps3 = theta ** 2 - 1
    phi_max = max(math.lgamma(1 + x) + 0.5772156649015329 * x for x in np.linspace(-0.5, 0.5, 2001))
    Bconst = math.log((1 + eps3) / (1 - eps3)) + 0.5 * math.log(1 + eps3) + phi_max
    return c1, math.log(c1), s, eps3, phi_max, Bconst


def check_E3(M=20000):
    S = 0.0
    worst_lo, worst_hi = 1e9, 1e9
    for m in range(1, M + 1):
        S += m * math.log(m)
        lo = m * m / 2 * math.log(m) - m * m / 4
        hi = (m + 1) ** 2 / 2 * math.log(m + 1)
        worst_lo = min(worst_lo, S - lo)
        worst_hi = min(worst_hi, hi - S)
    return worst_lo, worst_hi


def lemma2_algebra():
    rows = []
    for r in [1.0, 2.0, 5.0, 20.0]:
        for ratio in [36, 100, 1000, 10 ** 4]:
            m = int(math.ceil(ratio * r * r))
            R = 3 * r
            tau2 = m * m * math.log(m)
            Lam = 0.0
            for j in range(m):
                Lam += (math.lgamma(j + 1) - math.lgamma(m + 1)) + 2 * (m - j) * math.log(R) + 2 * m * math.log(2) + math.log(16 * tau2)
            main = m * m * math.log(math.sqrt(m) / r)
            D = m * m * (math.log(12) + 0.25) + m * math.log(3 * r) + m * math.log(16 * m * m * math.log(m))
            rows.append((r, m, Lam, -main + D, Lam <= -main + D + 1e-6, (main - D) / main))
    return rows


def lemma3_checks():
    mp.mp.dps = 60
    out = []
    for k in [20, 64, 200, 1000]:
        R2 = math.sqrt((k + 1) / 16)
        for R1 in [0.3, 0.9 * R2, min(R2 * 0.999, math.sqrt(k / math.e))]:
            if R1 >= R2:
                continue
            # S(j) <= 0
            Smax = max(sum(math.log(R1 * R1 / i) for i in range(j + 1, k + 1)) for j in range(0, k + 1))
            ok = True
            for R in [R1, R2]:
                lead = mp.mpf(R) ** k / mp.sqrt(mp.factorial(k))  # |xi_k| = 1
                head = mp.mpf(0)
                for j in range(k):
                    epsj = mp.mpf(R1) ** (k - j) * mp.sqrt(mp.factorial(j) / mp.factorial(k)) / (3 * k)
                    head += epsj * mp.mpf(R) ** j / mp.sqrt(mp.factorial(j))
                tail = mp.mpf(0)
                for j in range(k + 1, k + 400):
                    tail += mp.mpf(2) ** (j - k) / 3 * mp.mpf(R) ** j / mp.sqrt(mp.factorial(j))
                ok = ok and (head <= lead / 3 * (1 + mp.mpf(10) ** -40)) and (tail <= lead / 3) and (head + tail < lead)
            out.append((k, round(R1, 4), round(R2, 4), Smax, ok))
    return out


if __name__ == "__main__":
    print("Lemma 1: worst ratio |c_j| / bound over random trials =", check_lemma1())
    c1, logc1, s, eps3, phimax, B = constants()
    print(f"c_1 = {c1:.6f}, log c_1 = {logc1:.5f}; sum exp(-((9/4)^i-1)) = {s:.6f}")
    print(f"eps_3 = {eps3:.6f}; max_(|x|<=1/2) phi = {phimax:.5f}; B(L=3, theta=1/(9G)) <= {B:.5f}")
    lo, hi = check_E3()
    print(f"(E3): min over m<=20000 of [sum - lower] = {lo:.4f} (>=0), [upper - sum] = {hi:.4f} (>=0)")
    print("Lemma 2 algebra (r, m, Lambda, claimed bound, ok, (main-D)/main):")
    for row in lemma2_algebra():
        print("  ", row)
    print("Lemma 3 (k, R1, R2, max_j S(j), domination ok):")
    for row in lemma3_checks():
        print("  ", row)
