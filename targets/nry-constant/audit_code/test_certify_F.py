"""Sanity / mutation tests for the audit certificate certify_F.py (evidence that the certificate code can fail).

M1: the Taylor-form range bounds enclose the true range (dense sampling, exact rationals) for the actual polynomials
    and for random polynomials on random boxes, including boxes straddling zeros.
M2: Part B with D replaced by D - 1e-3 must FAIL (the true minimum of D outside I* is about 9.8e-4).
M3: Part C with beta replaced by beta - 0.05 must FAIL (then Phi < 0 for small c > 0 near p*, since beta(p*) = 0.0273).
M4: Part C with beta replaced by beta - 0.02: unknown truth; we report the outcome and check it by brute force sampling.
"""
import random
from gmpy2 import mpq
import sympy as sp
import certify_F as cf

random.seed(1)


def ev(P, s, t, k):
    tot = mpq(0)
    for e, cd in P.items():
        for (i, j), v in cd.items():
            tot += v * k ** e * s ** i * t ** j
    return tot


def M1(ntrials=300, grid=9):
    polys = [cf.coeffs(e, (cf.S, cf.Tt)) for e in (cf.beta, cf.G2, cf.G3a, cf.G3b, cf.alpha)]
    bad = 0
    for trial in range(ntrials):
        if trial < 200:
            P = random.choice(polys)
        else:  # random polynomial of bidegree (4,4) with kappa powers 0..2
            P = {e: {(i, j): mpq(random.randint(-50, 50), random.randint(1, 9)) for i in range(5) for j in range(5)} for e in range(3)}
        s0 = mpq(random.randint(0, 1600), 100)
        t0 = mpq(random.randint(0, 100), 100)
        ws = mpq(random.randint(1, 400), 1000)
        wt = mpq(random.randint(1, 300), 1000)
        box = ((s0, s0 + ws), (t0, t0 + wt))
        lo, hi = cf.bounds2(P, box)
        for i in range(grid):
            for j in range(grid):
                s = s0 + ws * i / (grid - 1)
                t = t0 + wt * j / (grid - 1)
                for k in (cf.KL, cf.KH):
                    v = ev(P, s, t, k)
                    if not (lo <= v <= hi):
                        bad += 1
    print("M1: enclosure violations in %d random boxes x %d samples: %d" % (ntrials, grid * grid * 2, bad))
    assert bad == 0


def expect_fail(fn, label):
    try:
        fn()
    except AssertionError as e:
        print("%s: FAILED as expected (%s)" % (label, str(e)[:90]))
        return True
    print("%s: PASSED (!)" % label)
    return False


if __name__ == "__main__":
    M1()
    assert expect_fail(lambda: cf.part_B(D_shift=sp.Rational(1, 1000)), "M2 (Part B with D - 1e-3)")
    assert expect_fail(lambda: cf.part_C(beta_shift=sp.Rational(5, 100)), "M3 (Part C with beta - 0.05)")
    r = expect_fail(lambda: cf.part_C(beta_shift=sp.Rational(2, 100)), "M4 (Part C with beta - 0.02)")
    # brute-force check of the M4 truth near p*: min over c in [0, cmax] of alpha + (beta-0.02) c + 3c^2
    import mpmath as mp
    f_al = sp.lambdify((cf.S, cf.Tt, cf.K), cf.alpha, 'mpmath')
    f_be = sp.lambdify((cf.S, cf.Tt, cf.K), cf.beta, 'mpmath')
    k = mp.mpf(int(cf.KL.numerator)) / int(cf.KL.denominator)
    worst = mp.mpf(1)
    for i in range(201):
        for j in range(201):
            s = mp.mpf('1.0') + mp.mpf('0.1') * i / 200
            t = mp.mpf('0.17') + mp.mpf('0.1') * j / 200
            al, be = f_al(s, t, k), f_be(s, t, k) - mp.mpf('0.02')
            cv = max(mp.mpf(0), -be / 6)
            worst = min(worst, al + be * cv + 3 * cv ** 2)
    print("M4 brute force: min over grid near p* of min_c Phi_mutated = %s (negative means the mutated claim is false)"
          % mp.nstr(worst, 6))
