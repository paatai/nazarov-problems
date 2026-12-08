r"""Numerical check of Lemma B8 of constructor_B.md, section 3.4 (two-sided jump inequality).

For p(N) = sum_k c_k exp(2 pi i theta_k N) with n frequencies, the lemma gives |p(N0)| <= n * max |p(N0 + j s)| over
0 < |j| <= n, for every step s. Here the LP (circumscribed 32-gon, factor 1.0048) computes
    V(theta) ~ max { |p(N0)| : |p(N0 + j s)| <= 1 for 0 < |j| <= n }
over random, clustered and Nelder-Mead-optimized frequency sets, and reports max V / n (should be <= 1.0048).
Single-threaded, runtime about one minute.
"""
import numpy as np
from scipy.optimize import minimize

import remez_gap as rg


def v_nodes(theta, n, s):
    js = np.array([j for j in range(-n, n + 1) if j != 0])
    return rg.lp_exp(theta, js * s, 0)


def main():
    rng = np.random.default_rng(2)
    s = 8
    print("n   best V   best V / n   (V = max |p(N0)| with |p| <= 1 at the 2n nodes N0 + j s)")
    for n in (2, 3, 5, 7, 9):
        best = 0.0
        cands = [rng.uniform(0, 1, n) for _ in range(120)]
        cands += [sc * np.arange(n) for sc in (0.002, 0.01, 0.05)]
        cands += [np.arange(n) / (n * s), np.arange(n) / s + 0.003 * np.arange(n)]
        vals = [(v_nodes(th, n, s), th) for th in cands]
        vals.sort(key=lambda t: -np.nan_to_num(t[0]))
        for v, th in vals[:3]:
            r = minimize(lambda t: -np.nan_to_num(v_nodes(t, n, s)), th, method="Nelder-Mead",
                         options={"maxiter": 300, "xatol": 1e-5, "fatol": 1e-6})
            best = max(best, v, -r.fun)
        print(f"{n:2d}  {best:7.3f}   {best / n:7.3f}")


if __name__ == "__main__":
    main()
