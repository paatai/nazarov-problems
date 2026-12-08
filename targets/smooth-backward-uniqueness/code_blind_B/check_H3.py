"""Numerical sanity checks for H2 (Euler operator bound) and H3 (the sequence l! (log(l+e))^l).
Evidence only; every inequality checked here is proved by hand in blind_reconstruction_B.md.
"""
from mpmath import mp, mpf, log, factorial, stirling2, zeta

mp.dps = 40
E = mp.e


def log_m(l):  # log m_l, m_l = (log(l+e))^l
    return l * log(log(l + E))


# (b) strong log-convexity: second differences of log m_l
L = 20000
lm = [log_m(l) for l in range(L + 2)]
second = min(lm[l + 1] - 2 * lm[l] + lm[l - 1] for l in range(1, L + 1))
print("min second difference of log m_l, 1<=l<=%d: %s" % (L, mp.nstr(second, 6)))

# (a) normalisation constants
c = log(1 + E)
M2t = 2 * log(2 + E) ** 2 / c ** 2
print("M_1 = log(1+e) =", mp.nstr(c, 12), "   M~_2 = 2 log(2+e)^2/log(1+e)^2 =", mp.nstr(M2t, 12))

# (c) quasi-analyticity: lower bound (1-delta_l)^(l-1) >= 1 - 1/log(1+e), and partial sums
print("1 - 1/log(1+e) =", mp.nstr(1 - 1 / c, 10))
worst = mpf(1)
S = mpf(0)
checkpoints = {10, 100, 1000, 10000, 100000}
for l in range(1, 100001):
    ratio = (log(l - 1 + E) / log(l + E)) ** (l - 1)
    worst = min(worst, ratio)
    term = ratio / (l * log(l + E))  # = M_{l-1}/M_l
    S += term
    if l in checkpoints:
        print("  l=%6d  sum_{n<=l} M_{n-1}/M_n = %s   loglog(l+e) = %s" %
              (l, mp.nstr(S, 8), mp.nstr(log(log(l + E)), 8)))
print("min_{l<=1e5} (1-delta_l)^(l-1) =", mp.nstr(worst, 10))

# (e1) M_{l+2}/M_l <= e^2 (l+2)^4 <= 21 e^2 4^l
worst1 = mpf(0)
worst2 = mpf(0)
for l in range(0, 3000):
    lm2 = log_m(l + 2) if l + 2 > L + 1 else lm[l + 2]
    r = (l + 1) * (l + 2) * mp.exp(lm2 - lm[l])
    worst1 = max(worst1, r / (E ** 2 * (l + 2) ** 4))
    worst2 = max(worst2, mpf(l + 2) ** 4 / 4 ** l)
print("max_{l<3000} (M_{l+2}/M_l) / (e^2 (l+2)^4) =", mp.nstr(worst1, 8),
      "   max (l+2)^4/4^l =", mp.nstr(worst2, 8))

# (e2) q(r) <= max(1, (er)^sqrt(r), e^{2r/log r}) and log q(r)/r
for r in [3, 10, 30, 100, 300, 1000, 3000]:
    best = max(l * log(mpf(r)) - (mp.log(factorial(l)) + lm[l]) for l in range(0, 4 * r + 10))
    bound = max(mpf(0), mp.sqrt(r) * log(E * r), 2 * r / log(mpf(r)))
    print("  r=%5d  log q(r) = %s   bound = %s   log q(r)/r = %s" %
          (r, mp.nstr(best, 8), mp.nstr(bound, 8), mp.nstr(best / r, 6)))

# H2: sum_j j! S(k,j) <= k^{k+1} and k^{k+1}/k! <= (2e)^k
ok = True
for k in range(1, 41):
    F = sum(factorial(j) * stirling2(k, j) for j in range(1, k + 1))
    if not (F <= mpf(k) ** (k + 1) and mpf(k) ** (k + 1) / factorial(k) <= (2 * E) ** k):
        ok = False
    for j in range(1, k + 1):
        if factorial(j) * stirling2(k, j) > mpf(j) ** k:
            ok = False
print("Euler-operator bounds j!S(k,j) <= j^k, sum <= k^{k+1} <= (2e)^k k!  for k<=40:", ok)

# constants used in H1
z = zeta(mpf(3) / 2)
print("zeta(3/2) =", mp.nstr(z, 10), "  6400 zeta^2 =", mp.nstr(6400 * z ** 2, 8),
      "  128*16/9 =", mp.nstr(mpf(128) * 16 / 9, 8), "  8 sqrt2 * 5/3 =", mp.nstr(8 * mp.sqrt(2) * 5 / 3, 8))
x = mpf(1) / 16
print("sum_{l>=2} l^3 x^{l-2} at x=1/16:", mp.nstr(((1 + 4 * x + x ** 2) * (1 - x) ** -4 - 1) / x, 8))
print("e^2 * (2/64 + 32*(25/16+1/64)/1600) =", mp.nstr(E ** 2 * (mpf(2) / 64 + 32 * (mpf(25) / 16 + mpf(1) / 64) / 1600), 8))
