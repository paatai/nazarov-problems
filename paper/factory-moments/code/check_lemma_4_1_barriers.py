"""Numerical checks (evidence only, Section 6 of main.tex) of the two barrier inequalities behind Lemma 4.1 (Steps 2(a) and 4 of its proof).
Here L denotes the exponent of the kernel (1+u^2)^(-L/2); main.tex takes L = beta = q+1.

(U) unresolved regime: for J ~ Hyp(2n, k, n), x = k/2n, K(u) = (1+u^2)^(-L/2),
      E K((J/n - xi) sqrt(n)/c0) >= 2^(-alpha/2) K((x - xi) sqrt(2n)/c0)
    i.e. consistency of the decaying-height kernels, with c0 = max(L/2, L/(4(1-2^(-alpha/2)))) (the 1/c_* term
    only enlarges c0).  Also reports the smallest c0 (bisection) for which it holds on the tested range.
(R) resolved regime, Step 2(a): with W(y) = (1+|y-xi|/w)^(-L), phi_n = theta n^(-beta) + (x(1-x)/n)^(beta/2),
      E[(W phi_n)(J/n)] >= (1+gamma/2) W(x) phi_{2n}(x)   whenever n^(-1/2) <= c w,
    reporting the largest c (on a grid) for which it holds; theta = theta_0(beta) of [BF, Lemma 6.1] and theta = 1.
Evidence only ([numerical]).
"""
import numpy as np
from scipy.special import gammaln

_CACHE = {}


def _lnC(a, b):
    with np.errstate(invalid="ignore"):
        out = gammaln(a + 1) - gammaln(b + 1) - gammaln(a - b + 1)
    return np.where((b < 0) | (b > a), -np.inf, out)


def hyp_matrix(n):
    """H[k, j] = C(k, j) C(2n-k, n-j) / C(2n, n), the law H_{2n,n}(k, .) of [BF, Lemma 2.1]."""
    if n not in _CACHE:
        k = np.arange(2 * n + 1, dtype=float)[:, None]
        j = np.arange(n + 1, dtype=float)[None, :]
        _CACHE[n] = np.exp(_lnC(k, j) + _lnC(2 * n - k, n - j) - _lnC(np.float64(2 * n), np.float64(n)))
    return _CACHE[n]


def check_U(alpha, L, c0, ns, xis):
    worst = np.inf
    for n in ns:
        H = hyp_matrix(n)
        x = np.arange(2 * n + 1) / (2 * n)
        y = np.arange(n + 1) / n
        for xi in xis:
            Kn = (1 + ((y - xi) * np.sqrt(n) / c0) ** 2) ** (-L / 2)
            K2n = (1 + ((x - xi) * np.sqrt(2 * n) / c0) ** 2) ** (-L / 2)
            lhs = H @ Kn
            worst = min(worst, np.min((lhs - 2 ** (-alpha / 2) * K2n) / K2n))
    return worst


def theta0(beta):
    gamma = (2 ** (beta / 2) - 1) / 2
    eta = (1 - 2 ** (-beta / 2)) / 2
    Cp = beta / 2 * abs(beta / 2 - 1) + beta
    cpp = max(8 ** (2 - beta / 2), 3 ** (beta / 2 - 2))
    ca = max(4, 2 * Cp * cpp)
    Ks = 2 * ca / eta
    return max(1.0, 2 * ca / eta * (Ks / 2) ** (beta / 2)), gamma


def check_R(beta, L, theta, gamma, ns, c, xis):
    worst = np.inf
    for n in ns:
        w = 1 / (c * np.sqrt(n))  # largest w-scale allowed: n^(-1/2) = c w
        H = hyp_matrix(n)
        x = np.arange(2 * n + 1) / (2 * n)
        y = np.arange(n + 1) / n
        phin = theta * n ** (-beta) + (y * (1 - y) / n) ** (beta / 2)
        phi2n = theta * (2 * n) ** (-beta) + (x * (1 - x) / (2 * n)) ** (beta / 2)
        for xi in xis:
            Wy = (1 + np.abs(y - xi) / w) ** (-L)
            Wx = (1 + np.abs(x - xi) / w) ** (-L)
            ratio = (H @ (Wy * phin)) / (Wx * phi2n)
            worst = min(worst, np.min(ratio))
    return worst - (1 + gamma / 2)


if __name__ == "__main__":
    ns = [4, 16, 64, 256, 1024]
    xis = [0.5, 0.3, 0.05]
    print("(U) unresolved consistency, margin min_k (E K_n - 2^(-a/2) K_2n)/K_2n  (>=0 required)")
    for alpha in [0.25, 0.5, 0.9, 1.5, 3.0]:
        q = int(np.floor(2 * alpha)) if 2 * alpha >= 1 else 1
        q = max(q, 1)
        L = q + 1
        c0 = max(L / 2, L / (4 * (1 - 2 ** (-alpha / 2))))
        m = check_U(alpha, L, c0, ns, xis)
        lo, hi = 0.05, c0
        for _ in range(22):
            mid = (lo + hi) / 2
            if check_U(alpha, L, mid, ns, xis) >= 0:
                hi = mid
            else:
                lo = mid
        print(flush=True); print(f"  alpha={alpha:4.2f} L={L} c0(formula)={c0:7.3f} margin={m:8.4f}   smallest working c0 ~ {hi:6.3f}")
    print("(R) resolved barrier with margin: largest grid c with min ratio - (1+gamma/2) >= 0")
    for beta in [2, 3, 4]:
        L = beta
        th0, gamma = theta0(beta)
        for theta in [th0, 1.0]:
            best = None
            for c in [16, 8, 4, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01]:
                if check_R(beta, L, theta, gamma, [16, 64, 256, 1024], c, [0.5, 0.3, 0.05]) >= 0:
                    best = c
                    break
            print(f"  beta={beta} theta={theta:10.1f} gamma={gamma:.3f}: holds for c = {best}")
