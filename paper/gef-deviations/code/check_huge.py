"""Checks of the numerical constants of Section 6 (huge deviations) and computation of Table 2 (single-threaded, a few seconds).

Each line prints a computed value and the inequality that the paper uses; the script exits with an error if a check fails.
Statement and equation numbers refer to the compiled paper. Table 2 is evidence only: no proof depends on it.
"""
import math
import sys

from mpmath import mp, mpf, exp as mexp, log as mlog, e as me, inf, nsum, nprod

mp.dps = 30
FAILED = []


def check(name, ok, detail):
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAILED.append(name)


# (6.2): sum_{k<=N} k log k <= (N+1)^2/2 log(N+1) - (N+1)^2/4 + 1/4 and sum_{n<N} log n! <= N^2/2 log N - N^2/4 + 1/4.
worst1 = worst2 = mpf(-10) ** 9
s1 = s2 = mpf(0)
logfact = mpf(0)
for N in range(1, 20001):
    s1 += N * mlog(N)
    s2 += logfact
    logfact += mlog(N)
    b1 = (N + 1) ** 2 * mlog(N + 1) / 2 - mpf(N + 1) ** 2 / 4 + mpf(1) / 4
    b2 = mpf(N) ** 2 * mlog(N) / 2 - mpf(N) ** 2 / 4 + mpf(1) / 4
    worst1 = max(worst1, s1 - b1)
    worst2 = max(worst2, s2 - b2)
check("(6.2), N <= 20000", worst1 <= 0 and worst2 <= 1e-25,
      f"max(sum k log k - bound) = {float(worst1):.4g}, max(sum log n! - bound) = {float(worst2):.4g}")

# Lemma 6.7(a): sum_{j>=1} (j+1) 12^(-j) = (12/11)^2 - 1 = 23/121, and 1/3 + 23/121 < 1.
s = nsum(lambda j: (j + 1) * mpf(12) ** (-j), [1, inf])
check("Lemma 6.7(a), 23/121", abs(s - mpf(23) / 121) < mpf(10) ** -25 and mpf(1) / 3 + mpf(23) / 121 < 1,
      f"sum = {float(s):.6f} = 23/121; 1/3 + 23/121 = 190/363 = {float(mpf(190) / 363):.6f} < 1")

# Lemma 6.7(b): y_n <= 1/(3N), via e^T 2^(-(N-2T)) <= 1 when N >= (2 + 1/log 2) T; and a direct check of the product.
check("Lemma 6.7(b), 2 + 1/log 2 <= 144", 2 + 1 / math.log(2) <= 144, f"2 + 1/log 2 = {2 + 1 / math.log(2):.4f}")
worst = -1e9
for T in (0.3, 1.0, 1.7, 2.5, 10.0, 37.3, 100.0):
    N = max(80, math.ceil(144 * T))
    logprod = 0.0
    for n in range(N - 1, -1, -1):
        logprod += math.log(T / (n + 1))
        worst = max(worst, logprod)
check("Lemma 6.7(b), prod_{k=n+1}^N T/k <= 1", worst <= 0,
      f"max over T in {{0.3, 1, 1.7, 2.5, 10, 37.3, 100}}, N = max(80, ceil(144 T)), 0 <= n < N, of log prod = {worst:.4g}")

# Lemma 6.7(b): P(iii) >= 1 - sum_{k>=2} e^(-k^2) >= 0.98.
p3 = nprod(lambda j: 1 - mexp(-(j + 1) ** 2), [1, inf])
tail = nsum(lambda k: mexp(-k ** 2), [2, inf])
check("Lemma 6.7(b), P(iii) >= 0.98", p3 >= 1 - tail >= mpf("0.98"),
      f"prod_(j>=1) (1 - e^(-(j+1)^2)) = {float(p3):.6f} >= 1 - sum_(k>=2) e^(-k^2) = {float(1 - tail):.6f} >= 0.98")


# Lemma 6.7(b): g(N) >= g_1(N) >= 0 for N >= 80.
def g(N):
    N = mpf(N)
    return N ** 2 / 4 - (N + mpf(1) / 2) * mlog(N + 1) - N * mlog(18 * N ** 2) - 1 + mlog(mpf("0.98"))


def g1(N):
    N = mpf(N)
    return N ** 2 / 4 - (3 * N + mpf(1) / 2) * mlog(N) - mpf("2.891") * N - mpf("2.031")


check("Lemma 6.7(b), hand constants", mlog(18) <= mpf("2.891") and 1 - mlog(mpf("0.98")) <= mpf("1.021")
      and mpf("80.5") / 80 <= mpf("1.01"),
      f"log 18 = {float(mlog(18)):.5f} <= 2.891, 1 - log 0.98 = {float(1 - mlog(mpf('0.98'))):.5f} <= 1.021, "
      f"(N+1/2) log(1+1/N) <= (N+1/2)/N <= 80.5/80 = {float(mpf('80.5') / 80):.5f} <= 1.01 for N >= 80")
d80 = mpf(40) - 3 * mlog(80) - 3 - mpf(1) / 160 - mpf("2.891")
check("Lemma 6.7(b), g_1(80) > 312 and g_1'(80) > 20", g1(80) > 312 and d80 > 20,
      f"g_1(80) = {float(g1(80)):.3f}, g_1'(80) = {float(d80):.3f}; g_1'' = 1/2 - 3/N + 1/(2N^2) > 0 for N >= 6")
gmin = min(g(N) - g1(N) for N in range(80, 100001, 7))
gneg = [N for N in range(1, 200) if g(N) < 0]
check("Lemma 6.7(b), g >= g_1 >= 0 on a grid of [80, 10^5]", gmin >= 0 and min(g(N) for N in range(80, 2000)) > 0,
      f"min (g - g_1) = {float(gmin):.4f} >= 0; g(80) = {float(g(80)):.2f}; g(N) < 0 exactly for N <= {max(gneg)} among N < 200")

# Lemma 6.9.
check("Lemma 6.9, 1/(1 - 1/e) <= 1.582", 1 / (1 - 1 / me) <= mpf("1.582"), f"1/(1 - 1/e) = {float(1 / (1 - 1 / me)):.6f}")
grid = [mpf(k) / 2000 for k in range(1, 1001)]
okq = all(4 * x / (1 - x ** 2) <= 16 * x / 3 and (1 - x) / (1 + x) >= 1 - 2 * x and (1 + x) / (1 - x) <= 3 for x in grid)
check("Lemma 6.9, q_+ - q_- <= 16 eps/3, q_- >= 1 - 2 eps, q_+ <= 3 on (0, 1/2]", okq,
      "q_+ - q_- = 4 eps/(1 - eps^2), q_- = (1-eps)/(1+eps), q_+ = (1+eps)/(1-eps), grid of 1000 points")
check("Lemma 6.9, 16/(3e) <= 2 and 3 log 5 <= 4.83", 16 / (3 * me) <= 2 and 3 * mlog(5) <= mpf("4.83"),
      f"16/(3e) = {float(16 / (3 * me)):.5f}, 3 log 5 = {float(3 * mlog(5)):.5f}")
okN = all(1 + 4 * N ** 2 * math.log(N) + N <= 5 * N ** 3 for N in range(2, 10001))
check("Lemma 6.9, 1 + 4N^2 log N + N <= 5 N^3", okN, "N = 2, ..., 10^4 (the proof uses log N < N and 1 + N <= N^3)")

# Corollary 6.10.
check("Cor. 6.10, log(2*1.582) < 14 and 1/4 + log 2 <= 0.95", mlog(2 * mpf("1.582")) < 14 and mpf(1) / 4 + mlog(2) <= mpf("0.95"),
      f"log 3.164 = {float(mlog(mpf('3.164'))):.4f}, 1/4 + log 2 = {float(mpf(1) / 4 + mlog(2)):.5f}")


def lhs(eta, ell):
    L = mexp(ell)
    return (1 + mlog(8 / eta)) / ell + mpf("14.33") / L + mpf("0.95") / L ** 2


def log_L_eta(eta):
    eta = mpf(eta)
    lo, hi = mpf(1), mpf(10) ** 6
    if lhs(eta, lo) <= 3 * eta / 4:
        return lo
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lhs(eta, mid) > 3 * eta / 4 else (lo, mid)
    return hi


vals = {eta: log_L_eta(eta) for eta in ("0.3", "0.2", "0.1", "0.05", "0.01")}
check("Cor. 6.10, thresholds L_eta", all(lhs(mpf(e_), v) <= 3 * mpf(e_) / 4 + mpf(10) ** -20 for e_, v in vals.items()),
      "log L_eta = " + ", ".join(f"{float(v):.3f} (eta = {e_})" for e_, v in vals.items()))

# Theorem 6.1.
okt = all((1 + x) * (1 - x / 4) ** 2 >= 1 and (1 - 2 * x) * (1 - x) >= 1 - 3 * x and (1 + x) ** 2 <= 1 + 3 * x
          for x in [mpf(k) / 3000 for k in range(1, 1000)])
check("Thm 6.1, (1+eta)(1-eta/4)^2 >= 1, (1-2eta)(1-eta) >= 1-3eta, (1+eta)^2 <= 1+3eta on (0, 1/3)", okt,
      "(1+eta)(1-eta/4)^2 - 1 = eta/2 - 7eta^2/16 + eta^3/16; grid of 999 points")

# Theorem 6.4.
okx = all((1 - x) ** -2 <= 1 + 6 * x for x in [mpf(k) / 2000 for k in range(0, 1001)])
ell = mexp(2)
b = mpf("14.33") * ell / mexp(ell) + mpf("0.95") * ell / mexp(2 * ell)
check("Thm 6.4, (1-x)^(-2) <= 1 + 6x on [0, 1/2]", okx, "grid of 1001 points (convexity; equality at x = 0 and x = 1/2)")
check("Thm 6.4, L >= e^(e^2): (14.33/L + 0.95/L^2) log L <= 1, 3/4 + 2/e^2 <= 2", b <= 1 and mpf(3) / 4 + 2 / mexp(2) <= 2,
      f"value at L = e^(e^2) = {float(mexp(ell)):.1f}: {float(b):.5f} (decreasing in L); 3/4 + 2/e^2 = {float(mpf(3) / 4 + 2 / mexp(2)):.4f}")

# Table 2: h(z) = (1 - |z|^2)_+^3, M_+ = 1, ||h||_1/pi = 1/4, R_0 = 1.01, omega(delta) = 1 - (1 - delta^2)^3.
# For fixed Q = lambda/r^2 and r -> infinity:
#   lower bound for -log P_+ / J_+ (Lemma 6.9 via (6.3), best eps):  ((Q - 1/4)/Q)^2 * 2 beta(eps) / log Q,
#       beta(eps) = (1/2 - 2 eps) log L - 3/4 - log(1/eps) - 2 eps,  L = (Q - 1/4)/R_0^2,  best eps = 1/(2 log L + 2);
#   upper bound (Proposition 6.8, best delta):  nu^2 (log nu/2 + log(1/delta)) / (log Q / 2) / Q^2,  nu = (Q + 1/4)/(1 - delta^2)^3.
R0 = mpf("1.01")


def lower(Q):
    L = (Q - mpf(1) / 4) / R0 ** 2
    eps = 1 / (2 * mlog(L) + 2)
    beta = (mpf(1) / 2 - 2 * eps) * mlog(L) - mpf(3) / 4 - mlog(1 / eps) - 2 * eps
    return ((Q - mpf(1) / 4) / Q) ** 2 * 2 * beta / mlog(Q)


def upper_at(Q, lu):
    u = mexp(lu)
    nu_log = mlog(Q + mpf(1) / 4) - 3 * mlog(1 - u)
    return mexp(2 * (nu_log - mlog(Q))) * (nu_log - lu) / mlog(Q)


def upper(Q):
    a, b_ = -80 - 2 * mlog(mlog(Q)), mpf(-1) / 10 ** 6
    phi = (mp.sqrt(5) - 1) / 2
    for _ in range(300):
        c, d = b_ - phi * (b_ - a), a + phi * (b_ - a)
        if upper_at(Q, c) < upper_at(Q, d):
            b_ = d
        else:
            a = c
    lu = (a + b_) / 2
    return upper_at(Q, lu), mp.sqrt(mexp(lu))


print("Table 2 (h = (1-|z|^2)_+^3): Q, lower bound, upper bound, best delta")
rows = []
for k in (6, 10, 20, 50, 100, 300, 1000, 10000):
    Q = mpf(10) ** k
    lo_, (up_, dl) = lower(Q), upper(Q)
    rows.append((k, lo_, up_))
    print(f"       Q = 10^{k}: lower {float(lo_):.4f}, upper {float(up_):.4f}, best delta = {float(dl):.4g}")
print(f"       Q = 10^4: lower {float(lower(mpf(10) ** 4)):.4f} (negative: no information)")
check("Table 2, lower < 1 < upper and both tend to 1", all(l < 1 < u for _, l, u in rows)
      and abs(rows[-1][1] - 1) < mpf("0.002") and abs(rows[-1][2] - 1) < mpf("0.001"),
      f"at Q = 10^10000: lower {float(rows[-1][1]):.4f}, upper {float(rows[-1][2]):.4f}")

print()
if FAILED:
    print("FAILED:", ", ".join(FAILED))
    sys.exit(1)
print("ALL CHECKS PASSED")
