# Curated by Paata Ivanisvili
# Random tests for Section 4 of blind_reconstruction_A.md (floating point; evidence only, not part of any proof).
#  (1) Lemma 3: sum of 1/(m+k) over all k with T_k(A) meeting J, against |J|/(beta1*l2) + (2*l1 + 2*log(2*C3))/Lambda.
#      T_k(A) meets J = [g1,g2] exactly when g1^(m+k) <= C3|A| and g2^(m+k) >= |A|/2.
#  (2) Facts T1, T2: phi(b) = A + b^m B_b with leading index k of B_b is strictly monotone, |phi'(b)| >= (m+k)|b^m B_b|, and for
#      0 < r <= |A|/2 the set S = {b in I: |phi| <= r} has length <= 4r/((m+k)|A|), and |A|/2 <= b^(m+k) <= C3|A| on S.
# usage: python3 count_check.py [trials1] [trials2]
import math
import random
import sys


def lemma3(trials, rng):
    worst, bad, nonempty = 0.0, 0, 0
    for _ in range(trials):
        b1 = rng.uniform(0.02, 0.45)
        b2 = rng.uniform(b1 + 1e-4, 0.49)
        m = math.ceil(4 / (1 - 2 * b2))
        l1, l2, c1 = math.log(1 / b1), math.log(1 / b2), 1 - 2 * b2
        logC3 = math.log(3 / (2 * c1))
        Lam0 = 2 * logC3 + 2 * m * l1
        g1 = rng.uniform(b1, b2)
        g2 = min(b2, g1 + (b2 - b1) * 10 ** rng.uniform(-6, 0))
        Lam = Lam0 * 10 ** rng.uniform(0, 2.5)
        lg1, lg2 = math.log(1 / g1), math.log(1 / g2)
        lo = max(m, math.ceil((Lam - logC3) / lg1))
        hi = math.floor((Lam + math.log(2)) / lg2)
        total = math.fsum(1.0 / N for N in range(lo, hi + 1))
        bound = (g2 - g1) / (b1 * l2) + (2 * l1 + 2 * (math.log(2) + logC3)) / Lam
        nonempty += hi >= lo
        bad += total > bound
        worst = max(worst, total / bound)
    print(f"Lemma 3: {trials} random (I,m,J,A), {nonempty} with a nonempty sum, violations {bad}, largest sum/bound {worst:.3f}")


def transversality(trials, rng):
    bad_len = bad_T = bad_mono = bad_der = 0
    least = float('inf')
    worst = 0.0
    for _ in range(trials):
        b1 = rng.uniform(0.05, 0.44)
        b2 = rng.uniform(b1 + 0.01, 0.47)
        m = math.ceil(4 / (1 - 2 * b2))
        c1, C3 = 1 - 2 * b2, 3 / (2 * (1 - 2 * b2))
        k = rng.randrange(0, 12)
        kind = rng.randrange(3)
        eps = [rng.choice((-1, 1))]
        eps += [(-eps[0] if kind == 0 else eps[0] if kind == 1 else rng.choice((-1, 0, 0, 1))) for _ in range(60)]

        def f(b):
            v = 0.0
            for e in reversed(eps):
                v = v * b + e
            return b ** (m + k) * (1 - b) * v

        def df(b):
            v = sum(e * b ** i for i, e in enumerate(eps))
            dv = sum(i * e * b ** (i - 1) for i, e in enumerate(eps) if i)
            return b ** (m + k - 1) * ((m + k) * (1 - b) * v + b * (-v + (1 - b) * dv))

        b0 = rng.uniform(b1, b2)
        A = -f(b0)
        r = abs(A) / 2 * 10 ** rng.uniform(-3, 0)
        A += rng.uniform(-1, 1) * r * 0.5
        r = min(r, abs(A) / 2)
        sgn = eps[0]
        grid = [b1 + (b2 - b1) * i / 200 for i in range(201)]
        vals = [sgn * f(b) for b in grid]
        bad_mono += any(y <= x for x, y in zip(vals, vals[1:]))
        ratio = min(sgn * df(b) / ((m + k) * abs(f(b))) for b in grid[::20])
        least = min(least, ratio)
        bad_der += ratio < 1

        def solve(level):  # b in I with sgn*(A+f(b)) = level, clipped to I
            lo, hi = b1, b2
            if sgn * (A + f(lo)) >= level:
                return lo
            if sgn * (A + f(hi)) <= level:
                return hi
            for _ in range(80):
                mid = (lo + hi) / 2
                if sgn * (A + f(mid)) < level:
                    lo = mid
                else:
                    hi = mid
            return (lo + hi) / 2

        s0, s1 = solve(-r), solve(r)
        bound = 4 * r / ((m + k) * abs(A))
        worst = max(worst, (s1 - s0) / bound)
        bad_len += s1 - s0 > bound * (1 + 1e-9)
        for b in (s0, s1):
            p = b ** (m + k)
            bad_T += not (abs(A) / 2 * (1 - 1e-9) <= p <= C3 * abs(A) * (1 + 1e-9))
    print(f"T1, T2: {trials} random configurations, violations: monotone {bad_mono}, derivative {bad_der}, length {bad_len}, "
          f"S in T_k(A) {bad_T}; least derivative/bound {least:.3f}, largest length/bound {worst:.3f}")


if __name__ == "__main__":
    t1 = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    t2 = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
    rng = random.Random(20261222)
    lemma3(t1, rng)
    transversality(t2, rng)
