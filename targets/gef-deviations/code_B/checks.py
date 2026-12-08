"""Constructor B (N078): checks of the elementary constants used in constructor_B.md.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 checks.py > checks_out.txt
Every check is evidence only; the proofs in constructor_B.md do not depend on it.
"""
import math
import mpmath as mp

mp.mp.dps = 40
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


# (1) sum_{k=1}^m k log k <= ((m+1)^2/2) log(m+1) - (m+1)^2/4 + 1/4   and
#     sum_{n<m} log n! <= (m^2/2) log m - m^2/4 + 1/4
worst1 = worst2 = -1e300
S = mp.mpf(0)      # sum_{k<=m} k log k
T = mp.mpf(0)      # sum_{n<m} log n!
lf = mp.mpf(0)     # log (m-1)!
for m in range(1, 20001):
    S += m * mp.log(m)
    if m >= 2:
        lf += mp.log(m - 1)
    T += lf  # adds log (m-1)!  -> T = sum_{n=0}^{m-1} log n!
    b1 = ((m + 1) ** 2 / mp.mpf(2)) * mp.log(m + 1) - (m + 1) ** 2 / mp.mpf(4) + mp.mpf(1) / 4
    b2 = (m ** 2 / mp.mpf(2)) * mp.log(m) - m ** 2 / mp.mpf(4) + mp.mpf(1) / 4
    worst1 = max(worst1, float(S - b1))
    worst2 = max(worst2, float(T - b2))
say("(1) max_{m<=20000} [sum k log k - bound] =", worst1, "(must be <= 0)")
say("    max_{m<=20000} [sum_{n<m} log n! - bound] =", worst2, "(must be <= 0)")

# (2) g(m) = m^2/4 - (m+1/2) log(m+1) - m log(18 m^2) - 1 + log(0.98) >= 0 for m >= m_*
c0 = 1 - math.log(0.98)


def g(m):
    return m * m / 4 - (m + 0.5) * math.log(m + 1) - m * math.log(18 * m * m) - c0


last_neg = max(m for m in range(1, 2000) if g(m) < 0)
say("(2) constant 1 - log 0.98 =", c0, "; last m < 2000 with g(m) < 0:", last_neg,
    "; g(62) =", g(62), "; g(80) =", g(80))
say("    min_{80<=m<=10^6} g(m) =", min(g(m) for m in range(80, 10 ** 6 + 1)))

# (3) sum_{j>=1} (j+1) q^j at q = 1/12, and the product prod_{j>=1} (1 - e^{-(j+1)^2})
q = mp.mpf(1) / 12
s3 = mp.nsum(lambda j: (j + 1) * q ** j, [1, mp.inf])
say("(3) sum (j+1) q^j at q=1/12 =", mp.nstr(s3, 12), "; 23/121 =", mp.nstr(mp.mpf(23) / 121, 12),
    "; 1/3 + that =", mp.nstr(mp.mpf(1) / 3 + s3, 12))
p3 = mp.nprod(lambda j: 1 - mp.e ** (-(j + 1) ** 2), [1, mp.inf])
say("    prod (1 - e^{-(j+1)^2}) =", mp.nstr(p3, 12), "; 1 - sum e^{-j^2}, j>=2:",
    mp.nstr(1 - mp.nsum(lambda j: mp.e ** (-j * j), [2, mp.inf]), 12))

# (4) y_n <= 1 check:  prod_{k=n+1}^m (T/k) <= 1 for all n < m when m >= 144 T, T >= 1
worst4 = -1e300
for T in [1.0, 1.7, 3.3, 10.0, 25.5, 60.0]:
    m = math.ceil(144 * T)
    logs = [math.log(T / k) for k in range(1, m + 1)]
    # log prod_{k=n+1}^m (T/k) = sum_{k=n+1}^m log(T/k); maximise over n
    acc = 0.0
    best = -1e300
    for k in range(m, 0, -1):
        acc += logs[k - 1]
        best = max(best, acc)
    worst4 = max(worst4, best)
    say("(4) T =", T, " m =", m, " max_n log prod_{k>n}(T/k) =", round(best, 3), "(must be <= log(9 m^2) =",
        round(math.log(9 * m * m), 3), ")")

# (5) Poisson-kernel constants and the elementary bound 1 + Lambda + m <= 5 m^3
for eps in [0.5, 0.25, 0.1, 0.01]:
    A = (1 + eps) / (1 - eps)
    B = (1 - eps) / (1 + eps)
    say("(5) eps =", eps, " A-B =", round(A - B, 6), "<= 16 eps/3 =", round(16 * eps / 3, 6),
        "; B - 1/2 =", round(B - 0.5, 6), ">= 1/2 - 2 eps =", round(0.5 - 2 * eps, 6))
say("    max_{2<=m<=10^5} (1 + 4 m^2 log m + m)/(5 m^3) =",
    max((1 + 4 * m * m * math.log(m) + m) / (5 * m ** 3) for m in range(2, 10 ** 5)))
say("    3 log 5 =", 3 * math.log(5), "(<= 4.83);  16/(3e) =", 16 / (3 * math.e), "(<= 2);  1/(1-1/e) =",
    1 / (1 - 1 / math.e), "(<= 1.582);  1/4 + log 2 =", 0.25 + math.log(2), "(<= 0.95)")

# (6) L_eta: least L >= e with (1 + log(8/eta))/log L + 14.33/L + 0.95/L^2 <= 3 eta / 4
for eta in [0.3, 0.2, 0.1, 0.05, 0.01]:
    # f as a function of ell = log L (decreasing in ell); bisect
    f = lambda ell: (1 + math.log(8 / eta)) / ell + 14.33 * math.exp(-ell) + 0.95 * math.exp(-2 * ell) - 0.75 * eta
    a, b = 1.0, 1e6
    for _ in range(200):
        c = 0.5 * (a + b)
        if f(c) <= 0:
            b = c
        else:
            a = c
    say("(6) eta =", eta, " log L_eta =", round(b, 3))

with open(__file__.replace("checks.py", "checks_out.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
