# Two tests for the reconstruction (evidence only, no statement depends on them).
# (1) Needle densities: h(t) = rho(z+tN) * prod_i (1+t*lam_i), rho theta-concave on the line, theta = kappa/(1-n*kappa), all factors positive.
#     Lemma 3 says that h is eta-concave with eta = kappa/(1-kappa). Tested by the inequality h(midpoint) >= M_eta(h(x), h(y)).
# (2) The one-dimensional fact (F2) on such needles: random sets D in A (unions of cells), T the monotone map from m_D to m,
#     delta* = sup of 1-|A cap [x,y]|/|x-y| over x in D, y in [x,T(x)]; then m(A) >= phi(s) with delta = delta*, up to the grid error.
#     Random starts followed by a local search that tries to make m(A)-phi negative.
import numpy as np

rng = np.random.default_rng(20261222)
N = 480                      # fine grid points
CELLS = 24                   # sets A, D are unions of cells
t = (np.arange(N) + 0.5) / N
edges = np.arange(N + 1) / N


def needle(n, kappa):
    """random density rho * prod(1+t lam_i) on (0,1): its logarithm, the normalized density, and the exponent eta"""
    knots = np.sort(rng.uniform(0, 1, 4))
    slopes = np.sort(rng.normal(0, 2, 5))[::-1]                       # decreasing slopes: concave
    conc = np.interp(t, np.r_[0, knots, 1], np.r_[0, np.cumsum(slopes * np.diff(np.r_[0, knots, 1]))])
    if kappa == 0:
        logrho = 2 * conc
    elif abs(1 - n * kappa) < 1e-12:
        logrho = np.zeros(N)
    else:
        theta = kappa / (1 - n * kappa)
        ell = conc - conc.min() + rng.uniform(0, .5) + 1e-3 if theta > 0 else conc.max() - conc + rng.uniform(0.02, .5)
        logrho = np.log(ell) / theta
    lam = []
    for _ in range(n - 1):                                            # affine factors, positive on (0,1)
        a, b = rng.uniform(0, 1, 2) * rng.integers(0, 2, 2)
        lam.append((a + 1e-9) * (1 - t) + (b + 1e-9) * t if a + b > 0 else np.ones(N))
    logh = logrho + sum(np.log(x) for x in lam)
    h = np.exp(logh - logh.max())
    return logh, h / h.sum(), (np.inf if kappa == 1 else kappa / (1 - kappa))


def eta_defect(logh, eta):
    i, k = np.triu_indices(N, 2)
    sel = (i + k) % 2 == 0
    i, k = i[sel], k[sel]
    a, b, c = logh[i], logh[k], logh[(i + k) // 2]
    if eta == 0:
        m = (a + b) / 2
    elif np.isinf(eta):
        m = np.maximum(a, b)
    else:
        top = np.maximum(eta * a, eta * b)
        m = (top + np.log((np.exp(eta * a - top) + np.exp(eta * b - top)) / 2)) / eta
    assert np.isfinite(m).all()
    return float(((c - m) / (1 + np.abs(c))).min())                                       # >= 0 if h is eta-concave


def phi(u, kappa, delta):
    return u ** delta if kappa == 0 else (delta * u ** kappa + 1 - delta) ** (1 / kappa)


def margin(h, kappa, A, D):
    a, d = np.repeat(A, N // CELLS), np.repeat(D, N // CELLS)
    s = h[d].sum()
    if s <= 0 or s >= 1 - 1e-12:
        return np.inf, 0.0
    cdf = np.r_[0, np.cumsum(h)]
    cdfD = np.r_[0, np.cumsum(h * d)] / s
    lenA = np.r_[0, np.cumsum(a)] / N
    xs = np.unique(np.r_[np.nonzero(d)[0], np.nonzero(d)[0] + 1])     # end points of the fine intervals of D
    Tx = np.interp(np.clip(cdfD[xs], 0, 1), cdf, edges)
    ell, x = lenA[xs], edges[xs]
    dist = edges[None, :] - x[:, None]
    lo, hi = np.minimum(x, Tx)[:, None], np.maximum(x, Tx)[:, None]
    ok = (edges[None, :] >= lo) & (edges[None, :] <= hi) & (np.abs(dist) > 1e-9)
    frac = np.where(ok, np.abs(lenA[None, :] - ell[:, None]) / np.maximum(np.abs(dist), 1e-9), 1.0)
    end = np.where(np.abs(Tx - x) > 1 / N, np.abs(np.interp(Tx, edges, lenA) - ell) / np.maximum(np.abs(Tx - x), 1e-9), 1.0)
    delta = 1 - min(frac.min(), end.min())
    if delta >= 1 - 1e-9 or delta <= 1e-9:
        return np.inf, delta
    return float(h[a].sum() - phi(s, kappa, delta)), delta


worst_eta, best, count = np.inf, (np.inf, None), 0
for trial in range(260):
    n = int(rng.integers(1, 5))
    kappa = [0.0, 1 / n, rng.uniform(0, 1 / n), -rng.uniform(0, 1), -rng.uniform(0, 6)][int(rng.integers(0, 5))]
    logh, h, eta = needle(n, kappa)
    worst_eta = min(worst_eta, eta_defect(logh, eta))
    A = np.zeros(CELLS, bool)
    c0, c1 = np.sort(rng.integers(0, CELLS + 1, 2))
    A[c0:c1] = True
    A |= rng.random(CELLS) < rng.uniform(0, .5)
    D = A & (rng.random(CELLS) < rng.uniform(.2, 1))
    m, dl = margin(h, kappa, A, D)
    for _ in range(120):                                              # local search: flip one or two cells
        A2, D2 = A.copy(), D.copy()
        for k in rng.integers(0, CELLS, int(rng.integers(1, 3))):
            state = int(rng.integers(0, 3))
            A2[k], D2[k] = state > 0, state == 2
        m2, dl2 = margin(h, kappa, A2, D2)
        count += 1
        if m2 < m:
            A, D, m, dl = A2, D2, m2, dl2
    if m < best[0]:
        best = (m, (n, round(kappa, 3), round(float(dl), 3), ''.join('D' if x else 'A' if y else '.' for x, y in zip(D, A))))
print('(1) smallest relative value of log h(mid) - log M_eta over 260 needles (none skipped): %.1e (>= 0 up to rounding)' % worst_eta)
print('(2) %d pairs (A,D) tested; smallest m(A) - phi: %.2e at (n, kappa, delta*, sets) = %s; grid step %.1e' % (count, best[0], best[1], 1 / N))
