"""Size of the Lebesgue function at the next Leja point, lambda_n(x_n), compared with Lambda_n.
Used with the recurrence  Lambda_N <= 1 + (1/tau) sum_{n<N} (1 + lambda_n(x_n))  (see the report)."""
import sys
import numpy as np
from leja_num import make_set, run


def lam(z, X, n):
    """Lebesgue function of x_0..x_{n-1} at the points z (log-domain)"""
    d = np.log(np.maximum(np.abs(X[:n][:, None] - X[:n][None, :]), 1e-300)); np.fill_diagonal(d, 0.)
    wp = d.sum(1)                                              # log|w_n'(x_k)|
    out = np.zeros(len(z))
    for a in range(0, len(z), 2048):
        D = np.log(np.maximum(np.abs(z[a:a + 2048, None] - X[None, :n]), 1e-300))
        w = D.sum(1)
        out[a:a + 2048] = np.exp(w[:, None] - D - wp[None, :]).sum(1)
    return out


if __name__ == "__main__":
    np.seterr(all='ignore')
    N = int(sys.argv[1]); G = 8192
    for name, tau, rule in (('circle', 1., 'leja'), ('ellipse', 1., 'leja'), ('curve', 1., 'leja'), ('interval', 1., 'leja'), ('two', 1., 'leja'),
                            ('circle', .5, 'close'), ('circle', .1, 'left'), ('interval', .1, 'left'), ('interval', .1, 'random')):
        z, cap, f, th = make_set(name, G)
        X, _ = run(name, tau, rule, N + 1, G)
        lx = np.array([lam(X[n:n + 1], X, n)[0] for n in range(1, N + 1)])
        ns = [n for n in (31, 63, 127, 255, 511) if n <= N]
        L = [lam(z, X, n).max() for n in ns]
        rec = [1 + (1 / tau) * np.sum(1 + lx[:n - 1]) for n in ns]
        print(f"{name:9s} tau={tau:3.1f} {rule:7s} max_(n<=N) lambda_n(x_n) = {lx.max():9.2f}  (at n = {int(lx.argmax()) + 1}), mean {lx.mean():7.2f};  "
              + "  ".join(f"n={n}: Lambda={l:8.2f} rec.bound={r:9.1f}" for n, l, r in zip(ns, L, rec)))
        sys.stdout.flush()
