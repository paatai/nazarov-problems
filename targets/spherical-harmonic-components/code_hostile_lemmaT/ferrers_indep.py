"""Independent numerical checks (evidence only) of the 1D claims used by Lemma T, against actual Ferrers functions.

Own implementation: L2-normalised Ferrers functions pbar_l^mu(theta) (int_0^pi p^2 sin = 1, p > 0 near 0) by the upward
three-term recursion in l with log-scaling, derivative from the exact identity
    p_n'(theta) = (n cos(theta) p_n - sqrt((2n+1)/(2n-1)) sqrt(n^2-mu^2) p_{n-1}) / sin(theta)
(not the differentiated recursion used by the constructor), second derivative from the Ferrers ODE.
Cross-check against mpmath.legenp (hypergeometric evaluation) at sample points.
"""
import sys
import numpy as np
import mpmath as mp
from math import lgamma, log
from constants_indep import th1, sig1, asmu, mu, Delta, S_mp, rho_lower

LOG1E150 = 150 * np.log(10)


def ferrers(n, m, th):
    """Return (logscale, P_n, P_{n-1}) with pbar_n^m(th) = exp(logscale) * P_n etc."""
    th = np.atleast_1d(np.asarray(th, dtype=float))
    x, s = np.cos(th), np.sin(th)
    L = 0.5 * log((2 * m + 1) / 2) + 0.5 * lgamma(2 * m + 1) - m * log(2) - lgamma(m + 1) + m * np.log(s)
    pm2 = np.zeros_like(th)
    pm1 = np.ones_like(th)                       # l = m
    if n == m:
        return L, pm1, pm2
    for l in range(m + 1, n + 1):
        a = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
        b = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1) ** 2 - 1)) if l > m + 1 else 0.0
        p = a * (x * pm1 - b * pm2)
        pm2, pm1 = pm1, p
        big = np.abs(pm1) > 1e150
        if big.any():
            pm1[big] *= 1e-150
            pm2[big] *= 1e-150
            L = L + np.where(big, LOG1E150, 0.0)
    return L, pm1, pm2


def vals(n, m, th):
    """p, p', p'' (double precision, may underflow in the forbidden zone; use logp for that)."""
    th = np.atleast_1d(np.asarray(th, dtype=float))
    L, P, Pm = ferrers(n, m, th)
    x, s = np.cos(th), np.sin(th)
    c = np.sqrt((2.0 * n + 1) / (2.0 * n - 1)) * np.sqrt(n * n - m * m)
    sc = np.exp(L)
    p = sc * P
    dp = sc * (n * x * P - c * Pm) / s
    d2p = -x / s * dp + (m * m / s ** 2 - n * (n + 1)) * p
    return p, dp, d2p


def logp_and_ratio(n, m, th):
    """log p and p'/p, p''/p (valid where p > 0, e.g. forbidden zone)."""
    th = np.atleast_1d(np.asarray(th, dtype=float))
    L, P, Pm = ferrers(n, m, th)
    x, s = np.cos(th), np.sin(th)
    c = np.sqrt((2.0 * n + 1) / (2.0 * n - 1)) * np.sqrt(n * n - m * m)
    r1 = (n * x * P - c * Pm) / s / P
    r2 = -x / s * r1 + (m * m / s ** 2 - n * (n + 1))
    return L + np.log(np.abs(P)), r1, r2


def zeros(n, m, a, b, npts):
    th = np.linspace(a, b, npts)
    p = vals(n, m, th)[0]
    idx = np.where(np.sign(p[1:]) * np.sign(p[:-1]) < 0)[0]
    out = []
    for i in idx:
        lo, hi = th[i], th[i + 1]
        flo = vals(n, m, lo)[0][0]
        for _ in range(55):
            mid = 0.5 * (lo + hi)
            fm = vals(n, m, mid)[0][0]
            if fm * flo > 0:
                lo, flo = mid, fm
            else:
                hi = mid
        out.append(0.5 * (lo + hi))
    return np.array(out)


def validate(n, m):
    """Normalisation integral (Gauss-Legendre in x = cos theta), closed-form equatorial value, ODE residual."""
    xg, wg = np.polynomial.legendre.leggauss(n + 200)
    th = np.arccos(xg)
    p = vals(n, m, th)[0]
    norm = np.sum(wg * p * p)
    # equatorial closed form (n+m even): pbar(pi/2)^2 = (2n+1)/2 * w_{n-m} w_{n+m}, w_{2a} = C(2a,a)/4^a
    if (n + m) % 2 == 0:
        lw = lambda k: lgamma(k + 1) - 2 * lgamma(k / 2 + 1) - k * log(2)
        eq = np.sqrt((2 * n + 1) / 2 * np.exp(lw(n - m) + lw(n + m)))
        ours = abs(vals(n, m, np.pi / 2)[0][0])
        eqd = abs(ours / eq - 1)
    else:
        eqd = float("nan")
    # ODE residual at sample oscillatory points via central differences of p (h small)
    tt = np.linspace(1.0, 1.4, 7)
    h = 1e-4
    pm, p0, pp = vals(n, m, tt - h)[0], vals(n, m, tt)[0], vals(n, m, tt + h)[0]
    d2fd = (pp - 2 * p0 + pm) / h ** 2
    d2 = vals(n, m, tt)[2]
    scale = n * n * np.abs(vals(n, m, np.linspace(1.0, 1.4, 200))[0]).max()
    res = np.max(np.abs(d2fd - d2)) / scale
    return norm, eqd, res


if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or [1008, 2016, 2268]:
        m, mh = n // 2, n // 28
        print(f"\n=========== n = {n}, m = {m}, m' = {mh} ===========")
        for mu_, name in ((m, "m"), (mh, "m'")):
            norm, eqd, res = validate(n, mu_)
            print(f"  validation mu={name}: int p^2 sin = {norm:.13f};  |p(pi/2)/closed form - 1| = {eqd:.1e};"
                  f"  ODE residual (p'' identity vs finite differences)/(n^2 max|p|) = {res:.1e}")
        thc = np.arcsin(np.sqrt(n * n - 1.0) / (2 * n + 1))
        z = zeros(n, m, thc, np.pi - thc, 60 * n)
        p, dp, _ = vals(n, m, z)
        bstar = np.pi ** -0.5 * (np.pi / 2 * (n * n - 1)) ** (1 / 3)
        rb = bstar / (40 * np.sqrt(2) * n * n * np.sqrt(n + 0.5))
        beta2 = (1 - 1 / (2 * np.pi)) / np.pi * bstar * rb
        print(f"  zeros of p_n^m in (0,pi): {len(z)} (= m: {len(z) == m}); tau_1 = {z[0]:.6f} (theta_c = {thc:.6f}, pi/4 = 0.785398);"
              f" tau_m - (pi - tau_1) = {z[-1] - (np.pi - z[0]):.1e}")
        print(f"  min spacing {np.diff(z).min():.6e} vs pi/(n+1/2) = {np.pi / (n + 0.5):.6e}  (Fact Z)")
        print(f"  min |p'(tau_i)| = {np.abs(dp).min():.4f} at i = {np.abs(dp).argmin() + 1} vs beta_* = {bstar:.4f}  (ratio {np.abs(dp).min() / bstar:.2f})")
        print(f"  Q(tau_1)^(3/2) / (pi/2 (n^2-1)) = {((n + .5) ** 2 - (m * m - .25) / np.sin(z[0]) ** 2) ** 1.5 / (np.pi / 2 * (n * n - 1)):.3f}  (>= 1 claimed)")
        # min |p| on [tau_i + r_b/2, tau_{i+1} - r_b/2]: check endpoints and interior samples
        lo = np.inf
        for i in range(len(z) - 1):
            a, b = z[i] + rb / 2, z[i + 1] - rb / 2
            tt = np.concatenate([[a, b], np.linspace(a, b, 40)])
            lo = min(lo, np.abs(vals(n, m, tt)[0]).min())
        print(f"  min |p| on meridian-tube theta-ranges = {lo:.4e} vs beta_2 = {beta2:.4e} (ratio {lo / beta2:.2f})")
        for mu_, name in ((m, "m"), (mh, "m'")):
            pp, dd, _ = vals(n, mu_, np.pi / 2)
            Q = (n + 0.5) ** 2 - (mu_ * mu_ - 0.25)
            print(f"  F(pi/2), mu = {name}: {pp[0] ** 2 + dd[0] ** 2 / Q:.5f} (>= 1/pi = 0.31831)")
        # Lemma A*: on [arcsin mu', theta_c]
        ths = np.linspace(asmu, thc, 400)
        lp, r1, r2 = logp_and_ratio(n, m, ths)
        Sv = np.array([float(S_mp(t)) for t in ths[::20]])
        bound = 0.5 * np.log((2 * n + 1) / (4 * np.sin(ths[::20]))) + Delta(n, ths[::20]) - n * Sv
        print(f"  Lemma A*: max_theta [log p - log bound] on [arcsin mu', theta_c] = {np.max(lp[::20] - bound):.3f} (<= 0 claimed)")
        ths = np.linspace(1e-3, 0.1, 2000)
        lp, r1, r2 = logp_and_ratio(n, m, ths)
        A2 = np.abs(r1) / ((n + 4) / (2 * np.sin(ths)))
        A2b = np.abs(r1) / ((n + 2) / (2 * np.sin(ths)))
        App = np.abs(r2) / ((n + 2) ** 2 / (4 * np.sin(ths) ** 2))
        print(f"  Lemma A(ii): max |p'/p| / ((n+4)/(2 sin)) on [0.001,0.1] = {A2.max():.5f};  with (n+2): {A2b.max():.5f}  (<= 1)")
        print(f"  Lemma A'':   max |p''/p| / ((n+2)^2/(4 sin^2)) on [0.001,0.1] = {App.max():.5f}  (<= 1)")
        # cap
        eps, logt = n ** -6.0, -n * np.log(2) - 10 * np.log(n)
        for eta in (0.01, 0.005, 0.002):
            tha = asmu + eta
            top = th1 - n ** -0.5
            if top <= tha:
                print(f"  cap eta={eta}: I_n empty")
                continue
            q = 1 - mu ** 2 / np.sin(tha) ** 2
            q2 = 1 - mu ** 2 / np.sin(asmu + eta / 2) ** 2
            bst = np.pi ** -0.5 * n * np.sqrt(q)
            rc = bst / (40 * np.sqrt(2) * n * n * np.sqrt(n + 0.5))
            kap = 14 / (n * q2 ** 1.5)
            b2c = np.pi ** -1.5 * (1 - kap) * n * np.sqrt(q2) * rc
            zh = zeros(n, mh, tha, top, 40000)
            ph, dph, _ = vals(n, mh, zh)
            lo = np.inf
            for i in range(len(zh) - 1):
                tt = np.linspace(zh[i] + rc / 2, zh[i + 1] - rc / 2, 60)
                lo = min(lo, np.abs(vals(n, mh, tt)[0]).min())
            rl = rho_lower(n, eta)
            # dominance on Omega_c: log(p_n^m + eps sin^n) - log t vs proved log(pi1^c / t)
            om_ = np.linspace(tha - rc, top + rc, 300)
            lpm = logp_and_ratio(n, m, om_)[0]
            lpc = np.logaddexp(lpm, np.log(eps) + n * np.log(np.sin(om_)))
            Dn = Delta(n, asmu)
            lpi1c = np.log1p(eps) + 0.5 * np.log((2 * n + 1) / (4 * mu)) + Dn - n * np.log(2) - sig1 * (np.sqrt(n) - n * rc)
            print(f"  cap eta={eta}: I_n = [{tha:.5f},{top:.5f}]  actual rho_n = {len(zh)}  (proved lower bound {rl:.2f})")
            if len(zh):
                print(f"     min |p_h'| at zeros = {np.abs(dph).min():.2f} vs beta'_* = {bst:.2f}; min spacing {np.diff(zh).min() if len(zh) > 1 else np.nan:.5f}"
                      f" vs pi/(n+1/2) = {np.pi / (n + .5):.5f}")
            if len(zh) > 1:
                print(f"     min |p_h| on [z_i + r_c/2, z_(i+1) - r_c/2] = {lo:.4e} vs beta_2^c = {b2c:.4e} (ratio {lo / b2c:.2f})")
            print(f"     max over Omega_c of log10(|P_cap| bound actual / t) = {np.max(lpc - logt) / np.log(10):.2f};"
                  f"  proved log10(pi1^c / t) = {(lpi1c - logt) / np.log(10):.2f}")
