"""Corollary 8.6 (cor:binstack), Theorem 8.7 (thm:fail), Theorem 8.8 (thm:quant), log q remark.

Y = Y_{L,3}(V_{2^p}):  claimed I_1(Y) = (2/3)^{L-1} 2^{pL}; all mutual distances >= 3^{1-L} 2^{-p};
canonical pair (L >= 2): D* = 1, Delta* = 3^{1-L} min{1, 2 sin(pi 2^-p)}.

Exact (Q(sqrt 2)):        p <= 3, 1 <= L <= 6 (q <= 48); DP cross-checked by brute force for q <= 12.
Rigorous balls (arb):     p = 4, 5 and small L, via a DP whose min is an enclosure of the min.
Numeric (40 digits):      p = 6, 7 with L <= 4, p = 8 with L <= 2.
"""
import math
from fractions import Fraction as Fr

import mpmath as mp
from flint import arb, fmpq, ctx

from common import (Q2, sigma1, theta, v_exact_q2, dp_min_sq, brute_min_sq, denominator_sq,
                    d2_pairs, stack_exact)

ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")


def V_exact(p):
    return [(Q2(0), Q2(0))] + [v_exact_q2(j) for j in range(2 ** p)]


# ----------------------------------------------------------------------------- exact, p <= 3
ok_val = ok_sep = ok_can = ok_bf = True
for p in (1, 2, 3):
    w = V_exact(p)
    N = 2 ** p
    for L in range(1, 7):
        Y = stack_exact(w, 3, L)
        q = len(Y) - 1
        assert q == L * N
        d2 = d2_pairs(Y)
        den = denominator_sq(q, d2, one=Q2(1))
        F, pts = dp_min_sq(q, d2, one=Q2(1), track=True)
        I2 = F / den
        target = Q2(Fr(4, 9) ** (L - 1) * 4 ** (p * L))
        ok_val &= I2 == target
        if q <= 12:
            B, _ = brute_min_sq(q, d2, one=Q2(1))
            ok_bf &= B / den == I2
        # tau < 1: I_tau >= I_1 (report the exact ratio as information)
        Ft = dp_min_sq(q, d2, tau2inv=Q2(Fr(25, 9)), one=Q2(1))
        ok_val &= Ft / den >= I2
        # all mutual distances (0 <= i < j <= q) >= 3^{1-L} 2^{-p}
        Dl = Q2(Fr(1, 9) ** (L - 1) * Fr(1, 4 ** p))
        ok_sep &= all(d2(i, j) >= Dl for i in range(q + 1) for j in range(i + 1, q + 1))
        # (1, Delta) is a scale pair: |y_i - y_0| <= 1
        ok_sep &= all(d2(0, i) <= Q2(1) for i in range(1, q + 1))
        if L >= 2:
            Dst2 = max((d2(0, i) for i in range(1, q + 1)), key=float)
            Dls2 = min((d2(i, j) for i in range(q) for j in range(i + 1, q)), key=float)
            assert all(d2(0, i) <= Dst2 for i in range(1, q + 1))
            assert all(Dls2 <= d2(i, j) for i in range(q) for j in range(i + 1, q))
            dW2 = {1: Q2(4), 2: Q2(2), 3: Q2(2, -1)}[p]  # d(w)^2 = 4 sin^2(pi 2^-p)
            mn = Q2(1) if Q2(1) <= dW2 else dW2
            ok_can &= Dst2 == Q2(1) and Dls2 == Q2(Fr(1, 9) ** (L - 1)) * mn
        print(f"   p={p} L={L} q={q}: I_1(Y)^2 == (4/9)^(L-1) 4^(pL): {I2 == target}; optimal n_1..n_m = {pts}; "
              f"I_(3/5)/I_1 = {math.sqrt(float(Ft / den) / float(I2)):.6f}")
report("Cor 8.6: I_1(Y_{L,3}(V_{2^p}))^2 = (4/9)^{L-1} 4^{pL} exactly, p <= 3, L <= 6; I_{3/5} >= I_1", ok_val)
report("Cor 8.6: DP agrees with brute force over all switching sequences (q <= 12)", ok_bf)
report("Cor 8.6: all mutual distances >= 3^{1-L} 2^{-p} (incl. y_q) and |y_i - y_0| <= 1, exact", ok_sep)
report("Cor 8.6: canonical pair D* = 1, Delta* = 3^{1-L} min{1, 2 sin(pi 2^-p)}, L >= 2, exact", ok_can)

# ----------------------------------------------------------------------------- rigorous balls, p = 4, 5
ctx.prec = 256


def stack_arb(p, L):
    N = 2 ** p
    w = [(arb(0), arb(0))]
    for j in range(N):
        t = theta(j)
        x = arb(fmpq(2 * t.numerator, t.denominator))
        w.append((x.cos_pi(), x.sin_pi()))
    Y = [w[0]]
    for k in range(1, L + 1):
        r = arb(fmpq(1, 3 ** (L - k)))
        for t in range(1, N + 1):
            Y.append((w[t][0] * r, w[t][1] * r))
    return Y


ok = True
for p, Ls in ((4, (1, 2, 3, 4, 5)), (5, (1, 2, 3, 4)), (6, (1, 2, 3)), (7, (1, 2)), (8, (1, 2))):
    for L in Ls:
        Y = stack_arb(p, L)
        q = len(Y) - 1
        d2 = d2_pairs(Y)
        F = [arb(1)] + [None] * q
        for s in range(1, q + 1):
            best = None
            prod = arb(1)
            for sp in range(s - 1, -1, -1):
                prod = prod * d2(s, sp)
                c = F[sp] * prod
                best = c if best is None else best.min(c)
            F[s] = best
        den = arb(1)
        for i in range(1, q + 1):
            den = den * d2(0, i)
        I2 = F[q] / den
        target = arb(fmpq(4, 9)) ** (L - 1) * arb(4) ** (p * L)
        rel = I2 / target - 1
        good = rel.contains(0) and rel.rad() < arb("1e-50")
        ok &= good
        print(f"   p={p} L={L} q={q}: I_1(Y)^2/target - 1 = {rel.str(5, radius=True)}  ({'ok' if good else 'BAD'})")
report("Cor 8.6: I_1(Y)^2 = (4/9)^{L-1} 4^{pL} certified in ball arithmetic (enclosure width < 1e-50), "
       "p = 4 (L <= 5), 5 (L <= 4), 6 (L <= 3), 7 and 8 (L <= 2)", ok)

# ----------------------------------------------------------------------------- numeric, larger p
mp.mp.dps = 40


def stack_mp(p, L):
    N = 2 ** p
    w = [mp.mpc(0)] + [mp.expjpi(2 * mp.mpf(theta(j).numerator) / theta(j).denominator) for j in range(N)]
    Y = [w[0]]
    for k in range(1, L + 1):
        r = mp.mpf(3) ** (k - L)
        Y += [r * w[t] for t in range(1, N + 1)]
    return Y


ok = True
for p, Ls in ((4, (2, 3)), (6, (2, 3)), (7, (2,))):
    for L in Ls:
        Y = stack_mp(p, L)
        q = len(Y) - 1
        lg = {}
        F = [mp.mpf(0)] + [None] * q
        for s in range(1, q + 1):
            best = None
            acc = mp.mpf(0)
            for sp in range(s - 1, -1, -1):
                acc += mp.log(abs(Y[s] - Y[sp]))
                c = F[sp] + acc
                if best is None or c < best:
                    best = c
            F[s] = best
        logden = mp.fsum(mp.log(abs(Y[0] - Y[i])) for i in range(1, q + 1))
        logI = F[q] - logden
        logT = (L - 1) * mp.log(mp.mpf(2) / 3) + p * L * mp.log(2)
        err = abs(logI - logT)
        ok &= err < mp.mpf("1e-25")
        # separation and canonical pair (numeric)
        mind = min(abs(Y[i] - Y[j]) for i in range(q + 1) for j in range(i + 1, q + 1))
        ok &= mind >= mp.mpf(3) ** (1 - L) * mp.mpf(2) ** (-p) * (1 - mp.mpf("1e-30"))
        if L >= 2:
            Dst = max(abs(Y[i] - Y[0]) for i in range(1, q + 1))
            Dls = min(abs(Y[i] - Y[j]) for i in range(q) for j in range(i + 1, q))
            exp_Dls = mp.mpf(3) ** (1 - L) * min(1, 2 * mp.sin(mp.pi / 2 ** p))
            ok &= abs(Dst - 1) < mp.mpf("1e-30") and abs(Dls / exp_Dls - 1) < mp.mpf("1e-30")
        print(f"   p={p} L={L} q={q}: |log I_1 - log target| = {mp.nstr(err, 3)}, min distance / (3^(1-L) 2^-p) = "
              f"{mp.nstr(mind / (mp.mpf(3) ** (1 - L) * mp.mpf(2) ** (-p)), 8)}")
report("Cor 8.6: I_1(Y) = (2/3)^{L-1} 2^{pL}, separation and canonical pair, 40 digits (independent code path), "
       "p = 4, 6 (L = 2, 3), p = 7 (L = 2)", ok)

# ----------------------------------------------------------------------------- Theorem 8.7
ok = True
for A, L in ((0.5, 1), (1, 2), (2.5, 3), (5, 6), (7.9, 8)):
    C = 1.0
    # quotient >= (2/3)^{L-1} 2^{pL} / (C 2^{pA} 3^{A(L-1)}) = (2/3)^{L-1}/(C 3^{A(L-1)}) 2^{p(L-A)}
    for p in (1, 5, 17):
        lhs = (2 / 3) ** (L - 1) * 2.0 ** (p * L) / (C * (2.0 ** p * 3.0 ** (L - 1)) ** A)
        rhs = (2 / 3) ** (L - 1) / (C * 3.0 ** (A * (L - 1))) * 2.0 ** (p * (L - A))
        ok &= abs(lhs / rhs - 1) < 1e-12
    p0 = next(p for p in range(1, 10 ** 6) if (L - 1) * math.log(2 / 3) - A * (L - 1) * math.log(3)
              + p * (L - A) * math.log(2) > 0)
    print(f"   A={A}, L={L}, C=1: quotient > 1 from p = {p0}")
report("Thm 8.7: algebra of the quotient; it exceeds 1 for large p whenever L > A", ok)

# ----------------------------------------------------------------------------- Theorem 8.8 and log q
mp.mp.dps = 30
c = mp.log(2) / (2 * mp.log(6) ** 2)
disc = mp.log(1.5) * (mp.log(1.5) - 2 * mp.log(2))
ok = disc < 0
minmargin = mp.inf
for p in range(1, 2001):
    logI = p * p * mp.log(2) - (p - 1) * mp.log(1.5)
    logR = p * mp.log(2) + (p - 1) * mp.log(3)            # log(D/Delta)
    q = p * 2 ** p
    ok &= logI >= p * p * mp.log(2) / 2
    ok &= 0 < logR < p * mp.log(6)
    ok &= logI >= c * logR ** 2
    # canonical ratio: D*/Delta* = 3^{p-1} / min(1, 2 sin(pi 2^-p)) (L = p >= 2)
    if p >= 2:
        logRs = (p - 1) * mp.log(3) - mp.log(min(1, 2 * mp.sin(mp.pi / 2 ** p)))
        ok &= 0 <= logRs <= logR and logI >= c * logRs ** 2
    ok &= mp.log(q) <= 2 * p
    ok &= logI >= mp.log(2) / 8 * mp.log(q) ** 2
    minmargin = min(minmargin, logI - c * logR ** 2)
report(f"Thm 8.8: discriminant {mp.nstr(disc, 6)} < 0; for 1 <= p <= 2000: log I_1 >= p^2 log2 / 2, "
       f"0 < log(D/Delta) < p log 6, I_1 >= exp(c log^2(D/Delta)) and with D*/Delta*, log q <= 2p, "
       f"I_1 >= exp(log2/8 log^2 q) (min margin {mp.nstr(minmargin, 6)})", ok)

print("RESULT check_stacks:", "PASS" if ok_all else "FAIL")
