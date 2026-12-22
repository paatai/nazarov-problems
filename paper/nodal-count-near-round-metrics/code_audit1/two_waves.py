# Curated by Paata Ivanisvili
"""Independent numerical test of the local form of the eigenfunctions (Lemmas 3.4, 6.2(c), 7.3).  Evidence only.

Metric g = exp(2 eps f) g0 with f = (8/3)(x3^4 - x1^4), so that the mean of f over great circles is
b(z) = (z1^2 - z3^2)(1 + z2^2).  Everything is even in each coordinate, so the Galerkin matrices split into
8 blocks.  In a block we compute the eigenfunctions phi with |sqrt(lambda) - n| < 1/2, normalized in L^2(dA_g).

Prediction near a point x, y = geodesic normal coordinate:
    phi(y) ~ sum_{j=1,2} sqrt(2 d_j) cos(k xi_j.y + beta_j),   k = sqrt(lambda) exp(eps f(x)),
where x cross xi_j = z_j are the points of C_x on the curve {b = E}, d_j = |B'| / (4 pi^2 |db/dtau(z_j)|) exp(-2 eps f(x)),
|B'| = 2 pi / (period of the curve), and E is the mean of f over phi^2 dA_g.  We fit two plane waves with free
directions, amplitudes and phases (least squares, discs of radius 10/k) and compare.

Eigenfunctions with 0.2 < |E| < 0.8, eight random points x for each, with |x2| >= 0.35, |x1 x3| >= 0.15, four points of C_x on
{b = E} and |z_1.z_2| <= 0.85.  Two of the eight blocks are used.
Usage: python3 two_waves.py eps n l0 l1   (spherical harmonics of degree l0..l1)
"""
import sys
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import least_squares

eps, n, l0, l1 = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])


def legendre(m, L, x):
    """Normalized P_l^m, l = m..L: integral over [-1,1] of the square is 1."""
    out = np.zeros((L + 1, len(x)))
    s = np.sqrt(1 - x * x)
    p = np.full(len(x), np.sqrt(0.5))
    for k in range(1, m + 1):
        p = p * s * np.sqrt((2 * k + 1) / (2 * k))
    out[m] = p
    if L > m:
        out[m + 1] = np.sqrt(2 * m + 3) * x * p
    for l in range(m + 2, L + 1):
        a = np.sqrt((4 * l * l - 1) / (l * l - m * m))
        c = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
        out[l] = a * (x * out[l - 1] - c * out[l - 2])
    return out


def basis(x2, phi, kind, par_m, par_l):
    """Values of the basis of one parity block at points with x2 = cos(theta) and longitude phi (x3 = s cos phi, x1 = s sin phi)."""
    cols, idx = [], []
    for m in range(par_m, l1 + 1, 2):
        if kind == 'sin' and m == 0:
            continue
        P = legendre(m, l1, x2)
        t = (np.cos(m * phi) if kind == 'cos' else np.sin(m * phi)) / np.sqrt(np.pi * (2 if m == 0 else 1))
        for l in range(l0, l1 + 1):
            if l >= m and l % 2 == par_l:
                cols.append(P[l] * t)
                idx.append(l)
    return np.array(cols).T, np.array(idx, float)


f = lambda p: 8 / 3 * (p[..., 2] ** 4 - p[..., 0] ** 4)
b = lambda z: (z[..., 0] ** 2 - z[..., 2] ** 2) * (1 + z[..., 1] ** 2)


def gradb(z):
    g = np.stack([2 * z[..., 0] * (1 + z[..., 1] ** 2), (z[..., 0] ** 2 - z[..., 2] ** 2) * 2 * z[..., 1],
                  -2 * z[..., 2] * (1 + z[..., 1] ** 2)], -1)
    return g - (g * z).sum(-1, keepdims=True) * z


def period(E):
    e = abs(E)
    th0 = np.arccos((1 - e) ** 0.25)
    th = np.pi / 2 - (np.pi / 2 - th0) * np.cos((np.arange(200000) + 0.5) / 200000 * np.pi)
    al = 0.5 * np.arccos(np.clip(e / (1 - np.cos(th) ** 4), -1, 1))
    z = np.stack([np.sin(th) * np.cos(al), np.cos(th), np.sin(th) * np.sin(al)], -1)
    d = np.linalg.norm(np.diff(z, axis=0), axis=1)
    mid = (z[1:] + z[:-1]) / 2
    mid /= np.linalg.norm(mid, axis=1)[:, None]
    return 2 * (d / np.linalg.norm(gradb(mid), axis=1)).sum()


nt, nq = 2 * ((l1 + 14) // 2), (l1 + 14) // 2
x, w = np.polynomial.legendre.leggauss(nt)
x, w = x[nt // 2:], 2 * w[nt // 2:]
ph = (np.arange(nq) + 0.5) * np.pi / (2 * nq)
X2, PH = [a.ravel() for a in np.meshgrid(x, ph, indexing='ij')]
Q = np.repeat(w, nq) * 2 * np.pi / nq
S = np.sqrt(1 - X2 ** 2)
fq = f(np.stack([S * np.sin(PH), X2, S * np.cos(PH)], -1))
rows, rg = [], np.random.default_rng(3)
RAD = 10.0
for kind, par_m, par_l in [('cos', 0, 0), ('sin', 1, 0)]:
    Y, ls = basis(X2, PH, kind, par_m, par_l)
    M = Q * np.exp(2 * eps * fq)
    A = Y * np.sqrt(M)[:, None]
    B = A.T @ A
    lam, V = eigh(np.diag(ls * (ls + 1)), B, subset_by_value=((n - 0.5) ** 2, (n + 0.5) ** 2))
    r = np.sqrt(lam)
    dens = (Y @ V) ** 2 * M[:, None]
    E = (dens * fq[:, None]).sum(0) / dens.sum(0)
    spread = [(V[(ls < l0 + 6) | (ls > l1 - 6), k] ** 2).sum() for k in range(len(r))]
    print('block', kind, par_m, par_l, 'size', len(ls), 'eigenvalues', len(r), 'weight near the ends of the band %.1e' % max(spread), flush=True)
    good = [k for k in range(len(r)) if 0.2 < abs(E[k]) < 0.8]
    pts, tag = [], []
    for k in good:
        T, cnt = period(E[k]), 0
        while cnt < 8:
            p = rg.normal(size=3)
            p /= np.linalg.norm(p)
            if abs(p[1]) < 0.35 or abs(p[0] * p[2]) < 0.15:
                continue
            e1 = np.cross(p, [0, 1.0, 0])
            e1 /= np.linalg.norm(e1)
            e2 = np.cross(p, e1)
            t = np.linspace(0, 2 * np.pi, 20001)
            v = b(np.outer(np.cos(t), e1) + np.outer(np.sin(t), e2)) - E[k]
            i = np.nonzero(v[:-1] * v[1:] < 0)[0]
            if len(i) != 4:
                continue
            z = [np.cos(t[j]) * e1 + np.sin(t[j]) * e2 for j in i[:2]]
            sl = np.array([abs(v[j + 1] - v[j]) / (t[1] - t[0]) for j in i[:2]])
            if abs(z[0] @ z[1]) > 0.85:
                continue
            kk = r[k] * np.exp(eps * f(p))
            y = rg.uniform(-1, 1, (500, 2))
            y = y[(y ** 2).sum(1) < 1] * RAD / kk
            ny = np.linalg.norm(y, axis=1)[:, None]
            q = p * np.cos(ny) + (y[:, :1] * e1 + y[:, 1:] * e2) * np.sin(ny) / ny
            pts.append(q)
            d = 2 * np.pi / T / (4 * np.pi ** 2 * sl) * np.exp(-2 * eps * f(p))
            a0 = np.array([np.arctan2(np.cross(z_, p) @ e2, np.cross(z_, p) @ e1) for z_ in z])
            tag.append((k, y, kk, d, a0))
            cnt += 1
    allp = np.vstack(pts)
    val = np.concatenate([basis(c[:, 1], np.arctan2(c[:, 0], c[:, 2]), kind, par_m, par_l)[0] @ V[:, good] for c in np.array_split(allp, 1 + len(allp) // 4000)])
    pos = 0
    for k, y, kk, d, a0 in tag:
        u = val[pos:pos + len(y), good.index(k)]
        pos += len(y)

        def fit(a):
            D = kk * (np.outer(y[:, 0], np.cos(a)) + np.outer(y[:, 1], np.sin(a)))
            G = np.hstack([np.cos(D), np.sin(D)])
            c = np.linalg.lstsq(G, u, rcond=None)[0]
            return G @ c - u, c[:2] ** 2 + c[2:] ** 2
        sol = least_squares(lambda a: fit(a)[0], a0, bounds=(a0 - 0.3, a0 + 0.3))
        res, amp2 = fit(sol.x)
        rows.append((np.sqrt((res ** 2).mean() / (u ** 2).mean()), *(amp2 / (2 * d)), np.abs(sol.x - a0).max(), np.log(amp2[0] / amp2[1]), np.log(d[0] / d[1])))
R = np.array(rows)
qu = lambda c: 'median %.3f, quartiles %.3f, %.3f' % (np.median(c), *np.percentile(c, [25, 75]))
print('eps', eps, 'n', n, 'l from', l0, 'to', l1, 'points', len(R), 'radius of the discs in units 1/k:', RAD)
print('relative residual of the two-wave fit:', qu(R[:, 0]))
print('change of the directions from the prediction (radians):', qu(R[:, 3]))
print('squared amplitude / (2 d_j):', qu(R[:, 1:3].ravel()))
print('log of the ratio of the squared amplitudes: correlation with log(d_1/d_2) %.2f, slope of the regression line through 0: %.2f' % (np.corrcoef(R[:, 4], R[:, 5])[0, 1], (R[:, 4] * R[:, 5]).sum() / (R[:, 5] ** 2).sum()))
print('difference of the two logs:', qu(R[:, 4] - R[:, 5]))
