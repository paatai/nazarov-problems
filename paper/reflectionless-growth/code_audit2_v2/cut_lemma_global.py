"""Audit 2 (version 2): independent tests of the cut lemma (Lemma 9.2), of its failure for s >= 2
(Remark 9.7(b)) and of the pointwise dyadic bound (9.5) of Lemma 9.4.  Evidence only.

For an atomic measure on a ray (the worst case, since |r_x - r_y| <= |x - y|), Y is a step function.
The exact optimal constant of the lemma for nu and L is
    C(nu, L) = (smallest c with |{t in R : Y(t) > c}| <= L/2) * L^s / ||nu||^2,
computed over ALL t in R (the lemma is a statement about the whole line), and
    C_sup(nu) = sup_L C(nu, L) = sup_k (2 c_k)^s Y_(k) / ||nu||^2,
where Y_(1) >= Y_(2) >= ... are the step values sorted decreasingly and c_k the cumulative lengths.
Lemma 9.2 says C_sup(nu) <= A_s for every finite nu (0 < s < 2).
"""
import numpy as np

rng = np.random.default_rng(8122026)


def A_s(s):
    g = 1 - s / 2
    return 1 + 2 ** (4 + s) / ((1 - 2 ** (-g)) * (1 - 2 ** (-g / 2)) ** 2)


def A_imp(s):
    return 1 + 9 * 2 ** (s + 4) / (1 - 2 ** (s - 2))


def steps(u, w, s):
    o = np.argsort(u)
    u, w = u[o], w[o]
    # merge coincident atoms (same radius: such pairs are never counted)
    uu, inv = np.unique(u, return_inverse=True)
    ww = np.bincount(inv, weights=w)
    n = len(uu)
    if n < 2:
        return np.zeros(0), np.zeros(0)
    du = uu[None, :] - uu[:, None]
    with np.errstate(divide="ignore"):
        P = np.where(du > 0, ww[:, None] * ww[None, :] * np.abs(du) ** (-s), 0.0)
    S = P.cumsum(0).cumsum(1)  # S[a,b] = sum_{i<=a, j<=b} P_ij
    k = np.arange(n - 1)
    Y = S[k, n - 1] - S[k, k]  # sum_{i<=k<j} P_ij on [u_k, u_{k+1})
    lens = np.diff(uu)
    return Y, lens


def C_sup(u, w, s):
    Y, lens = steps(u, w, s)
    if len(Y) == 0:
        return 0.0
    o = np.argsort(-Y)
    c = np.cumsum(lens[o])
    return float(np.max((2 * c) ** s * Y[o]) / w.sum() ** 2)


def C_at(u, w, s, L):
    Y, lens = steps(u, w, s)
    o = np.argsort(-Y)
    c = np.cumsum(lens[o])
    k = np.searchsorted(c, L / 2, side="right")  # first k with c_k > L/2
    if k >= len(c):
        return 0.0
    return float(Y[o][k] * L ** s / w.sum() ** 2)


def uniform_continuous_C_sup(s, ngrid=20001):
    """continuous length measure on [0,1]: Y(v) = (v^{2-s}+(1-v)^{2-s}-1)/((s-1)(2-s)) for s != 1;
    {Y > c} is a centred interval, so C(L) = L^s Y(1/2 - L/4) for 0 < L < 2."""
    Ls = np.linspace(1e-6, 2 - 1e-6, ngrid)
    v = 0.5 - Ls / 4
    Y = (v ** (2 - s) + (1 - v) ** (2 - s) - 1) / ((s - 1) * (2 - s))
    C = Ls ** s * Y
    i = np.argmax(C)
    return C[i], Ls[i], ((0.25) ** (2 - s) + 0.75 ** (2 - s) - 1) / ((s - 1) * (2 - s))


def hill_climb(s, n, iters, seed):
    r = np.random.default_rng(seed)
    u = np.sort(r.uniform(0, 1, n))
    lw = r.normal(size=n)
    best = C_sup(u, np.exp(lw), s)
    step = 0.2
    for it in range(iters):
        mask = r.random(n) < 0.25
        u2 = u + step * r.normal(size=n) * mask
        lw2 = lw + 2 * step * r.normal(size=n) * mask
        val = C_sup(u2, np.exp(lw2), s)
        if val > best:
            u, lw, best = u2, lw2, val
        if it % 400 == 399:
            step *= 0.75
    return best


def dyadic_check(s, d=3, n=120, trials=30):
    """pointwise (9.5): Y(t) <= m^2 L^-s + 2^s sum_k delta_k^-s n_k(t)^2, random atomic nu in R^d."""
    worst = 0.0
    for _ in range(trials):
        p = np.zeros(d)
        X = rng.normal(size=(n, d)) * rng.uniform(0.05, 2) + rng.normal(size=d) * 3
        if rng.random() < 0.5:  # add a dense cluster
            X[: n // 3] = X[0] + 1e-3 * rng.normal(size=(n // 3, d))
        w = rng.exponential(size=n)
        r = np.linalg.norm(X - p, axis=1)
        D = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
        L = rng.uniform(0.01, 5)
        m = w.sum()
        for t in rng.uniform(r.min(), r.max(), 15):
            inside = r <= t
            Y = (w[inside][:, None] * w[~inside][None, :] * D[np.ix_(inside, ~inside)] ** (-s)).sum()
            K = 60
            dk = L * 2.0 ** (-np.arange(K))
            nk = np.array([w[np.abs(r - t) < dl].sum() for dl in dk])
            bound = m ** 2 * L ** (-s) + 2 ** s * np.sum(dk ** (-s) * nk ** 2)
            worst = max(worst, Y / bound)
    return worst


if __name__ == "__main__":
    print("Lemma 9.2: exact optimal constants C_sup(nu) = sup_L C(nu,L), all t in R")
    for s in [0.5, 1.2, 1.5, 1.8, 1.95]:
        cu, Lu, cu1 = uniform_continuous_C_sup(s)
        line = [f"s={s}: A_s={A_s(s):.3e} improved={A_imp(s):.3e}",
                f"  continuous uniform: C(nu,L=support)={cu1:.4f}, sup_L C={cu:.4f} at L={Lu:.3f}"]
        for N in [10, 100, 1000, 3000]:
            u = (np.arange(N) + 0.5) / N
            line.append(f"  {N} equally spaced equal atoms: C_sup={C_sup(u, np.ones(N), s):.4f}")
        worst = 0.0
        for k in range(400):
            n = int(rng.integers(2, 80))
            u = rng.uniform(0, 1, n) ** rng.uniform(0.2, 5)
            w = rng.exponential(size=n) ** rng.uniform(0.3, 4)
            worst = max(worst, C_sup(u, w, s))
        line.append(f"  400 random atomic measures: max C_sup={worst:.4f}")
        hc = max(hill_climb(s, 16, 1600, sd) for sd in range(3))
        line.append(f"  hill-climb (16 atoms, 3 restarts): max C_sup={hc:.4f}")
        # Cantor-type and geometric clusters
        for ratio in [1 / 3, 0.45]:
            ints = [(0.0, 1.0)]
            for _ in range(11):
                ints = [q for (x, y) in ints for q in ((x, x + (y - x) * ratio), (y - (y - x) * ratio, y))]
            u = np.array([(x + y) / 2 for x, y in ints])
            line.append(f"  Cantor ratio {ratio:.3f}, 2^11 atoms: C_sup={C_sup(u, np.ones(len(u)), s):.4f}")
        u = np.concatenate([2.0 ** (-j) + 1e-6 * np.arange(5) for j in range(25)])
        line.append(f"  geometric clusters toward 0: C_sup={C_sup(u, np.ones(len(u)), s):.4f}")
        print("\n".join(line))
        assert worst < A_s(s) and hc < A_s(s) and cu < A_imp(s)

    print("\nRemark 9.7(b): N equally spaced equal atoms, C(nu, L=length) for s >= 2 (must be unbounded in N)")
    for s in [2.0, 2.5, 3.0]:
        vals = []
        for N in [8, 32, 128, 512, 2048]:
            u = (np.arange(N) + 0.5) / N
            vals.append(f"N={N}: {C_at(u, np.ones(N), s, 1.0):.4g}")
        print(f"s={s}: " + ", ".join(vals))
    s = 2.0
    for N in [64, 512, 2048]:
        u = (np.arange(N) + 0.5) / N
        print(f"  s=2, N={N}: C(nu,1)={C_at(u, np.ones(N), s, 1.0):.4f} >= log(N/8)={np.log(N/8):.4f}")
    for s in [2.5, 3.0]:
        for N in [32, 512]:
            u = (np.arange(N) + 0.5) / N
            print(f"  s={s}, N={N}: C(nu,1)={C_at(u, np.ones(N), s, 1.0):.4f} >= N^(s-2)={N**(s-2):.4f}")

    print("\nLemma 9.4, pointwise (9.5) on random atomic measures in R^3 (ratio must be <= 1):")
    for s in [0.5, 1.5, 1.9, 2.5, 3.5]:
        print(f"  s={s}: max Y/bound = {dyadic_check(s):.4f}")
