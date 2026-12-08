"""Numerical sanity checks (evidence only) of the 1D inequalities used in constructor_A_lemmaT.md,
for the actual L2-normalised Ferrers functions p = p_n^m (m = n/2) and p_h = p_n^{n/28}.

(a) |p'(theta_i)| >= beta_* at every zero of p in (0, pi/2]        (Lemma P(i),(ii)(b) + first-zero bound)
(b) 1/pi <= F(pi/2) <= 0.85 for mu = m and mu = m'                 (Wallis bounds)
(c) |p| >= beta_2 on [theta_i + r_b/2, theta_{i+1} - r_b/2]          (Lemma P*(c))
(d) p_n^m(theta) <= sqrt((2n+1)/(4 sin theta)) e^{Delta_n} e^{-n S(theta)} on [arcsin(1/28), theta1]   (Lemma A*)
(e) |p'/p| <= (n+4)/(2 sin theta) on [arcsin(1/28), 0.1]            (Lemma A(ii))
(f) |p_h'(theta')| >= pi^{-1/2} n q^{1/2} at zeros of p_h in I_n    (cap)
"""
import sys
import numpy as np
from math import lgamma, log
from scipy.integrate import quad
from lemmaT_constants import THETA1, S, MU

def pbar_and_deriv(n, m, th):
    """Return (logscale, P, D) with p(th) = e^{logscale} P, p'(th) = e^{logscale} D (L2-normalised Ferrers)."""
    th = np.asarray(th, dtype=float)
    x, s = np.cos(th), np.sin(th)
    L = (0.5 * log((2 * m + 1) / 2) + 0.5 * lgamma(2 * m + 1) - m * log(2) - lgamma(m + 1)) + m * np.log(s)
    P0 = np.ones_like(th)
    D0 = m * x / s
    if n == m:
        return L, P0, D0
    a = np.sqrt(2 * m + 3)
    P1 = a * x * P0
    D1 = a * (-s * P0 + x * D0)
    for l in range(m + 2, n + 1):
        al = np.sqrt((4 * l * l - 1) / (l * l - m * m))
        bl = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
        P2 = al * (x * P1 - bl * P0)
        D2 = al * (-s * P1 + x * D1 - bl * D0)
        P0, D0, P1, D1 = P1, D1, P2, D2
        big = np.abs(P1) + np.abs(D1) > 1e150
        if big.any():
            for arr in (P0, D0, P1, D1):
                arr[big] *= 1e-150
            L = L + np.where(big, 150 * np.log(10), 0.0)
    return L, P1, D1

def value(n, m, th):
    L, P, D = pbar_and_deriv(n, m, th)
    return np.exp(L) * P, np.exp(L) * D

def zeros(n, m, a, b, npts):
    th = np.linspace(a, b, npts)
    v, _ = value(n, m, th)
    idx = np.where(np.sign(v[1:]) != np.sign(v[:-1]))[0]
    z = []
    for i in idx:
        lo, hi = th[i], th[i + 1]
        flo = value(n, m, np.array([lo]))[0][0]
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            fm = value(n, m, np.array([mid]))[0][0]
            if np.sign(fm) == np.sign(flo):
                lo, flo = mid, fm
            else:
                hi = mid
        z.append(0.5 * (lo + hi))
    return np.array(z)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1008
    eta = 0.005
    m, mp = n // 2, n // 28
    print(f"n = {n}, m = {m}, m' = {mp}")
    beta_star = np.pi ** -0.5 * ((np.pi / 2) * (n * n - 1)) ** (1 / 3)
    r_b = beta_star / (40 * np.sqrt(2) * n * n * np.sqrt(n + 0.5))
    beta2 = np.pi ** -1.5 * (1 - 1 / (2 * np.pi)) * ((np.pi / 2) * (n * n - 1)) ** (1 / 3) * r_b
    thc = np.arcsin(np.sqrt(n * n - 1) / (2 * n + 1))
    z = zeros(n, m, thc, np.pi / 2, 40 * n)
    print(f"(a) zeros of p_n^m in (theta_c, pi/2]: {len(z)} (expected m/2 = {m//2}); first zero {z[0]:.6f} (theta_c = {thc:.6f}, pi/4 = 0.785398)")
    _, dz = value(n, m, z)
    print(f"    min |p'(theta_i)| = {np.abs(dz).min():.4f}  vs beta_* = {beta_star:.4f}   ratio = {np.abs(dz).min()/beta_star:.3f}")
    for mu, name in [(m, "m"), (mp, "m'")]:
        p, d = value(n, mu, np.array([np.pi / 2]))
        Q = (n + 0.5) ** 2 - (mu * mu - 0.25)
        F = p[0] ** 2 + d[0] ** 2 / Q
        print(f"(b) F(pi/2) for mu={name}: {F:.5f}   (bounds [1/pi, 0.85] = [{1/np.pi:.5f}, 0.85])")
    zz = np.concatenate([z, np.pi - z[::-1]])
    lo = np.inf
    for i in range(len(zz) - 1):
        a, b = zz[i] + r_b / 2, zz[i + 1] - r_b / 2
        th = np.concatenate([[a, b], np.linspace(a, b, 60)])
        v, _ = value(n, m, th)
        lo = min(lo, np.abs(v).min())
    print(f"(c) min |p| on meridian-tube ranges = {lo:.4e}  vs beta_2 = {beta2:.4e}   ratio = {lo/beta2:.3f}")
    Delta = (np.log(np.sqrt(3)) * (1 + 1 / (4 * n)) + np.arccosh(np.sqrt(1 - MU ** 2) / MU / np.sqrt(3)) / (2 * n)
             + n * np.sqrt(4 * n + 5) / (2 * np.sqrt(3) * np.sqrt(n * n - 1) * (2 * n - 1)))
    ths = np.linspace(np.arcsin(MU), THETA1, 25)
    L, P, D = pbar_and_deriv(n, m, ths)
    logp = L + np.log(np.abs(P))
    bound = 0.5 * np.log((2 * n + 1) / (4 * np.sin(ths))) + Delta - n * np.array([S(t) for t in ths])
    print(f"(d) max over theta of [log p_n^m - log(bound)] = {np.max(logp - bound):.3f}  (must be <= 0); min = {np.min(logp - bound):.3f}")
    ths = np.linspace(np.arcsin(MU), 0.1, 200)
    L, P, D = pbar_and_deriv(n, m, ths)
    ratio = np.abs(D / P) / ((n + 4) / (2 * np.sin(ths)))
    print(f"(e) max |p'/p| / ((n+4)/(2 sin theta)) on [arcsin(1/28), 0.1] = {ratio.max():.5f}  (must be <= 1)")
    a = np.arcsin(MU) + eta
    top = THETA1 - n ** -0.5
    zh = zeros(n, mp, a, top, 20000)
    q = 1 - MU ** 2 / np.sin(a) ** 2
    _, dzh = value(n, mp, zh)
    print(f"(f) zeros of p_h in I_n = [{a:.5f}, {top:.5f}]: {len(zh)};  min |p_h'| = {np.abs(dzh).min():.3f}  vs pi^-1/2 n q^1/2 = {np.pi**-0.5*n*np.sqrt(q):.3f}")
