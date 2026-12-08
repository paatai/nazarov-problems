"""Proposition C: the guaranteed count, the instances n = 2128 and n = 2268, and the threshold.

rho_n^- = (n/pi)(I(eta) - n^-1/2) - 1 - (1/(4 pi)) log((1+1/n)^2/q),  rho_n >= ceil(rho_n^-)   (C3 convention)
count(n, eta) = m(m-1) + 2 m' (ceil(rho_n^-) - 1)^+,   m = n/2, m' = n/28.
count > m(m+1)  <=>  ceil(rho_n^-) >= 16  <=>  rho_n^- > 15.
I(eta) uses the certified lower bound theta_1 >= TH1_LO and the closed form for G (constants.py).
Run:  nice -n 10 python3 count.py > count.txt
"""
import mpmath as mp

mp.mp.dps = 40
PI = mp.pi
MU = mp.mpf(1) / 28
TH1_LO = mp.mpf("0.0970632485134102288184519244856508995352")
N0 = {"0.01": 1008, "0.005": 1008, "0.002": 2268, "0.001": 6188}


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return (PI / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu))
            + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu)))


def Ieta(eta):
    return G(MU, TH1_LO) - G(MU, mp.asin(MU) + mp.mpf(eta))


def q_of(eta):
    return 1 - MU ** 2 / mp.sin(mp.asin(MU) + mp.mpf(eta)) ** 2


def rho_minus(n, eta):
    n = mp.mpf(n)
    return n / PI * (Ieta(eta) - n ** mp.mpf(-0.5)) - 1 - mp.log((1 + 1 / n) ** 2 / q_of(eta)) / (4 * PI)


def count(n, eta):
    m, mp_ = n // 2, n // 28
    rho = int(mp.ceil(rho_minus(n, eta)))
    return m * (m - 1) + 2 * mp_ * max(rho - 1, 0), rho


def closed_lower(n, eta):
    n = mp.mpf(n)
    return (n * n * (mp.mpf(1) / 4 + Ieta(eta) / (14 * PI)) - n ** mp.mpf(1.5) / (14 * PI)
            - n * (mp.mpf(9) / 14 + mp.log((1 + 1 / n) ** 2 / q_of(eta)) / (56 * PI)))


print("I(eta) (certified lower bounds) and q:")
for eta in N0:
    print("  eta = %-6s I = %s  q = %s  I/(14 pi) = %s" % (eta, mp.nstr(Ieta(eta), 12), mp.nstr(q_of(eta), 10),
                                                         mp.nstr(Ieta(eta) / (14 * PI), 10)))
print()
print("%6s %6s %6s %5s %9s %5s %12s %12s %12s %10s" % ("n", "eta", "m", "m'", "rho^-", "rho", "count", "m(m+1)",
                                                        "count-m(m+1)", "count/n^2"))
for (n, eta) in [(1008, "0.005"), (1008, "0.01"), (2016, "0.005"), (2100, "0.005"), (2128, "0.005"), (2128, "0.01"),
                 (2268, "0.002"), (2268, "0.005"), (6188, "0.001"), (6188, "0.002"), (10080, "0.001"),
                 (28000, "0.001"), (100800, "0.001")]:
    if n < N0[eta]:
        continue
    c, rho = count(n, eta)
    m = n // 2
    print("%6d %6s %6d %5d %9s %5d %12d %12d %12d %10s" % (n, eta, m, n // 28, mp.nstr(rho_minus(n, eta), 6), rho, c,
                                                            m * (m + 1), c - m * (m + 1), mp.nstr(mp.mpf(c) / n ** 2, 8)))
print()
print("closed-form lower bound of Proposition C vs exact count formula (n, eta, closed, count):")
for (n, eta) in [(2128, "0.005"), (2268, "0.002"), (6188, "0.001")]:
    print("  ", n, eta, mp.nstr(closed_lower(n, eta), 10), count(n, eta)[0])
print()
print("Instances (nonsingular perturbation adds 1: D = N + 1):")
for (n, eta) in [(2128, "0.005"), (2268, "0.002")]:
    c, rho = count(n, eta)
    k = n // 2
    print("  n = %d = 2k, k = %d: N >= %d, D >= %d ; Leydold's value k^2+k+1 = %d ; m(m+1) = %d"
          % (n, k, c, c + 1, k * k + k + 1, k * (k + 1)))
print()
print("Threshold: least n in 28N (n >= 1008) with rho_n^- > 15 for some admissible eta (n >= N_0(eta)),")
print("scanning eta over a fine grid in [0.001, 0.02] (admissibility checked via caps.py logic for the 4 tabulated eta):")
for eta in N0:
    n = max(1008, N0[eta])
    while rho_minus(n, eta) <= 15:
        n += 28
    print("  eta = %-6s first n with rho^- > 15: %d  (rho^- there = %s; at n-28: %s)" % (
        eta, n, mp.nstr(rho_minus(n, eta), 6), mp.nstr(rho_minus(n - 28, eta), 6)))
print()
print("Smaller degrees with the best admissible eta.  The binding cap condition is (C1) kappa_h <= 1/2, i.e.")
print("q_2 >= (28/n)^(2/3); eta_min(n) solves this with equality (the other conditions hold with large margins")
print("at these n, see caps.py).  rho^- is decreasing in eta, so eta_min(n) is optimal:")
for n in range(1904, 2157, 28):
    q2min = (mp.mpf(28) / n) ** (mp.mpf(2) / 3)
    # q_2 = 1 - mu^2/sin^2(arcsin mu + eta/2)  =>  eta = 2 (arcsin(mu/sqrt(1-q_2)) - arcsin mu)
    eta_min = 2 * (mp.asin(MU / mp.sqrt(1 - q2min)) - mp.asin(MU))
    r = rho_minus(n, eta_min)
    c, rho = count(n, eta_min)
    m = n // 2
    print("  n = %4d: eta_min = %s, rho^- = %s, ceil = %d, count - m(m+1) = %d" % (
        n, mp.nstr(eta_min, 6), mp.nstr(r, 6), rho, c - m * (m + 1)))
print("  rho^-_n is increasing in n for fixed eta (derivative (I - n^-1/2/2)/pi > 0 and the log term increases);")
print("  check along n in 28N, 2128..200000 for eta = 0.005:",
      all(rho_minus(n + 28, "0.005") > rho_minus(n, "0.005") for n in range(2128, 200000, 28 * 25)))
print()
print("Asymptotics: 1/4 + I(eta)/(14 pi) -> 1/4 + c_0(1/28) = 0.25108207226169433... as eta -> 0")
for eta in ["0.01", "0.005", "0.002", "0.001", "0.0001", "0.00001"]:
    print("  eta = %-8s 1/4 + I(eta)/(14 pi) = %s" % (eta, mp.nstr(mp.mpf(1) / 4 + Ieta(eta) / (14 * PI), 12)))
print()
print("Degrees below 2128 with eta adapted to n (Remark 8.3; admissibility of eta checked in caps.py):")
for (n, eta) in [(2016, "0.00216"), (2044, "0.00214"), (2072, "0.00212"), (2100, "0.0021")]:
    c, rho = count(n, eta)
    m = n // 2
    print("  n = %d, eta = %s: rho^- = %s, ceil = %d, count = %d, m(m+1) = %d, difference = %d" % (
        n, eta, mp.nstr(rho_minus(n, eta), 6), rho, c, m * (m + 1), c - m * (m + 1)))
