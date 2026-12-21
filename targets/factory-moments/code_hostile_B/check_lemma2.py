"""Lemma 2 of constructor_B.md on random positive polynomials and random mean-zero measures.

Claim: q(p) = sum_k c_k p^k (1-p)^(m-k), c_k >= 0, mu a probability measure with mean 0 and variance sigma^2:
    int q(x_v) dmu(v) >= exp(-m sigma^2/8) q(x0)          (and the sharper exp(-m int R dmu) q(x0)).
q(x_v) is evaluated directly (not through the identity used in the proof).
Negative controls: (a) a polynomial with a negative Bernstein coefficient, (b) a measure with nonzero mean.
"""
import numpy as np
from tilt_common import logistic_point, piece_value, mu_two_point, mu_random_atoms, mu_gauss, mu_heavy, \
    mu_symmetric, variance, R_of

rng = np.random.default_rng(20261221)


def random_poly(m):
    c = rng.exponential(size=m + 1)
    mask = rng.random(m + 1) < rng.uniform(0.05, 1.0)
    if not mask.any():
        mask[rng.integers(m + 1)] = True
    return c * mask


def random_measure():
    kind = rng.integers(5)
    scale = 10 ** rng.uniform(-3, 1)
    if kind == 0:
        return "two-point", mu_two_point(scale * rng.uniform(0.1, 3), scale * rng.uniform(0.1, 3))
    if kind == 1:
        return "random atoms", mu_random_atoms(rng, rng.integers(2, 8), scale)
    if kind == 2:
        return "gauss", mu_gauss(scale)
    if kind == 3:
        return "heavy (finite var)", mu_heavy(scale * 0.1, tail_exp=rng.uniform(2.05, 4))
    return "symmetric", mu_symmetric(scale)


def main():
    trials = 20000
    worst = (np.inf, None)
    worst_sharp = (np.inf, None)
    worst_nontriv = (np.inf, None)
    n_fail = n_fail_sharp = n_used = 0
    for t in range(trials):
        m = int(rng.integers(0, 80))
        c = random_poly(m)
        x0 = float(rng.choice([rng.uniform(0.001, 0.999), rng.uniform(1e-4, 0.02), rng.uniform(0.98, 0.9999)]))
        name, (a, w) = random_measure()
        if abs(np.dot(w, a)) > 1e-12 * (1 + np.abs(a).max()):
            a = a - np.dot(w, a)
        s2 = variance(a, w)
        xv = logistic_point(x0, a)
        xv = np.clip(xv, 1e-300, 1 - 1e-16)
        lhs = float(np.dot(w, piece_value(c, m, xv)))
        q0 = float(piece_value(c, m, np.array([x0]))[0])
        if q0 <= 1e-280 or lhs <= 0:
            continue
        n_used += 1
        # log-ratios (the right sides underflow when m*sigma^2 is huge)
        lr = np.log(lhs) - (np.log(q0) - m * s2 / 8)
        lr2 = np.log(lhs) - (np.log(q0) - m * float(np.dot(w, R_of(x0, a))))
        if lr < -1e-9:
            n_fail += 1
        if lr2 < -1e-9:
            n_fail_sharp += 1
        if lr < worst[0]:
            worst = (lr, (m, x0, name, s2))
        if lr2 < worst_sharp[0]:
            worst_sharp = (lr2, (m, x0, name, s2))
        if m >= 1 and m * s2 >= 0.1 and lr2 < worst_nontriv[0]:
            worst_nontriv = (lr2, (m, x0, name, s2))
    print(f"Lemma 2, {n_used} random trials used (m <= 79, x0 incl. near 0 and 1, sigma scale in [1e-3,10])")
    print(f"  failures of int q dmu >= exp(-m s^2/8) q(x0):     {n_fail}; min log-ratio {worst[0]:.3e} at {worst[1]}")
    print(f"  failures of int q dmu >= exp(-m int R dmu) q(x0): {n_fail_sharp}; min log-ratio {worst_sharp[0]:.3e} at {worst_sharp[1]}")
    print(f"  (sharp form, nontrivial trials m >= 1, m s^2 >= 0.1: min log-ratio {worst_nontriv[0]:.3e} at {worst_nontriv[1]})")

    # sharpness of the constant 1/8: q = p^{m/2}(1-p)^{m/2} at x0 = 1/2, mu = +-v: ratio -> 1 as v -> 0
    print("  sharpness: m=40, q = p^20 (1-p)^20, x0 = 1/2, mu = +-v; int q dmu / (exp(-m v^2/8) q(1/2)):")
    for v in [1.0, 0.3, 0.1, 0.03]:
        m = 40
        c = np.zeros(m + 1)
        c[20] = 1.0
        a, w = mu_symmetric(v)
        lhs = float(np.dot(w, piece_value(c, m, logistic_point(0.5, a))))
        print(f"    v = {v:5.2f}: ratio = {lhs / (np.exp(-m * v * v / 8) * piece_value(c, m, np.array([0.5]))[0]):.8f}")

    # negative control (a): q(p) = 1 - K (p - 1/2)^2 has degree-2 Bernstein coefficients (1-K/4, 1+K/4, 1-K/4),
    # i.e. c = (1-K/4, 2(1+K/4), 1-K/4) in the encoding sum_k c_k p^k (1-p)^(m-k)
    print("  negative control (a): q = 1 - K(p-1/2)^2, x0 = 1/2, mu = +-v, m = 2 (coefficient 1-K/4 < 0 for K > 4):")
    for K in [3.0, 4.0, 5.0, 8.0]:
        c = np.array([1 - K / 4, 2 * (1 + K / 4), 1 - K / 4])
        v = 0.05
        a, w = mu_symmetric(v)
        lhs = float(np.dot(w, piece_value(c, 2, logistic_point(0.5, a))))
        rhs = np.exp(-2 * v * v / 8) * 1.0
        print(f"    K = {K}: int q dmu - exp(-m v^2/8) q(1/2) = {lhs - rhs:+.3e}  ({'holds' if lhs >= rhs - 1e-15 else 'FAILS'})")

    # negative control (b): nonzero mean, q = (1-p)^m (decreasing in v), mu = delta_{v} (mean v, variance 0)
    m = 10
    c = np.zeros(m + 1)
    c[0] = 1.0
    x0 = 0.5
    lhs = float(piece_value(c, m, logistic_point(x0, np.array([0.2])))[0])
    print(f"  negative control (b): q = (1-p)^10, mu = delta_0.2 (mean 0.2): int q dmu / q(x0) = {lhs / 0.5 ** 10:.4f} < 1 = exp(0)")


if __name__ == "__main__":
    main()
