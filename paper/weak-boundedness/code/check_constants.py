#!/usr/bin/env python3
"""Numerical checks for the paper "The four weak boundedness conditions of
Nazarov, Treil and Volberg are mutually independent".

Single-threaded, standard library plus numpy; runs in well under a minute.
Each check prints OK or raises AssertionError.  The checks are evidence for
the arithmetic in the paper; they are not part of the proofs.
"""
import itertools
import math
import os

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_var] = "1"

import numpy as np  # noqa: E402


def ok(name):
    print(f"OK  {name}")


# ---------------------------------------------------------------------------
# Lemma 4.3: fourth moment of a lacunary sine sum.
# ---------------------------------------------------------------------------
def fourth_moment_count(k, i0=0):
    """(1/16) * sum of eps1*...*eps4 over zero-sum quadruples (exact)."""
    terms = [(i, e) for i in range(i0, i0 + k) for e in (1, -1)]
    total = 0
    for quad in itertools.product(terms, repeat=4):
        if sum(e * 2 ** i for i, e in quad) == 0:
            total += math.prod(e for _, e in quad)
    return total / 16


def fourth_moment_numeric(k, i0=0, grid=1 << 14):
    t = (np.arange(grid) + 0.5) / grid
    F = sum(np.sin(2 * np.pi * 2 ** i * t) for i in range(i0, i0 + k))
    return float(np.mean(F ** 4)), float(np.mean(F ** 2)), float(np.mean(np.abs(F)))


for k in range(1, 7):
    formula = (12 * k * k - 6 * k - 24 * max(k - 2, 0)) / 16
    exact = fourth_moment_count(k, i0=1)
    m4, m2, m1 = fourth_moment_numeric(k, i0=1)
    assert abs(exact - formula) < 1e-12, (k, exact, formula)
    assert abs(m4 - formula) < 1e-6, (k, m4, formula)
    assert abs(m2 - k / 2) < 1e-6
    assert formula <= 3 * k * k / 4 + 1e-12
    assert m1 >= math.sqrt(k / 6) - 1e-9, (k, m1)
ok("Lemma 4.3: int F^4 = (12k^2-6k-24(k-2)_+)/16 <= 3k^2/4, int|F| >= (k/6)^(1/2), k=1..6")

# Lemma 4.2 numerics
assert 4 / 0.96 <= 4.2 and (0.25 - 1 / 64) ** 0.5 > 0.48
assert 4.2 / 48 <= 0.1
ok("Lemma 4.2 / Prop. 4.5 constants 4/0.96 <= 4.2, 4.2/48 <= 0.1")


# ---------------------------------------------------------------------------
# Lemma 5.2: cell averages of cos(2 pi x) over quarter periods.
# ---------------------------------------------------------------------------
for q in range(4):
    val = 4 * (math.sin(2 * math.pi * (q + 1) / 4) - math.sin(2 * math.pi * q / 4)) / (2 * math.pi)
    sign = 1 if q in (0, 3) else -1
    assert abs(val - sign * 2 / math.pi) < 1e-12
for M in (6, 8, 12):
    worst = 0.0
    for q in range(4):
        for v in np.linspace(0, 2.0 ** -M, 9, endpoint=False):
            ks = np.arange(2 ** (M - 2))
            mean = np.mean(np.cos(2 * np.pi * (q / 4 + ks * 2.0 ** -M + v)))
            sign = 1 if q in (0, 3) else -1
            worst = max(worst, abs(mean - sign * 2 / math.pi))
    assert worst <= 2 * math.pi * 2.0 ** -M, (M, worst)
ok("Lemma 5.2: conditional mean of c_i is (2/pi)s_i up to 2*pi*2^-M (M=6,8,12)")


# ---------------------------------------------------------------------------
# Lemma 5.4 (calculus), Lemma 5.6 (block kernel), Lemma 5.7 (offset).
# ---------------------------------------------------------------------------
geo6 = 1 / (1 - 2.0 ** -6)
assert (4 / math.pi + 16) * 1.6 * geo6 <= 28.1
assert 7.5 * 1.6 * geo6 <= 12.2
assert 15 * (1 / (1 - 2.0 ** -6)) <= 15.3
assert 60 * (64 / 25) * 2.0 ** -18 <= 1          # 60 eta^2/eps^2 <= 2^{-Mn}, 2^{Mn} >= 2^18
assert (15 / 8) * 2.0 ** -6 < 1 / 32
assert 2 * (15 / 8) ** 2 <= 8 and 15 / 4 <= 8 * 2 * math.pi
assert 129 * 2.0 ** -36 <= 2.0 ** -28
xs_b = np.linspace(-1, 1, 400001)[1:-1]
bump = np.exp(-1 / (1 - xs_b ** 2))
bump_int = float(np.sum(bump) * (xs_b[1] - xs_b[0]))
c_supp = 0.12                                     # omega(x) = bump(x/c)/(c*int bump), supported in [-0.12, 0.12]
assert math.exp(-1) / (c_supp * bump_int) <= 8
ok("Lemma 5.4 (28.1, 12.2), Lemma 5.6 (kernel), Lemma 5.7 (offset, delta <= 129*2^-Mn <= 2^-28) constants; "
   f"a bump in C_c^inf((-1/8,1/8)) with sup {math.exp(-1) / (c_supp * bump_int):.2f} <= 8")


# ---------------------------------------------------------------------------
# Lemma 6.2 (Example S): random walk identity and error constants.
# ---------------------------------------------------------------------------
for m in range(1, 12):
    k = 2 * m + 1
    ES = sum(math.comb(k, j) * abs(2 * j - k) for j in range(k + 1)) / 2 ** k
    pm = math.comb(2 * m, m) / 4 ** m
    assert abs(ES - k * pm) < 1e-12
    assert pm >= 1 / (2 * math.sqrt(m)) - 1e-15
    assert ES >= math.sqrt(k / 2)
assert (40 + 4 * math.pi) / 1200 <= 0.044 and (64 + 8 * math.pi) / 1200 <= 0.075
ok("Lemma 6.2: E|S_k| = k p_m >= (k/2)^(1/2), error constants 0.044, 0.075")

# Exact check of sum_i E[theta_{i-1} D_i] = E|S|/4 for small odd k.
for k in (3, 5, 7, 9):
    paths = np.array(list(itertools.product((1, -1), repeat=k)))
    S = paths.sum(axis=1)
    G = (S > 0).astype(float)
    total = 0.0
    for i in range(1, k + 1):
        # condition on the first i-1 signs
        keys = [tuple(p[: i - 1]) for p in paths]
        theta, D = {}, {}
        for key in set(keys):
            mask = np.array([kk == key for kk in keys])
            theta[key] = G[mask].mean()
            D[key] = (paths[mask, i - 1] * G[mask]).mean()
        total += np.mean([theta[kk] * D[kk] for kk in keys])
    assert abs(total - np.abs(S).mean() / 4) < 1e-12, (k, total)
ok("Lemma 6.2: sum_i E[theta_{i-1} D_i] = E|S|/4 (k=3,5,7,9, exact)")

# Lemma 6.4 (normaliser) numerics
for k in range(3, 60, 2):
    assert 6 * k ** 1.5 * 2.0 ** (-12 * k) < 1
    assert 12 * k * 2.0 ** (-6 * k) <= 0.25
assert 28.1 + 12 + 2.0 ** -28 <= 40.2 and 28.1 + 12.2 + 4 + 4 + 2.0 ** -28 <= 48.4
ok("Lemma 6.4 and Prop. 6.5 constants (40.2, 48.4)")

# Example S' constants
assert (5 / 8) / math.sqrt(2) > 0.44 and 5 * math.sqrt(2) / 16 > 0.44
for k in range(3, 200, 2):
    M = next(m for m in itertools.count(6) if 2 ** m >= 1200 * k)
    assert M >= 12
    assert 48 * k * 2.0 ** (-M * k) <= 0.01 * 0.43
    assert (0.44 - 2 * 2.0 ** (-M * k)) >= 0.43     # l - 2 eta_k >= 0.43 eta_k^(1/2)
assert 28.1 + 0.01 + 2.0 ** -28 <= 28.2 and 28.1 + 12.2 + 0.01 + 2.0 ** -28 <= 40.4
ok("Prop. 7.2 constants (0.44, 0.43, 28.2, 40.4)")


# ---------------------------------------------------------------------------
# Lemma 8.1 (martingale lemma): constants, and the construction on a toy.
# ---------------------------------------------------------------------------
ys = np.linspace(1, 10, 100001)
assert np.min(1 - ys + ys ** 3 / 4) > 0.23
xs = np.linspace(-10, 10, 200001)
assert np.all(xs * np.clip(xs, -1, 1) >= xs ** 2 - xs ** 4 / 4 - 1e-12)
for r in range(1, 9):
    paths = np.array(list(itertools.product((1, -1), repeat=r)))
    X = paths.sum(axis=1) / math.sqrt(r)
    assert abs(np.mean(X ** 4) - (3 - 2 / r)) < 1e-12
assert math.sqrt(2 * math.exp(-8)) <= 0.026
n = 2 ** 10
assert 16 * math.sqrt(n) - 1 >= 15.96 * math.sqrt(n) and math.sqrt(15.96) >= 3.99
assert 0.5 * (0.25 - 0.052) >= 0.099
assert 0.099 * 3.99 / 512 >= 7.7e-4
ok("Lemma 8.1 constants (x clip x >= x^2 - x^4/4, E X^4 = 3-2/r, sqrt(2e^-8) <= 0.026, 7.7e-4)")


def lemma_q_toy(n, r, d, thr):
    """The construction of Lemma 8.1 with toy parameters, by exact enumeration.

    Returns max_{l,atom} |E[sum_{i>l} lambda_i d_i | F_l]|, the value
    E[sum lambda_i theta_{i-1} d_i], and max_i |E[lambda_i d_i | F_{i-1-r}]|.
    """
    paths = np.array(list(itertools.product((1, -1), repeat=n)), dtype=float)
    P = len(paths)
    W = np.concatenate([np.zeros((P, 1)), np.cumsum(paths, axis=1)], axis=1)  # W_0..W_n
    hit = np.abs(W[:, 1:]) >= thr
    tau = np.where(hit.any(axis=1), hit.argmax(axis=1) + 1, n + 10)          # first m with |W_m| >= thr
    dmat = np.zeros((P, n + 1))
    lam = np.zeros((P, n + 1))
    for i in range(1, n + 1):
        dmat[:, i] = d * (tau >= i)
    theta = 0.5 + d * np.array([W[np.arange(P), np.minimum(m, tau)] for m in range(n + 1)]).T
    assert theta.min() >= 0 and theta.max() <= 1

    def cond(values, level):
        """Conditional expectation given the first `level` signs."""
        if level <= 0:
            return np.full(P, values.mean())
        keys = paths[:, :level] @ (2.0 ** np.arange(level))
        out = np.empty(P)
        for key in np.unique(keys):
            msk = keys == key
            out[msk] = values[msk].mean()
        return out

    for i in range(r + 1, n + 1):
        X = paths[:, i - 1 - r:i - 1].sum(axis=1) / math.sqrt(r)
        lp = np.clip(X, -1, 1)
        num = cond(lp * dmat[:, i], i - 1 - r)
        den = cond(dmat[:, i], i - 1 - r)
        b = np.where(den > 0, num / np.where(den > 0, den, 1), 0.0)
        lam[:, i] = (lp - b) / 2
    worst_centred = max(np.max(np.abs(cond(lam[:, i] * dmat[:, i], i - 1 - r)))
                        for i in range(r + 1, n + 1))
    worst_a = 0.0
    for l in range(n + 1):
        tail = (lam[:, l + 1:] * dmat[:, l + 1:]).sum(axis=1)
        worst_a = max(worst_a, np.max(np.abs(cond(tail, l))))
    value = np.mean((lam[:, 1:] * theta[:, :-1] * dmat[:, 1:]).sum(axis=1))
    return worst_a, value, worst_centred


n_t, r_t, d_t, thr_t = 16, 3, 1 / 8, 3
wa, val, wc = lemma_q_toy(n_t, r_t, d_t, thr_t)
assert wc < 1e-12
assert wa <= r_t * d_t + 1e-12
assert val > 0
assert abs(val) <= 1 + 0.5 * n_t ** 0.25
print(f"    toy n={n_t}, r={r_t}, d={d_t}: max|E[sum_(i>l) lambda_i d_i | F_l]| = {wa:.4f} <= r*d = {r_t*d_t}, "
      f"E[sum lambda theta d] = {val:.5f} > 0")
ok("Lemma 8.1 construction on a toy instance: (8.1) exact, bound (a), positivity, Prop. 8.2 bound")


# ---------------------------------------------------------------------------
# Lemmas 9.1, 9.2 and Propositions 9.3, 10.1: constants.
# ---------------------------------------------------------------------------
assert 2 ** 6 + 2 ** 9 + 4 * math.pi <= 2 ** 10 and 2 ** 6 + 2 ** 9 + 8 * math.pi <= 2 ** 10
assert 2 ** 10 * 2.0 ** -14 <= 1 / 16
assert 8 / math.pi + 1 / 16 + 4 <= 6.7
c_iii = (12 / math.pi + 16) * 1.6 / (1 - 2.0 ** -24) + (16 / math.pi) * 2.0 ** -14
assert c_iii <= 31.8, c_iii
c_ii = 8 + 8 / math.pi + 8 / (1 - 2.0 ** -24) + (2 ** 8 + 3 * 2 ** 9 + 4 * math.pi) * 2.0 ** -14
assert c_ii <= 18.7, c_ii
assert 31.8 + 18.7 <= 50.5
assert 31.8 + 12.2 <= 44 and 18.7 + 12.2 <= 30.9 and 50.5 + 12.2 <= 62.7
assert 31.8 + 6 * 12.2 <= 105 and 50.5 + 6 * 12.2 <= 123.7 and 123.7 + 2.0 ** -28 <= 123.8
assert (8 / math.pi) * 7.7e-4 >= 1.9e-3
assert 2 * (15 / 8) * 4 == 15
ok(f"Lemmas 9.1-9.2 and Props. 9.3, 10.1 constants (6.7, {c_iii:.3f} <= 31.8, {c_ii:.3f} <= 18.7, 105, 123.8)")

print("All checks passed.")
