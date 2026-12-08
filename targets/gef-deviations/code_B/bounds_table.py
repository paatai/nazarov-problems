"""Constructor B (N078): numerical illustrations for constructor_B.md (evidence only).

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 bounds_table.py > bounds_out.txt

(A) Lemma R(b): exact log P(E_m) (independent coordinates) versus the proved bound -m^2 log(sqrt(m)/t1) - m log_+(1/t1).
(B) Lemma R(a): sup over |z| in {t1, t2, (t1+t2)/2} of |Phi - xi_m e_m| / |xi_m e_m| for coefficients on the boundary of E_m
    (|xi_n| = y_n, |xi_m| = 1, |xi_{m+j}| = j+1) with random phases; the proof gives <= 1/3 + 23/121 = 0.5234.
(C) Example h(z) = (1-|z|^2)_+^3: M_+ = 1, ||h||_1 = pi/4, R_0 = 1.01, omega(delta) = 1-(1-delta^2)^3.
    Limits as r -> infinity with Q = lambda/r^2 fixed of the explicit bounds for -log P / [(lambda/M)^2 log(sqrt(lambda)/r)]:
    lower = max_eps (Lemma U), upper = min_delta (Proposition L).
"""
import math
import random
import mpmath as mp

mp.mp.dps = 50
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


# (A) exact log P(E_m)
say("(A) Lemma R(b): exact log P(E_m) vs bound")
for (m, t1) in [(80, 0.5), (100, 0.2), (200, 1.0), (400, 1.2), (1000, 2.0), (3000, 4.0)]:
    lp = mp.mpf(-1)  # P(|xi_m| >= 1) = e^{-1}
    lmf = mp.log(mp.factorial(m))
    for n in range(m):
        ly2 = 2 * (-mp.log(3 * m) + (m - n) * mp.log(t1)) + mp.log(mp.factorial(n)) - lmf  # log y_n^2
        lp += mp.log(-mp.expm1(-mp.e ** ly2))
    lp += mp.nsum(lambda j: mp.log(1 - mp.e ** (-(j + 1) ** 2)), [1, mp.inf])
    bound = -m * m * mp.log(mp.sqrt(m) / t1) - m * max(0.0, -math.log(t1))
    say("   m =", m, " t1 =", t1, " exact log P =", mp.nstr(lp, 10), " bound =", mp.nstr(bound, 10),
        " exact - bound =", mp.nstr(lp - bound, 6), " (must be >= 0)")

# (B) Rouche ratio for boundary coefficients
say("(B) Lemma R(a): max ratio |Phi - xi_m e_m|/|xi_m e_m| on circles (bound 0.5234)")
random.seed(1)
for (m, t1, t2) in [(100, 0.2, math.sqrt(100 / 144)), (400, 1.2, math.sqrt(400 / 144)), (900, 0.7, 2.5)]:
    J = 120
    lmf = mp.log(mp.factorial(m))
    worst = mp.mpf(0)
    for trial in range(3):
        coef = {}
        for n in range(m):
            ly = -mp.log(3 * m) + (m - n) * mp.log(t1) + (mp.log(mp.factorial(n)) - lmf) / 2
            coef[n] = mp.e ** ly * mp.expjpi(2 * random.random())
        coef[m] = mp.expjpi(2 * random.random())
        for j in range(1, J + 1):
            coef[m + j] = (j + 1) * mp.expjpi(2 * random.random())
        for t in [t1, 0.5 * (t1 + t2), t2]:
            for k in range(24):
                z = t * mp.expjpi(2 * k / 24 + 0.013 * trial)
                main = coef[m] * z ** m / mp.sqrt(mp.factorial(m))
                rest = mp.mpf(0)
                for n, c in coef.items():
                    if n != m:
                        rest += c * z ** n / mp.sqrt(mp.factorial(n))
                worst = max(worst, abs(rest) / abs(main))
    say("   m =", m, " t1 =", round(t1, 4), " t2 =", round(t2, 4), " max ratio over samples =", mp.nstr(worst, 6))

# (C) example bound table
say("(C) example h = (1-|z|^2)_+^3, limits r -> infinity at fixed Q of the explicit bounds on -log P / D")
M, H1, R0 = mp.mpf(1), mp.pi / 4, mp.mpf("1.01")


def lower_ratio(Q):
    ell = (Q - H1 / mp.pi) / M
    Linf = ell / R0 ** 2
    best = mp.mpf("-inf")
    for k in range(1, 4001):
        eps = mp.mpf(k) / 8000  # eps in (0, 1/2]
        val = ell ** 2 * ((mp.mpf(1) / 2 - 2 * eps) * mp.log(Linf) - (mp.mpf(3) / 4 + mp.log(1 / eps) + 2 * eps))
        best = max(best, val)
    # also eps = 1/log L (good for huge L)
    eps = 1 / mp.log(Linf)
    if eps <= 0.5:
        best = max(best, ell ** 2 * ((mp.mpf(1) / 2 - 2 * eps) * mp.log(Linf) - (mp.mpf(3) / 4 + mp.log(1 / eps) + 2 * eps)))
    return best / ((Q / M) ** 2 * mp.log(Q) / 2)


def upper_ratio(Q):
    best = mp.mpf("inf")
    cands = [mp.mpf(k) / 400 for k in range(1, 401)] + [mp.power(mp.log(Q), -0.5) * mp.mpf(s) / 10 for s in range(1, 40)]
    for d in cands:
        if d <= 0 or d > 1:
            continue
        om = 1 - (1 - d * d) ** 3
        if om >= M:
            continue
        nu = (Q + H1 / mp.pi) / (M - om)
        if nu < 576 * R0 ** 2:
            continue
        val = nu ** 2 * (mp.log(nu) / 2 + mp.log(1 / d))
        best = min(best, val)
    return best / ((Q / M) ** 2 * mp.log(Q) / 2)


for e in [4, 6, 10, 20, 50, 100, 300, 1000, 10000]:
    Q = mp.mpf(10) ** e
    lo, up = lower_ratio(Q), upper_ratio(Q)
    say("   Q = 1e%d" % e, " lower =", mp.nstr(lo, 6), " upper =", mp.nstr(up, 6),
        " loglogQ/logQ =", mp.nstr(mp.log(mp.log(Q)) / mp.log(Q), 4))

with open(__file__.replace("bounds_table.py", "bounds_out.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
