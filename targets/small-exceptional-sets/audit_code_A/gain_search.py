# Curated by Paata Ivanisvili
# Search for sums with a large gain on a small exceptional set (evidence only, not part of any proof).
# Class: P(t) = sum_c e^{i w_c t} p_c(t), deg p_c < n_c, sum n_c = n  (limits of n-term sums; n_c = 1: single frequencies).
# For fixed frequencies: alternate (1) G fixed -> P = maximizer of ||P||_{L2(G)}/||P||_{L2(I\G)} (QR + SVD),
# (2) P fixed -> G = set of the measure x where |P| is largest.  The quotient never decreases.
# Printed: log of the quotient of the maxima on I and on I\G, divided by n-1, against L(x) = log((1+sqrt x)/(1-sqrt x)).
import numpy as np, sys, time
rng = np.random.default_rng(20261229)

def basis(t, w, nc):
    cols = []
    for wc, m in zip(w, nc):
        e = np.exp(1j * wc * (t - .5))
        L0, L1 = np.ones_like(t), 2 * t - 1
        for k in range(m):
            cols.append(e * L0 * np.sqrt(2 * k + 1))
            L0, L1 = L1, ((2 * k + 3) * (2 * t - 1) * L1 - (k + 1) * L0) / (k + 2)
    return np.array(cols).T

def alternate(V, x, G, it=15):
    N = V.shape[0]; m = int(round(x * N)); best = -1; last = -1
    for _ in range(it):
        A = V[~G]; Q, R = np.linalg.qr(A)
        d = np.abs(np.diag(R))
        if d.min() < 1e-13 * d.max(): return best, G, None
        B = np.linalg.solve(R.T, V[G].T).T
        U, s, Wh = np.linalg.svd(B, full_matrices=False)
        c = np.linalg.solve(R, Wh[0].conj())
        P = np.abs(V @ c)
        g = np.log(P.max() / P[~G].max())
        idx = np.argpartition(-P, m)[:m]
        G2 = np.zeros(N, bool); G2[idx] = True
        best = max(best, g)
        if (G2 == G).all() or abs(s[0] - last) < 1e-6 * s[0]: break
        G, last = G2, s[0]
    return best, G, P

def start_sets(t, x, kind):
    N = len(t); m = int(round(x * N)); G = np.zeros(N, bool)
    if kind == 'end': G[-m:] = True
    elif kind == 'mid': a = (N - m) // 2; G[a:a + m] = True
    elif kind == 'random': G[rng.permutation(N)[:m]] = True
    elif kind == 'blocks':
        L = max(1, int(N * x / rng.integers(2, 60)))
        while G.sum() < m: a = rng.integers(0, N - L); G[a:a + L] = True
        on = np.flatnonzero(G); G[on[m:]] = False
    elif kind == 'multiscale':        # density x at all scales around a point near the end
        r = np.abs(t - rng.uniform(0, 1)) + 1e-9; ph = (np.log(r) * rng.uniform(1, 6)) % 1
        G[np.argsort(ph)[:m]] = True
    return G

def best_gain(w, nc, x, tries=1, spp=3):
    spread = max(w) - min(w) + 4 * max(nc)
    N = int(min(6000, max(1200, spp * spread / (2 * np.pi) * 2)))
    t = (np.arange(N) + .5) / N
    V = basis(t, w, nc); b = (-1, None)
    for kind in ['end', 'mid'] + ['random', 'blocks', 'multiscale'] * tries:
        g, G, P = alternate(V, x, start_sets(t, x, kind))
        if g > b[0]: b = (g, kind)
    return b

def families(n):
    yield 'one cluster', [0.], [n]
    yield 'arith. progr. step 40', list(40. * np.arange(n)), [1] * n
    yield 'arith. progr. step 7', list(7. * np.arange(n)), [1] * n
    yield 'squares * 6', list(6. * np.arange(n) ** 2), [1] * n
    yield 'lacunary ratio 1.6', list(8. * 1.6 ** np.arange(min(n, 16))) + list(-8. * 1.6 ** np.arange(max(0, n - 16))), [1] * n
    for m in (2, 3, 4, 6):
        if n % m == 0:
            for D in (30., 120., 600.):
                yield f'{m} clusters step {D:g}', list(D * np.arange(m)), [n // m] * m
            yield f'{m} clusters ratio 4', [0.] + list(40. * 4. ** np.arange(m - 1)), [n // m] * m
    yield 'main cluster + outliers', [0.] + list(30. * 2. ** np.arange(n // 3)), [n - n // 3] + [1] * (n // 3)
    q = int(np.log2(n))
    cube = np.array([0.])
    for lam in 25. * 5. ** np.arange(q): cube = np.concatenate([cube, cube + lam])
    if len(cube) == n: yield 'cube (sums of subsets, ratio 5)', list(cube), [1] * n
    yield 'random log-uniform', list(np.exp(rng.uniform(np.log(5), np.log(1500), n)) * rng.choice([-1, 1], n)), [1] * n
    yield 'random uniform 0..500', list(rng.uniform(0, 500, n)), [1] * n

if __name__ == '__main__':
    print("Curated by Paata Ivanisvili")
    for x, ns in ((0.1, (8, 16, 24)), (0.03, (8, 16, 24, 32))):
        Lx = np.log((1 + np.sqrt(x)) / (1 - np.sqrt(x)))
        for n in ns:
            t0 = time.time(); rows = []
            for name, w, nc in families(n):
                g, kind = best_gain(w, nc, x)
                rows.append((g / (n - 1), name, kind))
            rows.sort(reverse=True)
            print(f"x={x} n={n} L(x)={Lx:.3f} [{time.time()-t0:.0f}s]  best: " + "; ".join(f"{a:.3f} {b} ({c})" for a, b, c in rows[:5]) +
                  "  ...  worst: " + f"{rows[-1][0]:.3f} {rows[-1][1]}", flush=True)
