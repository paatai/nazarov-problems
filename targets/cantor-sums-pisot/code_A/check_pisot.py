# Curated by Paata Ivanisvili
"""Checks for constructor_A.md (N190(b), Pisot ratios).  Not part of the proofs.

(1) Theorem 2: Lambda(P) from the coefficients of 1/P on |z| = 1 (FFT) against the closed formulas.
(2) Theorem 1, containment: for lambda = s_l/t_k and random x in C_a, y in C_b (300-digit arithmetic)
    t_k*(x + lambda*y) mod 1 lies in an arc of length Lambda_1 + Lambda_2 < 1 given by the residues.
(3) Count of the pairs of Pisot numbers of degree <= 2 (both > 2, multiplicatively independent,
    d_a + d_b > 1) that are decided by Theorem 1, by Remark 2 with multipliers
    c = (u+v*theta)/P'(theta), |u|,|v| <= 6, by Theorem 5, or by none of them (floating point).
(4) For the pairs left over: is the set S_1 + S_2 of Section 7 the whole circle for the smallest
    multipliers?  (floating point, resolution 1e-4)
"""
import itertools
import math
import random

import numpy as np
from mpmath import mp, mpf, floor, polyroots, polyval

mp.dps = 300


def lam_fft(P, M=1 << 15):
    z = np.exp(2j * np.pi * np.arange(M) / M)
    return float(np.abs(np.fft.fft(1 / np.polyval(P, z)) / M).sum())


def part1():
    for P, name, exact in [
        ([1, -3], "3", 1 / 2),
        ([1, -4], "4", 1 / 3),
        ([1, -4, 1], "2+sqrt3", 1 / 2),
        ([1, -5, 1], "(5+sqrt21)/2", 1 / 3),
        ([1, -3, -1], "(3+sqrt13)/2", 3 / (13 - 2 * 13 ** 0.5)),
        ([1, -4, -1], "2+sqrt5", 4 / (20 - 2 * 20 ** 0.5)),
    ]:
        v = lam_fft(P)
        assert abs(v - exact) < 1e-9, (name, v, exact)
        print(f"Lambda({name}) = {v:.9f} (formula {exact:.9f})")
    for A, eps in ((5, 1), (5, -1), (4, 1)):
        vals = [lam_fft([1, -A] + [0] * (D - 2) + [eps]) for D in range(2, 12)]
        assert max(vals) <= 1 / (A - 2) + 1e-9
        print(f"x^D-{A}x^(D-1){eps:+d}, D=2..11: max Lambda = {max(vals):.6f} <= 1/{A-2}")


def nearest(x):
    r = x - floor(x)
    return r - 1 if r > mpf(1) / 2 else r


def part2():
    rng = random.Random(1)
    cases = [([1, -4], [1, -4, 1]), ([1, -3], [1, -5, 0, 0, 1]), ([1, -3], [1, -5, 0, -1]),
             ([1, -3, -1], [1, -4, -1]), ([1, -3], [1, -4])]
    for P1, P2 in cases:
        data = []
        for P in (P1, P2):
            P = [mpf(v) for v in P]
            th = max((r.real for r in polyroots(P, maxsteps=400, extraprec=2000)))
            D = len(P) - 1
            dP = [P[i] * (D - i) for i in range(D)]
            c = 1 / polyval(dP, th)
            res = [nearest(c * th ** n) for n in range(-250, 250)]
            data.append((th, c, sum(r for r in res if r < 0), sum(r for r in res if r > 0)))
        (t1, c1, m1, p1), (t2, c2, m2, p2) = data
        L = p1 - m1 + p2 - m2
        assert L < 1
        a, b = 1 / t1, 1 / t2
        worst = mpf(0)
        for k, l in ((7, 5), (20, 17), (33, 40)):
            tk = c1 * t1 ** k / (1 - a)
            sl = c2 * t2 ** l / (1 - b)
            lam = sl / tk
            for _ in range(200):
                x = (1 - a) * sum(a ** j for j in range(400) if rng.random() < 0.5)
                y = (1 - b) * sum(b ** j for j in range(400) if rng.random() < 0.5)
                w = tk * (x + lam * y) - (m1 + m2)
                w -= floor(w)
                worst = max(worst, w if w < 1 - mpf(10) ** -30 else mpf(0))
        assert worst <= L + mpf(10) ** -40
        print(f"P1={P1}, P2={P2}: L1+L2 = {float(L):.6f}; largest position in the arc {float(worst):.6f}")


def pisots(maxth):
    out = [(float(N), 0.0, (N,)) for N in range(3, int(maxth) + 1)]
    for A in range(1, int(maxth) + 3):
        for B in range(-A, A + 1):
            D = A * A - 4 * B
            if B == 0 or D <= 0 or math.isqrt(D) ** 2 == D:
                continue
            th = (A + math.sqrt(D)) / 2
            if 2 < th <= maxth and abs(A - th) < 1:
                out.append((th, A - th, (A, B)))
    return sorted(out)


def multipliers(th, tc, tag, R=6):
    """list of (sum of |residues|, residues) for c = (u+v*theta)/P'(theta), smallest sums first"""
    out = {}
    for u in range(0, R + 1):
        for v in (range(-R, R + 1) if len(tag) == 2 else [0]):
            if (u, v) == (0, 0):
                continue
            if len(tag) == 1:
                r = [u * th ** (-n) for n in range(1, 60)]
            else:
                c, s = (u + v * th) / (th - tc), (u + v * tc) / (tc - th)
                r = [c * th ** (-n) for n in range(1, 60)] + [-s * tc ** n for n in range(400)]
            r = [x - round(x) for x in r]
            out.setdefault(round(sum(map(abs, r)), 9), r)
    return sorted(out.items(), key=lambda t: t[0])


def lam_direct(th, tc, tag):
    if len(tag) == 1:
        return 1 / (th - 1)
    return (1 / (th - 1) + 1 / (1 - abs(tc))) / abs(th - tc)


def gap(res, delta=2e-5):
    """largest gap of {sum of a subset of res} mod 1 at resolution delta (0.0 if none is seen)"""
    small = [r for r in res if abs(r) < delta]
    a = np.array([sum(r for r in small if r < 0) - 1e-9])
    b = np.array([sum(r for r in small if r > 0) + 1e-9])

    def merge(a, b):
        i = np.argsort(a)
        a, b = a[i], np.maximum.accumulate(b[i])
        st = np.nonzero(np.concatenate([[True], a[1:] > b[:-1]]))[0]
        return a[st], b[np.concatenate([st[1:] - 1, [len(a) - 1]])]

    for r in sorted((r for r in res if abs(r) >= delta), key=abs):
        a, b = merge(np.concatenate([a, a + r]), np.concatenate([b, b + r]))
    if (b - a).max() >= 1:
        return 0.0
    f = np.floor(a)
    a, b = merge(np.concatenate([a - f - 1, a - f, a - f + 1]), np.concatenate([b - f - 1, b - f, b - f + 1]))
    g = [y - x for x, y in zip(b[:-1], a[1:]) if 0 <= x < 1]
    return max([0.0] + g)


def part3():
    P = pisots(26)
    M = {p[2]: multipliers(*p) for p in P}
    n = {"all": 0, "Theorem 1": 0, "Theorem 1, both integers": 0, "Theorem 1, no integer": 0,
         "Remark 2 only": 0, "Theorem 5": 0, "left over": 0}
    left = []
    for p, q in itertools.combinations(P, 2):
        if math.log(2) / math.log(p[0]) + math.log(2) / math.log(q[0]) <= 1:
            continue
        rat = math.log(q[0]) / math.log(p[0])
        if any(abs(rat * k - round(rat * k)) < 1e-9 for k in range(1, 13)):
            continue
        n["all"] += 1
        ints = (len(p[2]) == 1) + (len(q[2]) == 1)
        if (p[0] - 2) * (q[0] - 2) <= 1:
            n["Theorem 5"] += 1
        elif lam_direct(*p) + lam_direct(*q) < 1 - 1e-9:
            n["Theorem 1"] += 1
            n["Theorem 1, both integers"] += ints == 2
            n["Theorem 1, no integer"] += ints == 0
        elif M[p[2]][0][0] + M[q[2]][0][0] < 1 - 1e-9:
            n["Remark 2 only"] += 1
        else:
            n["left over"] += 1
            left.append((p, q))
    print("pairs of Pisot numbers of degree <= 2 with d_a+d_b > 1:", n)
    return left, M


def part4(left, M):
    assert abs(gap(M[(3,)][0][1] + M[(4,)][0][1]) - 1 / 6) < 1e-4
    assert abs(gap(M[(3, -1)][0][1] + M[(4, -1)][0][1]) - (1 - 0.8800368)) < 1e-4
    seen = 0
    for p, q in left:
        seen += any(gap(r1 + r2) > 1e-4 for _, r1 in M[p[2]][:4] for _, r2 in M[q[2]][:4])
    print(f"left-over pairs for which a gap of S_1+S_2 is seen: {seen} of {len(left)}")


if __name__ == "__main__":
    part1()
    part2()
    part4(*part3())
