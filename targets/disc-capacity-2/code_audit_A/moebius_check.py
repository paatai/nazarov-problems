"""Audit check 1: the Moebius family u = m log|phi_a|, m*(1+a)/(1-a) <= 1 (all capacities explicit).

Everything is done with logarithms, so that delta, m and cap E may be extremely small.
Checks: Theorem 1 (defect against C_0), Theorem 2, Theorem 3(a), (6.1), N <= 5 R_*, Theorem 3(b),
the existence of a for a given pair (delta, Lambda), and the claims of Section 7, items 4 and 5.
"""
import numpy as np
from math import log, exp, expm1, log1p, sqrt

rng = np.random.default_rng(20261221)
C0 = log(175 / 2)


def one_minus_a2(m):
    return 4 * m / (1 + m) ** 2


def logN(x, b):
    """log N(r) for r = e^{-x}, 1-a^2 = b: N = b/(1 - r^2 a^2), 1 - r^2 a^2 = (1-r^2) + r^2 b."""
    r2 = np.exp(-2 * x)
    return np.log(b) - np.log(-np.expm1(-2 * x) + r2 * b)


def Rstar_log(delta, Lam, logdelta=None):
    """log R_* where R (Lam + log R) = delta; with R = e^{-Lam+s}: s e^s = delta e^{Lam}, s = W(delta e^Lam)."""
    y = (np.log(delta) if logdelta is None else logdelta) + Lam          # log of the argument of W
    # Newton for s + log s = y
    s = np.where(y > 1, np.maximum(y - np.log(np.maximum(y, 1.0)), 0.3), np.exp(np.minimum(y, 1.0)) * 0.6)
    for _ in range(80):
        f = s + np.log(s) - y
        step = f / (1 + 1 / s)
        sn = s - step
        s = np.where(sn > 0, sn, s / 2)
    return -Lam + s, s


def main():
    n = 400000
    # a: m_max = (1-a)/(1+a); m = theta * m_max with theta <= 1 (mass <= 1)
    mm = 10 ** rng.uniform(-14, 0, n)
    theta = np.where(rng.random(n) < 0.5, 1.0, 10 ** rng.uniform(-6, 0, n))
    b = one_minus_a2(mm)                      # 1-a^2
    m = theta * mm
    x = 10 ** rng.uniform(-10, 3.0, n)        # delta/m
    delta = m * x
    u = rng.random(n)
    c = np.where(u < .6, rng.uniform(0.001, 0.999, n), np.where(u < .8, 10 ** rng.uniform(-6, 0, n), 1 - 10 ** rng.uniform(-9, -0.01, n)))
    c = np.clip(c, 1e-9, 1 - 1e-12)
    Lam = x - logN(x, b)
    La = c * x - logN(c * x, b)               # log 1/cap A_{c delta}
    ok = np.isfinite(Lam) & np.isfinite(La)
    print("samples", ok.sum())

    # Theorem 2
    minfac = np.minimum(1.0, delta / Lam)
    lq2 = -La + c * Lam - (1 - c) * np.log(minfac)
    print("Thm 2: min log quotient cap A/((cap E)^c min(1,d/L)^{1-c}) =", lq2[ok].min(), " i.e.", np.exp(lq2[ok].min()))

    # Theorem 3a: only for delta <= Lam
    sel = ok & (delta <= Lam)
    lR, s = Rstar_log(delta, Lam)
    resid = np.abs((s + np.log(s)) - (np.log(delta) + Lam))[sel].max()
    lq3 = -La + c * Lam - (1 - c) * lR
    print("Thm 3a: residual of R_*:", resid, " min quotient", np.exp(lq3[sel].min()), " max c*quotient", (np.log(c) + lq3)[sel & (theta == 1)].max(), "(log) for total mass 1:",
          np.exp((np.log(c) + lq3)[sel & (theta == 1)].max()))
    one = sel & (theta == 1)
    print("   total mass 1: quotient range", np.exp(lq3[one].min()), np.exp(lq3[one].max()), " max of quotient*c", np.exp((lq3 + np.log(c))[one].max()))

    # (6.1) and N <= 5 R_*
    lN = logN(x, b)
    lhs = -La
    rhs = -np.log(c) - c * Lam + (1 - c) * lN
    print("(6.1): max of lhs-rhs", (lhs - rhs)[ok].max())
    print("N/R_*: max over total mass 1:", np.exp((lN - lR)[one].max()), " (claimed <= 5)")
    print("Thm 3b: max of log cap A - log[(5/c)(cap E)^c R_*^{1-c}] :", (lhs - (np.log(5 / c) - c * Lam + (1 - c) * lR))[one].max())

    # Theorem 1: defect  log 1/cap A - [c Lam + (1-c) l + (R/delta)(Lam-l)] maximised over a grid of admissible R
    best = np.full(n, -np.inf)
    Rmax = np.minimum(0.5, (1 - c) * delta)
    for f in np.concatenate([[1.0], 10 ** np.linspace(-0.05, -12, 60)]):
        R = Rmax * f
        l = -np.log(R)
        d = La - (c * Lam + (1 - c) * l + (R / delta) * (Lam - l))
        best = np.maximum(best, d)
    print("Thm 1: max defect (must be <= C0 = %.4f):" % C0, best[ok].max())

    # existence of a for given (delta, Lambda), Lambda >= delta : bisection in log m
    bad = 0
    worst = -np.inf
    for _ in range(3000):
        L = 10 ** rng.uniform(-3, 3)
        d = L * 10 ** rng.uniform(-12, 0) if rng.random() < .8 else L
        cc = rng.uniform(0.01, 0.99)
        f = lambda lm: d / exp(lm) - float(logN(np.array(d / exp(lm)), one_minus_a2(exp(lm)))) - L
        lo, hi = log(d) - 60 - log(L + 1), 0.0
        # f(hi) = d - L <= 0, f(lo) > 0
        if f(hi) > 1e-12:
            bad += 1
            continue
        while f(lo) <= 0:
            lo -= 5
        for _ in range(200):
            mid = .5 * (lo + hi)
            if f(mid) > 0:
                lo = mid
            else:
                hi = mid
        mr = exp(hi)
        xx = d / mr
        bb = one_minus_a2(mr)
        cap_a = -(cc * xx - float(logN(np.array(cc * xx), bb)))
        lRs = float(Rstar_log(np.array([d]), np.array([L]))[0][0])
        w = cap_a - (log(5 / cc) - cc * L + (1 - cc) * lRs)
        worst = max(worst, w)
    print("pairs (delta,Lambda): failures", bad, " max log violation of 3(b):", worst)

    # Section 7 item 4: is Theorem 3(a) 'of the same order as the trivial bound' when log(Lam/delta) > Lam ?
    for L in (10., 100., 1000.):
        lRs, s = Rstar_log(None, np.array([L]), logdelta=np.array([log(0.5 * L) - L]))
        print("item 4: Lam=%g, delta=Lam e^{-Lam}/2: log(R_*/cap E) = %.4f, so R_*^{1-c}(cap E)^c / cap E = exp((1-c)*that) -> unbounded" % (L, s[0]))


if __name__ == "__main__":
    main()
