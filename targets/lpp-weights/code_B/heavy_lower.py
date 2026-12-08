"""Numerics (evidence only) for constructor_B.md, d = 2, laws with a heavy lower tail.

Laws (integer valued, so ties are exact):
  heavy15 : 1 w.p. 0.45, 0 w.p. 0.45, -k w.p. 0.10 with P(k >= j) = j^{-1.5}  (E w^- < inf, E (w^-)^2 = inf)
  heavy11 : same with P(k >= j) = j^{-1.1}                                       (E w^- < inf, barely)
  bern    : fair {0,1} (reference, light tails)
Tasks:
  turns  : x = (n/2, n/2); for B environments compute MT = min number of turns over all maximal paths and
           C = number of maximal paths (exact DP); report mean, 1% quantile and min of MT/n and log2(C)/n.
  lpath  : P(the L-shaped path (0,0)->(a,0)->(a,a) is a maximal path from (0,0) to (a,a)), Monte Carlo.
  family : P(Y <= (Ew + tau)(L-1)) for one zigzag family of a chord of length L (Lemma 4.1(a)), tau = Delta/24.
Usage: python3 heavy_lower.py turns|lpath|family [seed]
"""
import sys
import numpy as np

LAWS = ("heavy15", "heavy11", "bern")


def sampler(law, rng):
    def f(size):
        if law == "bern":
            return rng.integers(0, 2, size).astype(np.int64)
        alpha = 1.5 if law == "heavy15" else 1.1
        u = rng.random(size)
        v = 1.0 - rng.random(size)  # in (0,1]
        k = np.floor(v ** (-1.0 / alpha))
        k = np.minimum(k, 1e15).astype(np.int64)
        out = np.where(u < 0.45, 1, 0).astype(np.int64)
        return np.where(u >= 0.9, -k, out)
    return f


def dp_turns(n, B, samp):
    a = n // 2
    b = n - a
    big = 10 ** 9
    G = [[None] * (b + 1) for _ in range(a + 1)]
    C = [[None] * (b + 1) for _ in range(a + 1)]
    T0 = [[None] * (b + 1) for _ in range(a + 1)]  # min turns, arrived via e1
    T1 = [[None] * (b + 1) for _ in range(a + 1)]  # min turns, arrived via e2
    for i in range(a + 1):
        for j in range(b + 1):
            w = samp(B)
            if i == 0 and j == 0:
                G[i][j] = w
                C[i][j] = np.ones(B)
                T0[i][j] = np.zeros(B, dtype=np.int64)
                T1[i][j] = np.zeros(B, dtype=np.int64)
                continue
            if i == 0:
                g2 = G[i][j - 1]
                G[i][j] = w + g2
                C[i][j] = C[i][j - 1]
                T1[i][j] = np.minimum(T1[i][j - 1], T0[i][j - 1] + 1)
                T0[i][j] = np.full(B, big, dtype=np.int64)
                continue
            if j == 0:
                g1 = G[i - 1][j]
                G[i][j] = w + g1
                C[i][j] = C[i - 1][j]
                T0[i][j] = np.minimum(T0[i - 1][j], T1[i - 1][j] + 1)
                T1[i][j] = np.full(B, big, dtype=np.int64)
                continue
            g1 = G[i - 1][j]
            g2 = G[i][j - 1]
            mx = np.maximum(g1, g2)
            o1 = g1 == mx
            o2 = g2 == mx
            G[i][j] = w + mx
            C[i][j] = np.where(o1, C[i - 1][j], 0.0) + np.where(o2, C[i][j - 1], 0.0)
            T0[i][j] = np.where(o1, np.minimum(T0[i - 1][j], T1[i - 1][j] + 1), big)
            T1[i][j] = np.where(o2, np.minimum(T1[i][j - 1], T0[i][j - 1] + 1), big)
        if i >= 1:  # free memory of row i-1
            G[i - 1] = C[i - 1] = T0[i - 1] = T1[i - 1] = None
    mt = np.minimum(T0[a][b], T1[a][b])
    return mt, C[a][b]


def task_turns(seed):
    rng = np.random.default_rng(seed)
    print("task turns: d=2, x=(n/2,n/2); MT = min #turns over maximal paths, C = #maximal paths")
    for law in LAWS:
        samp = sampler(law, rng)
        for n, B in ((50, 2000), (100, 2000), (200, 1000), (400, 500)):
            mt, c = dp_turns(n, B, samp)
            r = mt / n
            lc = np.log2(c) / n
            print(f"{law:8s} n={n:4d} B={B:5d}  MT/n: mean={r.mean():.4f} q01={np.quantile(r, 0.01):.4f} "
                  f"min={r.min():.4f} | log2C/n: mean={lc.mean():.4f} q01={np.quantile(lc, 0.01):.4f} "
                  f"P(log2C<=0.02n)={np.mean(lc <= 0.02):.4f}")
            sys.stdout.flush()


def task_lpath(seed):
    rng = np.random.default_rng(seed)
    print("task lpath: P(L-shaped path (0,0)->(a,0)->(a,a) is maximal among paths (0,0)->(a,a))")
    for law in LAWS:
        samp = sampler(law, rng)
        for a in (2, 4, 6, 8, 10, 12, 14, 16):
            B = 400000
            hits = 0
            done = 0
            while done < B:
                bs = min(100000, B - done)
                w = samp(bs * (a + 1) * (a + 1)).reshape(a + 1, a + 1, bs)
                G = np.empty_like(w)
                G[0, 0] = w[0, 0]
                for i in range(1, a + 1):
                    G[i, 0] = G[i - 1, 0] + w[i, 0]
                    G[0, i] = G[0, i - 1] + w[0, i]
                for i in range(1, a + 1):
                    for j in range(1, a + 1):
                        G[i, j] = w[i, j] + np.maximum(G[i - 1, j], G[i, j - 1])
                WL = w[:, 0].sum(axis=0) + w[a, 1:].sum(axis=0)
                hits += int(np.sum(WL == G[a, a]))
                done += bs
            p = hits / B
            print(f"{law:8s} a={a:3d} samples={B}  P(L-path maximal)={p:.6f}  -ln(p)/a="
                  f"{(-np.log(p) / a if p > 0 else float('inf')):.4f}")
            sys.stdout.flush()


def task_family(seed):
    rng = np.random.default_rng(seed)
    print("task family: eta(L) = P(Y <= (Ew+tau)(L-1)), Y = sum of L/2 copies of w + (L/2-1) copies of max(w,w')")
    from scipy.special import zeta
    for law in LAWS:
        samp = sampler(law, rng)
        if law == "bern":
            Ew, Emax = 0.5, 0.75
        else:
            # exact: E k = zeta(alpha), E min(k,k') = zeta(2 alpha); E max(w,w') = 1-0.55^2 - 0.01 zeta(2 alpha)
            alpha = 1.5 if law == "heavy15" else 1.1
            Ew = 0.45 - 0.1 * zeta(alpha)
            Emax = (1 - 0.55 ** 2) - 0.01 * zeta(2 * alpha)
        Delta = Emax - Ew
        tau = Delta / 24
        print(f"{law:8s} Ew={Ew:.5f} Delta={Delta:.5f} tau={tau:.5f} (exact series values)")
        for L in (8, 16, 32, 64, 128, 256, 512):
            B = 40000
            fixed = samp(B * (L // 2)).reshape(L // 2, B).sum(axis=0)
            m1 = samp(B * (L // 2 - 1)).reshape(L // 2 - 1, B)
            m2 = samp(B * (L // 2 - 1)).reshape(L // 2 - 1, B)
            Y = fixed + np.maximum(m1, m2).sum(axis=0)
            thr = (Ew + tau) * (L - 1)
            print(f"   L={L:4d}  eta(L)~{np.mean(Y <= thr):.5f}   (B={B})")
            sys.stdout.flush()


if __name__ == "__main__":
    task = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 12345
    {"turns": task_turns, "lpath": task_lpath, "family": task_family}[task](seed)
