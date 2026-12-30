# Curated by Paata Ivanisvili
# VARIANT (auditor's optional remark): Lemma B without the factor Lam in the trace bound, loss C(1+m v/kap_0)Lam + C log(em);
# then v_1 = Q^-2 L^-10 l_0^-6, rho = v_1/Q, x(beta) = Q^-8 L^-17 l_0^-11 (exponent 1/17 instead of 1/21).
# Hostile audit of N234, Theorem P: do all inequalities between the parameters hold at the same time
# for one fixed Q and all beta in (0,1/2], all step sizes M >= Y_0, all y in [sigma_0 M/2, D M],
# and does n >= C beta^{-8} suffice at every place?
# Every inequality used in Sections 3.0-3.7 of the audited text is written out with explicit constants
# (my own derivation of the constants; C_6, C_8, C_9 are not known numerically, they are input parameters).
import sys
from mpmath import mp, mpf, log, exp, quad, inf, pi, ceil, sqrt

mp.dps = 60
A = mpf(316)
C0 = log(2 * A)
C1 = log(32 * A)
C2 = C1 + 4
C7 = 2 * quad(lambda s: (2 + s) ** mpf(0.25) / (pi * (1 + s * s)), [0, 1, 10, 100, 1000, inf])
e = exp(1)
# C_(3) = sup_{tau>0} log(16A(2+tau)) / max(1/2,tau)^{1/8}  (growth outside [0,1], r <= 1)
C3p = max(log(16 * A * (2 + t)) / max(mpf(1) / 2, t) ** mpf(0.125)
          for t in [mpf(k) / 100 for k in range(1, 2000)] + [mpf(10) ** k for k in range(1, 40)])
C10 = max(5 * e ** 3, C1 * e ** 2, C3p * e ** 2)
C11 = max(5 * e, C1, C3p)
C12 = 2 * C10 + 1


def check(L, Q, C6, C8, C9, Cn, verbose=False):
    """returns list of violated inequalities; everything in logarithmic form where numbers are huge"""
    bad = []

    def need(name, cond):
        if not cond:
            bad.append(name)

    beta = 1 / L
    l0 = log(e * L)
    r = beta ** 2 / 1152
    s0 = beta / (32 * C2)
    kap = s0 / 8
    H = mpf(2) ** 21 / kap ** 2
    C4 = max(4 * C0, 8 * log(8 / s0))
    N0 = 16 * C2 * C4 / beta
    D = 240 * C1 * (1 + C4) / beta
    eps = 1 / (8 * (N0 + 2))
    lA = log(A / eps)
    m0 = 500 * C0 * D / s0
    q = ceil(Q * L ** 4 * l0 ** 3)
    need('q in range', q <= 2 * Q * L ** 4 * l0 ** 3)
    Y0 = Q ** 2 * L ** 5 * l0 ** 3
    n0 = C4 * Y0 / s0
    Y1 = Q * L
    Mp = Q ** 3 * L ** 7 * l0 ** 5
    v1 = Q ** -2 * L ** -10 * l0 ** -6
    rho = Q ** -3 * L ** -10 * l0 ** -6
    v2 = Q ** -4 * L ** -7 * l0 ** -5
    x = Q ** -8 * L ** -17 * l0 ** -11
    n = Cn * L ** 8
    lq = log(q)
    # --- 3.0 / [OLD] P0-P4, P6
    need('a1', q >= 4 and 1 + C6 / (q - 3) <= exp(kap / 16))
    need('a2 (3.1)', 2 * q >= log(2 * H * (C2 + 1) ** 2 / r))
    need('a3', rho <= mpf(1) / 8 and x <= rho and x <= mpf(1) / 4)
    # --- 3.2
    need('b1 lengths < r^2/8', log(C2) - 9 * q / 8 < log(r * r / 8))
    need('c2', 7 * q / 32 >= 1)
    need('c3', -q / 8 + log(2 * C2 / r ** 2) / 8 <= 0)
    need('d2', q / 32 - 3 * q / 8 + log(2 * C2 / r ** 2) / 8 <= 0)
    # --- 3.3
    need('e1 |T*| >= 3/4', 5 * rho / min(1 - eps, v1 / 8) <= mpf(1) / 8 and 5 * r <= mpf(1) / 8)
    need('e2 25DM', (1 + e + e ** 2) * 2 / C0 <= 25)
    need('f1', q / 8 >= log(4))
    need('f2 tail in S-thin', log(mpf(13) * C10 * D ** 2 / 50) - 11 * q / 4 <= log(s0 / 200))
    need('f3', log(4 * D / 50) - 11 * q / 4 <= log(mpf(1) / 100))
    p0 = mpf('0.01') * s0 / (s0 / 2 + 2 * C10 * D)
    v = 85 * v1 / p0 ** 2
    need('f5 v<1', v < mpf(1) / 2)
    need('f7', q / 72 >= log(2) and q / 9 >= log(2))
    need('f8 h', log(D / 150) - 11 * q / 4 <= log(mpf(1) / 16))
    need('f9 Lam <= 3q', log(1200 / s0) <= q / 4)
    need('g1', log(2) + q / 36 >= log(H))
    need('h2', log(1 + C10 * D + 2 * D + 2) + log(2) <= q / 9)
    need('i1', q / 16 - q / 17 >= log(H) / 2)
    need('i2', q / 17 >= log(2 + C10 * D))
    need('i4', q / 4 <= 7 * q / 8 and 2 * q - q / 8 >= 5 * q / 4)
    for k in [0, 1, 2, 5, 10, 30, 100, 300]:
        M = Y0 * mpf(10) ** k
        need('d3 k=%d' % k, (8 * (C7 * C11 + 1) / q + 1 / (D * M * e ** 2)) * lA <= mpf(1) / 2)
        need('f6', 9 * (C7 * C10 + 3) / q + 1 / (D * M) <= 1)
        for y in [s0 * M / 2, sqrt(s0 * D / 2) * M, D * M]:
            loss = log(3) + C8 * (1 + 26 * D * M * v * 4) * 3 * q + C8 * log(26 * e * D * M)
            need('f10 Lemma 3(c) k=%d' % k, loss <= mpf('0.03') * y)
            need('f11', y >= 100)
            chi = 6 + 2 * log(2 * H * M)
            need('h1', log(chi) <= mpf('0.05') * y)
            need('h4', log(50 * D * M) <= mpf('0.1') * y)
        need('i3', log(6 + 2 * log(2 * H * M)) + log(2) <= D * M)
        need('i6', log(2 * (m0 + 1)) <= mpf('1.5') * D * M)
        need('i7', s0 * M / 8 >= log(4))
        need('i8 Lemma 5(3) k=%d' % k,
             (m0 + 1) * (8 * (C7 * C12 + 3) * D / q + 1 / M) * lA <= kap / 2)
        need('i9', kap * M / 2 >= log(12))
    # --- 3.5
    need('j1', Mp >= 2 * n0 and Mp >= Y0 and log(2 * n0) + 2 * C0 * n0 <= Mp)
    need('j2', (q / 8 + log(Mp / H)) / 2 >= log(Mp + 2 * C10 * D * Mp + 4))
    need('j3', 14 * D * n0 <= Mp)
    need('j4', 9 * (C7 * C10 + 3) * D / q + 1 / Mp <= 1)
    need('j4b (0.1) for M\'', (8 * (C7 * C11 + 1) / q + 1 / (D * Mp)) * lA <= mpf(1) / 2)
    need('j5', D * Mp >= Y1 + log(2))
    need('j6 Theorem B', Y1 > log(16) + C9 * (2 * Mp * v2 + 1) * log(2 * e * Mp) ** 17)
    need('j7', v2 <= mpf(1) / 100)
    # --- 3.6
    need('k0', C4 * Y0 >= n0 * s0 * (1 - mpf(10) ** -40) and n0 >= Y0)
    need('k1', C4 * Y0 >= 16 * Y1 and Y1 >= 1)
    need('k2', Y1 <= s0 * Y0 / 2)
    need('k3', log((1 + N0) * C2) - 5 * q / 4 <= log(r / 2))
    need('k4', v2 * rho / 8 > x)
    need('k5', D / 2 >= C4 / 4 and D >= C4 + 1)
    need('k6', (8 / s0) * exp(-C4 / 4) <= 1)
    # --- 3.7
    Coff = max(C1, max(log(16 * A * (2 + t)) / (1 + sqrt(t)) for t in [mpf(k) / 10 for k in range(0, 500)]))
    need('l1', log(48 * Coff * beta / (8 * r)) - 3 * q <= log(beta / 16))
    pp0 = 3 * beta / (8 * C1)
    vv = 5 * 2 * 17 * 2 / pp0 ** 2 * rho * 2          # |J| = 1-5r >= 1/2
    need('l2', vv < mpf(1) / 2)
    need('l3', log(48 / beta) <= q)
    need('l4 Lemma 8', C8 * (1 + 2 * n * vv / r) * 4 * q + C8 * log(e * n) <= beta * n / 2)
    # --- conditions on n
    need('n1 M\' <= C2 n', Mp <= C2 * n)
    need('n2 b >= 2', n > 2 * e * D * n0)
    need('n3 Y1', Y1 < beta * n / 8)
    need('n4 K n e^{-7n}', 2 * q + log(n) <= 7 * n)
    need('n5 (n3)', log(2 * n * (7 + 2 * log(2 * H * n))) <= beta * n)
    need('n6 (n4)', log(30 * n ** 2) <= beta * n / 2)
    return bad


Ls = [mpf(2), mpf('2.5'), mpf(3), mpf(5), mpf(10)] + [mpf(10) ** k for k in (2, 3, 4, 5, 6, 7, 8, 10, 15, 20, 30, 50, 100, 200, 1000)]
print('C7 = %s, C10 = %s, C11 = %s, C12 = %s' % tuple(mp.nstr(z, 6) for z in (C7, C10, C11, C12)))
for (C6, C8, C9) in [(100, 10 ** 3, 10 ** 3), (10 ** 6, 10 ** 12, 10 ** 12)]:
    found = None
    for kQ in range(1, 400):
        Q = mpf(10) ** kQ
        # C in n >= C beta^{-8}:  try Cn = Q^4
        Cn = Q ** 4
        fails = {}
        for L in Ls:
            b = check(L, Q, mpf(C6), mpf(C8), mpf(C9), Cn)
            if b:
                fails[mp.nstr(L, 4)] = b
        if not fails:
            found = kQ
            break
        last = fails
    print('C6=%g C8=%g C9=%g : all inequalities hold for Q = 10^%s on the whole L-grid (n = Q^4 L^8)' % (C6, C8, C9, found))
    if found and found > 1:
        some = sorted(set(n for v in last.values() for n in v))
        print('   last inequalities to fail at Q = 10^%d: %s' % (found - 1, some))
