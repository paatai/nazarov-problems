r"""Blind reconstruction A, tests of Theorems 2 and 3.

(1) Theorem 2, n=2, f = sum of point masses c_i (limit of small discs), t=1: U = union of all discs B with mu(B) > |B|.
    For a centre a the largest admissible radius is r*(a) = max{ sqrt(m_k/pi) : |a-p_(k)| < sqrt(m_k/pi) }, m_k = mass of the k
    nearest points. The area of U is computed on a grid (centres on the grid only, so the area is slightly underestimated).
    Claim: mu(U) <= |U|.
(2) Theorem 3, n=1, exact computation of M 1_E for the iterated sets E_N = (0,1) cap P_1 cap ... cap P_N (P_j periodic with period
    delta_j and density theta): |{M1_E >= theta^k}| against theta^(-k)|E|, and ||M1_E||_p^p/|E| against p/(p-1) and against the
    limit formula for delta_j -> 0.
(3) Theorem 3(b), n=2: E = unit square cap strips of density t, area of {M1_E > t} with pixel discs (FFT)."""
import numpy as np
rng = np.random.default_rng(3)

print('(1) mu(U)/|U| for point masses in the plane, t = 1 (must be <= 1)')


def ratio(p, c, h):
    R = np.sqrt(c.sum() / np.pi); lo, hi = p.min(0) - 2 * R - h, p.max(0) + 2 * R + h
    g = [np.arange(lo[k], hi[k] + h, h) for k in (0, 1)]; X = np.stack(np.meshgrid(*g, indexing='ij'), -1).reshape(-1, 2)
    D = np.sqrt(((X[:, None] - p[None]) ** 2).sum(-1)); o = np.argsort(D, 1); Ds = np.take_along_axis(D, o, 1); r = np.sqrt(np.cumsum(c[o], 1) / np.pi)
    rs = np.where(Ds < r, r, 0).max(1); k = rs > 0; A, ra = X[k], rs[k]
    o = np.argsort(-ra); A, ra = A[o], ra[o]; inU = np.zeros(len(X), bool)
    for s in range(0, len(A), 200):
        rest = np.flatnonzero(~inU)
        if len(rest) == 0: break
        d2 = ((X[rest][:, None] - A[None, s:s + 200]) ** 2).sum(-1); inU[rest[(d2 < ra[None, s:s + 200] ** 2).any(1)]] = True
    return c.sum() / (inU.sum() * h * h)


worst = 0
for N in (1, 2, 3, 5, 8, 15):
    v = []
    for _ in range(12):
        p = rng.random((N, 2)) * N ** .5 * rng.uniform(.3, 1.6); c = rng.exponential(size=N) if rng.random() < .5 else np.ones(N)
        v.append(ratio(p, c, .05 * max(1, N ** .5 / 3)))
    worst = max(worst, max(v)); print(f'  {N} random masses: largest ratio {max(v):.4f}')
for m in (1, 2, 3, 4, 6):
    i, j = np.meshgrid(np.arange(-m, m + 1), np.arange(-m, m + 1)); q = np.c_[(i + j / 2).ravel(), (j * 3 ** .5 / 2).ravel()] / (3 ** .5 / 2) ** .5
    p = q[np.linalg.norm(q, axis=1) <= m * 1.08 + .1]; v = ratio(p, np.ones(len(p)), .06); worst = max(worst, v)
    print(f'  {len(p)} unit masses on a triangular lattice with cells of area 1: ratio {v:.4f}')
assert worst <= 1

print('(2) n = 1, iterated sets')


def M1(E, X):
    """max over intervals with one end at x of |E cap I|/|I|; E = sorted disjoint intervals; x sorted"""
    def right(E, X):                                             # sup over b > x of (F(b)-F(x))/(b-x), b = right ends of E
        b = E[:, 1]; cum = np.cumsum(E[:, 1] - E[:, 0]); j = np.searchsorted(b, X, side='right')     # first interval with b_j > x
        Fx = np.where(j < len(b), cum[np.minimum(j, len(b) - 1)] - (b - np.maximum(E[:, 0], 0 * b))[np.minimum(j, len(b) - 1)] + np.maximum(0, X - E[np.minimum(j, len(b) - 1), 0]), cum[-1])
        out = np.zeros(len(X)); hull = []; k = len(b)
        for i in range(len(X) - 1, -1, -1):
            while k > j[i]:
                k -= 1
                while len(hull) >= 2 and (cum[hull[-1]] - cum[k]) * (b[hull[-2]] - b[k]) <= (cum[hull[-2]] - cum[k]) * (b[hull[-1]] - b[k]): hull.pop()
                hull.append(k)
            if hull:                                             # slopes from (x,F(x)) along the hull are unimodal: ternary by bisection
                lo, hi = 0, len(hull) - 1; s = lambda q: (cum[hull[q]] - Fx[i]) / (b[hull[q]] - X[i])
                while lo < hi:
                    mid = (lo + hi) // 2
                    if s(mid) < s(mid + 1): lo = mid + 1
                    else: hi = mid
                out[i] = s(lo)
        return out
    L = right(np.c_[-E[::-1, 1], -E[::-1, 0]], -X[::-1])[::-1]
    return np.maximum(right(E, X), L)


for th, N, per in ((.5, 1, 100), (.5, 2, 60), (.5, 3, 30), (.7, 3, 30), (.8, 3, 30)):
    E = np.array([[0., 1.]]); dl = 1.
    for j in range(N):
        dl /= per * (1 + .013 * j); a = np.arange(0, 1, dl); P = np.c_[a, a + th * dl]; o = []
        i = np.searchsorted(P[:, 1], E[:, 0], side='right')
        for (l, r), q in zip(E, i):
            while q < len(P) and P[q, 0] < r: o.append((max(l, P[q, 0]), min(r, P[q, 1]))); q += 1
        E = np.array(o)
    mE = (E[:, 1] - E[:, 0]).sum(); T = 40.
    X = np.sort(np.r_[(np.arange(400000) + rng.random(400000)) / 400000 * 1.4 - .2]); hX = 1.4 / len(X); m = M1(E, X)
    Y = np.geomspace(.2, 1e7, 40000); y = np.r_[-Y[::-1]]; mo = [M1(E, y)[::-1], M1(E, 1 + Y)]
    row = [f'theta^{k}: {((m >= th ** k * (1 - 1e-9)).sum() * hX + sum(np.trapezoid((q >= th ** k) * 1., Y) for q in mo)) / mE * th ** k:.3f}' for k in range(1, N + 1)]
    print(f'  theta={th}, N={N}, {len(E)} intervals, |E|={mE:.4f}: |{{M1_E >= t}}| t/|E| at t =', ', '.join(row))
    for p in (1.5, 2, 4):
        S = ((m ** p).sum() * hX + sum(np.trapezoid(q ** p, Y) for q in mo)) / mE
        s = (np.arange(20000) + .5) / 20000 * (1 - th) / 2; gp = np.mean((th / (th + s)) ** p)
        lim = 1 + sum(th ** -i * (1 - th) * th ** ((i - 1) * p) for i in range(1, N + 1)) * gp + th ** (N * (p - 1)) * 2 / (p - 1)
        inf = 1 + (1 - th) * gp / (th * (1 - th ** (p - 1)))
        print(f'     p={p}: ||M1_E||^p/|E| = {S:.4f}; limit delta->0: {lim:.4f}; limit N->oo: {inf:.4f}; p/(p-1) = {p / (p - 1):.4f}')

print('(3) n = 2, unit square with strips of density t = 1/2, discs')
from numpy.fft import rfft2, irfft2
for S in (128, 256, 512):
    G = 3 * S; f = np.zeros((G, G)); f[S:2 * S, S:2 * S] = ((np.arange(S) % 8) < 4)[:, None]; ff = rfft2(f); U = np.zeros((G, G), bool)
    x = np.fft.fftfreq(G, 1 / G); r2 = x[:, None] ** 2 + x[None] ** 2
    for r in np.unique(np.r_[np.arange(.5, 12, .5), np.geomspace(12, S * .8, 60)]):
        B = (r2 <= r * r).astype(float); fB = rfft2(B); av = irfft2(ff * fB, (G, G)) / B.sum(); C = av > .5 + 1e-9
        if C.any(): U |= irfft2(rfft2(C.astype(float)) * fB, (G, G)) > .5
    print(f'  period {8 / S:.4f}: |{{M1_E > 1/2}}|/|E| = {U.sum() / f.sum():.4f} (claim: infimum 2)')
