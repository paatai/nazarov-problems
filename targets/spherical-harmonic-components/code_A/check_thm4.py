"""Finite-n consistency check of the inequalities behind Theorem 4 (evidence only).

n = 28*K, m = n/2, m' = n/28 (k = 7). L2-normalised Ferrers functions (int p^2 sin = 1).
(1) log10 p_n^m(theta) at the cap edge vs log10 t, t = 2^-n n^-10   (mpmath, high precision)
(2) number of zeros rho_n of p_n^{m'} in I_n = [arcsin(1/28)+eta, theta1 - n^-1/2]  (stable upward recursion)
(3) certified count m(m-1) + 2m'(rho_n - 1) vs EJN m(m+1)
"""
import sys
import numpy as np
import mpmath as mp
from cap_constants import theta1

mp.mp.dps = 60

def log10_pbar_mp(n, m, th):
    """log10 |L2-normalised P_n^m(cos th)| by upward recursion in l with renormalisation (log scale)."""
    x, s = np.cos(th), np.sin(th)
    logstart = (0.5 * np.log((2 * m + 1) / 2) + 0.5 * float(mp.loggamma(2 * m + 1)) - m * np.log(2)
                - float(mp.loggamma(m + 1)) + m * np.log(s))
    a, b = 1.0, np.sqrt(2 * m + 3) * x
    logscale = logstart
    for l in range(m + 2, n + 1):
        c1 = np.sqrt((4 * l * l - 1) / (l * l - m * m))
        c2 = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
        a, b = b, c1 * (x * b - c2 * a)
        if abs(b) > 1e100:
            a /= 1e100; b /= 1e100; logscale += 100 * np.log(10)
    return (np.log(abs(b)) + logscale) / np.log(10)

def pbar_column(n, m, th):
    """P_n^m(cos th) up to a positive factor depending on th (signs only), upward recursion with rescaling."""
    x = np.cos(th)
    a, b = np.ones_like(x), np.sqrt(2 * m + 3) * x
    for l in range(m + 2, n + 1):
        c1 = np.sqrt((4 * l * l - 1) / (l * l - m * m))
        c2 = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
        a, b = b, c1 * (x * b - c2 * a)
        big = np.abs(b) > 1e100
        if big.any():
            a[big] /= 1e100; b[big] /= 1e100
    return b

def cap_edge(n, m, target):
    lo, hi = 0.03, 0.12
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if log10_pbar_mp(n, m, mid) < target:
            lo = mid
        else:
            hi = mid
    return lo

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 72
    eta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.002
    n = 28 * K; m = n // 2; mp_ = n // 28
    log10t = -n * np.log10(2) - 10 * np.log10(n)
    te = theta1 - n ** -0.5
    print(f"n={n} m={m} m'={mp_}  theta1={theta1:.5f}  cap edge theta={te:.5f}")
    for th in [te, theta1, theta1 + 0.01]:
        print(f"  theta={th:.5f}: log10 p_n^m = {log10_pbar_mp(n, m, th):9.2f}   log10 t = {log10t:9.2f}")
    from scipy.integrate import quad
    a = np.arcsin(1 / 28) + eta
    te2 = cap_edge(n, m, log10t - np.log10(n))
    print(f"  empirical cap edge (p_n^m = t/n): theta = {te2:.5f}")
    for name, top in [("I_n (proof, theta1 - n^-1/2)", te), ("empirical edge", te2)]:
        th = np.linspace(a, top, 400001)
        v = pbar_column(n, mp_, th)
        rho = int(np.sum(np.sign(v[1:]) != np.sign(v[:-1])))
        pred = n / np.pi * quad(lambda t: np.sqrt(max(1 - (1 / 28) ** 2 / np.sin(t) ** 2, 0)), a, top)[0]
        cert = m * (m - 1) + 2 * mp_ * (rho - 1)
        print(f"  [{name}] rows rho = {rho} (LG prediction {pred:.1f}); count m(m-1)+2m'(rho-1) = {cert}; "
              f"EJN m(m+1) = {m*(m+1)}; gain = {cert - m*(m+1)}; count/n^2 = {cert/n**2:.6f}")
