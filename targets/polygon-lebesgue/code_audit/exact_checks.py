"""Hostile audit: exact (rational-arithmetic) checks of the algebraic identities in constructor_A.md.

1. Lemma 1: {pv/q} = w0 + sum_{k=1}^{q-1} w_k e(-pkv/q), w_k = 1/(q(e(k/q)-1)), w0 = (q-1)/(2q)
   (checked in exact cyclotomic-free form: we compare floating values with mpmath at 50 digits).
2. Lemma 2: {alpha v} - {pv/q} = gamma v + 1[q|v, v>0, gamma<0] for 0<=v<=lam<q_{n+1}, alpha irrational
   (checked with exact rationals alpha = long convergent, i.e. alpha replaced by p_N/q_N with N >> n).
3. Lemma 4: min_{0<d<q_n} d ||d p_n/q_n|| >= 1/(A_n+2), exact integers.
4. Theorem 1' formula: {pm/q + theta} = (w0 + beta0/q) + sum_k w_k e(-k j0/q) e(-m x_k).
5. Lemma 2': {alpha m + theta} = {pm/q+theta} + gamma m - 1_{P+}(m) + 1_{P-}(m) for |m| <= B < q_{n+1}.
Usage: python3 exact_checks.py
"""
from fractions import Fraction as Fr
import math
import random
import mpmath as mp

mp.mp.dps = 50


def mpq(x):
    x = Fr(x)
    return mp.mpf(x.numerator) / x.denominator


def frac(x):
    return x - math.floor(x)


def cf_convergents(a):
    p0, q0, p1, q1 = 1, 0, a[0], 1
    out = [(p1, q1)]
    for ai in a[1:]:
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        out.append((p1, q1))
    return out


def lemma1(p, q, vs):
    w0 = mp.mpf(q - 1) / (2 * q)
    err = mp.mpf(0)
    for v in vs:
        s = w0
        for k in range(1, q):
            wk = 1 / (q * (mp.expjpi(2 * mp.mpf(k) / q) - 1))
            s += wk * mp.expjpi(-2 * mp.mpf(p * k * v) / q)
        exact = mp.mpf((p * v) % q) / q
        err = max(err, abs(s - exact))
    return err


def lemma2(a, n, N):
    cv = cf_convergents(a)
    p, q = cv[n]
    qn1 = cv[n + 1][1]
    P, Q = cv[N]
    alpha = Fr(P, Q)  # rational stand-in for the irrational alpha, with N >> n
    gamma = alpha - Fr(p, q)
    bad = 0
    for v in range(0, qn1):
        lhs = frac(alpha * v) - frac(Fr(p * v, q))
        rhs = gamma * v + (1 if (v > 0 and v % q == 0 and gamma < 0) else 0)
        if lhs != rhs:
            bad += 1
    return bad, q, qn1, float(gamma)


def lemma4(a):
    cv = cf_convergents(a)
    worst = math.inf
    for n in range(1, len(cv)):
        p, q = cv[n]
        if q < 2 or q > 200000:
            continue
        A = max(a[1:n + 1])
        m = min(d * min((d * p) % q, q - (d * p) % q) for d in range(1, q))  # = q * min_d d||dp/q||
        worst = min(worst, Fr(m, q) * (A + 2))
    return worst


def thm1prime(p, q, theta, ms):
    j0 = math.floor(q * theta)
    beta0 = q * theta - j0
    w0 = mp.mpf(q - 1) / (2 * q)
    err = mp.mpf(0)
    for m in ms:
        s = w0 + mpq(beta0) / q
        for k in range(1, q):
            wk = 1 / (q * (mp.expjpi(2 * mp.mpf(k) / q) - 1))
            xk = mp.mpf((p * k) % q) / q
            s += wk * mp.expjpi(-2 * mp.mpf(k * j0) / q) * mp.expjpi(-2 * m * xk)
        exact = mpq(frac(Fr(p * m, q) + theta))
        err = max(err, abs(s - exact))
    return err


def lemma2prime(a, n, N, theta, Bfrac=0.999):
    cv = cf_convergents(a)
    p, q = cv[n]
    qn1 = cv[n + 1][1]
    P, Q = cv[N]
    alpha = Fr(P, Q)
    gamma = alpha - Fr(p, q)
    j0 = math.floor(q * theta)
    beta0 = q * theta - j0
    B = int(Bfrac * qn1)
    bad = 0
    for m in range(-B, B + 1):
        r = (p * m + j0) % q
        Pp = (r == q - 1) and (gamma * m >= (1 - beta0) / q)
        Pm = (r == 0) and (gamma * m < -beta0 / q)
        lhs = frac(alpha * m + theta)
        rhs = frac(Fr(p * m, q) + theta) + gamma * m - (1 if Pp else 0) + (1 if Pm else 0)
        if lhs != rhs:
            bad += 1
    return bad, q, qn1, B


if __name__ == "__main__":
    print("# Lemma 1 (50-digit check, all v in 0..2q)")
    for (p, q) in [(1, 2), (2, 3), (3, 7), (5, 13), (8, 21), (13, 34), (7, 60), (34, 55)]:
        print("  p/q=%d/%d  max err = %.2e" % (p, q, float(lemma1(p, q, range(0, 2 * q + 1)))))
    print("# Lemma 2 (exact rationals; alpha := p_N/q_N with N >> n; all 0 <= v < q_{n+1})")
    golden = [0] + [1] * 40
    big = [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 3000, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    mixed = [0, 2, 1, 7, 1, 1, 15, 2, 1, 1, 3, 1, 40, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    for name, a in (("golden", golden), ("big", big), ("mixed", mixed)):
        for n in (4, 6, 9, 10, 12):
            if n + 1 >= len(a) - 5:
                continue
            bad, q, qn1, g = lemma2(a, n, len(a) - 1)
            if qn1 > 400000:
                continue
            print("  %-6s n=%2d q_n=%7d q_n+1=%8d gamma=%+.2e  mismatches=%d" % (name, n, q, qn1, g, bad))
    print("# Lemma 4: min over convergents of (A_n+2) * min_d d||d p_n/q_n||  (must be >= 1)")
    rnd = random.Random(3)
    for name, a in (("golden", golden[:28]), ("big", big), ("mixed", mixed),
                    ("random", [0] + [max(1, int(1 / rnd.random())) for _ in range(30)])):
        w = lemma4(a)
        print("  %-6s worst = %s = %.4f" % (name, w, float(w)))
    print("# Theorem 1' exact formula for the inhomogeneous fractional parts")
    for (p, q, th) in [(3, 7, Fr(1, 3)), (5, 13, Fr(7, 10)), (8, 21, Fr(-5, 4)), (13, 34, Fr(314159, 100000))]:
        print("  p/q=%d/%d theta=%s  max err = %.2e" % (p, q, th, float(thm1prime(p, q, th, range(-2 * q, 2 * q + 1)))))
    print("# Lemma 2' case analysis (exact rationals, all |m| <= B ~ q_{n+1})")
    for name, a in (("golden", golden), ("big", big), ("mixed", mixed)):
        for n in (5, 8, 9):
            for th in (Fr(0), Fr(1, 3), Fr(-7, 9), Fr(99, 100)):
                cv = cf_convergents(a)
                if cv[n + 1][1] > 60000:
                    continue
                bad, q, qn1, B = lemma2prime(a, n, len(a) - 1, th)
                print("  %-6s n=%d q=%6d q_n+1=%6d B=%6d theta=%-6s mismatches=%d" % (name, n, q, qn1, B, th, bad))
