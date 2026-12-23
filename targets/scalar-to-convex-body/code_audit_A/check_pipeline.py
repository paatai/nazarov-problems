# Curated by Paata Ivanisvili
# Hostile audit A of constructor_A.md (N032). Sections 6-8 run as an algorithm (N = 1, cells of a grid):
# Lewis position (Lemma G), exceptional set with |E| <= |P|/8, density stopping rule (Lemma D0), recursion (Lemma E).
# The inclusion (6.1)  T(f 1_{3P})(x) - sum_W 1_W(x) T(f 1_{3W})(x) in tau_P <<f>>_{3P}  is tested EXACTLY by a linear program (Minkowski gauge of <<f>>_{3P}),
# where tau_P is the smallest admissible threshold for |T(u 1_{3P})| and M_{T,P}u, u = A f.  Then max tau_P is printed as a function of d.
# Run: nice -n 10 python3 check_pipeline.py
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(5)


def lewis(u0, iters=500):
    """u = A u0 with mean |u| = n and mean |om.u| >= |om| (normalized counting measure)."""
    n = u0.shape[1]
    A = np.eye(n)
    for _ in range(iters):
        u = u0 @ A.T
        r = np.linalg.norm(u, axis=1)
        w = np.where(r > 0, 1.0 / np.where(r > 0, r, 1), 0) / len(u0)
        ev, U = np.linalg.eigh((u.T * w) @ u)
        A = (U * ev ** -0.5) @ U.T @ A
    return A


def gauge(F, v):
    """min t: v = mean(phi f), |phi| <= t  (F: cells x d)."""
    N, d = F.shape
    keep = np.abs(F).sum(axis=1) > 0
    F2 = F[keep]
    if np.abs(v).max() < 1e-12:
        return 0.0
    m = len(F2)
    c = np.zeros(m + 1); c[-1] = 1
    A = np.hstack([np.vstack([np.eye(m), -np.eye(m)]), -np.ones((2 * m, 1))])
    res = linprog(c, A_ub=A, b_ub=np.zeros(2 * m), A_eq=np.hstack([F2.T / N, np.zeros((d, 1))]), b_eq=v,
                  bounds=[(None, None)] * m + [(0, None)], method="highs")
    return res.fun if res.status == 0 else np.inf


def run(T, f, L):
    """T: full matrix on 3*2^L cells; Q0 = middle third. Returns (max tau, max gauge/tau, number of cubes, packing)."""
    n = 2 ** L
    out = [0.0, 0.0, 0]
    stack = [(n, n)]                    # (start, length) of P inside the grid [0,3n)
    level_measure = []
    while stack:
        s, l = stack.pop()
        lo, hi = s - l, s + 2 * l      # 3P is inside the grid because P is in D(Q0)
        F = f[lo:hi]
        out[2] += 1
        rank = np.linalg.matrix_rank(F, tol=1e-9)
        if rank == 0:
            continue
        Us = np.linalg.svd(F, full_matrices=False)[2][:rank]        # basis of a complement of the kernel
        u0 = F @ Us.T
        A = lewis(u0)
        u = u0 @ A.T
        assert abs(np.linalg.norm(u, axis=1).mean() - rank) < 1e-6 * rank
        TT = T[s:s + l, lo:hi]
        val = np.linalg.norm(TT @ u, axis=1)
        M = np.zeros(l)
        w = l
        while w >= 1:
            for a in range(0, l, w):
                uu = u.copy()
                uu[max(a - w + l, 0):a + 2 * w + l] = 0
                z = np.linalg.norm(TT[a:a + w] @ uu, axis=1).max()
                M[a:a + w] = np.maximum(M[a:a + w], z)
            w //= 2
        both = np.maximum(val, M)
        tau = np.sort(both)[::-1][l // 8]                 # {both > tau} has at most l/8 cells
        E = both > tau * (1 + 1e-12)
        ch = []
        st = [(0, l)]
        while st:
            a, w = st.pop()
            if E[a:a + w].sum() > w / 4:                   # 2^{-N-1} = 1/4
                assert w < l and not E[a:a + w].all()      # Lemma D0 (i), (iii)
                ch.append((a, w))
            elif w > 1:
                st += [(a, w // 2), (a + w // 2, w // 2)]
        assert sum(w for _, w in ch) <= l / 2
        cov = np.zeros(l, bool)
        R = TT @ F
        for a, w in ch:
            cov[a:a + w] = True
            G = F.copy()
            mask = np.ones(len(F), bool); mask[max(a - w + l, 0):a + 2 * w + l] = False
            R[a:a + w] = TT[a:a + w][:, mask] @ F[mask]
        assert not np.any(E & ~cov)                        # Lemma D0 (ii)
        pts = range(l) if l <= 16 else rng.choice(l, 16, replace=False)
        for x in pts:
            t = gauge(F, R[x])
            assert t <= tau * (1 + 1e-6) + 1e-9, (t, tau)
            if tau > 0:
                out[1] = max(out[1], t / tau)
        out[0] = max(out[0], tau)
        stack += [(s + a, w) for a, w in ch]
    return out


L = 6
n = 3 * 2 ** L
x = np.arange(n)
D = x[:, None] - x[None, :]
H = np.where(D != 0, 1.0 / np.where(D == 0, 1, D), 0.0) / np.pi
S = np.zeros((n, n))
for k in range(1, 8):
    w = 2 ** k
    for s in range(0, n - w + 1, w):
        i = np.arange(s, s + w)
        a = np.where(np.arange(w) < w // 2, 1.0, -1.0)
        S[np.ix_(i, i)] += rng.choice([-1, 1]) * np.outer(a, np.roll(a, w // 4 if w >= 4 else 0)) / w
print("operator, d: max tau_P over the recursion (constant in (7.3)), max gauge/tau (must be <= 1), number of cubes")
for name, T in (("Hilbert", H), ("random shift", S)):
    for d in (1, 2, 3, 5, 8):
        res = [0, 0, 0]
        for trial in range(3):
            f = np.zeros((n, d))
            q = slice(2 ** L, 2 ** (L + 1))
            if trial == 0:
                f[q] = rng.normal(size=(2 ** L, d)) * np.exp(2 * rng.normal(size=(2 ** L, 1)))
            elif trial == 1:                         # coordinates at separated scales
                for j in range(d):
                    f[q, j] = np.where((np.arange(2 ** L) // max(1, 2 ** (L - 1 - j % L))) % 2 == 0, 1.0, -1.0) * (1 + j // L)
                f[q] += 1e-3 * rng.normal(size=(2 ** L, d))
            else:                                    # degenerate: rank < d on many cubes
                f[q] = (rng.random((2 ** L, 1)) < 0.2) * rng.normal(size=(2 ** L, d))
            r = run(T, f, L)
            res = [max(a, b) for a, b in zip(res, r)]
        print(f"  {name:13s} d={d}: tau={res[0]:.3f}  gauge/tau={res[1]:.4f}  cubes={res[2]}")
print("all assertions passed: Lemma D0 (i)-(iii), Lemma G normalization, inclusion (6.1)")
