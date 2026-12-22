# Curated by Paata Ivanisvili
"""Numerical sanity checks for blind reconstruction A (evidence only, never used in the proofs).

Finite branching structures with G generations; the cells of the last generation are points.  For a cell P that is
not a leaf, T_P(x) = int_{P minus the child containing x} K(x-y) dmu(y), K(z) = z/|z|^{s+1}, and F = sum_P T_P.
Checked quantities
  c1       largest c_1 for which (B1) holds in this structure; (B2) (diam of a child <= half the gap) is asserted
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
            w = np.minimum(w / w.sum(), A / n)     # renormalized below; the balance constant is then at most 6.3
            w = w / w.sum()
            if sizes == "flat":
                r = np.full(n, sep / 4.0)           # 4, not 3: a cell sticks out of its nominal size a little
            else:                                   # wildly varying child sizes, hence varying densities
                r = sep / 4.0 * 10.0 ** (-2.0 * rng.random(n))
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
    """Leaves of a generation-g cell are contiguous (blocks of n^{G-g} points), so T_P is computed block by block."""
    rng = np.random.default_rng(seed)
    X, mu, labs = build(d, n, G, rng, kind, A, sizes)
    N = len(X)
    T = np.zeros((G, N, d))
    den, diag, virerr, mean, c1 = 0.0, [], 0.0, 0.0, np.inf
    size, gap = [[] for _ in range(G)], [[] for _ in range(G)]
    for g in range(G):
        B = n ** (G - g)                            # points per cell
        b = B // n                                  # points per child
        for q in range(N // B):
            Y, w = X[q * B:(q + 1) * B], mu[q * B:(q + 1) * B]
            TP = np.zeros((B, d))
            ell2, sep2, vir = 0.0, np.inf, 0.0
            for i in range(n):                      # rows: one child at a time, in chunks
                for lo in range(i * b, (i + 1) * b, max(1, int(6.0e6 // (B * d)))):
                    hi = min(lo + max(1, int(6.0e6 // (B * d))), (i + 1) * b)
                    D = Y[lo:hi, None, :] - Y[None, :, :]
                    r2 = (D ** 2).sum(-1)
                    ell2 = max(ell2, r2.max())
                    r2[:, i * b:(i + 1) * b] = np.inf
                    k = r2 ** (-(s + 1) / 2) * w
                    TP[lo:hi] = np.einsum("ij,ijk->ik", k, D)
                    sep2 = min(sep2, r2.min())
                    v = np.multiply(k, r2, out=np.zeros_like(k), where=np.isfinite(r2))
                    vir += 0.5 * (w[lo:hi] * v.sum(1)).sum()
            T[g, q * B:(q + 1) * B] = TP
            m = w.sum()
            DP = m / ell2 ** (s / 2)
            c1 = min(c1, (sep2 / ell2) ** 0.5 * n ** (1.0 / d))
            size[g].append(ell2 ** 0.5)
            gap[g].append(sep2 ** 0.5)
            den += DP ** 2 * m
            diag.append((w * (TP ** 2).sum(1)).sum() / (DP ** 2 * m))
            virerr = max(virerr, abs((w[:, None] * TP * (Y - Y[0])).sum() - vir) / vir)
            mean = max(mean, np.linalg.norm((w[:, None] * TP).sum(0)) / (DP * m))
    for g in range(1, G):                           # (B2): diam(child) <= half the gap inside the parent
        assert np.all(np.array(size[g]) <= 0.5 * np.repeat(gap[g - 1], n) * (1 + 1e-9))
    off = 0.0
    for g in range(G):
        for h in range(g + 1, G):
            off += np.abs(np.bincount(labs[h], mu * (T[g] * T[h]).sum(1))).sum()
    F = T.sum(0)
    ratio = (mu * (F ** 2).sum(1)).sum() / den
    return c1, virerr, mean, min(diag), max(diag), off / den, ratio


if __name__ == "__main__":
    print("%-32s %5s %8s %8s %8s %8s %8s %8s"
          % ("case", "c1", "virial", "mean", "diagmin", "diagmax", "off", "ratio"), flush=True)
    both = ((1, "flat"), (3, "wild"))
    plan = [(1, 0.5, (8, 16), 3, both), (2, 1.0, (9, 16), 3, both), (3, 1.5, (8,), 4, both), (3, 1.5, (27,), 3, both),
            (3, 1.5, (27, 64, 125), 2, both), (3, 1.0, (64,), 2, both), (3, 2.0, (64,), 2, both), (3, 2.5, (64,), 2, both),
            (4, 1.5, (81,), 2, both), (4, 2.5, (16, 81), 2, both)]
    worst = np.inf
    for d, s, ns, G, settings in plan:
        for n in ns:
            for kind in ("grid", "random", "lopsided", "shell"):
                for A, sizes in settings:
                    out = study(d, s, n, G, kind, A, sizes, seed=1000 * d + n)
                    worst = min(worst, out[-1])
                    print("d=%d s=%.1f n=%-3d G=%d %-8s %s" % (d, s, n, G, kind, sizes)
                          + " %5.2f %8.1e %8.1e %8.3f %8.3f %8.4f %8.3f" % out, flush=True)
    print("smallest ratio over all runs: %.3f" % worst)
