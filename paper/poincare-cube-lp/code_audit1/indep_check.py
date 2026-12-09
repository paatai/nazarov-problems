"""Paper audit 1 (poincare-cube-lp, version 1): independent checks of the claims marked new in the paper
and of the numbers in Tables 1-2.  Run from paper/poincare-cube-lp/code_audit1/ (reads ../code/ read-only).

(1) Theorem C(a): independent re-certification of f_* on Omega_20001 with mpmath interval arithmetic
    (not arb), on the 57 intervals of the paper, using the unreduced full-level sums over k = 0..n
    (no symmetry or tail formula); minimal gap; R_p <= 0.997375 and kappa_p <= 0.99764 on [1.11, 1.112].
(2) the values file r5_F_n20001_values.txt equals N_j / 10^6.
(3) Table 2 lower-bound columns: s_{p'} and 2^{-1/p} 2/pi to 30 digits, compared with the printed
    (rounded-down) entries; the p = 1 row.
(4) s_p s_{p'} <= 1 on a grid of p in (1,2), the three printed values and (1/s_p - s_{p'})/delta^2.
(5) Theorem A constants: (1-log 2)/2 - 1/48, (W1-W2)/delta at eta = 1/3 on a grid (>= 1/8),
    q(1), q(3/2), the eta = 1/2 threshold p ~ 1.70, the limit radius 0.4457.
(6) misc numbers: sigma, 2 log2(3/2), Remark 7.1(b), majority on 3 bits.
"""
import sys
from fractions import Fraction
from math import comb
import mpmath as mp
from mpmath import iv

CODE = '../code/'

# ---------------------------------------------------------------- (1) and (2)
def load_N():
    return [int(l.split()[0]) for l in open(CODE + 'r5_F_n20001.txt') if l.strip() and not l.startswith('#')]


def part2(N):
    vals = [l.split()[0] for l in open(CODE + 'r5_F_n20001_values.txt') if l.strip()]
    ok = len(vals) == len(N) and all(Fraction(v) == Fraction(Nj, 10**6) for v, Nj in zip(vals, N))
    print(f'(2) r5_F_n20001_values.txt: {len(vals)} lines, equal to N_j/10^6 exactly: {ok}')


def full_terms(N, n=20001, D=10**6):
    """all levels k = 0..n, exact rationals; returns lists of (C(n,k), G_k) and (C(n,k), |F(k)|) and E f."""
    m = (n - 1) // 2
    K = len(N)
    F = [None] * (n + 1)
    for k in range(m + 1, n + 1):
        j = k - m
        F[k] = Fraction(N[j - 1], D) if j <= K else Fraction(1)
    for k in range(m + 1):
        F[k] = -F[n - k]
    tg, tf = [], []
    mean = Fraction(0)
    for k in range(n + 1):
        G = Fraction(0)
        if k >= 1:
            G += k * ((F[k] - F[k - 1]) / 2) ** 2
        if k <= n - 1:
            G += (n - k) * ((F[k] - F[k + 1]) / 2) ** 2
        c = comb(n, k)
        if G:
            tg.append((c, G))
        if F[k]:
            tf.append((c, abs(F[k])))
        mean += c * F[k]
    return tg, tf, mean


def group(terms):
    """merge equal values (exact) to shorten the sums: value -> total binomial weight."""
    d = {}
    for c, v in terms:
        d[v] = d.get(v, 0) + c
    return sorted(d.items())


def ivq(q):
    q = Fraction(q)
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def enclose(tg, tf, n, a, b):
    """upper bound of E|grad f|^p and lower bound of E|f|^p over p in [a,b] (a,b exact rationals)."""
    A, B = ivq(a), ivq(b)
    two_n = iv.mpf(2) ** n
    num = iv.mpf(0)
    for v, c in tg:
        V = ivq(v)
        u1, u2 = V ** (A / 2), V ** (B / 2)
        num += iv.mpf(c) * iv.mpf(max(u1.b, u2.b))
    den = iv.mpf(0)
    for v, c in tf:
        V = ivq(v)
        u1, u2 = V ** A, V ** B
        den += iv.mpf(c) * iv.mpf(min(u1.a, u2.a))
    return (num / two_n).b, (den / two_n).a


def part1(N):
    iv.dps = 30
    n = 20001
    tg, tf, mean = full_terms(N, n)
    print(f'(1) f_* on Omega_{n}: E f_* = {mean} (exact), levels with G>0: {len(tg)}, distinct |F| values: {len(group(tf))}')
    tg, tf = group(tg), group(tf)
    ivals = [(Fraction(1) + Fraction(i - 1, 500), Fraction(1) + Fraction(i, 500)) for i in range(1, 57)]
    ivals.append((Fraction(1112, 1000), Fraction(5561, 5000)))
    assert ivals[0][0] == 1 and ivals[-1][1] == Fraction(11122, 10000)
    assert all(ivals[i][1] == ivals[i + 1][0] for i in range(len(ivals) - 1))
    worst = None
    allok = True
    for a, b in ivals:
        nu, de = enclose(tg, tf, n, a, b)
        gap = de - nu
        ok = gap > 0
        allok &= ok
        if worst is None or gap < worst[0]:
            worst = (gap, a, b, nu, de)
    gap, a, b, nu, de = worst
    print(f'    57 intervals [1+(i-1)/500, 1+i/500], i<=56, and [1.112, 1.1122]: all certified = {allok}')
    print(f'    smallest gap (lower end) = {mp.nstr(mp.mpf(gap.a), 15)} on [{float(a)}, {float(b)}]; >= 0.00225: {gap.a >= iv.mpf("0.00225").b}')
    print(f'    there sup E|grad f|^p <= {mp.nstr(mp.mpf(nu.b), 15)}, inf E|f|^p >= {mp.nstr(mp.mpf(de.a), 15)}')
    # R_p and kappa_p on [1.11, 1.112]
    nu, de = enclose(tg, tf, n, Fraction(111, 100), Fraction(139, 125))
    R = (nu / de)
    print(f'    on [1.11,1.112]: R_p(f_*) <= {mp.nstr(mp.mpf(R.b), 12)}  (<= 0.997375: {R.b <= iv.mpf("0.997375").a})')
    k_up = (iv.mpf('0.997375') ** (iv.mpf(1) / ivq(Fraction(139, 125)))).b
    k_lo_end = (iv.mpf('0.997375') ** (iv.mpf(1) / ivq(Fraction(111, 100)))).b
    print(f'    0.997375^(1/p) at p=1.112: {mp.nstr(mp.mpf(k_up), 12)}, at p=1.11: {mp.nstr(mp.mpf(k_lo_end), 12)}'
          f'  -> kappa_p <= 0.99764 on [1.11,1.112]: {k_up <= iv.mpf("0.99764").a}')
    # direct: sup over the interval of R^(1/p), enclosure with p as an interval
    P = iv.mpf([mp.mpf(111) / 100, mp.mpf(139) / 125])
    kk = ((nu / de) ** (iv.mpf(1) / P)).b
    print(f'    direct enclosure of (N+/D-)^(1/p), p in [1.11,1.112]: <= {mp.nstr(mp.mpf(kk), 12)}')


# ---------------------------------------------------------------- (3), (4)
mp.mp.dps = 30


def N_alpha(alpha, x):
    return mp.hyp1f1(-mp.mpf(alpha) / 2, mp.mpf(1) / 2, mp.mpf(x) ** 2 / 2)


def s(alpha):
    """smallest positive zero of N_alpha: scan from 0 (N_alpha decreases on [0, s_alpha], INV18 Lemma A.1,
    and consecutive zeros are much further apart than the step), then bisect."""
    alpha = mp.mpf(alpha)
    f = lambda x: N_alpha(alpha, x)
    x, h = mp.mpf(0), mp.mpf('0.01')
    while f(x + h) > 0:
        x += h
    return mp.findroot(f, (x, x + h), solver='bisect', tol=mp.mpf(10) ** (-28))


def rdown(x, d=5):
    return mp.floor(x * 10**d) / 10**d


def part3():
    print('(3) Table 2 lower-bound columns (printed value vs 30-digit value; printed must equal round-down)')
    printed = {  # p: (s_{p'}, 2^{-1/p} 2/pi, lower bound) as in main.tex Table 2
        '1.02': ('0.21888', '0.32266', '0.32266'), '1.04': ('0.30515', '0.32690', '0.32690'),
        '1.06': ('0.36858', '0.33104', '0.36858'), '1.08': ('0.41989', '0.33508', '0.41989'),
        '1.1': ('0.46334', '0.33901', '0.46334'), '1.104': ('0.47130', '0.33978', '0.47130'),
        '1.107': ('0.47713', '0.34036', '0.47713'), '1.109': ('0.48095', '0.34075', '0.48095'),
        '1.11': ('0.48284', '0.34094', '0.48284'), '1.111': ('0.48472', '0.34113', '0.48472'),
        '1.1122': ('0.48696', '0.34136', '0.48696')}
    bad = 0
    for ps, (s_pr, b_pr, l_pr) in printed.items():
        p = mp.mpf(ps)
        sp = s(p / (p - 1))
        bp = 2 ** (-1 / p) * 2 / mp.pi
        lb = max(sp, bp)
        okS = mp.mpf(s_pr) == rdown(sp)
        okB = mp.mpf(b_pr) == rdown(bp)
        okL = mp.mpf(l_pr) == rdown(lb)
        bad += (not okS) + (not okB) + (not okL)
        print(f'    p={ps}: s_p\'={mp.nstr(sp, 10)} (printed {s_pr}, ok {okS}); 2^(-1/p)2/pi={mp.nstr(bp, 10)} '
              f'(printed {b_pr}, ok {okB}); max printed {l_pr} ok {okL}')
    print(f'    mismatches: {bad}')
    two_over_pi = 2 / mp.pi
    print(f'    p=1: 2/pi = {mp.nstr(two_over_pi, 12)}: rounded down {rdown(two_over_pi)}, to nearest {mp.nstr(two_over_pi, 5)};'
          f' 2^(-1/1)*2/pi = 1/pi = {mp.nstr(1 / mp.pi, 12)} (rounded down {rdown(1 / mp.pi)})')
    print(f'    a lower bound must be rounded down: kappa_1 >= 2/pi implies kappa_1 >= 0.63661, not kappa_1 >= 0.63662 '
          f'(0.63662 > 2/pi: {mp.mpf("0.63662") > two_over_pi})')


def part4():
    print('(4) s_p * s_{p\'} <= 1')
    worst = mp.mpf(0)
    grid = [mp.mpf(1) + mp.mpf(i) / 200 for i in range(1, 200)]
    for p in grid:
        prod = s(p) * s(p / (p - 1))
        if prod > worst:
            worst, pw = prod, p
    print(f'    grid p = 1.005, 1.010, ..., 1.995: max s_p s_p\' = {mp.nstr(worst, 12)} at p = {mp.nstr(pw, 6)} (< 1)')
    for ps in ['1.1', '1.5', '1.9']:
        p = mp.mpf(ps)
        print(f'    p={ps}: s_p={mp.nstr(s(p), 10)}, s_p\'={mp.nstr(s(p / (p - 1)), 10)}, product={mp.nstr(s(p) * s(p / (p - 1)), 8)}')
    for d in ['1e-2', '1e-3']:
        dl = mp.mpf(d)
        p = 2 - dl
        val = (1 / s(p) - s(p / (p - 1))) / dl ** 2
        print(f'    (1/s_p - s_p\')/delta^2 at delta={d}: {mp.nstr(val, 8)}')


# ---------------------------------------------------------------- (5), (6)
def part5():
    print('(5) Theorem A constants')
    c = (1 - mp.log(2)) / 2 - mp.mpf(1) / 48
    print(f'    (1-log2)/2 - 1/48 = {mp.nstr(c, 12)} (> 0.1325 > 1/8)')
    eta = mp.mpf(1) / 3
    worst = None
    for i in range(1, 1000):
        p = 1 + mp.mpf(i) / 1000
        dl = 2 - p
        W1 = p / 2 * (1 + eta) ** (-dl)
        W2 = (1 - eta) ** (-dl) * (p * (p - 1) / 2 + dl * eta**2 / (6 * (1 - eta**2)))
        r = (W1 - W2) / dl
        if worst is None or r < worst[0]:
            worst = (r, p)
    print(f'    min over p = 1.001..1.999 of (W1-W2)/delta at eta=1/3: {mp.nstr(worst[0], 10)} at p={mp.nstr(worst[1], 5)} (>= 1/8)')
    q = lambda p: p / (2 * mp.sqrt(3)) * (1 + (p - mp.mpf(3) / 2) * mp.log(3)) - p * (p - 1) / 2 - (2 - p) / 18
    print(f'    q(1) = {mp.nstr(q(mp.mpf(1)), 8)}, q(3/2) = {mp.nstr(q(mp.mpf(3) / 2), 8)}, p^2-coefficient = {mp.nstr(mp.log(3) / (2 * mp.sqrt(3)) - mp.mpf(1) / 2, 8)}')
    k = lambda p: p / 2 * mp.power(3, p - 2) - p * (p - 1) / 2 - (2 - p) / 18
    pth = mp.findroot(k, 1.7)
    print(f'    condition (3.3) at eta=1/2 holds up to p = {mp.nstr(pth, 8)} (paper: ~1.70)')
    g = lambda e: mp.log((1 + e) / (1 - e)) + e**2 / (6 * (1 - e**2)) - 1
    print(f'    limit radius as p->2: eta = {mp.nstr(mp.findroot(g, 0.44), 10)} (paper: 0.4457...)')


def part6():
    print('(6) misc')
    sig = (mp.e ** mp.mpf(0.5) * mp.quad(lambda t: mp.e ** (-t**2 / 2), [0, 1]) - 1) / 2
    print(f'    sigma = {mp.nstr(sig, 22)}; e^(1/2) I_0 = {mp.nstr(2 * sig + 1, 22)}')
    print(f'    2 log2(3/2) = {mp.nstr(2 * mp.log(mp.mpf(3) / 2, 2), 10)}')
    for mu in [mp.mpf(1) / 4, mp.mpf('1e-4')]:
        p = mp.mpf('1.5')
        a = 2**p * mu * (1 - mu) * (mu ** (p - 1) + (1 - mu) ** (p - 1))
        b = 1 - abs(1 - 2 * mu) ** p
        print(f'    Remark 7.1(b), p=1.5, mu={mp.nstr(mu, 3)}: E|f-Ef|^p = {mp.nstr(a, 6)}, E|f|^p-|Ef|^p = {mp.nstr(b, 6)}')
    print(f'    slope (2-gamma-log2)/2 = {mp.nstr((2 - mp.euler - mp.log(2)) / 2, 10)}')


if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4', '5', '6']
    N = load_N()
    if '2' in which:
        part2(N)
    if '1' in which:
        part1(N)
    if '3' in which:
        part3()
    if '4' in which:
        part4()
    if '5' in which:
        part5()
    if '6' in which:
        part6()
