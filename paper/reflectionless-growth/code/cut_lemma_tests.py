"""Numerical check (evidence only, not proof) for the paper
"Power growth of reflectionless measures for Riesz transforms", Section 13.2(d):
the cut lemma (Lemma 9.2) and the maximal-function version of Remark 9.7(a).

Reduction: for nu on R^d with radial push-forward nu_r, |r_x - r_y| <= |x - y| gives
Y_nu(t) <= Y_{nu_r}(t), so the worst case is one-dimensional (all mass on a ray).
For a discrete 1D measure, Y is piecewise constant and is computed exactly (O(N^2)).

Reported quantity: med(nu) := Lebesgue median of Y over [T1,T2], divided by m^2 L^{-s};
Lemma 9.2 says med(nu) <= A_s for every finite nu, and Remark 9.7(a) says
med(nu) <= 1 + 9*2^{s+4}/(1-2^{s-2}).
"""
import numpy as np

rng = np.random.default_rng(20261208)
T1, T2 = 2.0, 4.0
L = T2 - T1


def A_s(s):
    b = 1 - s / 2
    return 1 + 2 ** (4 + s) / ((1 - 2 ** (-b)) * (1 - 2 ** (-b / 2)) ** 2)


def A_max(s):
    """Constant of Remark 9.7(a), from the weak-(1,1) maximal inequality: 1 + 9*2^{s+4}/(1-2^{s-2})."""
    return 1 + 9 * 2 ** (s + 4) / (1 - 2 ** (s - 2))


def Y_pieces(u, w, s):
    """Exact Y on the intervals [u_k, u_{k+1}) for atoms u (any order) with weights w."""
    o = np.argsort(u)
    u, w = u[o], w[o]
    n = len(u)
    du = u[None, :] - u[:, None]
    with np.errstate(divide="ignore", invalid="ignore"):
        P = np.where(du > 0, w[:, None] * w[None, :] * np.abs(du) ** (-s), 0.0)
    # Y_k = sum_{i<=k<j} P_ij
    suff = np.cumsum(P[:, ::-1], axis=1)[:, ::-1]  # suff[i,j] = sum_{j'>=j} P[i,j']
    Y = np.zeros(n)
    colsum = np.zeros(n)
    for k in range(n - 1):
        colsum[: k + 1] = suff[: k + 1, k + 1]
        Y[k] = colsum[: k + 1].sum()
    return u, Y  # Y[k] valid on [u_k, u_{k+1}); Y = 0 outside [u_0, u_{n-1})


def Y_profile_on(u, w, s, t_lo=T1, t_hi=T2):
    us, Y = Y_pieces(u, w, s)
    knots = np.concatenate([[t_lo], us[(us > t_lo) & (us < t_hi)], [t_hi]])
    vals, lens = [], []
    for a, b in zip(knots[:-1], knots[1:]):
        if b <= a:
            continue
        k = np.searchsorted(us, a, side="right") - 1
        vals.append(Y[k] if 0 <= k < len(us) - 1 else 0.0)
        lens.append(b - a)
    return np.array(vals), np.array(lens)


def lebesgue_quantile(vals, lens, frac):
    """smallest c with |{Y > c}| <= (1-frac)*total."""
    o = np.argsort(vals)
    v, l = vals[o], lens[o]
    c = np.cumsum(l)
    k = np.searchsorted(c, frac * l.sum() - 1e-15)
    return v[min(k, len(v) - 1)]


def med_ratio(u, w, s):
    vals, lens = Y_profile_on(u, w, s)
    return lebesgue_quantile(vals, lens, 0.5) / (w.sum() ** 2 * L ** (-s))


def bad_measure(u, w, s, A):
    vals, lens = Y_profile_on(u, w, s)
    return lens[vals > A * w.sum() ** 2 * L ** (-s)].sum()


# ---------------- families -----------------
def uniform(a, b, n):
    u = a + (np.arange(n) + 0.5) * (b - a) / n
    return u, np.full(n, 1.0 / n)


def power_density(c, gamma, a, b, n):
    """density ~ |u-c|^{-gamma} on [a,b], discretised by quantiles."""
    x = a + (np.arange(n) + 0.5) * (b - a) / n
    w = np.abs(x - c) ** (-gamma)
    return x, w / w.sum()


def cantor(level, a=T1, b=T2, ratio=1 / 3):
    pts = np.array([a, b])
    ints = [(a, b)]
    for _ in range(level):
        new = []
        for (x, y) in ints:
            l = (y - x) * ratio
            new += [(x, x + l), (y - l, y)]
        ints = new
    u = np.array([(x + y) / 2 for x, y in ints])
    return u, np.full(len(u), 1.0 / len(u))


def clusters(nc, k, spread, a=T1, b=T2):
    cen = a + (np.arange(nc) + 0.5) * (b - a) / nc
    u = (cen[:, None] + spread * (np.arange(k)[None, :] - (k - 1) / 2) / max(k - 1, 1)).ravel()
    return u, np.full(len(u), 1.0 / len(u))


def hill_climb(s, n=24, iters=3000, seed=0):
    r = np.random.default_rng(seed)
    u = r.uniform(T1 - 0.5 * L, T2 + 0.5 * L, n)
    lw = r.normal(size=n)
    best = med_ratio(u, np.exp(lw), s)
    step = 0.3
    for it in range(iters):
        u2 = u + step * r.normal(size=n) * (r.random(n) < 0.3)
        lw2 = lw + step * r.normal(size=n) * (r.random(n) < 0.3)
        val = med_ratio(u2, np.exp(lw2), s)
        if val > best:
            u, lw, best = u2, lw2, val
        if it % 500 == 499:
            step *= 0.7
    return best, u, np.exp(lw) / np.exp(lw).sum()


def pointwise_maximal_check(u, w, s, ngrid=400):
    """check Y(t) <= m^2 L^-s + 2^{s+2}(1-2^{s-2})^{-1} L^{2-s} (M nu(t))^2 on a grid of t
    (Remark 9.7(a); M = centred maximal function of the 1D measure).  Returns max ratio (must be <= 1)."""
    m = w.sum()
    us, Y = Y_pieces(u, w, s)
    ws = w[np.argsort(u)]
    worst = 0.0
    for t in np.linspace(T1, T2, ngrid):
        k = np.searchsorted(us, t, side="right") - 1
        y = Y[k] if 0 <= k < len(us) - 1 else 0.0
        d = np.abs(us - t)
        hs = np.unique(d[d > 0])
        if len(hs) == 0:
            Mx = 0.0
        else:
            # nu((t-h,t+h)) is maximal just above each distance; sup of nu/(2h) over h
            # attained as h decreases to a distance from above: use h -> d_j^+ (closed count)
            cnt = np.array([ws[d <= h].sum() for h in hs])
            Mx = np.max(cnt / (2 * hs))
        bound = m ** 2 * L ** (-s) + 2 ** (s + 2) / (1 - 2 ** (s - 2)) * L ** (2 - s) * Mx ** 2
        worst = max(worst, y / bound)
    return worst


if __name__ == "__main__":
    out = []
    for s in [0.5, 1.2, 1.5, 1.8, 1.95]:
        out.append(f"=== s = {s}:  A_s = {A_s(s):.3e},  Remark 9.7(a) constant = {A_max(s):.3e},"
                   f"  uniform-[T1,T2] exact median = "
                   f"{((0.25) ** (2 - s) + 0.75 ** (2 - s) - 1) / ((s - 1) * (2 - s)) if s != 1 else float('nan'):.4f}")
        fam = {
            "uniform [T1,T2] n=1500": uniform(T1, T2, 1500),
            "uniform [T1-L/2,T2+L/2] n=1500": uniform(T1 - L / 2, T2 + L / 2, 1500),
            "uniform [T1-L,T2+L] n=1500": uniform(T1 - L, T2 + L, 1500),
            "uniform [T1+L/4,T2-L/4] n=1500": uniform(T1 + L / 4, T2 - L / 4, 1500),
            "power gamma=0.9 at 3, n=1500": power_density(3.0, 0.9, T1, T2, 1500),
            "Cantor level 10": cantor(10),
            "Cantor ratio .45 level 10": cantor(10, ratio=0.45),
            "clusters 16x40 spread .01": clusters(16, 40, 0.01),
            "clusters 64x16 spread .005": clusters(64, 16, 0.005),
            "single atom pair": (np.array([2.9, 3.1]), np.array([0.5, 0.5])),
        }
        for name, (u, w) in fam.items():
            out.append(f"   {name:34s} med = {med_ratio(u, w, s):9.4f}   bad|A_s| = {bad_measure(u, w, s, A_s(s)):.3g}")
        hb = max(hill_climb(s, n=20, iters=1500, seed=k)[0] for k in range(4))
        out.append(f"   hill-climb (20 atoms, 4 restarts) best med = {hb:.4f}")
        # random measures
        worst = 0.0
        for k in range(300):
            n = rng.integers(2, 60)
            u = rng.uniform(T1 - L, T2 + L, n)
            w = rng.exponential(size=n) ** rng.uniform(0.5, 4)
            worst = max(worst, med_ratio(u, w, s))
        out.append(f"   300 random measures: max med = {worst:.4f}")
        if s > 1:
            pm = max(pointwise_maximal_check(*fam[nm], s, ngrid=150) for nm in
                     ["uniform [T1,T2] n=1500", "Cantor level 10", "clusters 16x40 spread .01"])
            pm2 = max(pointwise_maximal_check(rng.uniform(T1 - L, T2 + L, 30), rng.exponential(size=30), s, 200)
                      for _ in range(20))
            out.append(f"   pointwise maximal-function bound: max Y/bound = {max(pm, pm2):.4f} (must be <= 1)")
    print("\n".join(out))
