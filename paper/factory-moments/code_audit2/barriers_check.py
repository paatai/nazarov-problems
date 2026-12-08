"""Independent spot check (paper audit 2) of the one-bump barrier inequalities of Lemma 4.1.

Evidence only. Exact binomial / hypergeometric laws (scipy). Constants as in Sec. 4.1 of main.tex, except
that the moment constants C_s of condition (M) are replaced by numerical LOWER estimates (sup over a finite
range); this makes c_* larger, i.e. the hypothesis Delta_n <= c_* w weaker, so the test is stronger.

Checks, for exponents beta = q+1 and for degrees n in L (powers of 2):
 2(a)  sum_j H_{2n,n}(k,j) (W phi_n)(j/n) >= (1+gamma/2) W(x) phi_{2n}(x),  x = k/(2n),  w = n^{-1/2}/c_*;
 2(b)  B_n[W phi_n](p) >= (3/4) 2^{-beta/2} W(p) Delta_n(p)^beta;
 4     sum_j H_{2n,n}(k,j) K((j/n-xi) sqrt(n)/c0) >= 2^{-alpha/2} K((x-xi) sqrt(2n)/c0)   (unresolved consistency),
       and B_n[K(( . -xi) sqrt n/c0)](y) >= (1/2) K((y-xi) sqrt n /c0)                  (unresolved (S1)).
"""
import numpy as np
from scipy.stats import hypergeom, binom

rng = np.random.default_rng(1)


def Delta(n, x):
    return np.maximum(np.sqrt(x * (1 - x) / n), 1.0 / n)


def theta0(al):
    # [BF, Lemma 6.1] constants, exponent al
    gam = (2 ** (al / 2) - 1) / 2
    eta = (1 - 2 ** (-al / 2)) / 2
    Cp = (al / 2) * abs(al / 2 - 1) + al
    cpp = max(8 ** (2 - al / 2), 3 ** (al / 2 - 2))
    ca = max(4, 2 * Cp * cpp)
    Ks = 2 * ca / eta
    return max(1.0, (2 * ca / eta) * (Ks / 2) ** (al / 2)), gam


def hyp_law(n, k):
    """law of J ~ H_{2n,n}(k,.) on its support (window)."""
    n, k = int(n), int(k)
    lo, hi = max(0, k - n), min(k, n)
    if hi - lo > 4000:
        kf, nf = float(k), float(n)
        sd = np.sqrt(kf * (2 * nf - kf) * nf * nf / ((2 * nf) ** 2 * (2 * nf - 1)))
        lo, hi = max(lo, int(k / 2 - 40 * sd - 10)), min(hi, int(k / 2 + 40 * sd + 10))
    j = np.arange(lo, hi + 1)
    pm = hypergeom(2 * n, k, n).pmf(j)
    keep = pm > 1e-300
    return j[keep], pm[keep]


_CACHE = {}


def est_C(s, nmax=512):
    """numerical lower estimates of C_s: binomial and hypergeometric (2m,m) forms of (M)."""
    if s in _CACHE:
        return _CACHE[s]
    best = 1.0
    for n in [1, 2, 3, 4, 5, 8, 16, 32, 64, 128, 256, nmax]:
        xs = np.linspace(0, 1, 201)
        k = np.arange(n + 1)
        for x in xs:
            v = np.sum(np.abs(k / n - x) ** s * binom(n, x).pmf(k)) / Delta(n, x) ** s
            best = max(best, v)
    for m in [1, 2, 3, 4, 8, 16, 64, 256]:
        for k in range(0, 2 * m + 1, max(1, (2 * m) // 64)):
            x = k / (2 * m)
            j, pm = hyp_law(m, k)
            v = np.sum(pm * np.abs(j / m - x) ** s) / Delta(m, x) ** s
            best = max(best, v)
    _CACHE[s] = best
    return best


def K(u, beta):
    return (1 + u * u) ** (-beta / 2)


def check_resolved(beta, ns):
    th, gam = theta0(beta)
    C1, Cb1 = est_C(1), est_C(beta + 1)
    cstar = gam / (beta * (th + 1) * 2 ** (2 * beta) * (C1 + Cb1))
    phi = lambda n, x: th * n ** (-beta) + (x * (1 - x) / n) ** (beta / 2)
    worst_a, worst_b = np.inf, np.inf
    for n in ns:
        w = n ** -0.5 / cstar
        for xi in [0.25, 0.4, 0.5, 0.6, 0.75] + list(rng.uniform(0, 1, 3)):
            W = lambda y: (1 + np.abs(y - xi) / w) ** (-beta)   # a w^{-beta} dropped (scale invariant)
            ks = sorted(set(list(range(0, min(2 * n, 40) + 1)) + list(range(max(0, 2 * n - 40), 2 * n + 1))
                            + list(np.linspace(0, 2 * n, 60).astype(int)) + [int(round(2 * n * xi))]))
            for k in ks:
                x = k / (2 * n)
                j, pm = hyp_law(n, k)
                lhs = np.sum(pm * W(j / n) * phi(n, j / n))
                rhs = (1 + gam / 2) * W(x) * phi(2 * n, x)
                worst_a = min(worst_a, lhs / rhs - 1)
            for p in list(np.linspace(0, 1, 41)) + [xi]:
                sdb = np.sqrt(n * p * (1 - p))
                kk = np.arange(max(0, int(n * p - 40 * sdb - 10)), min(n, int(n * p + 40 * sdb + 10)) + 1)
                lhs = np.sum(binom(n, p).pmf(kk) * W(kk / n) * phi(n, kk / n))
                rhs = 0.75 * 2 ** (-beta / 2) * W(p) * Delta(n, p) ** beta
                worst_b = min(worst_b, lhs / rhs - 1)
    return th, gam, C1, Cb1, cstar, worst_a, worst_b


def check_unresolved(alpha, ns, with_cstar_term):
    q = max(1, int(np.floor(2 * alpha)))
    beta = q + 1
    th, gam = theta0(beta)
    c0 = max(beta / 2, beta / (4 * (1 - 2 ** (-alpha / 2))))
    if with_cstar_term:
        C1, Cb1 = est_C(1), est_C(beta + 1)
        cstar = gam / (beta * (th + 1) * 2 ** (2 * beta) * (C1 + Cb1))
        c0 = max(c0, 1 / cstar)
    worst4, worstS1 = np.inf, np.inf
    for n in ns:
        for xi in [0.0, 0.05, 0.3, 0.5] + list(rng.uniform(0, 1, 3)):
            ks = sorted(set(list(range(0, min(2 * n, 30) + 1)) + list(np.linspace(0, 2 * n, 80).astype(int))
                            + [int(round(2 * n * xi)) + d for d in range(-3, 4) if 0 <= int(round(2 * n * xi)) + d <= 2 * n]))
            for k in ks:
                x = k / (2 * n)
                j, pm = hyp_law(n, k)
                lhs = np.sum(pm * K((j / n - xi) * np.sqrt(n) / c0, beta))
                rhs = 2 ** (-alpha / 2) * K((x - xi) * np.sqrt(2 * n) / c0, beta)
                worst4 = min(worst4, lhs / rhs - 1)
            kk = np.arange(n + 1)
            for y in list(np.linspace(0, 1, 41)) + [xi]:
                lhs = np.sum(binom(n, y).pmf(kk) * K((kk / n - xi) * np.sqrt(n) / c0, beta))
                worstS1 = min(worstS1, lhs / (0.5 * K((y - xi) * np.sqrt(n) / c0, beta)) - 1)
    return beta, c0, worst4, worstS1


if __name__ == "__main__":
    ns = [2 ** i for i in range(1, 11)]
    print("Step 2(a)/(b), resolved barrier, theta = theta_0(beta), w = n^{-1/2}/c_* (smallest allowed w)")
    for beta in [2, 3, 4]:
        th, gam, C1, Cb1, cstar, wa, wb = check_resolved(beta, ns + [2 ** 14, 2 ** 17])
        print(f"  beta={beta} theta0={th:.1f} gamma={gam:.3f} C1~{C1:.3f} C_(beta+1)~{Cb1:.3f} c_*~{cstar:.3e}:"
              f" min rel. margin 2(a) = {wa:.4f}, 2(b) = {wb:.4f}  (>= 0 required)")
    print("Step 4, unresolved consistency and (S1), exact hypergeometric/binomial laws")
    for alpha in [0.1, 0.25, 0.5, 0.9, 1.5, 3.0]:
        for tag in [False, True]:
            beta, c0, w4, wS1 = check_unresolved(alpha, ns, tag)
            print(f"  alpha={alpha:4.2f} beta={beta} c0={c0:10.3f} ({'with' if tag else 'without'} 1/c_* term):"
                  f" min rel. margin consistency = {w4:.4f}, (S1) B_n Phi >= Phi/2: {wS1:.4f}")
