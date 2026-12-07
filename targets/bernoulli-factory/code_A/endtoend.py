"""End-to-end check of the assembled family g_n = f_n - D B_n phi_n, h_n = f_n + D B_n phi_n on n = 2^l (evidence only).

(1) Lemma 8: min_k (E_{m->2m} phi_m(./m))_k / phi_{2m}(k/2m) versus 1+gamma, gamma=(2^{a/2}-1)/2.
(2) Smallest D making (iii) and (iv) hold at each level:
    D_iv(n)  = max_k |lam_n,k - (E lam_{n/2})_k| / ((E phi_{n/2})_k - phi_n(k/n)),
    D_iii(n) = max_x |f - f_n|(x) / B_n phi_n(x).
Bounded D_iv, D_iii in n is what Theorem A predicts.
"""
import sys
import numpy as np
from quasi import coeffs, elevate, evalB, test_grid, make_tests


def phi(n, x, a, theta):
    return theta * n ** (-a) + (x * (1 - x) / n) ** (a / 2)


def lemma8(a, theta, ms):
    g = (2 ** (a / 2) - 1) / 2
    worst = np.inf
    for m in ms:
        e = elevate(phi(m, np.arange(m + 1) / m, a, theta), 2 * m)
        rat = e / phi(2 * m, np.arange(2 * m + 1) / (2 * m), a, theta)
        worst = min(worst, rat.min())
    return worst, 1 + g


if __name__ == '__main__':
    # usage: python3 endtoend.py <r> [theta=20] [lmax=11]
    r = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    theta = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
    lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 11
    a = r + 1
    for th in [1.0, 2.0, 5.0, 20.0]:
        w, target = lemma8(a, th, [2 ** l for l in range(1, 12)])
        print(f"alpha={a} theta={th}: min_k ratio over m<=2048 = {w:.4f}  (1+gamma = {target:.4f})", flush=True)
    print(f"end-to-end with theta={theta}", flush=True)
    for name, f in make_tests(r).items():
        prev = None
        for l in range(4, lmax + 1):
            n = 2 ** l
            lam, _ = coeffs(f, n, r)
            x = test_grid(n)
            Bphi = evalB(phi(n, np.arange(n + 1) / n, a, theta), x)
            D_iii = (np.abs(evalB(lam, x) - f(x)) / Bphi).max()
            line = f"alpha={a} {name:12s} n={n:5d}  D_iii={D_iii:8.4f}"
            if prev is not None:
                m = n // 2
                incr = lam - elevate(prev, n)
                gap = elevate(phi(m, np.arange(m + 1) / m, a, theta), n) - phi(n, np.arange(n + 1) / n, a, theta)
                assert gap.min() > 0
                D_iv = (np.abs(incr) / gap).max()
                line += f"  D_iv={D_iv:8.4f}"
            print(line, flush=True)
            prev = lam
