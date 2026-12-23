"""Curated by Paata Ivanisvili

Sanity check for Theorem F of constructor_B.md, n = 3 (and n = 2): on a coset
a + A_0 Z^n of a lattice of almost periods the halo {k : {k.theta} < F(k/N)} is a
superlevel set of a Lipschitz function.  We
 (1) build S_a from the definition and from the formula u + m.delta < F(...),
     and count the disagreements (should be 0);
 (2) count the nodes of the tree of S_a with few children;
 (3) compute T = sum of the weights w(m) and T / ln^n(lambda).
No proof depends on this script.
"""
import sys
import numpy as np

sys.stdout.reconfigure(line_buffering=True)
rng = np.random.default_rng(3)


def profile(n):
    K = 5
    om = rng.normal(size=(K, n))
    om /= np.linalg.norm(om, axis=1)[:, None]
    ph = rng.uniform(0, 2 * np.pi, K)

    def F(X):
        r = np.sqrt((X ** 2).sum(axis=-1))
        s = 0.0
        for j in range(K):
            s = s + 2.0 ** (-j) * np.cos(2 * np.pi * 2.0 ** j * (X @ om[j]) / 2 + ph[j])
        return np.clip((0.55 + 0.2 * s) * np.clip(1.3 - r, 0, 1) * 1.2, 0, 1)

    return F


def almost_periods(theta, L, K):
    n = len(theta)
    g = np.stack(np.meshgrid(*[np.arange(K)] * n, indexing="ij"), axis=-1).reshape(-1, n)
    W, dl = [], []
    for i in range(n):
        base = np.zeros(n, dtype=np.int64)
        base[i] = int(L)
        t = (g + base) @ theta
        d = t - np.round(t)
        j = int(np.abs(d).argmin())
        W.append(g[j] + base)
        dl.append(d[j])
    return np.array(W).T, np.array(dl)


def run(n, N, L, K, shifts=3):
    theta = np.sqrt(np.array([2.0, 3.0, 5.0])[:n]) % 1
    F = profile(n)
    A0, dl = almost_periods(theta, L, K)
    lam = N / L
    M = int(np.ceil(1.6 * lam))
    ax = np.arange(-M, M + 1)
    pts = rng.uniform(-1.3, 1.3, (200000, n))
    mx = F(pts).max()
    done = 0
    while done < shifts:
        a = rng.integers(0, K, n)
        u = (a @ theta) % 1
        if not mx / 4 <= u <= mx / 2:
            continue
        done += 1
        rest = np.stack(np.meshgrid(*[ax] * (n - 1), indexing="ij"), axis=-1).reshape(-1, n - 1)
        bad = tot = 0
        T = 0.0
        few = [0] * n
        nodes = [0] * n
        r1 = 0
        for m1 in ax:
            m = np.column_stack([np.full(len(rest), m1), rest])
            k = a + m @ A0.T
            f = F(k / N)
            inA = (k @ theta) % 1.0 < f
            inB = u + m @ dl < f
            bad += int((inA != inB).sum())
            S = inA.reshape([len(ax)] * (n - 1))
            c = int(S.sum())
            if c == 0:
                continue
            tot += c
            r1 += 1
            if n == 2:
                ch = c
                T += (1 / r1) * (1 / np.arange(1, ch + 1)).sum()
                nodes[1] += 1
                few[1] += ch < np.sqrt(lam)
            else:
                rows = S.sum(axis=1)
                rows = rows[rows > 0]
                nodes[1] += 1
                few[1] += len(rows) < np.sqrt(lam)
                nodes[2] += len(rows)
                few[2] += int((rows < np.sqrt(lam)).sum())
                h = np.cumsum(1 / np.arange(1, rows.max() + 1))
                T += (1 / r1) * (h[rows - 1] / np.arange(1, len(rows) + 1)).sum()
        print(f"  n={n} N={N} lam={lam:.0f} |delta|={np.abs(dl).max():.1e} u={u:.3f}: |S_a|={tot} "
              f"disagreements={bad} root children={r1} few/nodes={[(few[i], nodes[i]) for i in range(1, n)]} "
              f"T/ln^n(lam)={T / np.log(lam) ** n:.3f}")


run(2, 10 ** 5, 1000, 200)
run(2, 10 ** 6, 2500, 400)
run(3, 2 * 10 ** 4, 1000, 60)
run(3, 6 * 10 ** 4, 1200, 80, shifts=2)
