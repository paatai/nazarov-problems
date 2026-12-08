"""Evidence only: check the maximal-function proof of the cut lemmas (K1 and the given s<2 lemma).

For a random finite atomic measure nu in R^3 (centre p = 0) we compute on a fine t-grid:
  Y(t) = sum_{i,j: |x_i| <= t < |x_j|} w_i w_j |x_i - x_j|^{-s},
  M(t) = sup_delta sigma([t-delta, t+delta]) / (2 delta)  (sigma = radial push-forward),
and check: (1) |{M > 12 m / L}| <= 3 m /(12 m/L) = L/4 (weak (1,1), Vitali constant 3);
(2) for t with M(t) <= 12 m/L the bound of the proof holds:
   s<2 : Y <= A_s m^2 L^{-s},  A_s = 1/4 + 144*2^s/(1-2^{s-2})
   s=2 : Y <= 1153 (1+log2(Lam L^2/m)) m^2 L^{-2}
   s>2 : Y <= A'_s m^{s/(s-1)} Lam^{(s-2)/(s-1)} L^{-s/(s-1)},
         A'_s = 1/4 + 24*2^s*6^{1/(s-1)}*(2+1/(1-2^{2-s}))
where for atoms Lam is replaced by the effective constant at the scales where pairs exist
(Lam_eff = max_{x atom, delta >= sep/2} nu(B(x,delta))/delta^s), which is what the proof uses.
Also reports the empirical worst ratio Y / bound on the good set.
"""
import numpy as np

rng = np.random.default_rng(1)


def make_measure(n_clusters=30, per=40, R0=10.0, L=5.0, spread=0.05):
    cs = []
    for _ in range(n_clusters):
        r = R0 + L * rng.random()
        v = rng.normal(size=3); v /= np.linalg.norm(v)
        c = r * v
        pts = c + spread * rng.normal(size=(per, 3)) * rng.random()
        cs.append(pts)
    X = np.vstack(cs)
    w = rng.random(len(X)) + 0.5
    return X, w


def Yt(X, w, s, ts):
    r = np.linalg.norm(X, axis=1)
    D = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
    np.fill_diagonal(D, np.inf)
    K = (w[:, None] * w[None, :]) * D ** (-s)
    out = np.empty(len(ts))
    for k, t in enumerate(ts):
        inside = r <= t
        out[k] = K[np.ix_(inside, ~inside)].sum()
    return out


def maximal(r, w, ts, deltas):
    order = np.argsort(r); rs = r[order]; cw = np.concatenate(([0.0], np.cumsum(w[order])))
    M = np.zeros(len(ts))
    for d in deltas:
        hi = np.searchsorted(rs, ts + d, side='right'); lo = np.searchsorted(rs, ts - d, side='left')
        M = np.maximum(M, (cw[hi] - cw[lo]) / (2 * d))
    return M


def lam_eff(X, w, s):
    D = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
    sep = np.min(D + np.diag(np.full(len(X), np.inf)))
    best = 0.0
    for d in np.geomspace(sep / 2, 50, 60):
        mass = ((D <= d) * w[None, :]).sum(axis=1)
        best = max(best, mass.max() / d ** s)
    return best


def bound(s, m, L, Lam):
    if s < 2:
        return (0.25 + 144 * 2 ** s / (1 - 2 ** (s - 2))) * m * m * L ** (-s)
    if s == 2:
        return 1153 * (1 + np.log2(max(Lam * L * L / m, 1.0))) * m * m / L ** 2
    A = 0.25 + 24 * 2 ** s * 6 ** (1 / (s - 1)) * (2 + 1 / (1 - 2 ** (2 - s)))
    return A * m ** (s / (s - 1)) * Lam ** ((s - 2) / (s - 1)) * L ** (-s / (s - 1))


if __name__ == "__main__":
    L = 5.0
    ts = np.linspace(10.0, 15.0, 4001)
    for trial in range(3):
        X, w = make_measure(spread=[0.3, 0.05, 0.01][trial])
        r = np.linalg.norm(X, axis=1); m = w.sum()
        tt = np.linspace(-5, 25, 30001)
        Mfull = maximal(r, w, tt, np.geomspace(1e-5, 40, 400))
        Efrac = np.mean(Mfull > 12 * m / L) * 30.0   # measure of exceptional set (approx)
        for s in [1.3, 1.8, 2.0, 2.5, 3.5]:
            Y = Yt(X, w, s, ts)
            M = maximal(r, w, ts, np.geomspace(1e-5, 40, 400))
            good = M <= 12 * m / L
            Lam = lam_eff(X, w, s)
            # hypothesis m <= Lam L^s needed for s >= 2
            Lam = max(Lam, m / L ** s)
            B = bound(s, m, L, Lam)
            worst = (Y[good] / B).max() if good.any() else np.nan
            print(f"trial {trial} spread {[0.3,0.05,0.01][trial]:5.2f} s={s:3.1f}: |E| ~ {Efrac:6.3f} (<= L/4 = {L/4}),"
                  f" good fraction of J = {good.mean():5.3f}, max Y/bound on good set = {worst:.2e}")
