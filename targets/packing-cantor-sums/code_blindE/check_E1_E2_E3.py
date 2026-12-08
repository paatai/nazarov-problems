"""Numerical sanity checks (evidence only) for blind reconstruction E.

E1: C_nu(r) computed directly vs. via the first-non-zero-digit master formula (0.3); remainder R(r) vs. its bounds.
E2: g(lambda, rho) at the corner window vs. 1/36, 1/9 and the sharper 4^{-s} lambda^{-d_b}.
E3: E(a^n) vs. N(a^n)/32 and N(a^n)/1152.

Estimators: for independent U, V with U sorted, P(|U - lam V| <= rho) = E_V[F_U(lam V + rho) - F_U((lam V - rho)-)],
estimated by a product (U-statistic) sample: unbiased, lower variance than plain Monte Carlo.
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(20261208)


def digits_depth(c):
    return int(math.ceil(17 * math.log(10) / math.log(1 / c))) + 2


def sample_diff(c, n):
    """(1-c) * sum_j eps_j c^j with eps_j in {-1,0,1}, probabilities 1/4, 1/2, 1/4."""
    out = np.zeros(n)
    w = 1.0
    for _ in range(digits_depth(c)):
        e = rng.integers(0, 2, n, dtype=np.int8) - rng.integers(0, 2, n, dtype=np.int8)
        out += e * w
        w *= c
    return (1 - c) * out


def prob_abs_le(Us, V, lam, rho):
    """P(|U - lam V| <= rho), Us sorted sample of U, V sample of V."""
    hi = np.searchsorted(Us, lam * V + rho, side="right")
    lo = np.searchsorted(Us, lam * V - rho, side="left")
    return (hi - lo).mean() / Us.size


def prob_sum_le(Us, V, cu, cv, r):
    """P(cu U + cv V <= r)."""
    return np.searchsorted(Us, (r - cv * V) / cu, side="right").mean() / Us.size


def run(a, b, NX=2_000_000, NY=200_000, JK=60):
    da, db = math.log(2) / math.log(1 / a), math.log(2) / math.log(1 / b)
    s = da + db
    lam_star = (1 - a) / (1 - b)
    rho_star = min(4 * a, b, 0.25)
    print(f"\n=== a={a}, b={b}: d_a={da:.4f}, d_b={db:.4f}, s={s:.4f}, lam*={lam_star:.4f}, rho*={rho_star:.4f}")
    # direct: C_nu(r) = P(|A + B| <= r)
    As = np.sort(sample_diff(a, NX))
    Bv = sample_diff(b, NY)
    # tilde variables (independent samples)
    Xs = np.sort((1 - a) + a * sample_diff(a, NX))
    Yv = (1 - b) - b * sample_diff(b, NY)
    bound_claim = 2 / ((1 - 2 * a) * (1 - 2 * b)) + 3 / (1 - 2 * b)
    bound_mine = 1.5 / (1 - 2 * b) + 0.5 / ((1 - 2 * a) * (1 - 2 * b))
    for r in [0.3, 0.1, 0.03, 0.01, 0.003]:
        direct = prob_abs_le(As, -Bv, 1.0, r)  # P(|A + B| <= r)
        main = T1 = T2 = 0.0
        for j in range(JK):
            for k in range(JK):
                w = 2.0 ** (-j - k) / 8
                lam = b ** k / a ** j
                rho = r / a ** j
                # Gamma(lam, rho): exact 0/1 shortcuts, else estimate
                if lam < 1 - 2 * a - rho or lam > (1 + rho) / (1 - 2 * b):
                    G = 0.0
                elif a ** j <= r and b ** k <= r:
                    G = 1.0
                else:
                    G = prob_abs_le(Xs, Yv, lam, rho)
                # same-sign term P(a^j X + b^k Y <= r)
                if a ** j * (1 - 2 * a) + b ** k * (1 - 2 * b) > r:
                    S = 0.0
                elif a ** j + b ** k <= r:
                    S = 1.0
                else:
                    S = prob_sum_le(Xs, Yv, a ** j, b ** k, r)
                if a ** j >= 2 * r:
                    main += w * G
                else:
                    T1 += w * G
                T2 += w * S
        via = main + T1 + T2
        rs = r ** (-s)
        print(
            f"r={r:<6} C_direct={direct:.5f} C_via(0.3)={via:.5f} rel.diff={(via - direct) / direct:+.4f} | "
            f"E={rs * direct:.4f} main={rs * main:.4f} R={rs * (T1 + T2):.4f} "
            f"(T1={rs * T1:.4f}, T2={rs * T2:.4f}; my bound {bound_mine:.3f}, claimed {bound_claim:.3f})"
        )
    # E2 corner window
    worst = (np.inf, None)
    worst_prod = (np.inf, None)
    for rho in [rho_star, rho_star / 3, rho_star / 10, rho_star / 30, rho_star / 100]:
        h = rho / (2 * (1 - b))
        for lam in [lam_star - h, lam_star - h / 2, lam_star, lam_star + h / 2, lam_star + h]:
            g = prob_abs_le(Xs, Yv, lam, rho) / rho ** s
            if g < worst[0]:
                worst = (g, (rho, lam))
            pr = lam ** db * g
            if pr < worst_prod[0]:
                worst_prod = (pr, (rho, lam))
    print(
        f"E2: min g over window grid = {worst[0]:.4f} at (rho,lam)={worst[1]} (claim >= {1/36:.4f}, mine > {1/9:.4f}); "
        f"min lam^d_b g = {worst_prod[0]:.4f} (mine >= 4^-s = {4 ** -s:.4f})"
    )
    # E2 integral: int_0^inf Gamma d lam = E[ |[X/Y - rho/Y, X/Y + rho/Y] cap [0, inf)| ]
    Xv = Xs[rng.choice(NX, NY, replace=False)]
    for rho in [rho_star, 0.5]:
        lo = np.maximum(Xv / Yv - rho / Yv, 0.0)
        hi = Xv / Yv + rho / Yv
        print(f"E2 integral rho={rho}: {np.mean(hi - lo):.5f} <= 2rho/(1-2b) = {2 * rho / (1 - 2 * b):.5f}")
    # E3 at r = a^n
    for n in range(1, 9):
        r = a ** n
        cnt = 0
        for j in range(n + 1):
            if a ** j < 2 * r or r / a ** j > rho_star:
                continue
            tol = r / (2 * (1 - b) * a ** j)
            if any(abs(b ** k / a ** j - lam_star) <= tol for k in range(200)):
                cnt += 1
        E = r ** (-s) * prob_abs_le(As, -Bv, 1.0, r)
        print(f"E3: n={n} r={r:.3e} E(r)={E:.4f} N(r)={cnt} N/32={cnt / 32:.4f} N/1152={cnt / 1152:.5f} ok={E >= cnt / 32}")


if __name__ == "__main__":
    pairs = [(0.2, 0.15), (0.3, 0.1), (0.25, 0.2), (0.4, 0.05)]
    if len(sys.argv) > 1:
        pairs = [tuple(map(float, sys.argv[1:3]))]
    for a, b in pairs:
        run(a, b)
