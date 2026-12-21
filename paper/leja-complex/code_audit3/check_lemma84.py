"""Lemma 8.4 (lem:stack) and (8.2) (eq:trunc) on random configurations, exactly.

w_0 = 0 and w_1..w_N are random rational points of the unit circle (Pythagorean points), so all
squared distances are rational and every comparison below is exact (Fractions).
Checked:
  (a)   all pairwise distances of Y (0 <= i < j <= q) are >= Delta_Y = b^{1-L} min{d(w), 1-1/b};
  (8.2) I_1(w^{(M)}) >= 2^{-(N-1-M)} I_1(w) for 0 <= M <= N-1;
  (b)   I_1(Y) >= (1-1/b)^{L-1} I_1(w)^L for b >= 3;
  Steps 2-3, for EVERY switching sequence of Y (exhaustive, q <= 12):
        xi_0 >= 1, xi_{kN} >= 1-1/b (1 <= k <= L-1), prod_{j in J_k} xi_j >= I_1(w) (1 <= k <= L),
        and the internal/external classification of Step 3 (Case 1 / Case 2) as stated.
"""
import random
from fractions import Fraction as Fr

from common import (dp_min_sq, brute_min_sq, denominator_sq, d2_pairs, stack_exact, pythagorean_point,
                    all_switching, nu_of)

rng = random.Random(20261221)
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")


def random_w(N):
    pts = set()
    while len(pts) < N:
        t = Fr(rng.randint(-40, 40), rng.randint(1, 40))
        if rng.random() < 0.1:
            t = Fr(rng.randint(-400, 400), rng.randint(1, 7))  # points near -1
        pts.add(pythagorean_point(t))
    pts = list(pts)
    rng.shuffle(pts)
    return [(Fr(0), Fr(0))] + pts


def I1_sq(points):
    q = len(points) - 1
    d2 = d2_pairs(points)
    return dp_min_sq(q, d2) / denominator_sq(q, d2)


n_a = n_trunc = n_b = n_seq = 0
ok_a = ok_trunc = ok_b = ok_seq = ok_class = ok_dp = True
min_ratio_b = None
for trial in range(400):
    N = rng.choice([2, 3, 4, 5, 6])
    w = random_w(N)
    dw = d2_pairs(w)
    dmin2 = min(dw(s, t) for s in range(1, N + 1) for t in range(s + 1, N + 1))
    I1w2 = I1_sq(w)
    # (8.2)
    for M in range(0, N):
        I1M2 = I1_sq(w[:M + 2])
        ok_trunc &= I1M2 >= Fr(1, 4 ** (N - 1 - M)) * I1w2
        n_trunc += 1
    for b in (Fr(3), Fr(7, 2), Fr(4), Fr(10)):
        for L in (1, 2, 3):
            if L * N > 15:
                continue
            Y = stack_exact(w, b, L)
            q = len(Y) - 1
            _d2 = d2_pairs(Y)
            D2 = [[_d2(i, j) for j in range(q + 1)] for i in range(q + 1)]
            d2 = lambda i, j, D2=D2: D2[i][j]
            # (a)
            DY2 = Fr(1) / b ** (2 * (L - 1)) * min(dmin2, (1 - 1 / b) ** 2)
            ok_a &= all(d2(i, j) >= DY2 for i in range(q + 1) for j in range(i + 1, q + 1))
            ok_a &= all(d2(0, i) <= 1 for i in range(1, q + 1))
            n_a += 1
            # (b)
            den = denominator_sq(q, d2)
            I1Y2 = dp_min_sq(q, d2) / den
            target = (1 - 1 / b) ** (2 * (L - 1)) * I1w2 ** L
            ok_b &= I1Y2 >= target
            r = I1Y2 / target
            min_ratio_b = r if min_ratio_b is None or r < min_ratio_b else min_ratio_b
            n_b += 1
            # per switching sequence, exhaustive for q <= 12
            if q <= 12 and trial % 8 == 0 and b in (3, 10):
                B, _ = brute_min_sq(q, d2)
                ok_dp &= B / den == I1Y2
                for pts in all_switching(q):
                    nu = nu_of(q, pts)
                    xi2 = [d2(nu[j], j) / d2(0, j + 1) for j in range(q)]
                    ok_seq &= xi2[0] >= 1
                    for k in range(1, L):
                        ok_seq &= xi2[k * N] >= (1 - 1 / b) ** 2
                    for k in range(1, L + 1):
                        Jk = range((k - 1) * N + 1, k * N)
                        prod = Fr(1)
                        for j in Jk:
                            prod *= xi2[j]
                        ok_seq &= prod >= I1w2
                        # classification of Step 3
                        Bk = set(range((k - 1) * N + 1, k * N + 1))
                        sw = [s for s in pts if s in Bk]
                        for j in Jk:
                            internal = nu[j] in Bk
                            if not sw:
                                ok_class &= not internal and k <= L - 1
                            else:
                                Mk = sw[-1] - (k - 1) * N - 1
                                t = j - (k - 1) * N
                                ok_class &= internal == (t <= Mk)
                            if not internal:
                                ok_class &= xi2[j] >= (b - 1) ** 2
                    n_seq += 1

report(f"Lemma 8.4(a): separation Delta_Y and |y_i - y_0| <= 1, {n_a} exact stacks", ok_a)
report(f"(8.2): I_1(w^(M)) >= 2^-(N-1-M) I_1(w), {n_trunc} exact cases", ok_trunc)
report(f"Lemma 8.4(b), b in (3, 7/2, 4, 10): {n_b} exact stacks; min of I_1(Y)^2 / ((1-1/b)^(2(L-1)) I_1(w)^(2L)) = "
       f"{float(min_ratio_b):.6f}", ok_b)
report("DP agrees with brute force on the exhaustively checked stacks", ok_dp)
report(f"Steps 2-3 for every switching sequence: xi_0 >= 1, xi_kN >= 1-1/b, block products >= I_1(w) "
       f"({n_seq} switching sequences)", ok_seq)
report("Step 3: internal iff t <= M_k (Case 2); all external and k <= L-1 if B_k has no switching point "
       "(Case 1); external factors >= b-1", ok_class)
print("RESULT check_lemma84:", "PASS" if ok_all else "FAIL")
