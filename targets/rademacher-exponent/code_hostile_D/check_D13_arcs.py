"""Hostile audit D: Theorem D13 (band-limited f, every E) -- independent checks of the two proved steps.

(1) Arc count.  For f with spectrum in {0..N-1} (b = 0) or in [-N, N] with a random constant b, and a threshold t,
    the number of components of {theta : |f(omega,theta) - b(omega)| < t} is computed from the roots of the
    algebraic polynomial z^D Q(z), Q = |f - b|^2 - t^2 (D = N-1, resp. 2N), and compared with the bound
    max{1, 2D} used in the proof (2N, resp. 4N).
(2) Bathtub + D12(b).  t = nu-quantile of |f - b| on Q (exact enumeration of the 2^n sign patterns, fine theta-grid),
    E* = {|f - b| < t}; with s = 2N (resp. 4N), K = ceil(4s/nu), X_j = {omega : I_j subset E*_omega}:
    check max_j P(X_j) >= nu/2 (the product X_j x I_j then has sides >= nu/2 and 1/K >= nu/(5s)).
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(424242)
GRID = 2 ** 14
th = (np.arange(GRID) + 0.5) / GRID


def comps_from_roots(c):
    """c: coefficients c_m, m=-D..D (array length 2D+1) of a real trig polynomial Q(theta)=sum c_m e(m theta).
    Returns (#components of {Q<0}, Q identically zero?)."""
    D = (len(c) - 1) // 2
    if np.max(np.abs(c)) < 1e-13:
        return 0, True
    if D == 0 or np.max(np.abs(c[:D])) < 1e-13 and np.max(np.abs(c[D + 1:])) < 1e-13:
        return (1 if c[D].real < 0 else 0), False
    # z^D Q(z) = sum_m c_m z^{m+D}; numpy.roots wants highest degree first
    poly = c[::-1]
    roots = np.roots(poly)
    on = roots[np.abs(np.abs(roots) - 1) < 1e-7]
    angs = np.sort(np.mod(np.angle(on) / (2 * np.pi), 1.0))
    if len(angs) == 0:
        val = np.real(np.sum(c * np.exp(2j * np.pi * np.arange(-D, D + 1) * 0.123)))
        return (1 if val < 0 else 0), False
    # evaluate sign on each arc between consecutive distinct roots
    angs = np.unique(np.round(angs, 10))
    mids = (angs + np.roll(angs, -1) + np.where(np.arange(len(angs)) == len(angs) - 1, 1.0, 0.0)) / 2
    vals = np.real(np.exp(2j * np.pi * np.outer(mids, np.arange(-D, D + 1))) @ c)
    neg = vals < 0
    if neg.all():
        return 1, False
    # components = number of maximal runs of negative arcs on the circle
    runs = np.sum(neg & ~np.roll(neg, 1))
    return int(runs), False


def trig_coeffs_abs2(a_w, freqs, b, t):
    """coefficients of |sum_k a_k e(k theta) - b|^2 - t^2 as a trig polynomial on m=-D..D."""
    fr = np.array(list(freqs) + [0])
    co = np.array(list(a_w) + [-b])
    D = int(np.max(np.abs(fr[:, None] - fr[None, :])))
    c = np.zeros(2 * D + 1, complex)
    for i in range(len(fr)):
        for j in range(len(fr)):
            c[fr[i] - fr[j] + D] += co[i] * np.conj(co[j])
    c[D] -= t * t
    return c, D


def one_trial(nsig, mode):
    pats = np.array(list(itertools.product([1.0, -1.0], repeat=nsig)))
    if mode == "window":
        N = nsig
        freqs = np.arange(N)
        kind = rng.integers(3)
        if kind == 0:
            a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        elif kind == 1:
            kk = rng.integers(1, N)
            a = np.array([math.comb(kk, j) for j in range(N)], float) * (np.arange(N) <= kk)
        else:
            a = np.zeros(N, complex); a[rng.choice(N, 2, replace=False)] = [1, 1]
        a = a / np.linalg.norm(a)
        b = np.zeros(len(pats))
        s_arcs = 2 * N
    else:  # [-N, N] with random constant
        N = (nsig - 1) // 2
        freqs = np.arange(-N, N + 1)
        a = rng.standard_normal(2 * N + 1) + 1j * rng.standard_normal(2 * N + 1)
        a = a / np.linalg.norm(a)
        b = (rng.random(len(pats)) * 0.0499) * np.exp(2j * np.pi * rng.random(len(pats)))
        s_arcs = 4 * N
    A = pats * a[None, :]  # coefficients of f(omega, .) per pattern
    vals = np.exp(2j * np.pi * np.outer(th, freqs)) @ A.T  # GRID x patterns
    absv = np.abs(vals - b[None, :])
    nu = rng.choice([0.3, 0.1, 0.03, 0.01])
    t = np.quantile(absv.ravel(), nu)
    maxarcs = 0
    for w in range(len(pats)):
        c, D = trig_coeffs_abs2(A[w], freqs, b[w], t)
        nc, zero = comps_from_roots(c)
        if not zero:
            maxarcs = max(maxarcs, nc)
    Estar = absv < t
    nu_eff = Estar.mean()
    K = math.ceil(4 * s_arcs / nu_eff)
    # I_j = [j/K, (j+1)/K): on the grid, cells with centres in I_j
    jidx = np.floor(th * K).astype(int)
    PX = np.zeros(K)
    for j in range(K):
        sel = jidx == j
        if sel.sum() == 0:
            continue
        PX[j] = np.mean(np.all(Estar[sel, :], axis=0))
    return maxarcs, s_arcs, D, PX.max() / (nu_eff / 2), nu_eff, K


print("(1) arc count of {|f-b|<t} per section (roots of z^D Q) vs bound used in proof;  (2) max_j P(X_j)/(nu/2)")
worst_arc_excess, worst_ratio = -10 ** 9, np.inf
for mode, nsigs in [("window", [2, 3, 4, 6, 8]), ("symm+b", [3, 5, 7])]:
    for nsig in nsigs:
        for _ in range(6):
            maxarcs, s_arcs, D, ratio, nu_eff, K = one_trial(nsig, mode)
            worst_arc_excess = max(worst_arc_excess, maxarcs - s_arcs)
            worst_ratio = min(worst_ratio, ratio)
            print(f"{mode:7s} signs={nsig} deg D={D:2d}: max #arcs={maxarcs:2d} (proof bound {s_arcs:2d}; "
                  f"max{{1,D}}={max(1, D)})  nu={nu_eff:.4f} K={K:5d}  max_j P(X_j)/(nu/2)={ratio:.3f}")
print(f"worst (#arcs - bound) = {worst_arc_excess} (must be <= 0); worst max_j P(X_j)/(nu/2) = {worst_ratio:.3f} "
      f"(must be >= 1, up to grid error)")
