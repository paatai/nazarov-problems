# Curated by Paata Ivanisvili
# Theorem 6(b): discretised norm of H on L^2(w), A_2 constant and the lower bound for the sparse operator.
# Piecewise constant functions on a graded partition; the matrix norm is a lower bound for ||H|| and grows
# with the refinement. Independent of the programs in code/.
import numpy as np, sys, math

def build(N, depth):
    C = [[(0.0, 1.0)]]
    for k in range(N):
        C.append([c for (p, l) in C[k] for c in ((p + l / 4, l / 16), (p + 3 * l / 4, l / 16))])
    leaves = np.array([p for (p, l) in C[N]]); L = 16.0 ** (-N)
    def Hg(x):  # H(gamma), density 8^N on the leaves
        return 8.0 ** N * np.sum(np.log(np.abs((x - leaves) / (x - leaves - L))))
    pieces, jmass = [], 0.0
    A = 1024.0 * N
    for k in range(N):
        for (p, l) in C[k]:
            a, b = p + 5 * l / 16, p + 3 * l / 4
            lo, hi = a, b
            for _ in range(200):
                m = (lo + hi) / 2
                if Hg(m) > 0: lo = m
                else: hi = m
            z = (lo + hi) / 2; h = l / (32 * math.sqrt(N))
            s = 8.0 ** k / N; t = 8.0 ** k / (32 * N ** 2.5)
            pieces += [(p, p + l / 4, s), (a, z - h, s), (z - h, z + h, t), (z + h, b, s), (p + 13 * l / 16, p + l, s)]
    pieces += [(p, p + L, 8.0 ** N) for p in leaves]
    out = [(-2.0 ** (i + 1), -2.0 ** i, 1.0 / N) for i in range(-6, 8)] + [(1 + 2.0 ** i, 1 + 2.0 ** (i + 1), 1.0 / N) for i in range(-6, 8)]
    out += [(-2.0 ** -6, 0.0, 1.0 / N), (1.0, 1 + 2.0 ** -6, 1.0 / N)]
    mesh = []
    for (a, b, v) in pieces:
        l = b - a; cuts = [0.5]
        for i in range(2, depth + 2): cuts += [2.0 ** -i, 1 - 2.0 ** -i]
        cuts = sorted([0.0, 1.0] + cuts)
        mesh += [(a + l * u, a + l * u2, v) for u, u2 in zip(cuts, cuts[1:])]
    return np.array(sorted(mesh + out)), sorted(pieces + out), C

def hmatrix(M):
    a, b = M[:, 0], M[:, 1]; c = (a + b) / 2; l = b - a
    F = lambda t: np.where(t == 0, 0.0, t * np.log(np.abs(np.where(t == 0, 1.0, t))))
    d = c[:, None] - c[None, :]; big = np.maximum(l[:, None], l[None, :])
    far = np.abs(d) > 12 * big
    dd = np.where(far, d, 1.0)
    G = (l[:, None] * l[None, :]) * (1 / dd + (l[:, None] ** 2 + l[None, :] ** 2) / (12 * dd ** 3))
    near = F(b[:, None] - a[None, :]) - F(b[:, None] - b[None, :]) - F(a[:, None] - a[None, :]) + F(a[:, None] - b[None, :])
    G = np.where(far, G, near)
    G = (G - G.T) / 2  # exact antisymmetry of the kernel 1/(x-y)
    s = M[:, 2]        # s = 1/w
    return G * np.sqrt(s[None, :] / s[:, None]) / np.sqrt(l[:, None] * l[None, :])

def norm(A, it=60):
    v = np.random.default_rng(1).standard_normal(A.shape[1]); s = 0
    for _ in range(it):
        v /= np.linalg.norm(v); u = A @ v; s = np.linalg.norm(u); v = A.T @ u
    return s

def a2(P):
    a = np.array([p[0] for p in P]); b = np.array([p[1] for p in P]); s = np.array([p[2] for p in P])
    e = np.append(a, b[-1]); S = np.append(0, np.cumsum((b - a) * s)); W = np.append(0, np.cumsum((b - a) / s))
    best = 0
    for i in range(len(e) - 1):
        d = e[i + 1:] - e[i]
        best = max(best, np.max((S[i + 1:] - S[i]) * (W[i + 1:] - W[i]) / d ** 2))
    return best

print(" N depth  size   A2/N^2   |H|/N   sparse^2/N^3")
for N in range(1, int(sys.argv[1]) + 1):
    for depth in ((3, 7) if N < 5 else (3,)):
        M, P, C = build(N, depth)
        A = hmatrix(M); h = norm(A)
        # sparse operator applied to s*1_{[0,1)}: averages over the cubes of C_0..C_{N-1}
        num = 0.0
        for k in range(N):
            for (p, l) in C[k]:
                inside = (M[:, 0] >= p - 1e-15) & (M[:, 1] <= p + l + 1e-15)
                av = np.sum((M[inside, 1] - M[inside, 0]) * M[inside, 2]) / l
                M_add = np.where(inside, av, 0.0)
                acc = M_add if (k == 0) else acc + M_add
        num = np.sum(acc ** 2 / M[:, 2] * (M[:, 1] - M[:, 0]))
        i01 = (M[:, 0] >= 0) & (M[:, 1] <= 1); den = np.sum((M[i01, 1] - M[i01, 0]) * M[i01, 2])
        print("%2d %4d %6d %8.3f %8.3f %8.3f" % (N, depth, len(M), a2(P) / N ** 2, h / N, num / den / N ** 3), flush=True)
