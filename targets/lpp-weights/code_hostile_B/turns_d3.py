"""Independent d=3 illustration of (M): minimal number of turns among maximal paths 0 -> x = (n/3,n/3,n/3),
and log2 of the number of maximal paths, for a law with a heavy lower tail and for fair Bernoulli weights.

heavy15: 1 w.p. 0.45, 0 w.p. 0.45, -K w.p. 0.10, P(K >= j) = j^{-1.5} (E w^- < inf, E (w^-)^2 = inf, E e^{t w^-} = inf).
Exact integer arithmetic, so ties are exact.  Usage: python3 turns_d3.py SEED
"""
import sys
import numpy as np

BIG = 10 ** 9


def sampler(law, rng):
    def f(size):
        if law == "bern":
            return rng.integers(0, 2, size).astype(np.int64)
        u = rng.random(size)
        v = 1.0 - rng.random(size)
        k = np.minimum(np.floor(v ** (-1.0 / 1.5)), 1e15).astype(np.int64)
        out = np.where(u < 0.45, 1, 0).astype(np.int64)
        return np.where(u >= 0.9, -k, out)
    return f


def dp(x, B, samp):
    X, Y, Z = x
    prevW = prevC = prevT = None
    for i in range(X + 1):
        W = np.empty((Y + 1, Z + 1, B), dtype=np.int64)
        C = np.empty((Y + 1, Z + 1, B))
        T = np.empty((Y + 1, Z + 1, 3, B), dtype=np.int64)
        for j in range(Y + 1):
            for k in range(Z + 1):
                w = samp(B)
                if i == 0 and j == 0 and k == 0:
                    W[0, 0] = w
                    C[0, 0] = 1.0
                    T[0, 0] = 0
                    continue
                preds = []
                if i > 0:
                    preds.append((0, prevW[j, k], prevC[j, k], prevT[j, k]))
                if j > 0:
                    preds.append((1, W[j - 1, k], C[j - 1, k], T[j - 1, k]))
                if k > 0:
                    preds.append((2, W[j, k - 1], C[j, k - 1], T[j, k - 1]))
                mx = preds[0][1]
                for p in preds[1:]:
                    mx = np.maximum(mx, p[1])
                W[j, k] = mx + w
                c = np.zeros(B)
                t = np.full((3, B), BIG, dtype=np.int64)
                for e, pw, pc, pt in preds:
                    ok = pw == mx
                    c += np.where(ok, pc, 0.0)
                    others = np.min(np.delete(pt, e, axis=0), axis=0) + 1
                    t[e] = np.where(ok, np.minimum(pt[e], others), BIG)
                C[j, k] = c
                T[j, k] = t
        prevW, prevC, prevT = W, C, T
    return prevT[Y, Z].min(axis=0), prevC[Y, Z]


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = np.random.default_rng(seed)
    print("d=3, x=(n/3,n/3,n/3); MT = min #turns over maximal paths, C = #maximal paths")
    for law in ("heavy15", "bern"):
        samp = sampler(law, rng)
        for n, B in ((30, 2000), (60, 2000), (90, 1000), (120, 600), (150, 400)):
            x = (n // 3, n // 3, n - 2 * (n // 3))
            mt, c = dp(x, B, samp)
            r = mt / n
            lc = np.log2(c) / n
            print(f"{law:8s} n={n:4d} B={B:5d}  MT/n: mean={r.mean():.4f} q01={np.quantile(r, 0.01):.4f} "
                  f"min={r.min():.4f} | log2C/n: mean={lc.mean():.4f} q01={np.quantile(lc, 0.01):.4f} "
                  f"min={lc.min():.4f} P(log2C<=0.02n)={np.mean(lc <= 0.02):.4f}")
            sys.stdout.flush()
    print("D3_DONE")


if __name__ == "__main__":
    main()
