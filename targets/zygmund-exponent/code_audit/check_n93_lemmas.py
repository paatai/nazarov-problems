"""Hostile audit, zygmund-exponent: numerical checks of the N93 facts used by constructor_B §0-§1 (evidence only).

(1) N93 Lemma 2.1, key counting step: sum_{a<k<2a} k <= 4 a^2 for a = eps*t > 0 (l. 1755-1756).
(2) N93 l. 3138-3140 versus constructor_B's repair. For a unit-coefficient polynomial q of degree n and the open set
    U = {z in T : |q(z)| < thr}, every component arc F of U satisfies
      - with thr = (delta/(4e))^n : mu(F) <= (4/pi) arctan(delta/(4e)) < delta/(pi e)   (Bernstein-Walsh for an arc),
      - Theorem 1.4 (16e/pi) alone only gives mu(F) <= 4 delta/pi.
    We sample random and adversarial q and record the largest normalized arc length divided by delta, and the number
    of arcs (claim: <= n).
(3) Green function of the complement of an arc at the opposite point: g_A(-1) = log cot(alpha/4) (constructor_B §3.6),
    checked against Chebyshev-type extremal growth computed by a discrete sup-norm LP.
Single-threaded; runtime well under a minute.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math

import numpy as np
from scipy.optimize import linprog


def check_lemma21():
    worst = -1e9
    for a in np.concatenate([np.linspace(1e-3, 5, 20001), np.linspace(5, 200, 20001)]):
        lo = math.floor(a) + 1
        hi = math.ceil(2 * a) - 1
        s = sum(k for k in range(lo, hi + 1) if a < k < 2 * a)
        worst = max(worst, s - 4 * a * a)
    print(f"(1) max over a of [sum_(a<k<2a) k - 4a^2] = {worst:.4g} (claim: <= 0)")


def arcs_of_sublevel(lead, roots, thr, ngrid=2 ** 18):
    """Components of {theta in [0,1): |q(e^{2 pi i theta})| < thr}, q = lead * prod (z - r), evaluated in factored
    form (no cancellation); returns the list of normalized arc lengths (grid resolution 2^-18)."""
    th = np.arange(ngrid) / ngrid
    z = np.exp(2j * np.pi * th)
    logv = np.full(ngrid, math.log(abs(lead)))
    for r in roots:
        logv += np.log(np.abs(z - r) + 1e-300)
    inside = logv < math.log(thr)
    if inside.all():
        return [1.0]
    if not inside.any():
        return []
    k0 = int(np.argmin(inside))  # a point outside; rotate so that the sequence starts outside
    ins = np.roll(inside, -k0)
    lengths, run = [], 0
    for b in ins:
        if b:
            run += 1
        elif run:
            lengths.append(run / ngrid)
            run = 0
    if run:
        lengths.append(run / ngrid)
    return lengths


def check_arc_lengths(rng):
    print("(2) N93 l.3138-3140: arcs of {|q| < (delta/4e)^n}, q unit-coefficient, deg <= n")
    for n in (1, 2, 3, 4, 6, 8):
        delta = 1.0 / (8 * n * (n + 1))
        thr = (delta / (4 * math.e)) ** n
        worst_ratio, worst_count = 0.0, 0
        for trial in range(200):
            kind = trial % 5
            if kind == 0:  # random complex Gaussian coefficients
                a = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
                roots = np.roots(a[::-1])
            elif kind == 1:  # roots clustered near one point of the circle (makes one long shallow arc)
                roots = np.exp(2j * np.pi * (0.25 + 1e-3 * rng.normal(size=n))) * (1 + 1e-3 * rng.normal(size=n))
            elif kind == 2:  # roots spread on the circle, slightly perturbed
                roots = np.exp(2j * np.pi * (np.arange(n) / n + 0.01 * rng.normal(size=n)))
            elif kind == 3:  # (z - 1)^n : maximally flat zero
                roots = np.ones(n, dtype=complex)
            else:  # roots on a short arc of the circle, equally spaced (Chebyshev-like small set)
                w = 0.5 * delta * rng.uniform(0.2, 2.0)
                roots = np.exp(2j * np.pi * (w * (np.arange(n) - (n - 1) / 2) / max(n - 1, 1)))
            coeff = np.poly(roots)
            lead = 1.0 / np.linalg.norm(coeff)  # unit l^2 coefficient vector
            L = arcs_of_sublevel(lead, roots, thr)
            if L:
                worst_ratio = max(worst_ratio, max(L) / delta)
            worst_count = max(worst_count, len(L))
        bw = (4 / math.pi) * math.atan(delta / (4 * math.e)) / delta
        print(f"   n={n}: max mu(F)/delta = {worst_ratio:.4f} (N93 claim <= 1; Bernstein-Walsh bound {bw:.4f};"
              f" Thm 1.4 alone gives {4 / math.pi:.4f}); max #arcs = {worst_count} (claim <= {n})")


def chebyshev_growth_arc(alpha, deg, npts=600):
    """max |P(-1)| subject to |P| <= 1 on npts points of the arc {e^{i phi}: |phi| <= alpha}; P of degree deg.
    Real-coefficient symmetric extremal suffices by symmetry; sup-norm via LP on real parts with a 16-gon."""
    phi = np.linspace(-alpha, alpha, npts)
    z = np.exp(1j * phi)
    c0 = 0.5 * (1 + math.cos(alpha))
    rad = abs(np.exp(1j * alpha) - c0)
    V = np.vstack([((z - c0) / rad) ** k for k in range(deg + 1)]).T  # well-conditioned basis on the arc
    # variables: real coefficients c_k (symmetric problem: extremal can be taken real), maximize P(-1) = sum c_k (-1)^k
    m = 16
    A, b = [], []
    for j in range(m):
        w = np.exp(2j * np.pi * j / m)
        A.append(np.real(np.conj(w) * V))
        b.append(np.ones(npts))
    A = np.vstack(A)
    b = np.concatenate(b)
    cobj = -np.array([((-1.0 - c0) / rad) ** k for k in range(deg + 1)])
    res = linprog(cobj, A_ub=A, b_ub=b, bounds=[(None, None)] * (deg + 1), method="highs")
    return float("nan") if res.fun is None else -res.fun


def check_green():
    print("(3) Green function of an arc at the opposite point: log cot(alpha/4)")
    for alpha in (0.5, 1.0, 2.0, 2.8):
        for deg in (4, 8, 12):
            val = chebyshev_growth_arc(alpha, deg)
            pred = (1 / math.tan(alpha / 4)) ** deg
            print(f"   alpha={alpha:.2f}, deg={deg:2d}: LP max|P(-1)| = {val:.4g}, cot(alpha/4)^deg = {pred:.4g},"
                  f" ratio^(1/deg) = {(val / pred) ** (1 / deg):.4f}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261208)
    check_lemma21()
    check_arc_lengths(rng)
    check_green()
