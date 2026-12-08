"""Exact (enumeration) check of the first-non-zero-digit master formula (0.2)-(0.3) for digit-truncated variables.

A_D = (1-a) sum_{j<D} eps_j a^j (finitely many atoms). With J = first non-zero digit (J = inf w.p. 2^-D, then A_D = 0),
given J = j < D:  A_D ~ a^j sigma Xt^{(D-j-1)},  Xt^{(m)} = (1-a) + a A_m  (A_0 = 0).  Hence, with the same for B_D,
P(|A_D+B_D| <= r) = sum_{j,k<D} 2^{-j-k-3} [P(|a^j Xt - b^k Yt| <= r) + P(a^j Xt + b^k Yt <= r)]
                  + sum_{j<D} 2^{-j-1-D} P(a^j Xt <= r) + sum_{k<D} 2^{-k-1-D} P(b^k Yt <= r) + 4^{-D}.
Both sides are computed exactly (dyadic weights, float values); the infinite-digit identity (0.3) is the D -> inf limit.
"""
import itertools
import sys

import numpy as np


def atoms(c, D):
    """Values and probabilities of (1-c) sum_{j<D} eps_j c^j."""
    vals = np.zeros(1)
    probs = np.ones(1)
    w = 1.0
    for _ in range(D):
        vals = np.concatenate([vals - w, vals, vals + w])
        probs = np.concatenate([probs / 4, probs / 2, probs / 4])
        w *= c
    vals *= 1 - c
    order = np.argsort(vals)
    return vals[order], probs[order]


def p_interval(vals, cum, lo, hi):
    """P(U in [lo, hi]) for sorted atoms, vectorised over arrays lo, hi."""
    i_hi = np.searchsorted(vals, hi, side="right")
    i_lo = np.searchsorted(vals, lo, side="left")
    c0 = np.concatenate([[0.0], cum])
    return c0[i_hi] - c0[i_lo]


def check(a, b, D, r):
    Av, Ap = atoms(a, D)
    Bv, Bp = atoms(b, D)
    Bcum = np.cumsum(Bp)
    lhs = float(np.sum(Ap * p_interval(Bv, Bcum, -Av - r, -Av + r)))
    X = {m: atoms(a, m) for m in range(D)}
    Y = {m: atoms(b, m) for m in range(D)}
    rhs = 0.0
    for j, k in itertools.product(range(D), range(D)):
        xv, xp = X[D - j - 1]
        yv, yp = Y[D - k - 1]
        Xt = a ** j * ((1 - a) + a * xv)  # sorted increasing
        Yt = b ** k * ((1 - b) + b * yv)
        Xcum = np.cumsum(xp)
        opp = np.sum(yp * p_interval(Xt, Xcum, Yt - r, Yt + r))
        same = np.sum(yp * p_interval(Xt, Xcum, -np.inf * np.ones_like(Yt), r - Yt))
        rhs += 2.0 ** (-j - k - 3) * (opp + same)
    for j in range(D):
        xv, xp = X[D - j - 1]
        rhs += 2.0 ** (-j - 1 - D) * np.sum(xp[a ** j * ((1 - a) + a * xv) <= r])
    for k in range(D):
        yv, yp = Y[D - k - 1]
        rhs += 2.0 ** (-k - 1 - D) * np.sum(yp[b ** k * ((1 - b) + b * yv) <= r])
    rhs += 4.0 ** (-D)
    return lhs, rhs


if __name__ == "__main__":
    D = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for a, b in [(0.3, 0.1), (0.25, 0.2), (0.2, 0.15), (0.4, 0.05), (0.45, 0.35)]:
        for r in [0.3, 0.03, 0.003, 0.0007]:
            lhs, rhs = check(a, b, D, r)
            print(f"D={D} a={a} b={b} r={r}: direct={lhs:.15f} via={rhs:.15f} diff={rhs - lhs:+.2e}")
