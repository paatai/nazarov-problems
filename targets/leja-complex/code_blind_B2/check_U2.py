"""Evidence for U2 (stacking): for w = (0, w_1..w_N), w_t distinct on the unit circle,
Y = Y_{L,lam}(w):
  (a) Y in closed disc, distinct, |y_i| <= 1, min_{i<j} |y_i-y_j| >= lam^{1-L} min(sigma(w), 1-1/lam);
  (b) lam >= 3:  I_1(Y) >= (1-1/lam)^{L-1} I_1(w)^L;
  (c) lam > 1:   I_1(Y) <= (1+1/lam)^{L-1} I_1(w)^L.
Also probes (b) for 1 < lam < 3, where it is not claimed.

Run: python3 check_U2.py
"""

import math
import random
import time
from fractions import Fraction

from mpmath import mpf, mpc, expjpi, log as mlog

from itau import (beta_mp, stack, logI_mp, logI_brute, I_sq_exact, pythagorean_points,
                  min_sep)

TOL = 1e-9


def rand_w(rng, N):
    while True:
        th = sorted(rng.random() for _ in range(N))
        if min(b - a for a, b in zip(th, th[1:] + [th[0] + 1])) > 1e-3:
            break
    rng.shuffle(th)
    return [mpc(0)] + [expjpi(2 * mpf(t)) for t in th]


def sigma(w):
    return min(abs(w[a] - w[b]) for a in range(1, len(w)) for b in range(a + 1, len(w)))


def check_a(w, L, lam, Y):
    N = len(w) - 1
    assert len(Y) == L * N + 1
    assert all(abs(z) <= 1 + mpf(10) ** -40 for z in Y)
    assert all(abs(Y[i] - Y[0]) <= 1 + mpf(10) ** -40 for i in range(1, len(Y)))
    sep = min_sep(Y)
    bound = mpf(lam) ** (1 - L) * min(sigma(w), 1 - 1 / mpf(lam))
    assert sep > 0
    assert sep >= bound * (1 - mpf(10) ** -30), (sep, bound)
    return float(sep / bound)


def main():
    rng = random.Random(20261220)
    t0 = time.time()

    # Part A: brute force over all switching sequences (L*N <= 15), cross-checked with the DP.
    nA, worst_dp, min_b, max_c = 0, 0.0, math.inf, -math.inf
    for trial in range(120):
        N = rng.randint(2, 5)
        L = rng.randint(1, max(1, min(3, 15 // N)))
        lam = rng.choice([3, 3.5, 5, 10, 3 + 17 * rng.random()])
        w = rand_w(rng, N)
        Y = stack(w, L, mpf(lam))
        check_a(w, L, lam, Y)
        lw, _ = logI_brute(w)
        lY, _ = logI_brute(Y)
        lYdp, _ = logI_mp(Y)
        worst_dp = max(worst_dp, abs(lY - float(lYdp)))
        rb = lY - ((L - 1) * math.log(1 - 1 / lam) + L * lw)
        rc = ((L - 1) * math.log(1 + 1 / lam) + L * lw) - lY
        min_b, max_c = min(min_b, rb), max(max_c, -rc)
        assert rb >= -TOL and rc >= -TOL, (N, L, lam, rb, rc)
        nA += 1
    print(f"Part A: {nA} random cases (lam >= 3, L*N <= 15) by brute force: (a),(b),(c) hold; "
          f"min log-margin in (b) = {min_b:.3e}; max |brute - DP| = {worst_dp:.1e}")

    # Part B: larger cases by the 50-digit DP, including structured w.
    nB, min_b = 0, mpf("inf")
    cases = []
    for N in range(2, 9):
        cases.append(("beta", beta_mp(N)))
        cases.append(("roots", [mpc(0)] + [expjpi(mpf(2 * t) / N) for t in range(N)]))
    for _ in range(40):
        cases.append(("random", rand_w(rng, rng.randint(2, 8))))
    for name, w in cases:
        N = len(w) - 1
        lw, _ = logI_mp(w)
        for L in (2, 4, 6):
            if L * N > 48:
                continue
            for lam in (3, 4, 7):
                Y = stack(w, L, mpf(lam))
                check_a(w, L, lam, Y)
                lY, _ = logI_mp(Y)
                rb = lY - ((L - 1) * mlog(1 - mpf(1) / lam) + L * lw)
                rc = ((L - 1) * mlog(1 + mpf(1) / lam) + L * lw) - lY
                assert rb >= -mpf(10) ** -30 and rc >= -mpf(10) ** -30, (name, N, L, lam)
                min_b = min(min_b, rb)
                nB += 1
    print(f"Part B: {nB} cases (N<=8, L in 2,4,6, lam in 3,4,7; beta, roots of unity, random) "
          f"by 50-digit DP: (a),(b),(c) hold; min log-margin in (b) = {float(min_b):.3e}")

    # Part C: exact rational arithmetic with Pythagorean points of the unit circle.
    P = pythagorean_points(5)
    nC = 0
    for _ in range(60):
        N = rng.randint(2, 4)
        L = rng.randint(1, 4)
        lam = rng.choice([Fraction(3), Fraction(7, 2), Fraction(4), Fraction(5)])
        pts = rng.sample(P, N)
        w = [(Fraction(0), Fraction(0))] + pts
        Y = stack(w, L, lam)
        Iw2, _ = I_sq_exact(w)
        IY2, _ = I_sq_exact(Y)
        assert IY2 >= (1 - 1 / lam) ** (2 * (L - 1)) * Iw2 ** L
        assert IY2 <= (1 + 1 / lam) ** (2 * (L - 1)) * Iw2 ** L
        nC += 1
    print(f"Part C: {nC} exact cases (Pythagorean w, lam in 3, 7/2, 4, 5, L<=4): (b),(c) hold exactly")

    # Part D: (c) for 1 < lam < 3, and a probe of (b) for 1 < lam < 3 (not claimed).
    nD, viol, worst = 0, 0, None
    for _ in range(150):
        N = rng.randint(2, 5)
        L = rng.randint(2, max(2, min(3, 15 // N)))
        lam = rng.choice([1.2, 1.5, 2.0, 2.5, 2.9])
        w = rand_w(rng, N)
        Y = stack(w, L, mpf(lam))
        check_a(w, L, lam, Y)
        lw, _ = logI_brute(w)
        lY, _ = logI_brute(Y)
        rc = ((L - 1) * math.log(1 + 1 / lam) + L * lw) - lY
        assert rc >= -TOL
        rb = lY - ((L - 1) * math.log(1 - 1 / lam) + L * lw)
        if rb < -TOL:
            viol += 1
            if worst is None or rb < worst[0]:
                worst = (rb, N, L, lam, [complex(z) for z in w])
        nD += 1
    print(f"Part D: {nD} random cases with 1 < lam < 3: (a),(c) hold; "
          f"inequality (b) violated in {viol} cases")
    if worst:
        rb, N, L, lam, w = worst
        print(f"   most negative log-margin of (b): {rb:.4f} at N={N}, L={L}, lam={lam}, "
              f"w angles/(2pi) = {[round((math.atan2(z.imag, z.real) / (2 * math.pi)) % 1, 4) for z in w[1:]]}")

    # Part E: an explicit exact example for lam = 2 (if (b) fails there).
    w = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0))]
    for lam in (Fraction(2), Fraction(5, 2), Fraction(3)):
        for L in (2, 3):
            Y = stack(w, L, lam)
            Iw2, _ = I_sq_exact(w)
            IY2, seq = I_sq_exact(Y)
            lhs = IY2
            rhs = (1 - 1 / lam) ** (2 * (L - 1)) * Iw2 ** L
            print(f"   exact w=(0,1,-1), lam={lam}, L={L}: I_1(Y)^2 = {IY2}, "
                  f"[(1-1/lam)^(L-1) I_1(w)^L]^2 = {rhs}, (b) {'holds' if lhs >= rhs else 'FAILS'}; "
                  f"optimal sequence {seq}")

    # Part F: an exact witness that inequality (b) can fail when lam < 3 (lam = 6/5).
    w = [(Fraction(0), Fraction(0)), (Fraction(7, 25), Fraction(-24, 25)),
         (Fraction(-7, 25), Fraction(-24, 25)), (Fraction(4, 5), Fraction(-3, 5))]
    lam, L = Fraction(6, 5), 3
    Iw2, seqw = I_sq_exact(w)
    Y = stack(w, L, lam)
    IY2, seq = I_sq_exact(Y)
    rhs = (1 - 1 / lam) ** (2 * (L - 1)) * Iw2 ** L
    assert IY2 < rhs
    print(f"Part F: exact w=(0, (7-24i)/25, (-7-24i)/25, (4-3i)/5), lam=6/5, L=3: "
          f"I_1(Y)^2 / [(1-1/lam)^(L-1) I_1(w)^L]^2 = {IY2 / rhs} = {float(IY2 / rhs):.6f} < 1; "
          f"optimal sequence for Y: {seq} (blocks end at 3, 6, 9)")

    # Part G: exact random search for failures of (b) at lam in {3/2, 2, 5/2, 14/5}.
    P4 = pythagorean_points(4)
    rng2 = random.Random(7)
    for lam in (Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(14, 5)):
        fails, best = 0, None
        for _ in range(400):
            N = rng2.randint(2, 3)
            L = rng2.randint(2, 3)
            w = [(Fraction(0), Fraction(0))] + rng2.sample(P4, N)
            Iw2, _ = I_sq_exact(w)
            IY2, _ = I_sq_exact(stack(w, L, lam))
            ratio = IY2 / ((1 - 1 / lam) ** (2 * (L - 1)) * Iw2 ** L)
            fails += ratio < 1
            best = ratio if best is None else min(best, ratio)
        print(f"Part G: lam={lam}: 400 exact random cases (N<=3, L<=3), failures of (b): {fails}, "
              f"min ratio^2 = {float(best):.6f}")

    print(f"U2 checks finished in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
