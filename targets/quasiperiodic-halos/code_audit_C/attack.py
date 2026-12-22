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
for tr in range(60):
    n = 2 + tr % 2; M = 14 if n == 2 else 5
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
    return e1, e2, -tau * L / (2 * n), e3 / (.75 ** n), e4, int(low.sum())       # tau: minimum over the lattice points; -tau <= 2n/L is the claim


for n, N in ((2, 1e4), (2, 1e6), (3, 1e4)):
    res = []
    for tr in range(6):
        xi = rng.normal(size=n); xi /= np.linalg.norm(xi)
        if tr % 3 == 0: ins = lambda x: (x @ xi) > 0.45 * np.sqrt((x ** 2).sum(1))                  # cone with vertex 0
        elif tr % 3 == 1:                                                                             # power horn with exponent 1/2
            ins = lambda x: ((x @ xi) > 0) & (np.sqrt(np.maximum((x ** 2).sum(1) - (x @ xi) ** 2, 0)) < np.maximum(x @ xi, 0) ** 2 * 3)
        else:                                                                                         # union of balls that accumulate at 0
            cs = [(2.0 ** -j * xi, 2.0 ** -j * .4) for j in range(12)]
            ins = lambda x: np.any([((x - c) ** 2).sum(1) < q * q for c, q in cs], axis=0)
        r1 = .5; g = rng.normal(size=(40000, n)); g = g / np.linalg.norm(g, axis=1)[:, None] * (r1 * rng.random(40000) ** (1 / n))[:, None]
        g = g[ins(g)]; far = np.linalg.norm(g, axis=1) >= r1 / 4; h = min(1.0, float((g[far] @ xi).min()))
        res.append(test_B(n, N, r1, ins, xi, h))
    res = np.array(res)
    print(f'   n={n} N={N:.0e}: max|p-Tx| {res[:,0].max():.1e}; wrong supports {int(res[:,1].sum())}; -tau L/2n <= {res[:,2].max():.3f} (claim: <= 1); '
          f'min a_m/(3/4)^n on low nodes {res[:,3].min():.3f}; (5.2) quotient {res[:,4].max():.3f}; low points >= {int(res[:,5].min())}')

print('(3) thin sections of unions of 40 horns, n = 3, i = 1, 2: largest number / (lambda^i delta^alpha), lambda = 64, 128')
for al in (1.0, .5):
    H = 40; base = rng.uniform(-.6, .6, (H, 3)); nu = rng.normal(size=(6, 3)); nu /= np.linalg.norm(nu, axis=1)[:, None]; ix = rng.integers(0, 6, H)
    out = []
    for lam in (64, 128):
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
for tr in range(100):
    n = int(rng.integers(1, 4)); N = float(rng.uniform(50, 400 if n < 3 else 60)); eps = rng.uniform(.2, 1); Q = floor(N ** (1 - eps / n)) + 1
    K = int(N ** (n - eps)); assert Q ** n > N ** (n - eps)
    ex = rng.integers(-int(N), int(N) + 1, (K, n)); cl = set(map(tuple, ex % Q)); assert len(cl) < Q ** n
    x0 = next(c for c in itertools.product(range(Q), repeat=n) if c not in cl); b = rng.uniform(-5, 5, n); c = rng.uniform(-.3, .3, n); rad = .6
    W = lambda k: (((k - b) / N - c) ** 2).sum(-1) < rad ** 2
    m = np.stack(np.meshgrid(*[np.arange(-int(2 * N / Q) - 3, int(2 * N / Q) + 4)] * n, indexing='ij'), -1).reshape(-1, n)
    left = W(np.array(x0) + Q * m); right = (((m - (b - np.array(x0)) / Q) / (N / Q) - c) ** 2).sum(-1) < rad ** 2
    worst += int((left != right).sum())
print('   100 random cases, wrong points:', worst)


print('(5) norms: ||Z^n cap (N W + b)|| / log^n N, random b')


def l1mask(mk):
    sh = [int(2 ** np.ceil(np.log2(4 * d))) for d in mk.shape]
    f = np.abs(np.fft.rfftn(mk.astype(float), s=sh, axes=tuple(range(mk.ndim)))); w = np.full(f.shape[-1], 2.0); w[[0, -1]] = 1
    return float((f * w).sum() / np.prod(sh))


def koch(z, depth=7):                                                      # indicator of the snowflake: union of triangles
    r3 = sqrt(3); tri = [(np.array([0, 0]), 1.0, 0)]
    c = np.exp(1j * (np.pi / 2 + 2 * np.pi / 3 * np.arange(3))) / r3; seg = [(c[i], c[(i + 1) % 3]) for i in range(3)]; T = [tuple(c)]
    for _ in range(depth):
        new = []
        for a, b in seg:
            p, q = a + (b - a) / 3, a + 2 * (b - a) / 3; t = p + (q - p) * np.exp(1j * np.pi / 3)
            if abs(t) < abs((p + q) / 2): t = p + (q - p) * np.exp(-1j * np.pi / 3)
            new += [(a, p), (p, t), (t, q), (q, b)]; T.append((p, t, q))
        seg = new
    out = np.zeros(z.shape, bool); xs = z[:, 0].real; ys = z[0].imag; cr = lambda u, v: u.real * v.imag - u.imag * v.real
    for a, b, d in T:
        i = slice(*np.searchsorted(xs, [min(a.real, b.real, d.real), max(a.real, b.real, d.real) + 1e-12])); j = slice(*np.searchsorted(ys, [min(a.imag, b.imag, d.imag), max(a.imag, b.imag, d.imag) + 1e-12]))
        zz = z[i, j]
        if zz.size:
            s1, s2, s3 = cr(b - a, zz - a), cr(d - b, zz - b), cr(a - d, zz - d); out[i, j] |= ((s1 >= 0) & (s2 >= 0) & (s3 >= 0)) | ((s1 <= 0) & (s2 <= 0) & (s3 <= 0))
    return out


for N in (50, 200, 800):
    b = rng.random(2); k = np.arange(-int(.7 * N) - 1, int(.7 * N) + 2); z = ((k - b[0]) / N)[:, None] + 1j * ((k - b[1]) / N)[None, :]
    print(f'   snowflake N={N}: {l1mask(koch(z)) / log(N) ** 2:.3f}')
cs = rng.random((25, 3)) * .8; ed = .08 + .12 * rng.random(25)
for N in (16, 32, 64):
    b = rng.random(3); k = np.arange(0, N + 2); x = [(k - t) / N for t in b]; mk = np.zeros((len(k),) * 3, bool)
    for c, e in zip(cs, ed):
        I = [np.nonzero((x[t] > c[t]) & (x[t] < c[t] + e))[0] for t in range(3)]; mk[np.ix_(*I)] = True
    print(f'   union of 25 cubes in R^3, N={N}: {l1mask(mk) / log(N) ** 3:.3f}')

print('(6) Section 9(2),(3): S_a against the superlevel set of Phi_a, exact comparison (n = 2, 3)')
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 60
for n in (2, 3):
    th = [Decimal(p).sqrt() for p in (2, 3, 5)[:n]]; N = 10 ** 9; lam = 24 if n == 2 else 12; L = N // lam; K = 1000 if n == 2 else 100
    SC = 1 << 150; T = [int((t % 1) * SC) for t in th]                      # exact integers: theta mod 1 in units 2^-150
    g = np.stack(np.meshgrid(*[np.arange(K)] * n, indexing='ij'), -1).reshape(-1, n); fr = (g @ np.array([float(t % 1) for t in th])) % 1.0
    W, de = [], []
    for i in range(n):
        base = (L * T[i]) % SC / SC; d = (fr + base + .5) % 1.0 - .5; j = int(np.abs(d).argmin()); w = [int(v) for v in g[j]]; w[i] += L; W.append(w)
        e = sum(x * t for x, t in zip(w, T)) % SC; de.append((e if e < SC // 2 else e - SC) / SC)
    A0 = np.array(W).T; mm = np.stack(np.meshgrid(*[np.arange(-3 * lam, 3 * lam + 1)] * n, indexing='ij'), -1).reshape(-1, n)

    def F(x):                                                              # Hoelder 1/2, max 0.9
        r = np.sqrt((x ** 2).sum(-1)); return np.maximum(0, .9 - np.sqrt(np.abs(r - .3)) * (1 + .3 * np.sin(5 * x[:, 0])))
    M = .9; wrong = tot = used = 0
    while used < 8:
        a = [int(v) for v in rng.integers(0, K, n)]; u = sum(x * t for x, t in zip(a, T)) % SC
        if not .25 * M <= u / SC <= .5 * M: continue
        used += 1; k = np.array(a) + mm @ A0.T; Fk = F(k / N)
        ph = np.array([sum(int(v) * t for v, t in zip(q, T)) % SC / SC for q in k]) if n == 2 else None
        if n == 3:
            sel = Fk > 0; ph = np.ones(len(k)); ph[sel] = [sum(int(v) * t for v, t in zip(q, T)) % SC / SC for q in k[sel]]
        left = ph < Fk; right = Fk - mm @ np.array(de) > u / SC; right &= (np.sqrt((mm ** 2).sum(1)) <= 3 * lam)
        left &= (np.sqrt((mm ** 2).sum(1)) <= 3 * lam); wrong += int((left != right).sum()); tot += int(left.sum())
    print(f'   n={n}: N={N:.0e}, lambda={lam}, max|delta_i|={max(map(abs, de)):.1e}; points of S_a: {tot}, wrong: {wrong}')
