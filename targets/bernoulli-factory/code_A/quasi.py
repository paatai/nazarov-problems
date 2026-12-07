"""Numerical checks for the local quasi-interpolant construction (constructor A, bernoulli-factory target).

f_n(x) = sum_k lambda_{n,k}(f) p_{n,k}(x), lambda_{n,k}(g) = c_k^{(n)}(L_{n,k} g), where L_{n,k} g is the degree-(r+1)
Lagrange interpolant of g at r+2 equispaced nodes of I_{n,k} = [a, a+h], h = Delta_n(k/n)/2, a = clip(k/n - h/2, 0, 1-h),
and c_k^{(n)}(P) = sum_j P^{(j)}(k/n) mu_{n,j}(k/n)/j! is the degree-n Bernstein coefficient of P.
Numerics are evidence only.
"""
import sys
import numpy as np
from scipy.stats import binom
from math import comb, lgamma, exp


def delta(n, x):
    return np.maximum(np.sqrt(x * (1 - x) / n), 1.0 / n)


def mu(n, k, J):
    """mu_{n,j}(k/n), j=0..J: degree-n Bernstein coefficient (index k) of (y-k/n)^j, via exp(n psi(t))."""
    x = k / n
    a = np.zeros(J + 1)
    for m in range(2, J + 1):
        a[m] = ((-1) ** (m - 1) / m) * (x * (1 - x) ** m + (1 - x) * (-x) ** m)
    s = n * a  # series of n*psi
    # exponentiate power series: E' = s' E
    E = np.zeros(J + 1)
    E[0] = 1.0
    for j in range(1, J + 1):
        E[j] = sum(i * s[i] * E[j - i] for i in range(1, j + 1)) / j
    out = np.array([E[j] / comb(n, j) for j in range(J + 1)])
    return out


def mu_exact(n, k, J):
    """Direct hypergeometric formula (check)."""
    x = k / n
    out = []
    for j in range(J + 1):
        s = 0.0
        for i in range(0, j + 1):
            if i <= k and j - i <= n - k:
                s += comb(k, i) * comb(n - k, j - i) * (1 - x) ** i * (-x) ** (j - i)
        out.append(s / comb(n, j))
    return np.array(out)


def weights(n, k, r):
    """nodes y_i and weights w_i with lambda_{n,k}(g) = sum_i w_i g(y_i)."""
    x = k / n
    D = max(np.sqrt(x * (1 - x) / n), 1.0 / n)
    h = D / 2
    a = min(max(x - h / 2, 0.0), 1.0 - h)
    q = r + 1
    y = a + h * np.arange(q + 1) / q
    z = (y - x) / h
    V = np.vander(z, q + 1, increasing=True)  # V[i,j] = z_i^j
    Vinv = np.linalg.inv(V)  # coefficients: ell_i(z) = sum_j Vinv[j,i] z^j
    m = mu(n, k, q)
    w = np.array([sum(Vinv[j, i] * m[j] / h ** j for j in range(q + 1)) for i in range(q + 1)])
    return y, w


def coeffs(f, n, r):
    lam = np.empty(n + 1)
    nrm = np.empty(n + 1)
    for k in range(n + 1):
        y, w = weights(n, k, r)
        lam[k] = np.dot(w, f(y))
        nrm[k] = np.abs(w).sum()
    return lam, nrm


def elevate(c, n_target):
    c = np.asarray(c, dtype=float)
    N = len(c) - 1
    while N < n_target:
        k = np.arange(N + 2)
        cp = np.zeros(N + 2)
        cp[1:] += (k[1:] / (N + 1)) * c
        cp[:-1] += (1 - k[:-1] / (N + 1)) * c
        c = cp
        N += 1
    return c


def evalB(c, x):
    n = len(c) - 1
    k = np.arange(n + 1)
    P = binom.pmf(k[None, :], n, x[:, None])
    return P @ c


def test_grid(n):
    pts = [0.0, 1.0]
    pts += list(np.arange(1, 40) / n)
    pts += list(1 - np.arange(1, 40) / n)
    pts += list(np.linspace(0, 1, 801))
    pts += list(np.geomspace(1e-6, 0.5, 300))
    pts += list(1 - np.geomspace(1e-6, 0.5, 300))
    pts += list(0.5 + np.geomspace(1e-7, 0.1, 200)) + list(0.5 - np.geomspace(1e-7, 0.1, 200))
    x = np.unique(np.clip(np.array(pts), 0, 1))
    return x


# ---------------- test functions ----------------
def weier(y, kind, J=40):
    # kind 0: W(y)=sum 2^-j cos(2^j pi y) (Zygmund, not Lipschitz); kind 1: antiderivative; kind 2: 2nd antiderivative
    y = np.asarray(y, dtype=float)
    s = np.zeros_like(y)
    for j in range(1, J + 1):
        w = 2.0 ** j * np.pi
        if kind == 0:
            s += 2.0 ** (-j) * np.cos(w * y)
        elif kind == 1:
            s += 2.0 ** (-j) * np.sin(w * y) / w
        elif kind == 2:
            s += -2.0 ** (-j) * np.cos(w * y) / w ** 2
        elif kind == 3:
            s += -2.0 ** (-j) * np.sin(w * y) / w ** 3
    return s


def xlogx(u):
    u = np.asarray(u, dtype=float)
    out = np.zeros_like(u)
    nz = u != 0
    out[nz] = u[nz] * np.log(np.abs(u[nz]))
    return out


def make_tests(r):
    T = {}
    if r == 0:
        T['weier'] = lambda y: 0.5 + 0.25 * weier(y, 0)
        T['mid_xlogx'] = lambda y: 0.5 + 0.5 * xlogx(y - 0.5)
        T['bdry_xlogx'] = lambda y: 0.5 + 0.5 * xlogx(y)
    elif r == 1:
        T['weier'] = lambda y: 0.5 + 2.0 * weier(y, 1)
        T['mid_x2logx'] = lambda y: 0.5 + 0.5 * (y - 0.5) * xlogx(y - 0.5)
        T['bdry_x2logx'] = lambda y: 0.5 + 0.5 * y * xlogx(y)
    elif r == 2:
        T['weier'] = lambda y: 0.5 + 10.0 * weier(y, 2)
        T['mid_x3logx'] = lambda y: 0.5 + 1.0 * (y - 0.5) ** 2 * xlogx(y - 0.5)
        T['bdry_x3logx'] = lambda y: 0.5 + 0.5 * y ** 2 * xlogx(y)
    elif r == 3:
        T['weier'] = lambda y: 0.5 + 50.0 * weier(y, 3)
        T['mid_x4logx'] = lambda y: 0.5 + 2.0 * (y - 0.5) ** 3 * xlogx(y - 0.5)
        T['bdry_x4logx'] = lambda y: 0.5 + 0.5 * y ** 3 * xlogx(y)
    return T


def run(r, levels, use_bernstein=False):
    alpha = r + 1
    T = make_tests(r)
    for name, f in T.items():
        print(f"== r={r} alpha={alpha} test={name} {'[plain Bernstein B_n]' if use_bernstein else '[quasi-interpolant]'}")
        prev = None
        for ell in levels:
            n = 2 ** ell
            if use_bernstein:
                lam = f(np.arange(n + 1) / n)
                nrm = np.ones(n + 1)
            else:
                lam, nrm = coeffs(f, n, r)
            x = test_grid(n)
            err = np.abs(evalB(lam, x) - f(x)) / delta(n, x) ** alpha
            kk = np.arange(n + 1) / n
            line = f"n={n:6d}  max|f-f_n|/D^a={err.max():8.4f} (at x={x[err.argmax()]:.3e})  max||lam||={nrm.max():7.3f}"
            line += f"  coef range=[{lam.min():.4f},{lam.max():.4f}]"
            if prev is not None:
                d = lam - elevate(prev, n)
                rb = np.abs(d) / delta(n, kk) ** alpha
                line += f"  max|incr_k|/D_n(k/n)^a={rb.max():8.4f} (k/n={kk[rb.argmax()]:.3e})"
            print(line, flush=True)
            prev = lam


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('mu', 'all'):
        print("== mu check: max_k |mu_{n,j}(k/n)| / Delta_n(k/n)^j")
        for n in [8, 16, 64, 256, 1024, 4096]:
            J = 7
            rat = np.zeros(J + 1)
            for k in range(n + 1):
                m = mu(n, k, J)
                if n <= 64:
                    me = mu_exact(n, k, J)
                    assert np.allclose(m, me, rtol=1e-8, atol=1e-14), (n, k, m, me)
                D = max(np.sqrt((k / n) * (1 - k / n) / n), 1.0 / n)
                rat = np.maximum(rat, np.abs(m) / D ** np.arange(J + 1))
            print(f"n={n:5d} " + " ".join(f"j={j}:{rat[j]:.3f}" for j in range(J + 1)), flush=True)
    for r in range(4):
        if which in (f'r{r}', 'all'):
            levels = range(4, 13) if r <= 1 else range(4, 12)
            run(r, levels)
            if r >= 1:
                run(r, levels, use_bernstein=True)
