"""Evidence only: checks for blind_reconstruction_A2.md.

1. Lemma 5.1: F_i(d) = (v^r_i + v^l_i) d_i, F_i(e) = v^r_i e_i, v^r nondecreasing, v^l nonincreasing
   => e_i/d_i nonincreasing in i.  Control: v^l in random order.
2. Lemma 5.2 for w = 1: the gaps of P(1,1,1,...) are nonincreasing (whole-line solution: integers).
3. Growth: nu([0,R]) ~ R^{1+beta/2}, i.e. P_j ~ j^{1/(1+beta/2)} for w = 1. The half-line system is
   truncated at n+1 atoms and the field of the atoms beyond is replaced by that of the density of the
   blow-down limit, b t^{beta/2} dt on (T, infinity), matched to the mass n+1 (one-parameter fixed point).
"""
import sys

import numpy as np

from check_A import F_and_A, follow, phi, solve1

rng = np.random.default_rng(5)


def lemma51():
    print("1. Lemma 5.1, 20 random cases, 15 gaps")
    for beta in (0.2, 0.7):
        worst = ctrl = -1.0
        res = 0.0
        for _ in range(10):
            w = np.exp(rng.uniform(-3, 3, 16))
            vr = np.sort(np.exp(rng.uniform(-3, 3, 15)))
            vl = np.sort(np.exp(rng.uniform(-3, 3, 15)))[::-1]
            one, r0 = solve1(w, beta)
            e, r1 = follow(w, np.ones(15), vr, beta, one, 40)
            d, r2 = follow(w, vr, vr + vl, beta, e, 40)
            q = e / d
            worst = max(worst, np.max(q[1:] / q[:-1] - 1))
            d3, r3 = follow(w, vr, vr + rng.permutation(vl), beta, e, 40)
            q = e / d3
            ctrl = max(ctrl, np.max(q[1:] / q[:-1] - 1))
            res = max(res, r0, r1, r2, r3)
        print(f"   beta={beta}: max relative increase of e_i/d_i = {worst:.2e} (<= 0 expected); "
              f"control {ctrl:.2e}; residual {res:.1e}")


def halfline(n, beta, rounds=25):
    """w = 1; returns positions of P(1,1,...), j <= n, from the matched system"""
    a = beta / 2
    d, _ = solve1(np.ones(n + 1), beta)
    w = np.ones(n + 1)
    v_old = np.ones(n)
    for _ in range(rounds):
        x = np.concatenate([[0.0], np.cumsum(d)])
        T = x[-1] + 0.5 * d[-1]
        b = (n + 1) * (1 + a) / T ** (1 + a)                 # mass n+1 on [0,T]
        # stiffness of the tail at the gap i: int_T^inf b t^a phi(t - x_{i+1}; d_i) dt / d_i,
        # Gauss-Legendre on the panels T + h [0, 1], T + h [2^m, 2^(m+1)], 0 <= m < 400
        gx, gw = np.polynomial.legendre.leggauss(12)
        h = 0.5 * d[-1]
        lo = np.concatenate([[0.0], h * 2.0 ** np.arange(0, 400)])
        hi = h * 2.0 ** np.arange(0, 401)
        s = (T + 0.5 * (lo + hi)[:, None] + 0.5 * (hi - lo)[:, None] * gx[None, :]).ravel()
        c = (0.5 * (hi - lo)[:, None] * gw[None, :]).ravel()
        v = np.array([np.sum(c * b * s ** a * phi(s - x[i + 1], d[i], beta)) / d[i] for i in range(n)])
        d_new, r = follow(w, v_old, v, beta, d, 4)
        ch = np.max(np.abs(np.log(d_new / d_new[0]) - np.log(d / d[0])))
        d = d_new / d_new[0]
        v_old = v_old * 0 + F_and_A(d, w, beta)[0] / d
        if ch < 1e-10:
            break
    return np.concatenate([[0.0], np.cumsum(d)]), ch


def growth():
    print("2./3. w = 1: gaps of P(1,1,1,...) nonincreasing; local exponent of the mass")
    for beta in (0.3, 0.5, 0.8):
        x, ch = halfline(100, beta)
        d = np.diff(x)
        j = np.array([12, 24, 48, 90])
        slope = [np.log((j2 + 1.0) / (j1 + 1.0)) / np.log((x[j2] + x[j2 + 1]) / (x[j1] + x[j1 + 1]))
                 for j1, j2 in zip(j[:-1], j[1:])]
        print(f"   beta={beta}: max gap ratio d_(i+1)/d_i = {np.max(d[1:]/d[:-1]):.6f} (<= 1 expected); "
              f"d_1..d_3 = {d[1]:.6f} {d[2]:.6f} {d[3]:.6f}; exponents {' '.join('%.4f' % s for s in slope)}"
              f" -> {1+beta/2:.4f}; fixed-point change {ch:.1e}")


if __name__ == "__main__":
    if "growth" not in sys.argv:
        lemma51()
    growth()
