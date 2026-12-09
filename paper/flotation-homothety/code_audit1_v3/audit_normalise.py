"""Paper audit 1 (version 3): independent evaluation of the normalisation constants C_M of Lemma 5.13, eq. (5.6).

Written from the text of Step 4 of the proof, not from code/chain_interval.py.  Differences: the incomplete Bell
polynomials are obtained from their generating function, sum_n B_{n,k} t^n/n! = (sum_j x_j t^j/j!)^k / k!, by
truncated power-series multiplication (not by the recurrence used in the paper); mpmath iv, 35 digits.
Checks: C_4 at s = 2.65 against 357.6; C_9 at s = 2.80 against 1.739e8 and gamma = 2e-6/C_9 >= 1.15e-14;
the monotonicity of C_M(eta)/eta... (the bound divided by eta) in eta on a grid; the best s for M = 4 and 9.
"""
import math
from mpmath import iv, mpf

iv.dps = 35


def cosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def sinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def bell_gf(M, x):
    """B[n][k], 0 <= k <= n <= M, via powers of X(t) = sum_{j=1}^M x_j t^j / j!  (x[1..M] intervals)"""
    X = [iv.mpf(0)] + [x[j] / math.factorial(j) for j in range(1, M + 1)]
    B = [[iv.mpf(0)] * (M + 1) for _ in range(M + 1)]
    power = [iv.mpf(1)] + [iv.mpf(0)] * M        # X^0
    for k in range(0, M + 1):
        for n in range(k, M + 1):
            B[n][k] = power[n] * math.factorial(n) / math.factorial(k)
        new = [iv.mpf(0)] * (M + 1)               # power <- power * X, truncated at degree M
        for i in range(M + 1):
            if power[i] == 0:
                continue
            for j in range(1, M + 1 - i):
                new[i + j] += power[i] * X[j]
        power = new
    return B


def upper(z):
    return mpf(z.b)


def bound(M, eta, s):
    """the right-hand side of (5.6) with nu = 3 eta, divided by eta (an interval)"""
    eta = iv.mpf(eta)
    s = iv.mpf(s)
    nu = 3 * eta
    W0 = (cosh(2 * nu) - 1) + sinh(2 * nu)
    Ws = (cosh(2 * nu) - 1) + sinh(2 * nu) * cosh(s)
    assert upper(Ws) < 1
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Ma = Ws / (1 + iv.sqrt(1 - Ws))
    Mt0 = W0 / (1 - W0)
    Mt = Ws / (1 - Ws)
    h = s / 2
    alpha = [1 + Ma0] + [math.factorial(j) * Ma / h ** j for j in range(1, M + 1)]
    x = [None, 1 + Mt0] + [math.factorial(j) * Mt / h ** j for j in range(1, M)]     # x_{j+1} = j! M_t / (s/2)^j
    B = bell_gf(M, x)
    cands = [sum((B[n][k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)]
    beta = max(cands, key=upper)
    Lc = [sum((math.comb(n, k) * alpha[n - k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)]
    L = max(Lc, key=upper)
    A = Ma0 + sum(alpha[1:], iv.mpf(0))
    m0 = Ma0 + (1 + Ma0) * eta
    assert upper(m0) < 1
    rhs = (A + L * beta * eta + m0) / (1 - m0)
    return rhs / eta, dict(Ws=Ws, A=A / eta, L=L, beta=beta, m0=m0)


# sanity check of bell_gf against the closed forms B_{n,1} = x_n, B_{n,n} = x_1^n, B_{4,2} = 4x1x3 + 3x2^2
xs = [None] + [iv.mpf(v) for v in (2, 3, 5, 7, 11)]
Bt = bell_gf(5, xs)
assert all(abs(upper(Bt[n][1]) - upper(xs[n])) < 1e-25 for n in range(1, 6))
assert all(abs(upper(Bt[n][n]) - 2 ** n) < 1e-25 for n in range(1, 6))
assert abs(upper(Bt[4][2]) - (4 * 2 * 5 + 3 * 9)) < 1e-25
assert abs(upper(Bt[5][2]) - (5 * 2 * 7 + 10 * 3 * 5)) < 1e-25          # 5 x1 x4 + 10 x2 x3

C4, p4 = bound(4, '0.01', '2.65')
print("M = 4, eta = 0.01, s = 2.65: W_s <= %.6f, A_4/eta <= %.4f, L_4 <= %.4f, beta_4 <= %.4f, m_0 <= %.6f, C_4 <= %.4f; <= 357.6: %s"
      % (upper(p4['Ws']), upper(p4['A']), upper(p4['L']), upper(p4['beta']), upper(p4['m0']), upper(C4), upper(C4) <= 357.6))
C9, p9 = bound(9, '0.01', '2.80')
gam = iv.mpf('2e-6') / iv.mpf('1.739e8')
print("M = 9, eta = 0.01, s = 2.80: W_s <= %.6f, C_9 <= %.6e; <= 1.739e8: %s; 2e-6/1.739e8 >= %.6e >= 1.15e-14: %s"
      % (upper(p9['Ws']), upper(C9), upper(C9) <= mpf('1.739e8'), mpf(gam.a), mpf(gam.a) >= mpf('1.15e-14')))

# monotonicity of the bound/eta in eta (grid), at the fixed s used in the paper
for M, s in ((4, '2.65'), (9, '2.80')):
    grid = [mpf(10) ** (-e / 4) for e in range(8, 61)]      # eta from 1e-2 down to 1e-15
    vals = [upper(bound(M, str(g), s)[0]) for g in grid]
    mono = all(vals[i] >= vals[i + 1] - mpf('1e-20') * vals[i] for i in range(len(vals) - 1))
    print("M = %d, s = %s: bound/eta is non-increasing as eta decreases from 1e-2 to 1e-15 (53 grid points): %s; value at 1e-15: %.4f"
          % (M, s, mono, vals[-1]))

# best s (coarse scan), for information
for M in (4, 9):
    best = min(((upper(bound(M, '0.01', '%.3f' % (2.0 + 0.01 * i))[0]), 2.0 + 0.01 * i) for i in range(0, 120)
                if True), key=lambda t: t[0])
    print("M = %d: smallest bound over s in {2.00, 2.01, ..., 3.19}: %.6g at s = %.2f" % (M, best[0], best[1]))
