# Curated by Paata Ivanisvili
"""Numerical sanity checks for blind reconstruction A (evidence only, never used in the proofs).

Finite branching structures with G generations; the cells of the last generation are points.  For a cell P that is
not a leaf, T_P(x) = int_{P minus the child containing x} K(x-y) dmu(y), K(z) = z/|z|^{s+1}, and F = sum_P T_P.
Checked quantities
  virial   max relative error in  int T_P.(x-x_P) dmu = 1/2 iint_{different children} |x-y|^{1-s}
  mean     max |int_P T_P dmu| / (D(P) mu(P))                        (should be 0: oddness)
  diag     min and max over P of |T_P|^2_{L^2(mu)} / (D(P)^2 mu(P))   (single-cell bounds)
  off      sum_{P''<P'} |<T_P',T_P''>| / sum_P D(P)^2 mu(P)           (should decay with n like n^{-kappa/d})
  ratio    |F|^2_{L^2(mu)} / sum_P D(P)^2 mu(P)                       (the claim: bounded below)
Usage: nice -n 10 python3 check_blind_A.py
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import itertools
import numpy as np


def diameter(X):
    m = 0.0
    for i in range(0, len(X), 512):
        d2 = ((X[i:i + 512, None, :] - X[None, :, :]) ** 2).sum(-1)
        m = max(m, d2.max())
    return m ** 0.5


def layout(n, d, rng, kind):
    """n centres in a set of diameter about 1, separated by a multiple of n^{-1/d}; positions otherwise arbitrary."""
    if kind == "grid":
        m = round(n ** (1.0 / d))
        assert m ** d == n
        g = np.array(list(itertools.product(range(m), repeat=d)), float) / max(m - 1, 1)
        return g / d ** 0.5
    fine = int(np.ceil((3.0 * n) ** (1.0 / d))) + 1
    g = np.array(list(itertools.product(range(fine), repeat=d)), float)
    if kind == "random":
        pick = rng.choice(len(g), n, replace=False)
    elif kind == "lopsided":                       # children crowd one corner, a few sit far away
        order = np.argsort(np.abs(g).max(1) + 1e-6 * rng.random(len(g)))
        pick = np.concatenate([order[: n - 2], order[-2:]])
    elif kind == "shell":                          # children near the boundary first
        order = np.argsort(-np.abs(g - (fine - 1) / 2).max(1) + 1e-6 * rng.random(len(g)))
        pick = order[:n]
    X = g[pick]
    return X / ((fine - 1) * d ** 0.5)


def build(d, n, G, rng, kind, A, sizes):
    """Leaves (points), masses, and labels lab[g] = index of the generation-g cell of each leaf."""
    X = np.zeros((1, d))
    mass = np.ones(1)
    scale = np.ones(1)
    labs = [np.zeros(1, int)]
    for _ in range(G):
        newX, newm, news, parent = [], [], [], []
        for i in range(len(X)):
            C = layout(n, d, rng, kind)
            sep = min(np.sqrt(((C[j + 1:] - C[j]) ** 2).sum(1).min()) for j in range(n - 1))
            w = rng.random(n) ** 2 if A > 1 else np.ones(n)
            w = np.minimum(w / w.sum(), A / n)
            w = w / w.sum()
            if sizes == "flat":
                r = np.full(n, sep / 3.0)
            else:                                   # wildly varying child sizes, hence varying densities
                r = sep / 3.0 * 10.0 ** (-2.0 * rng.random(n))
            newX.append(X[i] + scale[i] * C)
            newm.append(mass[i] * w)
            news.append(scale[i] * r)
            parent.append(np.full(n, i))
        X = np.concatenate(newX)
        mass = np.concatenate(newm)
        scale = np.concatenate(news)
        parent = np.concatenate(parent)
        labs = [l[parent] for l in labs] + [np.arange(len(X))]
    return X, mass, labs


def study(d, s, n, G, kind, A, sizes, seed):
    rng = np.random.default_rng(seed)
    X, mu, labs = build(d, n, G, rng, kind, A, sizes)
    N = len(X)
    T = np.zeros((G, N, d))
    vir = [np.zeros(int(labs[g].max()) + 1) for g in range(G)]
    step = max(1, int(2.0e7 // (N * d)))
    for i in range(0, N, step):
        sl = slice(i, min(i + step, N))
        D = X[sl, None, :] - X[None, :, :]
        r2 = (D ** 2).sum(-1)
        r2[r2 == 0] = np.inf
        k = r2 ** (-(s + 1) / 2) * mu
        v = r2 ** ((1 - s) / 2)
        v[~np.isfinite(v)] = 0.0
        v = np.where(np.isfinite(r2), v, 0.0) * mu
        for g in range(G):
            mask = (labs[g][sl][:, None] == labs[g][None, :]) & (labs[g + 1][sl][:, None] != labs[g + 1][None, :])
            T[g, sl] = np.einsum("ij,ijk->ik", np.where(mask, k, 0.0), D)
            np.add.at(vir[g], labs[g][sl], 0.5 * mu[sl] * np.where(mask, v, 0.0).sum(1))
    den, diag, virerr, mean = 0.0, [], 0.0, 0.0
    cellD = []
    for g in range(G):
        K = int(labs[g].max()) + 1
        m = np.bincount(labs[g], mu, K)
        order = np.argsort(labs[g], kind="stable")
        parts = np.split(order, np.cumsum(np.bincount(labs[g], minlength=K))[:-1])
        ell = np.array([diameter(X[p]) for p in parts])
        Dn = m / ell ** s
        cellD.append(Dn)
        den += (Dn ** 2 * m).sum()
        nrm = np.bincount(labs[g], mu * (T[g] ** 2).sum(1), K)
        diag.append(nrm / (Dn ** 2 * m))
        for q, p in enumerate(parts):
            xP = X[p[0]]
            lhs = (mu[p, None] * T[g][p] * (X[p] - xP)).sum()
            virerr = max(virerr, abs(lhs - vir[g][q]) / vir[g][q])
            mean = max(mean, np.linalg.norm((mu[p, None] * T[g][p]).sum(0)) / (Dn[q] * m[q]))
    off = 0.0
    for g in range(G):
        for h in range(g + 1, G):
            ip = np.bincount(labs[h], mu * (T[g] * T[h]).sum(1))
            off += np.abs(ip).sum()
    F = T.sum(0)
    ratio = (mu * (F ** 2).sum(1)).sum() / den
    diag = np.concatenate(diag)
    return virerr, mean, diag.min(), diag.max(), off / den, ratio


if __name__ == "__main__":
    print("%-24s %8s %8s %8s %8s %8s %8s" % ("case", "virial", "mean", "diagmin", "diagmax", "off", "ratio"))
    plan = [(1, 0.5, (8, 16, 24), 3), (2, 1.0, (9, 16, 25), 3), (3, 1.5, (8, 27), 3), (3, 1.0, (27,), 3),
            (3, 2.0, (27,), 3), (3, 2.5, (27,), 3), (3, 1.5, (64, 125), 2), (4, 2.5, (16, 81), 2)]
    worst = np.inf
    for d, s, ns, G in plan:
        for n in ns:
            for kind in ("grid", "random", "lopsided", "shell"):
                for A, sizes in ((1, "flat"), (3, "wild")):
                    out = study(d, s, n, G, kind, A, sizes, seed=1000 * d + n)
                    worst = min(worst, out[-1])
                    print("d=%d s=%.1f n=%-3d %-8s %s" % (d, s, n, kind, sizes) + " %8.1e %8.1e %8.3f %8.3f %8.4f %8.3f" % out,
                          flush=True)
    print("smallest ratio over all runs: %.3f" % worst)
