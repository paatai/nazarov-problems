#!/usr/bin/env python3
"""Monte Carlo evidence for Section 7 of the paper (not used in any proof).

f(z) = sum_k xi_k z^k / sqrt(k!) is the Gaussian entire function and
U = log|f| - |z|^2/2.  For each sample we integrate the gradient curve of
X = -grad U = z - conj(f'/f) from z = 0 to its sink a_0 and record

  tau_0  travel time,             ell_0  length of the curve,
  |a_0|  distance to the sink,    U(0) = log|xi_0|,
  rho    cone radius rho(a_0),    Dep    depth Dep(a_0)

(definitions of rho and Dep as in Section 4.2 of the paper).  Independently
we sample the Palm model g = sum_{k>=1} xi_k z^k / sqrt(k!) with |xi_1|^2 ~
Gamma(2,1) (Corollary 4.5) and record rho_g(0), Dep_g(0).

Numerical scheme: Dormand-Prince 5(4) in the parameter sigma with
dz/dsigma = X/(1+|X|), dtau/dsigma = 1/(1+|X|), dell/dsigma = |X|/(1+|X|),
absolute/relative tolerance 1e-10/1e-9, step <= min(0.05, |f/f'|/2); stop
when |f/f'| < 1e-6, refine the zero by Newton's method and add the radial
remainders |z-a|^2/2 (time) and |z-a| (length).  The power series is
truncated at 30 + |z|^2 + 12|z| terms (at most 200).  rho is found by
testing the cone condition for 2^-j, j = 1, 2, ..., on a staggered polar
grid (8 radii x 48 angles) together with the winding number of f on the
circle (192 points); Dep is minus the minimum of U on the circle |z-a| = rho
(128 grid points refined by golden-section search).  These are grid
approximations: the test can accept a radius at which the cone condition
fails between grid points.  They are phase-invariant functions of T_a f,
computed by the same routine for the flow and the Palm samples.

Run as:  python3 sim_flow.py 8000000 8000000 > sim_flow.txt
(arguments: number of curves, number of Palm samples; about 15 minutes on
8 threads).  Each batch of 20000 samples has its own seed, so smaller runs
reproduce the first batches of larger ones.
"""
import math
import sys
import time

import numba as nb
import numpy as np
from scipy import stats

NMAX = 200
HALF_LOG_FACT = np.array([0.5 * math.lgamma(k + 1.0) for k in range(NMAX + 1)])
TWO_PI = 2.0 * math.pi


@nb.njit(cache=False)
def nterms(r):
    n = 30 + int(r * r + 12.0 * r)
    return n if n < NMAX else NMAX


@nb.njit(cache=False)
def feval(c, z):
    n = nterms(abs(z))
    p = c[n]
    dp = 0j
    for k in range(n - 1, -1, -1):
        dp = dp * z + p
        p = p * z + c[k]
    return p, dp


@nb.njit(cache=False)
def field(c, z):
    """Returns X = -grad U at z and the Newton distance |f/f'|."""
    f, fp = feval(c, z)
    X = z - (fp / f).conjugate()
    nd = abs(f / fp) if fp != 0 else 1e300
    return X, nd


@nb.njit(cache=False)
def newton_zero(c, z):
    a = z
    for _ in range(60):
        f, fp = feval(c, a)
        step = f / fp
        a = a - step
        if abs(step) < 1e-15 * (1.0 + abs(a)):
            break
    return a


@nb.njit(cache=False)
def flow_to_sink(c, z0, hmax, atol, rtol, maxsteps):
    """Integrates the gradient curve from z0.  Returns
    (status, a, tau, ell, maxabs); status 0 = reached a zero."""
    # Dormand-Prince 5(4) tableau
    a21 = 1.0 / 5.0
    a31 = 3.0 / 40.0; a32 = 9.0 / 40.0
    a41 = 44.0 / 45.0; a42 = -56.0 / 15.0; a43 = 32.0 / 9.0
    a51 = 19372.0 / 6561.0; a52 = -25360.0 / 2187.0; a53 = 64448.0 / 6561.0
    a54 = -212.0 / 729.0
    a61 = 9017.0 / 3168.0; a62 = -355.0 / 33.0; a63 = 46732.0 / 5247.0
    a64 = 49.0 / 176.0; a65 = -5103.0 / 18656.0
    b1 = 35.0 / 384.0; b3 = 500.0 / 1113.0; b4 = 125.0 / 192.0
    b5 = -2187.0 / 6784.0; b6 = 11.0 / 84.0
    e1 = 71.0 / 57600.0; e3 = -71.0 / 16695.0; e4 = 71.0 / 1920.0
    e5 = -17253.0 / 339200.0; e6 = 22.0 / 525.0; e7 = -1.0 / 40.0

    z = z0
    tau = 0.0
    ell = 0.0
    maxabs = abs(z0)
    h = 1e-3
    X, nd = field(c, z)
    s = abs(X)
    k1z = X / (1.0 + s); k1t = 1.0 / (1.0 + s); k1l = s / (1.0 + s)
    for _ in range(maxsteps):
        if nd < 1e-6:
            a = newton_zero(c, z)
            r = abs(z - a)
            return 0, a, tau + 0.5 * r * r, ell + r, maxabs
        if abs(z) > 7.5:
            return 2, z, tau, ell, maxabs
        hlim = min(hmax, 0.5 * nd)
        if h > hlim:
            h = hlim
        while True:
            X2, _ = field(c, z + h * (a21 * k1z))
            s2 = abs(X2)
            k2z = X2 / (1 + s2); k2t = 1 / (1 + s2); k2l = s2 / (1 + s2)
            X3, _ = field(c, z + h * (a31 * k1z + a32 * k2z))
            s3 = abs(X3)
            k3z = X3 / (1 + s3); k3t = 1 / (1 + s3); k3l = s3 / (1 + s3)
            X4, _ = field(c, z + h * (a41 * k1z + a42 * k2z + a43 * k3z))
            s4 = abs(X4)
            k4z = X4 / (1 + s4); k4t = 1 / (1 + s4); k4l = s4 / (1 + s4)
            X5, _ = field(c, z + h * (a51 * k1z + a52 * k2z + a53 * k3z + a54 * k4z))
            s5 = abs(X5)
            k5z = X5 / (1 + s5); k5t = 1 / (1 + s5); k5l = s5 / (1 + s5)
            X6, _ = field(c, z + h * (a61 * k1z + a62 * k2z + a63 * k3z + a64 * k4z
                                      + a65 * k5z))
            s6 = abs(X6)
            k6z = X6 / (1 + s6); k6t = 1 / (1 + s6); k6l = s6 / (1 + s6)
            znew = z + h * (b1 * k1z + b3 * k3z + b4 * k4z + b5 * k5z + b6 * k6z)
            tnew = tau + h * (b1 * k1t + b3 * k3t + b4 * k4t + b5 * k5t + b6 * k6t)
            lnew = ell + h * (b1 * k1l + b3 * k3l + b4 * k4l + b5 * k5l + b6 * k6l)
            X7, nd7 = field(c, znew)
            s7 = abs(X7)
            k7z = X7 / (1 + s7); k7t = 1 / (1 + s7); k7l = s7 / (1 + s7)
            ez = h * abs(e1 * k1z + e3 * k3z + e4 * k4z + e5 * k5z + e6 * k6z + e7 * k7z)
            et = h * abs(e1 * k1t + e3 * k3t + e4 * k4t + e5 * k5t + e6 * k6t + e7 * k7t)
            el = h * abs(e1 * k1l + e3 * k3l + e4 * k4l + e5 * k5l + e6 * k6l + e7 * k7l)
            err = max(ez / (atol + rtol * (1.0 + abs(z))),
                      et / (atol + rtol * (1.0 + tau)),
                      el / (atol + rtol * (1.0 + ell)))
            if err <= 1.0:
                break
            fac = 0.9 * err ** (-0.2) if err > 0 else 5.0
            h = h * max(0.1, min(0.5, fac))
            if h < 1e-14:
                return 3, z, tau, ell, maxabs
        z = znew; tau = tnew; ell = lnew
        if abs(z) > maxabs:
            maxabs = abs(z)
        k1z = k7z; k1t = k7t; k1l = k7l
        nd = nd7
        fac = 0.9 * err ** (-0.2) if err > 0 else 5.0
        h = h * max(0.2, min(5.0, fac))
    return 1, z, tau, ell, maxabs


@nb.njit(cache=False)
def cone_holds(c, a, rho):
    """Grid test of the cone condition C(a, rho) and of 'a is the only zero
    in the closed disc' (winding number of f on |z-a| = rho)."""
    nr = 8
    nth = 48
    for i in range(1, nr + 1):
        r = rho * i / nr
        off = 0.5 * (i % 2)
        for j in range(nth):
            th = TWO_PI * (j + off) / nth
            d = r * complex(math.cos(th), math.sin(th))
            z = a + d
            f, fp = feval(c, z)
            if f == 0:
                return False
            G = (fp / f).conjugate() - z          # grad U
            ip = (G * d.conjugate()).real
            if not (ip > 0.0 and ip >= 0.5 * abs(G) * abs(d)):
                return False
    m = 192
    tot = 0.0
    f0, _ = feval(c, a + rho)
    prev = f0
    for j in range(1, m + 1):
        th = TWO_PI * j / m
        f, _ = feval(c, a + rho * complex(math.cos(th), math.sin(th)))
        if f == 0:
            return False
        tot += math.atan2((f / prev).imag, (f / prev).real)
        prev = f
    return abs(tot - TWO_PI) < 1.0


@nb.njit(cache=False)
def U_on_circle(c, a, rho, th):
    z = a + rho * complex(math.cos(th), math.sin(th))
    f, _ = feval(c, z)
    return math.log(abs(f)) - 0.5 * (z.real * z.real + z.imag * z.imag)


@nb.njit(cache=False)
def rho_dep(c, a):
    rho = 0.0
    for j in range(1, 40):
        r = 0.5 ** j
        if cone_holds(c, a, r):
            rho = r
            break
    if rho == 0.0:
        return 0.0, np.nan
    m = 128
    best = 1e300
    jb = 0
    for j in range(m):
        u = U_on_circle(c, a, rho, TWO_PI * j / m)
        if u < best:
            best = u
            jb = j
    lo = TWO_PI * (jb - 1) / m
    hi = TWO_PI * (jb + 1) / m
    gr = 0.5 * (math.sqrt(5.0) - 1.0)
    x1 = hi - gr * (hi - lo)
    x2 = lo + gr * (hi - lo)
    f1 = U_on_circle(c, a, rho, x1)
    f2 = U_on_circle(c, a, rho, x2)
    for _ in range(50):
        if f1 < f2:
            hi = x2; x2 = x1; f2 = f1
            x1 = hi - gr * (hi - lo)
            f1 = U_on_circle(c, a, rho, x1)
        else:
            lo = x1; x1 = x2; f1 = f2
            x2 = lo + gr * (hi - lo)
            f2 = U_on_circle(c, a, rho, x2)
    best = min(best, f1, f2)
    return rho, -best


@nb.njit(parallel=True, cache=False)
def run_flow_batch(C, out):
    n = C.shape[0]
    for i in nb.prange(n):
        c = C[i]
        st, a, tau, ell, mx = flow_to_sink(c, 0j, 0.05, 1e-10, 1e-9, 200000)
        out[i, 0] = st
        out[i, 1] = tau
        out[i, 2] = ell
        out[i, 3] = abs(a)
        out[i, 4] = math.log(abs(c[0]))
        out[i, 7] = mx
        if st == 0:
            rho, dep = rho_dep(c, a)
            out[i, 5] = rho
            out[i, 6] = dep
            _, fp = feval(c, a)
            out[i, 8] = (abs(fp) ** 2) * math.exp(-abs(a) ** 2)
        else:
            out[i, 5] = np.nan
            out[i, 6] = np.nan
            out[i, 8] = np.nan


@nb.njit(parallel=True, cache=False)
def run_palm_batch(C, out):
    n = C.shape[0]
    for i in nb.prange(n):
        rho, dep = rho_dep(C[i], 0j)
        out[i, 0] = rho
        out[i, 1] = dep


def coefficients(rng, n, palm):
    xi = (rng.standard_normal((n, NMAX + 1)) +
          1j * rng.standard_normal((n, NMAX + 1))) / math.sqrt(2.0)
    if palm:
        xi[:, 0] = 0.0
        mod = np.sqrt(rng.gamma(2.0, 1.0, n))
        xi[:, 1] = mod * np.exp(1j * rng.uniform(0.0, TWO_PI, n))
    return xi * np.exp(-HALF_LOG_FACT)[None, :]


def self_test():
    """f(z) = z: radial flow, tau = -log(1-r^2)/2 and ell = r from |z0| = r."""
    c = np.zeros(NMAX + 1, dtype=np.complex128)
    c[1] = 1.0
    worst = 0.0
    for r in (0.1, 0.5, 0.9):
        st, a, tau, ell, _ = flow_to_sink(c, r * np.exp(0.7j), 0.05, 1e-10, 1e-9, 200000)
        worst = max(worst, abs(tau + 0.5 * math.log(1 - r * r)), abs(ell - r), abs(a))
    return worst


def main():
    n_flow = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
    n_palm = int(sys.argv[2]) if len(sys.argv) > 2 else 1_000_000
    batch = 20_000
    t0 = time.time()
    print("sim_flow.py: gradient flow of U = log|f| - |z|^2/2 for the GEF")
    print(f"numba threads: {nb.get_num_threads()}")
    print(f"self-test f(z)=z (exact radial flow): max error {self_test():.2e}")

    rows = []
    for b in range(0, n_flow, batch):
        m = min(batch, n_flow - b)
        C = coefficients(np.random.default_rng(10_000 + b // batch), m, False)
        out = np.empty((m, 9))
        run_flow_batch(C, out)
        rows.append(out)
    F = np.vstack(rows)
    t1 = time.time()
    rows = []
    for b in range(0, n_palm, batch):
        m = min(batch, n_palm - b)
        C = coefficients(np.random.default_rng(90_000 + b // batch), m, True)
        out = np.empty((m, 2))
        run_palm_batch(C, out)
        rows.append(out)
    P = np.vstack(rows)
    t2 = time.time()
    report(F, P, t1 - t0, t2 - t1)


def report(F, P, tf, tp):
    st = F[:, 0]
    ok = (st == 0) & np.isfinite(F[:, 6])
    tau, ell, absa, U0, rho, dep, mx, s1 = (F[ok, j] for j in range(1, 9))
    n = ok.sum()
    print(f"\n[flow] samples {len(F)}, reached a sink {int((st == 0).sum())}, "
          f"max steps {int((st == 1).sum())}, left |z|<7.5 {int((st == 2).sum())}, "
          f"step underflow {int((st == 3).sum())}, depth undefined "
          f"{int(((st == 0) & ~np.isfinite(F[:, 6])).sum())}; time {tf:.0f} s")
    print(f"[flow] max |Z| along all curves {mx.max():.3f}")

    print("\n== travel time tau_0 (Theorem B(a): Exp(2)) ==")
    se = tau.std(ddof=1) / math.sqrt(n)
    print(f"mean {tau.mean():.5f} +- {se:.5f} (1/2),  variance {tau.var(ddof=1):.5f} (1/4)")
    ks = stats.kstest(tau, lambda t: 1 - np.exp(-2 * t))
    print(f"KS test against Exp(2): D = {ks.statistic:.2e}, p = {ks.pvalue:.3f}")
    print(" t     P(tau>t)     e^{-2t}      z-score")
    for t in (0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5):
        p = (tau > t).mean()
        q = math.exp(-2 * t)
        print(f" {t:<4} {p:.4e}  {q:.4e}  {(p - q) / math.sqrt(q * (1 - q) / n):+.2f}")

    print("\n== length ell_0 (Proposition C: E ell = pi/4) ==")
    se = ell.std(ddof=1) / math.sqrt(n)
    print(f"mean {ell.mean():.5f} +- {se:.5f},  pi/4 = {math.pi / 4:.5f}, "
          f"z-score {(ell.mean() - math.pi / 4) / se:+.2f}")
    print(f"mean |a_0| {absa.mean():.5f};  max ell {ell.max():.3f}, max |a_0| {absa.max():.3f}")
    print(" R     P(ell>R)     P(|a_0|>R)   -log P(ell>R)")
    for R in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5):
        p = (ell > R).mean()
        q = (absa > R).mean()
        lp = -math.log(p) if p > 0 else float("inf")
        print(f" {R:<4} {p:.4e}  {q:.4e}  {lp:.2f}")

    print("\n== cone radius rho(a_0) (8 x 48 grid test) ==")
    for j in range(1, 8):
        r = 0.5 ** j
        print(f" rho = 2^-{j}: flow {int((rho == r).sum()):8d}   "
              f"Palm {int((P[:, 0] == r).sum()):8d}")
    print(f" rho < 2^-7: flow {int((rho < 0.5 ** 7).sum())}   Palm {int((P[:, 0] < 0.5 ** 7).sum())}")

    depP = P[np.isfinite(P[:, 1]), 1]
    print(f"\n== depth Dep(a_0) (Lemma 4.6: P(Dep>K) <= 14620 e^(-2K); Lemma 4.7: "
          f"P(Dep>K) >= e^(-2K)/600 for K >= 9); Palm samples "
          f"{len(P)}, time {tp:.0f} s ==")
    ks2 = stats.ks_2samp(dep, depP)
    print(f"two-sample KS, Dep at the sink of 0 vs Palm model: D = {ks2.statistic:.2e}, "
          f"p = {ks2.pvalue:.3f}")
    print(f"median Dep: flow {np.median(dep):.4f}, Palm {np.median(depP):.4f}; "
          f"min Dep: flow {dep.min():.3f}, Palm {depP.min():.3f}")
    print(" K     P_flow(Dep>K)  P_Palm(Dep>K)  e^{2K} P_Palm")
    for K in range(0, 8):
        p1 = (dep > K).mean()
        p2 = (depP > K).mean()
        print(f" {K:<4}  {p1:.4e}     {p2:.4e}     {math.exp(2 * K) * p2:.2f}")

    print("\n== |f'(a_0)|^2 exp(-|a_0|^2) = |(T_{a_0} f)'(0)|^2 (Corollary 4.5: Gamma(2,1)) ==")
    print(f"mean {s1.mean():.5f} (2), variance {s1.var(ddof=1):.5f} (2)")
    ks3 = stats.kstest(s1, stats.gamma(2.0).cdf)
    print(f"KS test against Gamma(2,1): D = {ks3.statistic:.2e}, p = {ks3.pvalue:.3f}")

    print("\n== independence of tau_0 and the landscape at the sink (Theorem B(b)) ==")
    print(f"Pearson corr(tau, Dep) = {np.corrcoef(tau, dep)[0, 1]:+.4f},  "
          f"Spearman = {stats.spearmanr(tau, dep).statistic:+.4f}")
    print(f"Pearson corr(tau, rho) = {np.corrcoef(tau, rho)[0, 1]:+.4f}")
    print(f"Pearson corr(tau, |(T_a f)'(0)|^2) = {np.corrcoef(tau, s1)[0, 1]:+.4f},  "
          f"Spearman = {stats.spearmanr(tau, s1).statistic:+.4f}")
    print(f"control: Pearson corr(tau, U(0)) = {np.corrcoef(tau, U0)[0, 1]:+.4f},  "
          f"Spearman = {stats.spearmanr(tau, U0).statistic:+.4f}")
    print("chi-square tests of independence on 5 x 5 quantile bins:")
    qt = np.searchsorted(np.quantile(tau, [0.2, 0.4, 0.6, 0.8]), tau)
    for name, v in (("(tau, Dep)", dep), ("(tau, |(T_a f)'(0)|^2)", s1),
                    ("control (tau, U(0))", U0)):
        qv = np.searchsorted(np.quantile(v, [0.2, 0.4, 0.6, 0.8]), v)
        table = np.zeros((5, 5))
        np.add.at(table, (qt, qv), 1)
        chi = stats.chi2_contingency(table)
        print(f" {name:<24} chi2 = {chi.statistic:10.1f} (16 d.f.),  p = {chi.pvalue:.3g}")
    print(" condition          n          P(tau>0.5|.)  P(tau>1|.)   KS p vs Exp(2)")
    conds = [("all", np.ones(n, bool)), ("Dep > 1", dep > 1), ("Dep > 2", dep > 2),
             ("Dep > 3", dep > 3), ("Dep < 0", dep < 0), ("rho = 1/2", rho == 0.5),
             ("rho <= 1/8", rho <= 0.125), ("control U(0) > 0.5", U0 > 0.5)]
    for name, m in conds:
        tt = tau[m]
        kp = stats.kstest(tt, lambda t: 1 - np.exp(-2 * t)).pvalue
        print(f" {name:<18} {int(m.sum()):9d}   {(tt > 0.5).mean():.4f}       "
              f"{(tt > 1).mean():.4f}       {kp:.3g}")
    print(f" (e^-1 = {math.exp(-1):.4f}, e^-2 = {math.exp(-2):.4f})")

    print("\n== Lemma 4.2(iv): ell <= sqrt(tau (U(0)+Dep)_+) + 1 ==")
    bound = np.sqrt(tau * np.maximum(U0 + dep, 0.0)) + 1.0
    print(f"violations {int((ell > bound).sum())},  max ell/bound {np.max(ell / bound):.4f}")

    print("\n== product formula of Section 5: P(tau (M+Dep) > r^2, M+Dep > 0) vs E h(Dep) ==")
    print(" R    M=log R   direct        E h(Dep) (empirical law of Dep)")
    for R in (2.0, 3.0, 4.0):
        M = math.log(R)
        r2 = (R - 1.0) ** 2
        s = M + dep
        direct = ((s > 0) & (tau * s > r2)).mean()
        hv = np.where(s > 0, np.exp(-2.0 * r2 / np.where(s > 0, s, 1.0)), 0.0)
        print(f" {R:<4} {M:.4f}    {direct:.4e}    {hv.mean():.4e}")


if __name__ == "__main__":
    main()
