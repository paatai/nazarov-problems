# Curated by Paata Ivanisvili
"""Sanity checks for blind_reconstruction_A.md (they are not part of the proofs). N = 1, P = [0,1) with n cells, 3P = [-1,2).

A  weak-type quotient sup_l l|{M_{T,P}g > l}| / int_{3P}|g| for linear T without any kernel regularity (rough signs on both sides)
   and for the Hilbert kernel; the same quotient for the NON-linear operator of Section 4 (it must grow like log n)
B  the counting step: for each i at least half of the sets A not containing i are good, and one A serves 1/4 of the mass
C  the stopping time argument of Theorem 1 for nearly degenerate f (d = 2, 3, 4), tested with support functions; the union of the
   families of the components f_1, ..., f_d is tested on the same data and must fail
"""
import itertools
import numpy as np

rng = np.random.default_rng(7)


def hilbert(n):
    x = np.arange(n)[:, None]
    y = np.arange(-n, 2 * n)[None, :]
    d = (x - y).astype(float)
    d[d == 0] = np.inf
    return 1.0 / d


def haar_rough(n):
    """a(x) * (random Haar multiplier on a shifted lattice) * b(y), with a, b = random signs."""
    s = int(rng.integers(1, n))                      # base interval [-2n+s, 2n+s) contains [-n, 2n)
    K = np.zeros((n, 3 * n))
    x = np.arange(n) + 2 * n - s
    y = np.arange(-n, 2 * n) + 2 * n - s
    m = 4 * n
    while m >= 2:
        eps = rng.choice([-1.0, 1.0], size=4 * n // m)
        sx = np.where(x % m < m // 2, 1.0, -1.0)
        sy = np.where(y % m < m // 2, 1.0, -1.0)
        same = (x // m)[:, None] == (y // m)[None, :]
        K += same * (eps[x // m] * sx)[:, None] * sy[None, :] / m
        m //= 2
    return rng.choice([-1.0, 1.0], n)[:, None] * K * rng.choice([-1.0, 1.0], 3 * n)[None, :]


def T_and_M(K, g, a, m):
    """T(g 1_{3Q}) and M_{T,Q} g on Q = cells [a, a+m); K has rows 0..n-1 and columns -n..2n-1."""
    n = K.shape[0]
    c0 = a - m + n
    B = K[a:a + m, c0:c0 + 3 * m] * g[c0:c0 + 3 * m]
    C = np.concatenate([np.zeros((m, 1)), np.cumsum(B, axis=1)], axis=1)
    full = C[:, -1]
    M = np.zeros(m)
    r = np.arange(m)
    w = m
    while w >= 1:
        k = r // w
        v = np.abs(full - (C[r, (k + 2) * w + m] - C[r, (k - 1) * w + m]))
        M = np.maximum(M, np.repeat(v.reshape(-1, w).max(axis=1), w))
        w //= 2
    return full, M


def weak_quotient(M, g):
    s = np.sort(M)[::-1]
    return float((s * np.arange(1, len(s) + 1)).max() / np.abs(g).sum())


def part_A():
    print("A. weak-type quotients of M_{T,P} (maximum over 60 test functions g)")
    print("     n   Hilbert   rough Haar   non-linear T (g = 1 on P)")
    for L in range(5, 12):
        n = 2 ** L
        res = []
        for K in (hilbert(n), haar_rough(n)):
            best = 0.0
            for t in range(60):
                kind = t % 4
                if kind == 0:
                    g = rng.choice([-1.0, 1.0], 3 * n)
                elif kind == 1:
                    g = np.repeat(rng.choice([-1.0, 1.0], 3 * n // 4 + 1), 4)[:3 * n]
                elif kind == 2:
                    g = rng.standard_cauchy(3 * n)
                else:                                 # g aligned with a row of K
                    g = np.sign(K[int(rng.integers(n))]) * rng.random(3 * n) ** float(rng.integers(0, 6))
                best = max(best, weak_quotient(T_and_M(K, g, 0, n)[1], g))
            res.append(best)
        # non-linear T: T(1_{P\3W}) = sum over all dyadic Q, W < Q < P, of the averages
        M = np.zeros(n)
        for x in range(n):
            w = 1
            while w <= n:
                k = x // w
                lo, hi = max(0, (k - 1) * w), min(n, (k + 2) * w)
                q, s = w, 0.0
                while q <= n:
                    a = (x // q) * q
                    s += (q - max(0, min(hi, a + q) - max(lo, a))) / q
                    q *= 2
                M[x] = max(M[x], s)
                w *= 2
        res.append(weak_quotient(M, np.ones(n)))
        print(f"{n:6d}   {res[0]:7.3f}   {res[1]:10.3f}   {res[2]:10.3f}")


def part_B():
    worst_half, worst_quarter = 1.0, 1.0
    for _ in range(200):
        n = 256
        K = haar_rough(n)
        g = rng.standard_normal(3 * n)
        Ws, used, a = [], [], 0
        while True:                                   # intervals W_i with disjoint triples
            w = 2 ** int(rng.integers(0, 5))
            a = (max(a, w) + w - 1) // w * w
            if a + 2 * w > n:
                break
            Ws.append((a, w))
            a = a + 2 * w + int(rng.integers(0, 20))
        Ws = Ws[:8]
        k = len(Ws)
        lab = np.zeros(3 * n, int)
        for i, (a, w) in enumerate(Ws, 1):
            lab[a - w + n:a + 2 * w + n] = i
        pieces = np.array([K @ (g * (lab == i)) for i in range(k + 1)])
        ys, vals = [], []
        for i, (a, w) in enumerate(Ws, 1):
            v = np.abs(pieces.sum(0) - pieces[i])[a:a + w]
            ys.append(a + int(v.argmax()))
            vals.append(v.max())
        sets = np.array(list(itertools.product([0, 1], repeat=k + 1)))
        TgA = sets @ pieces
        good = np.array([(sets[:, i] == 0) & (np.abs(TgA[:, ys[i - 1]]) >= vals[i - 1] / 2 - 1e-12) for i in range(1, k + 1)])
        worst_half = min(worst_half, (good.sum(1) / 2 ** k).min())
        mass = np.array([w for _, w in Ws], float)
        worst_quarter = min(worst_quarter, (mass @ good).max() / mass.sum())
    print("B. minimal proportion of good A among the A not containing i:", round(worst_half, 3), " (proved: >= 0.5)")
    print("   minimal share of the mass served by the best A:           ", round(worst_quarter, 3), " (proved: >= 0.25)")


def position(f):
    """Approximate Auerbach basis of the body {average of phi f : |phi| <= 1}, f of shape (r, cells) and of full rank r."""
    d = f.shape[0]
    M = f @ f.T / f.shape[1]
    for _ in range(60):                               # Lewis position for L^1
        w, U = np.linalg.eigh(M)
        R = U @ np.diag(1 / np.sqrt(w)) @ U.T
        r = np.linalg.norm(R @ f, axis=0)
        M = (f / np.maximum(r, 1e-300)) @ f.T / f.shape[1]
    w, U = np.linalg.eigh(M)
    R = U @ np.diag(1 / np.sqrt(w)) @ U.T
    h = R @ f
    th = np.concatenate([np.eye(d), rng.standard_normal((d, 300))], axis=1)
    ext = (np.sign(th.T @ h) @ h.T / h.shape[1]).T     # extreme points of the body in the new coordinates
    idx = list(range(d))
    for _ in range(20):                               # maximize |det| by exchanging one vector at a time
        old = list(idx)
        for i in range(d):
            c = np.linalg.solve(ext[:, idx], ext)[i]
            idx[i] = int(np.abs(c).argmax())
        if old == idx:
            break
    return np.linalg.inv(R) @ ext[:, idx]


def family(K, f):
    """Stopping cubes of Section 3 with the smallest admissible Lambda_0 in each cube.
    Returns the list of cubes (a, m), max Lambda_0 and the coordinate functionals used (test directions)."""
    n = K.shape[0]
    out, lam_max, todo, dirs = [], 0.0, [(0, n)], []
    while todo:
        a, m = todo.pop()
        out.append((a, m))
        loc = f[:, a - m + n:a + 2 * m + n]
        if np.abs(loc).max() == 0:
            continue
        U, sv, _ = np.linalg.svd(loc, full_matrices=False)
        r = int((sv > 1e-9 * sv[0]).sum())            # V = span K has dimension r; r < d is the degenerate case
        V = U[:, :r]
        A = np.linalg.solve(position(V.T @ loc), V.T)  # rows = coordinate functionals with <|A_i f|>_{3Q} <= 1
        dirs.extend(A)
        F = np.zeros(m)
        for c in A @ f:
            t, M = T_and_M(K, c, a, m)
            F = np.maximum(F, np.maximum(np.abs(t), M))
        lam = np.sort(F)[::-1][m // 8]                # |{F > lam}| <= m/8 = 2^{-N-2}|Q|
        lam_max = max(lam_max, lam)
        E = F > lam

        def split(b, w):
            if E[b:b + w].sum() > w / 4:
                todo.append((a + b, w))
            elif w > 1:
                split(b, w // 2)
                split(b + w // 2, w // 2)
        if m > 1:
            split(0, m // 2)
            split(m // 2, m // 2)
    return out, lam_max, dirs


def test_quotient(K, f, fam, thetas):
    """max over x and theta of |theta.Tf(x)| / sum_{Q in fam, Q > x} <|theta.f|>_{3Q}."""
    n = K.shape[0]
    Tf = f @ K.T
    worst = 0.0
    for th in thetas:
        g = th @ f
        s = np.concatenate([[0.0], np.cumsum(np.abs(g))])
        den = np.zeros(n)
        for a, m in fam:
            den[a:a + m] += (s[a + 2 * m + n] - s[a - m + n]) / (3 * m)
        num = np.abs(th @ Tf)
        ok = num > 1e-7 * np.abs(g).max()
        if ok.any():
            worst = max(worst, float((num[ok] / np.maximum(den[ok], 1e-300)).max()))
    return worst


def part_C():
    """f_i = u + delta^i v_i (i >= 1), f_0 = u with spikes v_i: the bodies are thin around the diagonal. The construction of the proof is
    invariant under invertible linear maps of the values, so it is run on h = (u, v_1, ..., v_{d-1}); the families of the components are
    computed from f_0, ..., f_{d-1} themselves and tested on the same span."""
    print("C. Theorem 1: max over x and theta of |theta.Tf(x)| / sum_{Q > x} <|theta.f|>_{3Q}")
    print("     n  d  operator   cubes   max Lambda_0   family of the proof   union of the families of the components, delta = 1e-1, 1e-3, 1e-5")
    for L in (6, 8, 10, 11):
        n = 2 ** L
        for name, K in (("Hilbert", hilbert(n)), ("rough  ", haar_rough(n))):
            for d in (2, 3, 4):
                h = np.zeros((d, 3 * n))
                h[0] = 1 + 0.3 * rng.random(3 * n)
                for i in range(1, d):
                    h[i, n + rng.integers(0, n, 3)] = rng.choice([-1.0, 1.0], 3) * n
                fam, lam, dirs = family(K, h)
                pick = [dirs[i] for i in rng.choice(len(dirs), min(150, len(dirs)), replace=False)]
                thetas = list(np.eye(d)) + pick + [rng.standard_normal(d) for _ in range(50)]
                q1 = test_quotient(K, h, fam, thetas)
                q2 = []
                for delta in (1e-1, 1e-3, 1e-5):
                    naive = set()
                    for i in range(d):
                        fi = h[0] + (delta ** i * h[i] if i else 0)
                        naive |= set(family(K, fi[None, :])[0])
                    q2.append(test_quotient(K, h, sorted(naive), thetas))
                flag = "" if q1 <= d * lam * 1.05 else "  <-- VIOLATION of the bound d*Lambda_0"
                print(f"{n:6d}  {d}  {name}  {len(fam):5d}   {lam:12.2f}   {q1:19.2f}   " + "  ".join(f"{q:10.2f}" for q in q2) + flag)


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
