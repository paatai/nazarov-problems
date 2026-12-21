#!/usr/bin/env python3
"""Hostile audit A2, m = 1 (evidence only, not used in any argument).

On S^1 with x = (cos t, sin t), e = (0, 1) and odd n, Kostlan's field is the random trigonometric polynomial
    f(t) = sum_{j odd <= n} s_j (a_j cos jt + b_j sin jt),  s_j^2 = 2^{1-n} C(n, (n-j)/2),  a_j, b_j iid N(0,1),
(covariance cos^n(t - t')), and the shift of Proposition 6.1 is
    h(t) = (T / W_n(pi/2)) 2^{1-n} sum_{j odd} C(n, (n-j)/2) sin(jt)/j,   h'(t) = T cos^n t / W_n(pi/2),
which equals T W_n(t)/W_n(pi/2) for |t| <= pi/2 (W_n(t) = int_0^t cos^n).

(A) Step (3), deterministic: for random g in the same span scaled to ||g||_n = sup max(|g|, |g'|/sqrt n) <= 0.99 (grid sup,
    with a safety factor), h + g has exactly one zero in [0, pi) (N = 2 on S^1).  Also structured g: sin(jt), cos(jt) scaled.
(B) Monte Carlo of P{N(f_n) = 2} (exactly one real root) for odd n, to compare -log P / sqrt n with the even-n persistence
    numbers of the reconstruction (Section 7: -log P{N = 0}/sqrt n about 1.0-1.2 for n = 4..64).
"""
import math
import sys

import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(20261221)
T = 16.0


def freqs(n):
    j = np.arange(1, n + 1, 2)
    logC = gammaln(n + 1) - gammaln((n - j) / 2 + 1) - gammaln((n + j) / 2 + 1)
    s2 = np.exp((1 - n) * math.log(2) + logC)
    return j, s2


def W_full(n):
    return math.exp(0.5 * math.log(math.pi) + gammaln((n + 1) / 2) - math.log(2) - gammaln(n / 2 + 1))


def count_zeros_half(vals):
    """vals: (..., M) samples of an odd-symmetric function on [0, pi) (f(t + pi) = -f(t)); returns #sign changes on the circle / 2."""
    ext = np.concatenate([vals, -vals[..., :1]], axis=-1)
    return np.sum(np.signbit(ext[..., 1:]) != np.signbit(ext[..., :-1]), axis=-1)


def part_A(n, trials=2000, M=None):
    j, s2 = freqs(n)
    M = M or 400 * (n + 1)
    t = np.pi * np.arange(M) / M
    C, S = np.cos(np.outer(j, t)), np.sin(np.outer(j, t))
    coef_h = (T / W_full(n)) * s2 / j  # h = sum coef_h * sin(jt)
    h = coef_h @ S
    dt = np.pi / M
    bad = 0
    worst_sep = np.inf
    for k in range(trials + 2 * len(j)):
        if k < trials:
            a, b = rng.standard_normal(len(j)) * np.sqrt(s2), rng.standard_normal(len(j)) * np.sqrt(s2)
        else:
            i = (k - trials) // 2
            a, b = np.zeros(len(j)), np.zeros(len(j))
            (a if (k - trials) % 2 == 0 else b)[i] = 1.0
        g = a @ C + b @ S
        dg = (-a * j) @ S + (b * j) @ C
        d2max = np.max(np.abs((-a * j**2) @ C + (-b * j**2) @ S))
        # grid sups underestimate by at most dt/2 * sup|derivative|
        sup_g = np.max(np.abs(g)) + dt / 2 * np.max(np.abs(dg)) * 1.01
        sup_dg = np.max(np.abs(dg)) + dt / 2 * d2max * 1.01
        scale = 0.99 / max(sup_g, sup_dg / math.sqrt(n))
        v = h + scale * g
        z = count_zeros_half(v)
        if z != 1:
            bad += 1
        # separation from tangency: min over grid of max(|v|, |v'|/sqrt n) (positive means regular zeros)
        dv = (coef_h * j) @ C + scale * dg
        worst_sep = min(worst_sep, np.min(np.maximum(np.abs(v), np.abs(dv) / math.sqrt(n))))
    return bad, trials + 2 * len(j), worst_sep


def part_B(n, samples, chunk=5000, Mfac=32):
    j, s2 = freqs(n)
    M = Mfac * (n + 1)
    t = np.pi * np.arange(M) / M
    basis = np.concatenate([np.cos(np.outer(j, t)), np.sin(np.outer(j, t))]) * np.sqrt(np.concatenate([s2, s2]))[:, None]
    hits = 0
    done = 0
    while done < samples:
        k = min(chunk, samples - done)
        xi = rng.standard_normal((k, 2 * len(j)))
        vals = xi @ basis
        hits += int(np.sum(count_zeros_half(vals) == 1))
        done += k
    return hits, samples


if __name__ == "__main__":
    print("(A) deterministic check of step (3) on S^1: #zeros of h + g in [0, pi) for ||g||_n <= 0.99")
    for n in (1, 3, 5, 11, 21, 71, 151):
        bad, tot, sep = part_A(n, trials=1000 if n <= 71 else 300)
        print(f"    n={n:>3}: {tot} perturbations, {bad} with != 1 zero in [0, pi); min_grid max(|v|,|v'|/sqrt n) = {sep:.3f}")
    sys.stdout.flush()
    print("\n(B) Monte Carlo P{N(f_n) = 2} (exactly one real root), odd n, m = 1 (grid 32(n+1) points on [0, pi))")
    plan = [(5, 200000), (9, 200000), (15, 300000), (25, 400000), (37, 600000), (51, 800000)]
    for n, ns in plan:
        hits, tot = part_B(n, ns)
        p = hits / tot
        se = math.sqrt(p * (1 - p) / tot) if hits else float("nan")
        r = -math.log(p) / math.sqrt(n) if hits else float("nan")
        print(f"    n={n:>3}: {hits:>7} / {tot} -> P = {p:.3e} (+- {se:.1e}),  -log P / sqrt n = {r:.3f}")
        sys.stdout.flush()
