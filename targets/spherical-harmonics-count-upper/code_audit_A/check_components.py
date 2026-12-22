"""Audit of Theorem 1, Lemmas 1.2 and 1.3, Corollary 2 (c) (evidence only).
Nodal lines of spherical harmonics on a subdivided icosahedron (marching triangles): number of components, length of each
component, total length.  Compared with 2 pi n, 2 pi sin(theta_n), n / sin(theta_n), and the parity of n."""
import numpy as np
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(1)


def icosphere(k):
    t = (1 + 5 ** 0.5) / 2
    v = np.array([[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]], float)
    f = np.array([[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]])
    v /= np.linalg.norm(v, axis=1)[:, None]
    for _ in range(k):
        e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
        u, inv = np.unique(e, axis=0, return_inverse=True); inv = inv.reshape(-1)
        m = v[u[:, 0]] + v[u[:, 1]]; m /= np.linalg.norm(m, axis=1)[:, None]
        n = len(v); F = len(f); a, b, c = n + inv[:F], n + inv[F:2 * F], n + inv[2 * F:]
        v = np.vstack([v, m])
        f = np.vstack([np.c_[f[:, 0], a, c], np.c_[f[:, 1], b, a], np.c_[f[:, 2], c, b], np.c_[a, b, c]])
    return v, f


V, F = icosphere(7)
# a fixed random rotation, so that the mesh has no special position
Qr = np.linalg.qr(rng.normal(size=(3, 3)))[0]; V = V @ Qr
E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1)
EU, inv = np.unique(E, axis=0, return_inverse=True); FE = inv.reshape(-1).reshape(3, -1).T
ct = V[:, 2]; st = np.sqrt(1 - ct ** 2); ph = np.arctan2(V[:, 1], V[:, 0])


def basis(n):
    """L^2-normalised P_n^m(cos theta), m = 0..n, by the stable recursion in the degree"""
    P = np.zeros((n + 1, len(V)))
    pmm = np.full(len(V), np.sqrt(1 / (4 * np.pi)))
    for m in range(n + 1):
        if m > 0:
            pmm = pmm * np.sqrt((2 * m + 1) / (2 * m)) * st
        a, b = np.zeros_like(pmm), pmm
        for l in range(m + 1, n + 1):
            A = np.sqrt((4 * l * l - 1) / (l * l - m * m)); B = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
            a, b = b, A * (ct * b - B * a)
        P[m] = b
    return P


def nodal(f):
    f = np.where(f == 0, 1e-300, f)
    s = f > 0
    cut = s[EU[:, 0]] != s[EU[:, 1]]
    w = np.zeros(len(EU)); i, j = EU[cut].T
    lam = f[i] / (f[i] - f[j]); pt = np.zeros((len(EU), 3)); pt[cut] = V[i] + lam[:, None] * (V[j] - V[i])
    T = cut[FE]; k = T.sum(1) == 2
    fe = FE[k]; t = T[k]
    first = np.argmax(t, axis=1); last = 2 - np.argmax(t[:, ::-1], axis=1)
    a, b = fe[np.arange(len(fe)), first], fe[np.arange(len(fe)), last]
    L = np.linalg.norm(pt[a] - pt[b], axis=1)
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    ids = np.flatnonzero(cut); back = -np.ones(len(EU), int); back[ids] = np.arange(len(ids))
    nc, lab = connected_components(coo_matrix((np.ones(len(a)), (back[a], back[b])), shape=(len(ids), len(ids))), directed=False)
    return nc, np.bincount(lab[back[a]], weights=L, minlength=nc)


def theta(n):
    return np.arccos(leggauss(n)[0].max())


if __name__ == '__main__':
    print('n | random harmonics: max N, bound n/sin(theta_n) (odd: 1+(n-1)/sin); max length/(2 pi n); min component length/(2 pi sin theta_n); parity ok; odd n: longest component/(2 pi)')
    for n in (2, 3, 4, 5, 6, 8, 11, 14, 20, 25):
        P = basis(n); th = theta(n); mN = 0; mL = 0; mn = 9; par = True; lo = 9
        for r in range(60 if n < 12 else 25):
            c = rng.normal(size=n + 1) * (rng.random(n + 1) < rng.choice([1, 0.4])) ; d = rng.normal(size=n + 1)
            if not c.any(): c[0] = 1
            f = sum(P[m] * (c[m] * np.cos(m * ph) + (d[m] * np.sin(m * ph) if m else 0)) for m in range(n + 1))
            N, L = nodal(f); mN = max(mN, N); mL = max(mL, L.sum() / (2 * np.pi * n)); mn = min(mn, L.min() / (2 * np.pi * np.sin(th))); par &= (N - n) % 2 == 0
            if n % 2: lo = min(lo, L.max() / (2 * np.pi))
        b = n / np.sin(th) if n % 2 == 0 else 1 + (n - 1) / np.sin(th)
        print(f'{n:3d} | {mN:4d}  {b:8.2f}   {mL:.4f}   {mn:.4f}   {par}   {"" if n % 2 == 0 else "%.3f" % lo}', flush=True)
    print('zonal harmonics: N, shortest component / (2 pi sin theta_n)')
    for n in (3, 4, 9, 16):
        N, L = nodal(basis(n)[0]); print('  ', n, N, '%.4f' % (L.min() / (2 * np.pi * np.sin(theta(n)))))
    n = 4; P4 = (35 * ct ** 4 - 30 * ct ** 2 + 3) / 8
    f = st ** 2 * (7 * ct ** 2 - 1) * np.cos(2 * ph) - 0.05 * st ** 4 * np.cos(4 * ph) + 0.004 * P4
    N, L = nodal(f); print('degree 4 example: N =', N, ' lengths / (2 pi sin theta_4):', np.round(np.sort(L) / (2 * np.pi * np.sin(theta(4))), 3))
    # perturbed separable harmonics Y_{n,n/2} - eps sin^n cos(n phi) + small zonal term
    for n in (6, 8, 12):
        P = basis(n); m = n // 2
        for e1 in (0.02, 0.005):
            f = P[m] * np.cos(m * ph) - e1 * P[n] * np.cos(n * ph) + (1e-4 if m % 2 == 0 else 0) * P[0]
            N, L = nodal(f); print(f'  n={n} m={m} eps={e1}: N = {N}, m(n-m+1) = {m * (n - m + 1)}, bound {n / np.sin(theta(n)):.2f}, min length ratio {L.min() / (2 * np.pi * np.sin(theta(n))):.3f}')
