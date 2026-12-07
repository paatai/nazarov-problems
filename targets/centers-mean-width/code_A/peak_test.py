"""Evidence for the peak-time argument (constructor_A.md, Section 6).

(1) Lemma P1: if w_L(omega) >= w_K(omega) for some omega, then vol((1-lam)K + lam L) >= (1-lam)^{n-1} vol K  (n = 2, 3).
    Worst case tested: L rescaled so that max_omega w_L/w_K = 1 on a dense direction sample.
(2) For random polytopes K in R^3 projecting onto [0,1] along e_1, with T = sup_omega (first maximizer of t -> w_{K_t}(omega)):
    s_x <= (1+T)/2, c_x >= T/3, A(t)/(T-t) nondecreasing on [0,T), s_x - c_x <= 1/2 + T/6 <= 2/3.
"""
import numpy as np
from scipy.spatial import ConvexHull
from poly3 import volume_centroid, steiner_point, _edges

rng = np.random.default_rng(7)


def sphere_dirs(n, m):
    if n == 2:
        th = (np.arange(m) + 0.5) * np.pi / m
        return np.stack([np.cos(th), np.sin(th)], 1)
    X = rng.normal(size=(m, n))
    return X / np.linalg.norm(X, axis=1, keepdims=True)


def widths(P, U):
    v = P @ U.T
    return v.max(0) - v.min(0)


def random_body(n, k):
    P = rng.normal(size=(k, n)) * np.exp(rng.uniform(-3, 3, size=n))
    if rng.random() < 0.3:
        P = P[:max(2, rng.integers(2, n + 2))]  # low-dimensional / few points (segment, triangle)
    return P


def minkowski_volume(K, L, lam):
    S = ((1 - lam) * K[:, None, :] + lam * L[None, :, :]).reshape(-1, K.shape[1])
    try:
        return ConvexHull(S).volume
    except Exception:
        return 0.0


def test_lemma(n, trials, m):
    U = sphere_dirs(n, m)
    worst = np.inf
    for _ in range(trials):
        K = rng.normal(size=(rng.integers(n + 1, 9), n)) * np.exp(rng.uniform(-3, 3, size=n))
        L = random_body(n, rng.integers(2, 9))
        wK, wL = widths(K, U), widths(L, U)
        L = L / np.max(wL / wK)
        volK = ConvexHull(K).volume
        for lam in (0.1, 0.3, 0.5, 0.7, 0.9, 0.99):
            r = minkowski_volume(K, L, lam) / ((1 - lam) ** (n - 1) * volK)
            worst = min(worst, r)
    return worst


def section_points(P, edges, t):
    pts = [P[i, 1:] for i in range(len(P)) if abs(P[i, 0] - t) < 1e-12]
    for (i, j) in edges:
        p, q = P[i], P[j]
        if p[0] > q[0]:
            p, q = q, p
        if p[0] < t - 1e-12 and q[0] > t + 1e-12:
            lam = (t - p[0]) / (q[0] - p[0])
            pts.append(p[1:] + lam * (q[1:] - p[1:]))
    return np.array(pts)


def peak_data(P, nomega=4000, ngrid=400):
    _, E = _edges(P)
    edges = list(E.keys())
    xs = np.unique(np.round(P[:, 0], 13))
    om = (np.arange(nomega) + 0.5) * np.pi / nomega
    W = np.stack([np.cos(om), np.sin(om)], 1)
    Wt = np.array([widths(section_points(P, edges, t), W) for t in xs])  # (len(xs), nomega)
    first_max = np.argmax(Wt >= Wt.max(0) - 1e-12 * (1 + Wt.max(0)), axis=0)
    T = xs[first_max].max()
    ts = np.linspace(0, 1, ngrid + 1)[1:-1]
    A = []
    for t in ts:
        S = section_points(P, edges, t)
        A.append(ConvexHull(S).volume if len(S) >= 3 else 0.0)
    A = np.array(A)
    mask = ts < T - 1e-9
    m = A[mask] / (T - ts[mask])
    mono = np.min(np.diff(m) / np.maximum(m[1:], 1e-300)) if mask.sum() > 1 else 0.0
    return T, mono


def test_chain(trials):
    worst_c, worst_s, worst_mono, best_gap = np.inf, np.inf, np.inf, -np.inf
    for _ in range(trials):
        k = rng.integers(5, 12)
        P = rng.normal(size=(k, 3)) * np.exp(rng.uniform(-3, 3, size=3))
        P = P[ConvexHull(P).vertices]
        P[:, 0] = (P[:, 0] - P[:, 0].min()) / (P[:, 0].max() - P[:, 0].min())
        c, _ = volume_centroid(P)
        s, _ = steiner_point(P)
        T, mono = peak_data(P)
        worst_c = min(worst_c, c[0] - T / 3)
        worst_s = min(worst_s, (1 + T) / 2 - s[0])
        worst_mono = min(worst_mono, mono)
        best_gap = max(best_gap, s[0] - c[0] - (0.5 + T / 6))
    return worst_c, worst_s, worst_mono, best_gap


if __name__ == "__main__":
    print(f"Lemma P1, n = 2: min vol((1-lam)K+lam L)/((1-lam) vol K) = {test_lemma(2, 3000, 2000):.6f}")
    print(f"Lemma P1, n = 3: min vol((1-lam)K+lam L)/((1-lam)^2 vol K) = {test_lemma(3, 600, 4000):.6f}")
    wc, ws, wm, g = test_chain(150)
    print(f"R^3 polytopes: min(c_x - T/3) = {wc:.6f}; min((1+T)/2 - s_x) = {ws:.6f}; "
          f"min relative increment of A/(T-t) = {wm:.2e}; max(s_x - c_x - 1/2 - T/6) = {g:.6f}")
