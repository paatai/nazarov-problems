"""Sanity checks for constructor_A.md (evidence only). Single-threaded.

(i)  Lemma S(b): for a finite Riesz skeleton Lambda = {sum m_j k_j : |m_j| <= A}, k_j = b^j, compare the
     maximal window density of Lambda + [-W, W] at length ell with the bound 8 W C_J / k_J, J = max{j : k_j <= ell}.
(ii) kappa = int_0^1 rho log rho, rho(theta) = (2/3)(1 + cos 2 pi theta)^2  (torus-model concentration rate, §8.2).
"""
import itertools
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402
from scipy import integrate  # noqa: E402


def skeleton(A, ks):
    pts = [0.0]
    for k in ks:
        pts = [p + m * k for p in pts for m in range(-A, A + 1)]
    return np.array(sorted(pts))


def max_window_measure(centres, W, ell):
    """sup over x of |(centres + [-W, W]) cap [x, x + ell]|; intervals assumed disjoint.
    The sup is attained with an endpoint of the window at an endpoint of some interval."""
    lo = centres - W
    hi = centres + W
    cands = np.concatenate([lo, hi, lo - ell, hi - ell])
    best = 0.0
    for x in cands:
        a, b = x, x + ell
        i0 = np.searchsorted(hi, a, side="left")
        i1 = np.searchsorted(lo, b, side="right")
        if i1 <= i0:
            continue
        seg_lo = np.maximum(lo[i0:i1], a)
        seg_hi = np.minimum(hi[i0:i1], b)
        m = float(np.clip(seg_hi - seg_lo, 0, None).sum())
        best = max(best, m)
    return best


def check_lemma_S():
    out = []
    A, W = 1, 0.25
    b = math.ceil(10 * (2 * A + 1) * (1 + W))
    ks = [float(b ** j) for j in range(1, 5)]
    r = [sum(A * ks[i] for i in range(J)) for J in range(len(ks))]
    for J in range(len(ks)):
        assert ks[J] > 4 * (r[J] + W), "(S1) fails"
    lam = skeleton(A, ks)
    gaps = np.diff(np.unique(np.concatenate([lam, (lam[:, None] + lam[None, :]).ravel()])))
    out.append(f"(i) A={A}, W={W}, k_j={b}^j (j=1..4); #Lambda={lam.size}; "
               f"min gap of Lambda u (Lambda+Lambda) = {gaps.min():.3f} (> 4W = {4 * W})")
    for ell in [ks[0], 3 * ks[0], ks[1], 3 * ks[1], ks[2], 3 * ks[2]]:
        J = max(j for j in range(len(ks)) if ks[j] <= ell)
        C = (2 * A + 1) ** J
        bound = 8 * W * C / ks[J]
        dens = max_window_measure(lam, W, ell) / ell
        out.append(f"    ell={ell:>10.0f}: max window density = {dens:.3e}, bound 8W C_J/k_J = {bound:.3e}, "
                   f"ok={dens <= bound + 1e-12}")
    return out


def kappa():
    rho = lambda th: (2.0 / 3.0) * (1 + math.cos(2 * math.pi * th)) ** 2
    f = lambda th: rho(th) * math.log(rho(th)) if rho(th) > 0 else 0.0
    val, err = integrate.quad(f, 0, 1, limit=200, points=[0.5])
    tot, _ = integrate.quad(rho, 0, 1)
    return [f"(ii) int rho = {tot:.12f}; kappa = int rho log rho = {val:.6f} (quad error {err:.1e})"]


if __name__ == "__main__":
    lines = check_lemma_S() + kappa()
    text = "\n".join(lines)
    print(text)
    with open(os.path.join(os.path.dirname(__file__), "checks_out.txt"), "w") as fh:
        fh.write(text + "\n")
