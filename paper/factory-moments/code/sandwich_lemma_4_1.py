"""Numerical check (evidence only, Section 8 of main.tex): end-to-end test of the one-bump sandwich of Lemma 4.1.

The proven constants (c_* ~ 1e-7 for beta = 2) make N_b astronomically large, so the structure is tested with
practical constants: q = 1 (QI_n = B_n), beta = L = 2, theta = 1, c_* = 1, D = 1.25 x (numerically needed D),
A = 2(3^L Lambda_1 + D(theta+1)), c_0 = max{L/2, L/(4(1-2^{-alpha/2})), 1/c_*}. Every inequality of the construction
is then checked directly: (S1) on a fine grid, (S2) coefficientwise for all consecutive dyadic degrees (including the
transition N_b/2 -> N_b), coefficient bound, and the moment profile sum_n n^alpha tau_n(p) against min{1,(w/delta)^alpha}.
Elevation degree n -> 2n is done exactly by n successive degree raisings.
"""
import sys
import numpy as np
from scipy.special import gammaln


def psi(t):
    out = np.zeros_like(t, dtype=float)
    m = np.abs(t) < 1
    out[m] = np.exp(1.0 - 1.0 / (1.0 - t[m] ** 2))
    return out


def raise_once(c):
    m = len(c) - 1
    k = np.arange(m + 2)
    out = np.zeros(m + 2)
    out[1:] += (k[1:] / (m + 1)) * c
    out[:-1] += ((m + 1 - k[:-1]) / (m + 1)) * c
    return out


def elevate(c, n_to):
    while len(c) - 1 < n_to:
        c = raise_once(c)
    return c


def bern_eval(coef, y, chunk=400):
    n = len(coef) - 1
    k = np.arange(n + 1)
    lc = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)
    out = np.empty(len(y))
    for s in range(0, len(y), chunk):
        yy = y[s:s + chunk]
        with np.errstate(divide="ignore", invalid="ignore"):
            A = lc[None, :] + k[None, :] * np.log(yy)[:, None] + (n - k)[None, :] * np.log1p(-yy)[:, None]
        A = np.where(np.isnan(A), -np.inf, A)
        P = np.exp(A)
        P[yy == 0, :] = 0; P[yy == 0, 0] = 1
        P[yy == 1, :] = 0; P[yy == 1, n] = 1
        out[s:s + chunk] = P @ coef
    return out


def run(alpha, w, xi, n_max_factor=16):
    L = beta = 2
    theta, cstar, Lam = 1.0, 1.0, 1.0
    eps = 1.0
    a = eps * w ** (2 * alpha)
    b = lambda y: a * psi((y - xi) / w)
    W = lambda y: a * w ** (-beta) * (1 + np.abs(y - xi) / w) ** (-L)
    phi = lambda n, y: theta * n ** (-beta) + (y * (1 - y) / n) ** (beta / 2)
    n0 = 2
    Ls = [n0 * 2 ** l for l in range(40)]
    Nb = min(n for n in Ls if n >= (cstar * w) ** -2)
    Ls = [n for n in Ls if n <= n_max_factor * Nb]
    # --- needed D in the resolved regime (consistency and sandwich)
    Dneed = 0.0
    y = np.unique(np.concatenate([np.linspace(0, 1, 3001), xi + w * np.linspace(-3, 3, 1201)]))
    y = y[(y >= 0) & (y <= 1)]
    for n in [m for m in Ls if m >= Nb and 2 * m in Ls]:
        kn, k2n = np.arange(n + 1) / n, np.arange(2 * n + 1) / (2 * n)
        d = b(k2n) - elevate(b(kn), 2 * n)                      # c^{(2n)}(B_{2n} b - B_n b)
        brace = elevate(W(kn) * phi(n, kn), 2 * n) - W(k2n) * phi(2 * n, k2n)
        if np.min(brace) <= 0:
            print("  brace not positive at n =", n, np.min(brace)); return
        Dneed = max(Dneed, np.max(np.abs(d) / brace))
    for n in [m for m in Ls if m >= Nb]:
        kn = np.arange(n + 1) / n
        err = np.abs(bern_eval(b(kn), y) - b(y))
        bar = bern_eval(W(kn) * phi(n, kn), y)
        Dneed = max(Dneed, np.max(err / bar))
    D = 1.25 * Dneed
    A = 2 * (3 ** L * Lam + D * (theta + 1))
    c0 = max(L / 2, L / (4 * (1 - 2 ** (-alpha / 2))), 1 / cstar)
    K = lambda u: (1 + u ** 2) ** (-L / 2)

    def coefs(n):
        kn = np.arange(n + 1) / n
        if n < Nb:
            rho = (Nb / (2 * n)) ** (alpha / 2)
            Phi = A * a * rho * K((kn - xi) * np.sqrt(n) / c0)
            return -Phi, Phi
        return b(kn) - D * W(kn) * phi(n, kn), b(kn) + D * W(kn) * phi(n, kn)

    worst_S1, worst_S2, maxcoef = np.inf, np.inf, 0.0
    taus = {}
    for i, n in enumerate(Ls):
        G, H = coefs(n)
        maxcoef = max(maxcoef, np.max(np.abs(G)), np.max(np.abs(H)))
        Gy, Hy, by = bern_eval(G, y), bern_eval(H, y), b(y)
        worst_S1 = min(worst_S1, np.min(by - Gy) / a, np.min(Hy - by) / a)
        taus[n] = (H - G)
        if i + 1 < len(Ls):
            G2, H2 = coefs(2 * n)
            eG, eH = elevate(G, 2 * n), elevate(H, 2 * n)
            s2 = min(np.min(G2 - eG), np.min(eH - H2))
            worst_S2 = min(worst_S2, s2 / a)
    print(f"alpha={alpha} w=1/{round(1/w)} xi={xi}: N_b={Nb}, degrees {Ls[0]}..{Ls[-1]}, D_needed={Dneed:.3f}, D={D:.3f}, A={A:.2f}, c0={c0:.3f}")
    print(f"  (S1) min over n,p of (b-G_n, H_n-b)/a = {worst_S1:.3e}   (>= 0 required, up to roundoff)")
    print(f"  (S2) min over consecutive n of coefficient margins /a = {worst_S2:.3e}   (>= 0 required)")
    print(f"  (S3) max |coefficient| / (eps w^alpha) = {maxcoef / (eps * w ** alpha):.3f}")
    ps = xi + np.array([0, 0.5, 1, 2, 4, 8, 16, 32, 64]) * w
    ps = ps[ps <= 1]
    mom = np.zeros(len(ps))
    for n in Ls:
        mom += n ** alpha * bern_eval(taus[n], ps)
    n_last = Ls[-1]
    tail = n_last ** alpha * bern_eval(taus[n_last], ps) * (2 ** (alpha - beta / 2) / (1 - 2 ** (alpha - beta / 2)))
    mom += tail
    for p, m in zip(ps, mom):
        dl = abs(p - xi)
        ref = min(1.0, (w / dl) ** alpha) if dl > 0 else 1.0
        print(f"    delta/w={dl / w:6.1f}  sum n^a tau_n(p) = {m:.4e}   / (eps*min(1,(w/delta)^a)) = {m / (eps * ref):.3f}")


if __name__ == "__main__":
    alpha = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    for w in [1 / 16, 1 / 32, 1 / 64]:
        run(alpha, w, 0.5)
    run(alpha, 1 / 32, 0.3)
