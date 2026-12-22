"""Independent tests for audit_hostile_C.md (evidence only; nothing is imported from the other code folders).

(1) Tools (1.1)-(1.3): tree inequality, restriction to cosets of A Z^n, windows: exact inequalities between L^1 norms (FFT).
(2) Section 5, steps (2)-(4): for random unit vectors xi, sets W with an exposed point, scales N and translations b:
    a_m != 0 <=> p_m in V,  (2.1), (2.2),  |tau| <= 2n/L,  (5.2),  number of children of non-thin nodes.
(3) Lemma 2: thin sections of unions of horns (exponent alpha) and of a set with a corkscrew condition, arbitrary translations.
(4) Theorem C: a class modulo Q without exceptional points always exists; both sides of the identity for the restricted sets.
"""
import itertools, sys
import numpy as np
from math import sqrt, log, ceil, floor
rng = np.random.default_rng(20261222)


def l1(coef):
    """L^1 norm of sum a_m e(m x); coef: dict m -> a"""
    ks = np.array(list(coef)); ks = ks - ks.min(axis=0); sh = [int(2 ** np.ceil(np.log2(4 * (s + 1)))) for s in ks.max(axis=0)]
    a = np.zeros(sh, complex); a[tuple(ks.T)] = list(coef.values())
    return float(np.abs(np.fft.fftn(a)).mean())


def tree_sum(coef):
    def rec(keys, i):
        if i == len(keys[0]): return abs(coef[keys[0]])
        ch = {}
        for k in keys: ch.setdefault(k[i], []).append(k)
        return sum(rec(ch[t], i + 1) / (j + 1) for j, t in enumerate(sorted(ch)))
    return rec(list(coef), 0)


def phi(v, r, n):                                                          # overlap of two balls of radius r/2, n = 2
    d = np.minimum(np.sqrt((v ** 2).sum(-1)) / r, 1.0)
    return 2 / np.pi * (np.arccos(d) - d * np.sqrt(1 - d * d)) if n == 2 else np.maximum(0, 1 - d) ** 2 * (1 + d / 2)


print('(1) tools')
lo_tree, bad_win, bad_cos = 9.0, 0, 0
for tr in range(150):
    n = 2 + tr % 2; M = 24 if n == 2 else 9
    pts = [k for k in itertools.product(range(-M, M + 1), repeat=n) if rng.random() < rng.choice([.05, .3, .9])]
    if not pts: continue
    co = {k: complex(rng.normal(), rng.normal()) if tr % 5 == 0 else 1.0 for k in pts}
    f = l1(co); lo_tree = min(lo_tree, f / tree_sum(co))
    b = rng.uniform(-M, M, n); r = rng.uniform(3, 2 * M); w = phi(np.array(pts) - b, r, n)
    cw = {k: a * x for (k, a), x in zip(co.items(), w) if x > 0}
    if cw: bad_win += l1(cw) > f * 1.03                                    # 3 % for the discretization of the integral
    while True:
        A = rng.integers(-3, 4, (n, n)); D = round(np.linalg.det(A))
        if D: break
    x0 = rng.integers(-3, 4, n); inv = np.linalg.inv(A); sub = {}
    for k, a in co.items():
        m = inv @ (np.array(k) - x0); mi = np.rint(m).astype(int)
        if np.array_equal(A @ mi + x0, k): sub[tuple(mi)] = a
    if sub: bad_cos += l1(sub) > f * 1.03
print(f'   smallest ||P|| / tree sum: {lo_tree:.3f}; violations window {bad_win}, coset {bad_cos}')

print('(2) one good exposed point: conditions of Theorem 1 after the change of coordinates (n = 2, 3)')


def test_B(n, N, r1, inside, xi, h):
    b = rng.uniform(-50, 50, n); L = sqrt(N); lam = N / L
    Om = np.linalg.qr(np.column_stack([xi, rng.normal(size=(n, n - 1))]))[0]; Om[:, 0] *= np.sign(Om[:, 0] @ xi)
    A = np.rint(L * Om).astype(int); T = np.linalg.inv(A / L); b1 = np.linalg.solve(A, b)
    R = int(2 * r1 * lam) + 3; c0 = np.rint(b1).astype(int)
    m = np.stack(np.meshgrid(*[np.arange(c - R, c + R + 1) for c in c0], indexing='ij'), -1).reshape(-1, n)
    x = (m @ A.T - b) / N; p = (m - b1) / lam
    e1 = np.abs(x @ T.T - p).max()                                         # p_m = T x
    a = np.where(inside(x), phi(x, r1, n), 0); nz = a > 0
    G0 = inside(x) & (np.sqrt((x ** 2).sum(1)) < r1)
    e2 = int((nz != G0).sum())
    tau = p[nz, 0].min(); low = nz & (p[:, 0] < tau + h / 2)
    e3 = float(a[low].min()) if low.any() else 9
    e4 = float(np.abs(p[nz, 0] - x[nz] @ xi).max() * L / (2 * n))          # (5.2): must be <= 1
    return e1, e2, tau * L / (2 * n), e3 / (.75 ** n), e4, int(low.sum())


for n, N in ((2, 1e4), (2, 1e6), (3, 1e4), (3, 1e5)):
    res = []
    for tr in range(12):
        xi = rng.normal(size=n); xi /= np.linalg.norm(xi)
        if tr % 3 == 0: ins = lambda x: (x @ xi) > 0.45 * np.sqrt((x ** 2).sum(1))                  # cone with vertex 0
        elif tr % 3 == 1:                                                                             # power horn with exponent 1/2
            ins = lambda x: ((x @ xi) > 0) & (np.sqrt(np.maximum((x ** 2).sum(1) - (x @ xi) ** 2, 0)) < np.maximum(x @ xi, 0) ** 2 * 3)
        else:                                                                                         # union of balls that accumulate at 0
            cs = [(2.0 ** -j * xi, 2.0 ** -j * .4) for j in range(12)]
            ins = lambda x: np.any([((x - c) ** 2).sum(1) < q * q for c, q in cs], axis=0)
        r1 = .5; g = rng.normal(size=(200000, n)); g = g / np.linalg.norm(g, axis=1)[:, None] * (r1 * rng.random(200000) ** (1 / n))[:, None]
        g = g[ins(g)]; far = np.linalg.norm(g, axis=1) >= r1 / 4; h = min(1.0, float((g[far] @ xi).min()))
        res.append(test_B(n, N, r1, ins, xi, h))
    res = np.array(res)
    print(f'   n={n} N={N:.0e}: max|p-Tx| {res[:,0].max():.1e}; wrong supports {int(res[:,1].sum())}; |tau|L/2n <= {np.abs(res[:,2]).max():.3f}; '
          f'min a_m/(3/4)^n on low nodes {res[:,3].min():.3f}; (5.2) quotient {res[:,4].max():.3f}; low points >= {int(res[:,5].min())}')

print('(3) thin sections, n = 3, i = 1, 2: largest number / (lambda^i delta^alpha), and the same with a random rotation')
for al in (1.0, .5):
    H = 40; base = rng.uniform(-.6, .6, (H, 3)); nu = rng.normal(size=(6, 3)); nu /= np.linalg.norm(nu, axis=1)[:, None]; ix = rng.integers(0, 6, H)
    out = []
    for lam in (64, 128, 256):
        b = rng.random(3); ax = [np.arange(-lam, lam + 1) - b[t] for t in range(3)]; ax = [a / lam for a in ax]
        s = np.linspace(0, .5, 4 * lam + 1)[1:]
        r1 = np.zeros(2 * lam + 1); r2 = np.zeros((2 * lam + 1,) * 2)     # lower bounds for rho_1, rho_2 of the union of horns (sup over the axis points)
        occ1 = np.zeros_like(r1, bool); occ2 = np.zeros_like(r2, bool)
        for p, l in zip(base, ix):
            for sj in s:
                c = p + sj * nu[l]; rad = .3 * sj ** (1 / al)
                I = np.nonzero(np.abs(ax[0] - c[0]) < rad)[0]
                if len(I):
                    q = np.sqrt(rad ** 2 - (ax[0][I] - c[0]) ** 2); r1[I] = np.maximum(r1[I], q); occ1[I] = True
                    J = np.nonzero(np.abs(ax[1] - c[1]) < rad)[0]
                    if len(J):
                        d2 = rad ** 2 - (ax[0][I][:, None] - c[0]) ** 2 - (ax[1][J][None, :] - c[1]) ** 2; ok = d2 > 0
                        sub = r2[np.ix_(I, J)]; r2[np.ix_(I, J)] = np.maximum(sub, np.sqrt(np.maximum(d2, 0))); occ2[np.ix_(I, J)] |= ok
        for de in [2.0 ** -k for k in range(2, int(np.log2(lam)) + 1) if 2.0 ** -k >= lam ** -.5]:
            out.append((int((occ1 & (r1 < de)).sum()) / (lam * de ** al), int((occ2 & (r2 < de)).sum()) / (lam ** 2 * de ** al)))
    print(f'   alpha={al}: i=1: {max(o[0] for o in out):.2f}, i=2: {max(o[1] for o in out):.2f}')

print('(4) Theorem C: free classes and the identity for the restricted sets')
worst = 0
for tr in range(300):
    n = int(rng.integers(1, 4)); N = float(rng.uniform(50, 400 if n < 3 else 60)); eps = rng.uniform(.2, 1); Q = floor(N ** (1 - eps / n)) + 1
    K = int(N ** (n - eps)); assert Q ** n > N ** (n - eps)
    ex = rng.integers(-int(N), int(N) + 1, (K, n)); cl = set(map(tuple, ex % Q)); assert len(cl) < Q ** n
    x0 = next(c for c in itertools.product(range(Q), repeat=n) if c not in cl); b = rng.uniform(-5, 5, n); c = rng.uniform(-.3, .3, n); rad = .6
    W = lambda k: (((k - b) / N - c) ** 2).sum(-1) < rad ** 2
    m = np.stack(np.meshgrid(*[np.arange(-int(2 * N / Q) - 3, int(2 * N / Q) + 4)] * n, indexing='ij'), -1).reshape(-1, n)
    left = W(np.array(x0) + Q * m); right = (((m - (b - np.array(x0)) / Q) / (N / Q) - c) ** 2).sum(-1) < rad ** 2
    worst += int((left != right).sum())
print('   300 random cases, wrong points:', worst)
