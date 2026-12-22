"""Checks of the identities and constants added in version 3 (Section 10 and Proposition 8.1(c) of main.tex).

Single-threaded, standard library only. Run:  python3 check_v3.py
Sets F are unions of cells [i/M,(i+1)/M) with M a common multiple of the numbers D_j, so v(t) = |F n (F-t)| and the
averages u_j are exact rational numbers for all rotations t that occur. These checks are evidence for the hand proofs, not proofs.
"""

import math
import random
from fractions import Fraction
from functools import reduce
from math import gcd

results = []


def check(label, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {label}  {detail}")


def gcds(ks):
    """D_0, ..., D_{n-1} with D_j = gcd(k_{j+1}, ..., k_n)."""
    return [reduce(gcd, ks[j:]) for j in range(len(ks))]


def condition(ks):
    D = gcds(ks)
    return all(ks[j - 1] % D[j] != 0 for j in range(1, len(ks)))


def random_head(rng):
    kind = rng.randrange(4)
    if kind == 0:
        q = rng.choice([2, 2, 2, 3])
        s = rng.randrange(3)
        return [q ** (j + s) for j in range(rng.randrange(2, 7 if q == 2 else 5))]
    if kind == 1:
        ks = [rng.randrange(1, 5)]
        while len(ks) < 6 and ks[-1] * 2 <= 720:
            ks.append(ks[-1] * rng.choice([2, 2, 3, 4]))
        return [k for k in ks if k <= 720]
    if kind == 2:
        ks = [rng.choice([1, 3, 5]) * 2 ** j for j in range(1, 7)]
        return sorted(set(ks))
    return rng.choice([[3, 10, 28, 72], [6, 10, 15], [2, 6, 12, 24, 72], [1, 2, 6, 24, 120], [9, 12, 16]])


def random_set(rng, M):
    kind = rng.randrange(4)
    if kind == 0:
        p = rng.random()
        F = [1 if rng.random() < p else 0 for _ in range(M)]
    elif kind == 1:
        q, a, w = rng.choice([1, 2, 4, 8, 16, 32, 64]), rng.random(), rng.uniform(0.05, 0.95)
        F = [1 if ((q * (i + .5) / M + a) % 1) < w else 0 for i in range(M)]
    elif kind == 2:
        q = rng.randrange(2, 40)
        cell = [rng.randrange(2) for _ in range(q)]
        F = [cell[(i * q) // M] for i in range(M)]
    else:
        q = rng.choice([1, 2, 4, 8, 16, 32])
        F = [(1 if math.cos(2 * math.pi * q * (i + .5) / M) > 0 else 0) ^ (1 if rng.random() < .05 else 0) for i in range(M)]
    return F


def main():
    rng = random.Random(20261221)

    # ---- Section 10, Steps 2 and 3
    pairs = 0
    chain = mean = count = shift = half = True
    exceptional_seen = [0, 0, 0, 0]
    worst = 10.0
    while pairs < 700:
        ks = random_head(rng)
        if len(ks) < 2 or not condition(ks):
            continue
        D = gcds(ks)
        L = reduce(lambda a, b: a * b // gcd(a, b), D)
        M = L * max(1, 128 // L)
        if M > 1500:
            continue
        F = random_set(rng, M)
        if sum(F) == 0:
            continue
        pairs += 1
        n = len(ks)
        nu = Fraction(sum(F), M)
        cache = {}

        def v(s):
            s %= M
            if s not in cache:
                cache[s] = Fraction(sum(F[i] & F[(i + s) % M] for i in range(M)), M)
            return cache[s]

        u = [sum(v(s * (M // d)) for s in range(d)) / d for d in D]
        chain &= nu ** 2 <= u[n - 1] and u[0] <= nu and all(u[j] <= u[j - 1] for j in range(1, n))
        b = 0
        for j in range(1, n):
            d, k = D[j], ks[j - 1]
            weight = [2 - 2 * math.cos(2 * math.pi * ((k * s) % d) / d) for s in range(d)]
            values = [v(s * (M // d)) for s in range(d)]
            m = sum(w * float(x) for w, x in zip(weight, values)) / d
            low = float(4 * u[j] - 2 * u[j - 1])
            mean &= m >= low - 1e-9
            worst = min(worst, m - low)
            if u[j - 1] > Fraction(3, 2) * u[j]:
                b += 1
            else:
                shift &= any(w >= float(nu) - 1e-9 and x >= nu ** 2 / 4 for w, x in zip(weight, values))
        count &= Fraction(3, 2) ** b <= u[0] / u[n - 1] <= 1 / nu
        exceptional_seen[min(b, 3)] += 1
        if nu >= Fraction(1, 2):
            half &= b <= 1
    check("(10.3): nu^2 <= u_{n-1} <= ... <= u_0 <= nu", chain, f"{pairs} pairs (head, F), exact")
    check("Step 2: mean of |e(k_j t)-1|^2 v(t) >= 4u_j - 2u_{j-1}", mean, f"smallest difference {worst:.2e}")
    check("Step 3: (3/2)^b <= u_0/u_{n-1} <= 1/nu", count, f"pairs with b = 0,1,2,>=3: {exceptional_seen}")
    check("Step 3: b <= 1 if |F| >= 1/2", half)
    check("Step 3: a rotation with |e(k_j t)-1|^2 >= nu and v(t) >= nu^2/4 for every other j", shift)

    # ---- constants of Steps 3 to 5
    check("J_{1/2} = 1", math.floor(math.log(2) / math.log(1.5)) == 1 and 1.5 ** 2 > 2)
    c = math.sqrt(2) * math.sqrt(1 + math.sqrt(2)) * (4 * math.sqrt(2)) ** .25
    check("Theorem G(i): sqrt2 (1+sqrt2)^{1/2} (4 sqrt2)^{1/4} < 4", c < 4, f"{c:.4f}")
    check("Step 4: 1 + 2 sqrt2 <= 4;  Theorem G(ii): 4 sqrt2 < 6", 1 + 2 * math.sqrt(2) <= 4 and 4 * math.sqrt(2) < 6)
    ok = True
    for i in range(1, 101):
        nu = i / 100
        J = math.floor(math.log(1 / nu) / math.log(1.5) + 1e-12)
        for n in (1, 2, 5, 50, 1000):
            for lr in (0.0, -1.0, -10.0, -1e3, -1e6):
                l0 = math.log(4) + .5 * math.log(n / nu) + nu ** 2 / 4 * lr
                step5 = .5 * math.log(2) + math.log(1 + math.sqrt(2)) * sum(nu ** r for r in range(1, J + 1)) + nu ** (J + 1) * l0
                bound = math.log(6) + J * math.log(1 + math.sqrt(2)) + .5 * math.log(n / nu) + nu ** (J + 3) / 4 * lr
                ok &= step5 <= bound + 1e-9
    check("Step 5: right-hand side <= bound of Theorem G(ii) on a grid of nu, n, rho", ok)
    check("Theorem G(i) gives (L*) with C = 4: 4 n^{1/8} <= 4^n", all(4 * n ** .125 <= 4 ** n for n in range(1, 200)))

    # ---- Remark 10.2
    ok = all(Fraction(1, 3) <= Fraction(q // 2, q) <= Fraction(1, 2) for q in range(2, 3000))
    check("Remark 10.2: [q/2]/q in [1/3,1/2], so |e(k_j t)-1| >= sqrt3", ok and abs(2 * math.sin(math.pi / 3) - math.sqrt(3)) < 1e-12)
    check("Remark 10.2: 2 sqrt(2/3) < 1.64 and 1 + 1.64 sqrt(n) <= 3 sqrt(n)",
          2 * math.sqrt(2 / 3) < 1.64 and all(1 + 1.64 * math.sqrt(n) <= 3 * math.sqrt(n) for n in range(1, 1000)))
    check("Remark 10.2: sqrt2 3^{3/4} < 4 (nu = 3/4)", math.sqrt(2) * 3 ** .75 < 4, f"{math.sqrt(2) * 3 ** .75:.4f}")

    # ---- Remark 10.3: the averaging operator keeps exactly the residue class of N
    ok = True
    for m in range(2, 12):
        for N in (17, 30):
            for k in range(0, 45):
                re = sum(math.cos(2 * math.pi * i * (k - N) / m) for i in range(m)) / m
                im = sum(math.sin(2 * math.pi * i * (k - N) / m) for i in range(m)) / m
                ok &= abs(re - (1 if (k - N) % m == 0 else 0)) < 1e-9 and abs(im) < 1e-9
    check("Remark 10.3: averaging over m rotations keeps the class of N modulo m", ok)
    check("Remark 10.3: 3 divides no power of 2", all(pow(2, j, 3) for j in range(1, 200)))

    # ---- Remark 10.4
    ok = True
    for n in range(2, 8):
        M = 2 ** (n + 3)
        for i in range(1, n):
            F = [1 if math.cos(2 * math.pi * 2 ** i * (x + .5) / M) > 0 else 0 for x in range(M)]
            d = 2 ** (i + 1)
            ok &= reduce(gcd, [2 ** j for j in range(i + 1, n + 1)]) == d and 2 * sum(F) == M
            for s in range(d):
                if (2 ** i * s) % d:
                    ok &= sum(F[x] & F[(x + s * (M // d)) % M] for x in range(M)) == 0
    check("Remark 10.4(b): every useful rotation moves F off itself", ok)
    ks = [3 ** j // 2 ** j for j in range(1, 121)]
    ok = all(a < b for a, b in zip(ks, ks[1:])) and not any(condition(ks[:n]) for n in range(3, 121))
    ok &= all(Fraction(3, 2) ** n < 2 ** (n - 1) for n in range(3, 121))
    scales = {}
    for k in ks:
        scales[k.bit_length()] = scales.get(k.bit_length(), 0) + 1
    check("Remark 10.4(d): [(3/2)^j] is increasing, (10.1) fails for 3 <= n <= 120, at most 2 terms per dyadic scale", ok and max(scales.values()) == 2)
    ok = True
    for _ in range(3000):
        ks = sorted(rng.sample(range(1, 400), rng.randrange(1, 6)))
        if condition(ks):
            ok &= ks[-1] >= 2 ** (len(ks) - 1)
    check("(10.1) implies k_n >= 2^{n-1} (random heads)", ok)

    # ---- Proposition 8.1(c): bookkeeping of the constants, exact
    ok = True
    for nu in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(9, 10)):
        for eta in (Fraction(1, 7), Fraction(1, 100)):
            a1 = 1 / (2 * (1 - nu))                                   # a' for a = 1
            uu, u3 = eta / (2 * (1 + eta)), 1 / (1 + eta)
            ok &= a1 >= 1 and 2 * uu + u3 == 1 and 1 / (2 * a1) == 1 - nu
            ok &= 4 * a1 / u3 == 2 * (1 + eta) / (1 - nu)             # head terms per a(b+|lambda|)
            ok &= 2 * (4 * a1 / u3) == 4 * (1 + eta) / (1 - nu)       # threshold for C_Q in units of log C / theta
    check("Proposition 8.1(c): |F| >= nu, head count 2(1+eta')ab/(1-nu), threshold 4(1+eta') log C/((1-nu) theta)", ok)
    check("Proposition 8.1(c): nu = 1/2 gives 8 log C/theta; C = e^{2 eps}, theta = eps/A gives 16A", 4 / Fraction(1, 2) == 8 and 8 * 2 == 16)

    print(f"\n{sum(results)} of {len(results)} checks passed.")


if __name__ == "__main__":
    main()
