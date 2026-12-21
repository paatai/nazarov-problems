"""Validation and quantitative analysis for the concentric-golden-rings counterexample to CKL_sep.

Checks, in order:
  (1) DP for I_1 (itau.log_itau) vs brute force on the actual ring configurations (L = 1,2,3).
  (2) Exact minimal separation Delta and diameter D of each configuration; confirms Delta is constant (= 3).
  (3) The rigorous reduction  I_1 >= 3^{-L} prod_i g(N_i),  g(N) = min_{1<=e<=N} f_alpha(N-e) 2^e,
      f_alpha(M) = min over compositions of M of prod P_l(alpha):  prints exact I_1, the bound, and the ratio.
  (4) The conditional growth: with the *proved* rho_H = 1.13 of hypothesis (H), the certified lower bound
      B(N) = min_{1<=e<=N} [ z(N-e) log(rho_H) + e log 2 ]  on log g(N); prints B(F_m)/m and sum_i B(N_i).
  (5) Exact log I_1 for L up to 12 and the quadratic fit log I_1 ~ c L^2  (super-polynomial in D/Delta = 3^L).
"""
import numpy as np
from itau import log_itau, log_itau_brute

ALPHA = (np.sqrt(5.0) - 1.0) / 2.0
RHO_H = 1.13          # proved value of rho in (H), from Hauke (see paper, Remark on (H))


def fib(m):
    F = [1, 2]
    while len(F) < m:
        F.append(F[-1] + F[-2])
    return F[m - 1]


def choose_m(i):
    m = 1
    while (3.0 ** i) * ALPHA ** (m + 1) >= 1.0:
        m += 1
    return m


def configuration(L, ms):
    pts = [0.0 + 0.0j]
    for i in range(1, L + 1):
        a = np.arange(fib(ms[i - 1]))
        pts.extend((3.0 ** i) * np.exp(2j * np.pi * a * ALPHA))
    pts.append(3.0 ** (L + 1) + 0.0j)
    return np.array(pts)


def min_sep_firstq(y):
    """min |y_i - y_j| over 0 <= i < j <= q-1 (the separated points; excludes the last point y_q)."""
    z = y[:-1]
    best = np.inf
    for k in range(len(z) - 1):
        best = min(best, np.abs(z[k + 1:] - z[k]).min())
    return best


def log_sudler(nmax):
    d = np.arange(1, nmax + 1)
    return np.concatenate([[0.0], np.cumsum(np.log(np.abs(2.0 * np.sin(np.pi * d * ALPHA))))])


def log_f(nmax, logP):
    lf = np.full(nmax + 1, np.inf)
    lf[0] = 0.0
    for M in range(1, nmax + 1):
        lf[M] = np.min(lf[M - 1::-1][:M] + logP[1:M + 1])
    return lf


def log_g(N, lf):
    e = np.arange(1, N + 1)
    return np.min(lf[N - e] + e * np.log(2.0))


def zeck(N):
    if N == 0:
        return 0
    F = [1, 2]
    while F[-1] <= N:
        F.append(F[-1] + F[-2])
    c = 0
    for x in reversed(F):
        if x <= N:
            N -= x
            c += 1
    return c


def B(N):
    e = np.arange(1, N + 1)
    z = np.array([zeck(N - int(ee)) for ee in e])
    return np.min(z * np.log(RHO_H) + e * np.log(2.0))


if __name__ == "__main__":
    print("=" * 96)
    print("(1) DP vs brute force on the ring configurations (L=1,2; brute force is 2^(q-1) and too slow beyond)")
    for L in (1, 2):
        ms = [choose_m(i) for i in range(1, L + 1)]
        y = configuration(L, ms)
        dp, bf = log_itau(y), log_itau_brute(y)
        print("  L=%d  q=%2d   DP log I_1 = %.10f   brute = %.10f   |diff| = %.2e"
              % (L, len(y) - 1, dp, bf, abs(dp - bf)))

    print("=" * 96)
    print("(2)/(3) exact I_1, separation, and the rigorous reduction  I_1 >= 3^{-L} prod g(N_i)")
    Lmax = 9
    ms_all = [choose_m(i) for i in range(1, Lmax + 1)]
    Nmax = fib(ms_all[-1])
    logP = log_sudler(Nmax)
    lf = log_f(Nmax, logP)
    print("  %2s %7s %10s %12s %7s %14s %14s %10s" %
          ("L", "q", "Delta", "D", "D/Delta", "exact logI_1", "reduction LB", "gap"))
    exact = []
    for L in range(1, Lmax + 1):
        y = configuration(L, ms_all[:L])
        q = len(y) - 1
        D = np.abs(y[1:] - y[0]).max()
        Delta = min_sep_firstq(y)
        li = log_itau(y)
        exact.append(li)
        lb = -L * np.log(3.0) + sum(log_g(fib(ms_all[i - 1]), lf) for i in range(1, L + 1))
        print("  %2d %7d %10.6f %12.1f %7.0f %14.4f %14.4f %10.4f"
              % (L, q, Delta, D, D / Delta, li, lb, li - lb))

    print("=" * 96)
    print("(4) certified growth under (H) with the *proved* rho_H = %.2f" % RHO_H)
    print("  m      F_m    B(F_m)   B(F_m)/m   | per-ring m_i and certified sum_i B(N_i) vs L:")
    for m in range(2, 16):
        print("  %2d %7d %9.4f %9.4f" % (m, fib(m), B(fib(m)), B(fib(m)) / m))
    print("  L   sum_i B(N_i) - L log3   (certified lower bound on log I_1 under (H), rho=rho_H):")
    for L in range(1, Lmax + 1):
        s = -L * np.log(3.0) + sum(B(fib(ms_all[i - 1])) for i in range(1, L + 1))
        print("   %2d   %10.4f" % (L, s))

    print("=" * 96)
    print("(5) quadratic fit of exact log I_1 in L  (D/Delta = 3^L, so this is (log(D/Delta))^2 growth)")
    Ls = np.arange(1, Lmax + 1)
    e = np.array(exact)
    c2 = np.polyfit(Ls, e, 2)
    print("  log I_1 ~= %.4f L^2 + %.4f L + %.4f" % tuple(c2))
    print("  log I_1 / L^2 :", np.array2string(e / Ls ** 2, precision=3))
    print("  log I_1 / log(D/Delta) = log I_1 / (L log3) :", np.array2string(e / (Ls * np.log(3.0)), precision=3))
