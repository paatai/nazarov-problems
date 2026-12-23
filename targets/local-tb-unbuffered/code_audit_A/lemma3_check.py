"""Curated by Paata Ivanisvili

Independent numerical test of Lemma 3 of constructor_A2.md (cut-off adapted to two functions), d = 2.
Grid of n x n cells on R=[0,1)^2, embedded in 3R.  F = f^p 1_{3R} + g^q 1_R is piecewise constant on the cells.
We carry out the construction of the proof literally:
  bad dyadic cubes  int_{3P} F >= L l(P);  greedy choice P_i with disjoint 3P_i;  E = union of 9P_i;
  u(x) = min length of gamma outside E, from x to R^c  (Dijkstra on the 8-neighbour grid graph, weight 0 inside one 9P_i);
  eta = min(1, u/theta).
Then we evaluate  J(eta) = sum_{x in 3R, y in R} f(x) g(y) |eta(x)-eta(y)| |x-y|^{-2} dx dy  by FFT-free direct sums over
dyadic distance shells (cells at distance >= 1 cell; the self-cell contribution is estimated with the Lipschitz bound).
For comparison: the plain Lipschitz cut-off eta0 = min(1, dist(x,R^c)/theta).
Nothing here is a proof; it is a sanity check of the constants and of the mechanism.
"""
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

def normalize(f, g, p, q, h):
    f = f / ((np.sum(f ** p) * h * h / 9.0) ** (1 / p))
    g = g / ((np.sum(g ** q) * h * h) ** (1 / q)) if g.sum() > 0 else g
    return f, g

def box_sum(F, h):
    S = np.zeros((F.shape[0] + 1, F.shape[1] + 1))
    S[1:, 1:] = np.cumsum(np.cumsum(F, 0), 1) * h * h
    return S

def rect(S, i0, i1, j0, j1):
    N = S.shape[0] - 1
    i0, i1, j0, j1 = [int(min(max(v, 0), N)) for v in (i0, i1, j0, j1)]
    return S[i1, j1] - S[i0, j1] - S[i1, j0] + S[i0, j0]

def construction(F, n, L):
    """F on 3n x 3n grid for 3R, R = cells [n,2n)."""
    N, h = 3 * n, 1.0 / n
    S = box_sum(F, h)
    chosen = []
    k, side = 0, n
    while side >= 1:
        ell = side * h
        for a in range(0, N, side):
            for b in range(0, N, side):
                if rect(S, a - side, a + 2 * side, b - side, b + 2 * side) >= L * ell:
                    box = (a - side, a + 2 * side, b - side, b + 2 * side)
                    if all(box[1] <= c[0] or c[1] <= box[0] or box[3] <= c[2] or c[3] <= box[2] for c, _, _ in chosen):
                        chosen.append((box, (a, b, side), ell))
        side //= 2
    ids = -np.ones((N, N), int)
    rects = []
    for m, (_, (a, b, side), ell) in enumerate(chosen):
        rects.append((max(a - 4 * side, 0), min(a + 5 * side, N), max(b - 4 * side, 0), min(b + 5 * side, N)))
    theta = max(sum(9 * np.sqrt(2) * ell for *_, ell in chosen), 0.05)
    return rects, theta, chosen

def dist_u(n, rects):
    """u = distance to R^c with zero cost inside every rectangle of rects (graph approximation)."""
    N, h = 3 * n, 1.0 / n
    inE = np.zeros((N, N), bool)
    for (a, b, c, d) in rects:
        inE[a:b, c:d] = True
    idx = np.arange(N * N).reshape(N, N)
    rows, cols, w = [], [], []
    for di, dj in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        A = idx[max(0, -di):N - max(0, di), max(0, -dj):N - max(0, dj)]
        B = idx[max(0, di):N - max(0, -di), max(0, dj):N - max(0, -dj)]
        eA, eB = inE.ravel()[A.ravel()], inE.ravel()[B.ravel()]
        ww = np.hypot(di, dj) * h * (1 - 0.5 * eA - 0.5 * eB)
        ww = np.maximum(ww, 1e-12)
        rows.append(A.ravel()); cols.append(B.ravel()); w.append(ww)
    G = coo_matrix((np.concatenate(w), (np.concatenate(rows), np.concatenate(cols))), shape=(N * N, N * N)).tocsr()
    out = np.ones((N, N), bool); out[n:2 * n, n:2 * n] = False
    src = idx[out]
    # only the layer next to R matters
    layer = np.zeros((N, N), bool); layer[n - 1:2 * n + 1, n - 1:2 * n + 1] = True; layer[n:2 * n, n:2 * n] = False
    dd = dijkstra(G, directed=False, indices=idx[layer], min_only=True)
    u = dd.reshape(N, N); u[out] = 0.0
    return u

def energy(f, g, eta, n, lip):
    N, h = 3 * n, 1.0 / n
    tot = 0.0
    R = slice(n, 2 * n)
    gy = np.zeros((N, N)); gy[R, R] = g[R, R]
    m = n                                    # |x-y|_infty <= 1
    for di in range(-m, m + 1):
        for dj in range(-m, m + 1):
            if di == 0 and dj == 0:
                continue
            a0, a1 = max(0, -di), N - max(0, di)
            b0, b1 = max(0, -dj), N - max(0, dj)
            X = (slice(a0, a1), slice(b0, b1)); Y = (slice(a0 + di, a1 + di), slice(b0 + dj, b1 + dj))
            tot += np.sum(f[X] * gy[Y] * np.abs(eta[X] - eta[Y])) / (di * di + dj * dj)
    tot *= h * h                              # h^4 / h^2
    self_cell = np.sum(f * gy) * h ** 3 * 3.0 * lip   # int_cell int_cell |x-y|^{-1} ~ 3 h^3, times Lipschitz constant
    return tot, self_cell

def examples(n, p, q, rng):
    N = 3 * n
    X, Y = np.meshgrid((np.arange(N) + .5) / n - 1, (np.arange(N) + .5) / n - 1, indexing="ij")
    out = {}
    tube = (np.abs(Y - .5) < 1.0 / n) & (X < .5)
    F = 1e-6 + tube * 1.0
    out["one tube from R^c to the centre"] = F
    F = 1e-6 + 0 * X
    for z in np.linspace(.1, .9, 8):
        F = F + (np.abs(Y - z) < .6 / n) * 1.0
    out["8 parallel tubes across R"] = F
    pts = rng.random((6, 2))
    F = 1e-3 + 0 * X
    for a, b in pts:
        F = F + 1 / (np.hypot(X - a, Y - b) + .5 / n) ** 1.9
    out["6 point singularities |x|^-1.9"] = F
    F = np.ones((N, N))
    size = N
    for lev in range(6):                       # random multiplicative cascade, very uneven
        k = 2 ** (lev + 1) * 3
        if N % k: break
        w = rng.choice([.1, .3, 1., 3.4], size=(k, k))
        F = F * np.kron(w, np.ones((N // k, N // k)))
    out["multiplicative cascade"] = F
    return out

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    rng = np.random.default_rng(7)
    for (p, q) in [(1.5, 1.5), (1.15, 1.15), (1.05, 1.05)]:
        print(f"p={p}, q={q}, 1/p+1/q={1/p+1/q:.3f}  (Part 1 needs <= 1.5, Part 2 allows < 2), n={n}")
        for name, F in examples(n, p, q, rng).items():
            f = F ** (1 / p); g = F ** (1 / q)
            f, g = normalize(f, np.where((np.indices(F.shape)[0] // n == 1) & (np.indices(F.shape)[1] // n == 1), g, 0), p, q, 1 / n)
            FF = f ** p + g ** q
            L = 200.0
            rects, theta, ch = construction(FF, n, L)
            theta = min(theta, .12)
            u = dist_u(n, rects)
            eta = np.minimum(1, u / theta)
            u0 = dist_u(n, [])
            eta0 = np.minimum(1, u0 / theta)
            e, s = energy(f, g, eta, n, 1 / theta)
            e0, s0 = energy(f, g, eta0, n, 1 / theta)
            R = eta[n:2 * n, n:2 * n]
            print(f"   {name:34s} bad cubes chosen {len(ch):3d}  |eta!=1|={np.mean(R < 1 - 1e-9):.2f}"
                  f"  J(adapted)={e:9.3f}  J(plain Lipschitz)={e0:9.3f}")
