# Curated by Paata Ivanisvili
# Paper audit 2 of paper/projection-body-fixed-points-3d: numerical tests (evidence only, no part of a proof).
#   python3 checks.py            (numpy only; about one minute)
# 1 Lemma 3.2, both parts, by enumeration of all admissible combinatorial cases.
# 2 Theorem 3 and formula (5.3) for random point sets, among them near-pencils and sets with many collinear points.
# 3 Lemma 2.2 with the measure of an oblique prism; the constants D = 6|Pi K| = 6c|K| and c = 8|K|.
# 4 Remark 5.2 for random zonotopes.
# 5 Proposition 4: normal form of random solutions Pi K = TK (oblique prisms over regular polygons).
# 6 the optional remark (optional.diff): weights for which X is uniform, and log(number of lines) >= H(XY) > log n.
import itertools, math
import numpy as np
rng = np.random.default_rng(1)
def H(p): p = np.array([x for x in p if x > 0]); return float(-(p * np.log(p)).sum())

def part1():
    # a point: (type, charged line through it or None); lines through the points: 'incident' tells for an atom and a charged line whether they meet.
    # e(x,y): table of Lemma 3.1.  Lines are labelled; the atom positions are given by the set of labelled lines that contain them.
    labels = ['a', 'b', 'c']; pts = [(2, None, frozenset())] + [(1, l, frozenset(l)) for l in labels]
    for r in range(3):
        for s in itertools.combinations(labels, r): pts.append((0, None, frozenset(s)))
    def e(p, q):
        if p[0] > q[0]: p, q = q, p
        t = (p[0], q[0])
        if t == (0, 0) or t == (0, 2) or t == (2, 2): return 0.0
        if t == (0, 1): return -.5 if q[1] in p[2] else .5
        if t == (1, 1): return -1.0 if p[1] == q[1] else 1.0
        return .5
    n = 0; worst = 9; worst2 = 9
    for x, y, z in itertools.product(pts, repeat=3):
        # excluded: a common line of all three points; two atoms on two common lines are impossible as well
        on = lambda p, l: l in p[2]
        if any(on(x, l) and on(y, l) and on(z, l) for l in labels): continue
        if any(len(p[2] & q[2]) > 1 for p, q in ((x, y), (y, z), (z, x))): continue
        T = e(x, y) + e(y, z) + e(z, x); n += 1; worst = min(worst, T)
        if x[0] == 1 and not on(y, x[1]) and not on(z, x[1]): worst2 = min(worst2, T)
    print("1  cases %d, min T = %g (claim >= 0), min T in the second part = %g (claim >= 1)" % (n, worst, worst2))

def det3(W): return np.einsum('ia,jka->ijk', W, np.cross(W[:, None, :], W[None, :, :]))
def lines(W):
    n = len(W); L = {}; idx = -np.ones((n, n), int); reps = []
    for i in range(n):
        for j in range(n):
            if i == j: continue
            c = np.cross(W[i], W[j]); c /= np.linalg.norm(c)
            for k, r in enumerate(reps):
                if min(np.abs(c - r).max(), np.abs(c + r).max()) < 1e-9: idx[i, j] = k; break
            else: reps.append(c); idx[i, j] = len(reps) - 1
    return idx, reps
def rand_points():
    kind = rng.integers(5); n = rng.integers(3, 11)
    if kind == 0: W = rng.normal(size=(n, 3))
    elif kind == 1: W = np.vstack([np.c_[rng.normal(size=(n - 1, 2)), np.zeros(n - 1)], rng.normal(size=(1, 3))])          # near-pencil
    elif kind == 2:                                                                                                         # grid points
        g = [(i, j, 1) for i in range(3) for j in range(3)] + [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0)]; W = np.array([g[i] for i in rng.choice(len(g), min(n + 2, 12), replace=False)], float)
    elif kind == 3: W = np.vstack([np.c_[rng.normal(size=(max(2, n - 2), 2)), np.zeros(max(2, n - 2))], rng.normal(size=(2, 3))])
    else: W = np.vstack([np.eye(3), [[1, 1, 0], [0, 1, 1], [1, 0, 1], [1, 1, 1]][:rng.integers(1, 5)]]).astype(float)
    W = W @ rng.normal(size=(3, 3)); W /= np.linalg.norm(W, axis=1)[:, None]; keep = []
    for i in range(len(W)):
        if all(np.linalg.norm(np.cross(W[i], W[j])) > 1e-7 for j in keep): keep.append(i)
    return W[keep], kind
def part2(N=400):
    mind = 9; maxerr = 0; eq = []; noneq = 9; done = 0
    while done < N:
        W, kind = rand_points()
        if len(W) < 3 or np.linalg.matrix_rank(W, tol=1e-9) < 3: continue
        b = np.exp(rng.normal(size=len(W)) * rng.choice([.1, 1, 3])); G = np.abs(det3(W)); G[G < 1e-12] = 0; G = G * np.einsum('i,j,k->ijk', b, b, b); G /= G.sum(); n = len(b)
        idx, reps = lines(W); m = len(reps); px = G.sum((1, 2)); pl = np.zeros(m); J = np.zeros((n, m, m))
        for i, j, k in zip(*np.nonzero(G)): pl[idx[i, j]] += G[i, j, k]; J[i, idx[i, j], idx[j, k]] += G[i, j, k]
        I = sum(H(J[i].sum(0).ravel()) + H(J[i].sum(1).ravel()) - H(J[i].ravel()) - H([px[i]]) for i in range(n))
        d = H(pl) - H(px); mind = min(mind, d); maxerr = max(maxerr, abs(d - I))
        near = any(np.sum([abs(np.dot(r, w)) > 1e-8 for w in W]) == 1 for r in reps)
        if near: eq.append(abs(d))
        else: noneq = min(noneq, d)
        done += 1
    print("2  %d sets: min H(XY)-H(X) = %.2e, max |difference - I(XY;YZ|X)| = %.1e; near-pencils (%d): max |difference| = %.1e; others: min = %.2e" % (N, mind, maxerr, len(eq), max(eq), noneq))

def zonotope(W, b):
    # body with h(u) = 1/2 sum b_i |u.w_i|: measure mu = sum b_i delta(+-w_i) on points; returns lines, Phi(mu), h at the lines, volume, h_{Pi Z} at w_i
    idx, reps = lines(W); m = len(reps); F = np.zeros(m); R = np.array(reps)
    for i in range(len(b)):
        for j in range(len(b)):
            if i != j: F[idx[i, j]] += b[i] * b[j] * np.linalg.norm(np.cross(W[i], W[j]))
    h = .5 * np.abs(R @ W.T) @ b; vol = (h * F).sum() / 3; hP = .5 * np.abs(W @ R.T) @ F
    return R, F, h, vol, hP
def prism(k):
    C = np.array([[math.cos(t), math.sin(t)] for t in np.sort(rng.uniform(0, math.pi, k))]); a = rng.uniform(.3, 2, k)     # edge normals and half the lengths of the polygon C = -C
    A = rng.normal(size=(3, 3)) + 1.5 * np.eye(3)
    ang = np.arctan2(C[:, 1], C[:, 0]); E = np.c_[-C[:, 1], C[:, 0]]                                                         # edge directions; edge vector 2 a_i E_i
    area = sum(4 * a[i] * a[j] * abs(E[i, 0] * E[j, 1] - E[i, 1] * E[j, 0]) for i in range(k) for j in range(i))             # C = sum [-a_i E_i, a_i E_i]
    n = [np.r_[c, 0] for c in C] + [np.array([0, 0, 1.])]; f = [2 * a[i] * 2 for i in range(k)] + [area]                      # C x [-1,1]: face areas
    B = np.linalg.inv(A).T; det = abs(np.linalg.det(A)); W = []; b = []
    for v, s in zip(n, f): w = B @ v * det; q = np.linalg.norm(w); W.append(w / q); b.append(2 * s * q)                       # faces with normals +-v together
    return np.array(W), np.array(b), det * 2 * area
def part3(N=200):
    e1 = e2 = e3 = 0
    for _ in range(N):
        W, b, vol = prism(rng.integers(2, 6)); R, F, hP, volP, hPP = zonotope(W, b)                                           # M = b on W, N = F on R, h_{Pi K} = hP on R, |Pi K| = volP, h_{Pi^2 K} = hPP on W
        c = 8 * vol; hK = hPP / c; D = np.einsum('i,j,k,ijk->', b, b, b, np.abs(det3(W)))
        e1 = max(e1, abs(D / (6 * volP) - 1), abs(D / (6 * c * vol) - 1), abs((hK * b).sum() / (3 * vol) - 1))
        _, M2, _, _, _ = zonotope(R, F); R2 = zonotope(R, F)[0]                                                               # c^2 M = Phi(N)
        for w, x in zip(R2, M2):
            i = int(np.argmax(np.abs(W @ w))); e2 = max(e2, abs(x / (c * c * b[i]) - 1), 1 - abs(W[i] @ w))
        G = np.abs(det3(W)) * np.einsum('i,j,k->ijk', b, b, b) / D; idx, _ = lines(W); pl = np.zeros(len(R))
        for i in range(len(b)):
            for j in range(len(b)):
                if i != j: pl[idx[i, j]] += G[i, j].sum()
        e3 = max(e3, np.abs(G.sum((1, 2)) - hK * b / (3 * vol)).max(), np.abs(pl - hP * F / (3 * volP)).max())
    print("3  %d oblique prisms: errors of D = 6|Pi K| = 6c|K|: %.1e, of c^2 M = Phi(N): %.1e, of the laws m, m': %.1e" % (N, e1, e2, e3))
def part4(N=200):
    e = 0
    for _ in range(N):
        n = rng.integers(3, 9); W = rng.normal(size=(n, 3)); W /= np.linalg.norm(W, axis=1)[:, None]; b = np.exp(rng.normal(size=n)); R, F, h, vol, hP = zonotope(W, b)
        G = np.abs(det3(W)) * np.einsum('i,j,k->ijk', b, b, b); G /= G.sum(); idx, _ = lines(W); pl = np.zeros(len(R))
        for i in range(n):
            for j in range(n):
                if i != j: pl[idx[i, j]] += G[i, j].sum()
        q = b * hP; e = max(e, np.abs(pl - h * F / (h * F).sum()).max(), np.abs(G.sum((1, 2)) - q / q.sum()).max())
    print("4  %d random zonotopes: error in Remark 5.2: %.1e" % (N, e))
def part5(N=200):
    # K0 = P x [-t,t], P a regular 2k-gon: Pi K0 = (4t R P) x [-|P|,|P|] = T0 K0; K = A K0 solves Pi K = T K with T = |det A| A^{-t} T0 A^{-1}
    e = 0
    for _ in range(N):
        k = rng.integers(2, 6); V = np.array([[math.cos(math.pi * j / k), math.sin(math.pi * j / k)] for j in range(2 * k)]); area = k * math.sin(math.pi / k); t = rng.uniform(.3, 2)
        A = rng.normal(size=(3, 3)); det = np.linalg.det(A); Q = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]); T0 = Q @ np.diag([4 * t, 4 * t, area / t]); T = abs(det) * np.linalg.inv(A).T @ T0 @ np.linalg.inv(A)
        X = np.array([np.r_[v, s * t] for v in V for s in (-1, 1)]) @ A.T                                                      # vertices of K
        S0 = np.linalg.inv(A); Wm = np.linalg.inv(T).T @ T; Wo = S0 @ Wm @ np.linalg.inv(S0)                                   # S0 makes the symmetry group orthogonal here
        T1 = abs(np.linalg.det(S0)) * np.linalg.inv(S0).T @ T @ np.linalg.inv(S0)
        w, U = np.linalg.eigh(T1 @ T1.T); Qp = U @ np.diag(np.sqrt(w)) @ U.T; Vv = np.linalg.inv(Qp) @ T1; Sq = U @ np.diag(w ** .25) @ U.T
        S = Sq @ S0; lam = abs(np.linalg.det(Sq)); T2 = abs(np.linalg.det(S)) * np.linalg.inv(S).T @ T @ np.linalg.inv(S); Y = X @ S.T; Z = Y @ (Vv @ Vv).T
        same = max(np.min(np.abs(Y - z).max(1)) for z in Z)
        e = max(e, np.abs(Wo @ Wo.T - np.eye(3)).max(), np.abs(Vv @ Vv.T - np.eye(3)).max(), np.abs(T2 - lam * Vv).max() / lam, same)
    print("5  %d solutions Pi K = TK: error in the normal form Pi K' = lambda V K', V^2 K' = K': %.1e" % (N, e))
def part6(N=400):
    grid = [(i, j, 1) for i in range(4) for j in range(4)] + [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0)]; na = nb = bad = 0; err = 0; gap = 9
    for _ in range(N):
        n = rng.integers(4, 13); W = np.array([grid[i] for i in rng.choice(len(grid), n, replace=False)], float)
        if np.linalg.matrix_rank(W) < 3: continue
        W /= np.linalg.norm(W, axis=1)[:, None]; idx, reps = lines(W); m = len(reps); k = max(sum(abs(np.dot(r, w)) < 1e-9 for w in W) for r in reps)
        if 3 * k >= 2 * n: nb += 1; bad += not (m == n if k == n - 1 else m >= 2 * k > n); continue                        # part (b)
        A = np.abs(det3(W)); A[A < 1e-12] = 0; s = np.zeros(n); f = lambda u: np.log((A * np.exp(u[:, None, None] + u[None, :, None] + u[None, None, :])).sum()) - 3 * u.mean()
        for _ in range(400):                                                                                                 # Newton's method for the minimum of F
            b = np.exp(s - s.max()); G = A * np.einsum('i,j,k->ijk', b, b, b); G /= G.sum(); p = G.sum((1, 2)); g = 3 * p - 3 / n
            if abs(g).max() < 1e-13: break
            d = np.linalg.lstsq(3 * np.diag(p) + 6 * G.sum(2) - 9 * np.outer(p, p), -g, rcond=None)[0]; st = 1.
            while f(s + st * d) > f(s) + 1e-4 * st * (g @ d) and st > 1e-10: st /= 2
            s = s + st * d; s -= s.mean()
        pl = np.zeros(m)
        for i in range(n):
            for j in range(n):
                if i != j: pl[idx[i, j]] += G[i, j].sum()
        na += 1; err = max(err, abs(p - 1 / n).max()); gap = min(gap, H(pl) - math.log(n)); bad += math.log(m) < H(pl) - 1e-12
    print("6  %d sets in case (a): max |P(X=x)-1/n| = %.1e, min H(XY)-log n = %.2e; %d sets in case (b); violations: %d" % (na, err, gap, nb, bad))
part1(); part2(); part3(); part4(); part5(); part6()
