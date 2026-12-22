# Curated by Paata Ivanisvili
"""Sanity test for targets/nodal-count-perturbed-metrics (evidence only; not used in the proofs).

Eigenfunctions of the metric g = exp(2 eps f) g_0 on the unit sphere, f = (8/3)(x_3^4 - x_1^4), whose mean over great circles is
b_2(w) = (w_1^2 - w_3^2)(1 + w_2^2).  In dimension two the equation is  -Delta_0 u = lambda exp(2 eps f) u.
With the polar axis e_2:  f = -(8/3) sin(theta)^4 cos(2 phi),  exp(2 eps f) = sum_j (-1)^j I_j(z) (2 - delta_j0) cos(2 j phi),  z = (16/3) eps sin^4.
Galerkin method in spherical harmonics of degree <= L, split into the 8 symmetry classes (cos/sin, parity of m, parity of l-m).
Nodal domains are counted on a grid (grid points of equal sign are joined; in a cell with alternating signs the sign of the bilinear
interpolation at its saddle decides).

usage: metric_nodal_count.py eps n L ppw step        all classes; every step-th eigenfunction with sqrt(lambda) in [n-1, n+1]
"""
import sys
import time
import numpy as np
from scipy import ndimage
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import ive


def legendre_all(L, x):
    """T[m][l-m] = normalised associated Legendre function (int over [-1,1] of the square = 1)"""
    s = np.sqrt(1-x*x)
    lead = np.full(len(x), np.sqrt(.5))
    out = []
    for m in range(L+1):
        if m:
            lead = lead*s*np.sqrt((2*m+1)/(2*m))
        rows = [lead]
        a, b = np.zeros(len(x)), lead
        for l in range(m+1, L+1):
            A = np.sqrt((4*l*l-1)/(l*l-m*m))
            B = np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)) if l-1 > m else 0.
            a, b = b, A*(x*b-B*a)
            rows.append(b)
        out.append(np.array(rows))
    return out


def coeff(j, z):
    """(1/2pi) int exp(2 eps f) cos(2 j phi) d phi"""
    return (-1)**j*ive(j, z)*np.exp(z)


def class_problem(eps, L, kind, par_m, par_l, jmax=8):
    x, w = np.polynomial.legendre.leggauss(L+40)
    T = legendre_all(L, x)
    z = 16/3*eps*(1-x*x)**2
    a = [coeff(j, z) for j in range(jmax+1)]
    ms = [m for m in range(par_m, L+1, 2) if not (kind == "s" and m == 0)]
    idx, off = [], {}
    for m in ms:
        ls = np.arange(m+par_l, L+1, 2)
        off[m] = (len(idx), len(ls))
        idx += [(int(l), m) for l in ls]
    n = len(idx)
    B = np.zeros((n, n))
    for m in ms:
        o, c = off[m]
        if c == 0:
            continue
        Tm = T[m][par_l::2]
        for k in ms:
            if k < m or (k-m)//2 > jmax:
                continue
            o2, c2 = off[k]
            if c2 == 0:
                continue
            E = a[(k-m)//2].copy()
            if (k+m)//2 <= jmax and m > 0:
                E = E + (a[(k+m)//2] if kind == "c" else -a[(k+m)//2])
            if m == 0 and k > 0:
                E = E*np.sqrt(2)
            block = (Tm*(w*E))@T[k][par_l::2].T
            B[o:o+c, o2:o2+c2] = block
            B[o2:o2+c2, o:o+c] = block.T
    A = np.diag([l*(l+1.) for l, m in idx])
    return A, B, idx


class Counter:
    def __init__(self, L, n, ppw):
        self.L = L
        self.Nt, self.Np = n*ppw//2, n*ppw
        th = (np.arange(self.Nt)+.5)*np.pi/self.Nt
        self.T = legendre_all(L, np.cos(th))
        ph = (np.arange(self.Np)+.5)*2*np.pi/self.Np
        m = np.arange(L+1)[:, None]
        self.C, self.S = np.cos(m*ph)/np.sqrt(np.pi), np.sin(m*ph)/np.sqrt(np.pi)
        self.C[0] /= np.sqrt(2)

    def field(self, kind, idx, v):
        rad = np.zeros((self.L+1, self.Nt))
        for (l, m), c in zip(idx, v):
            if abs(c) > 1e-14:
                rad[m] += c*self.T[m][l-m]
        return rad.T@(self.C if kind == "c" else self.S)

    def count(self, f):
        a = np.abs(f)
        M = a.max()
        pos = f > 0
        lab, k1 = ndimage.label(pos)
        lab2, k2 = ndimage.label(~pos)
        lab = np.where(pos, lab, lab2+k1)-1
        K = k1+k2
        e = [np.stack([lab[:, 0], lab[:, -1]])[:, pos[:, 0] == pos[:, -1]]]
        g = np.concatenate([f, f[:, :1]], 1)
        q = np.concatenate([pos, pos[:, :1]], 1)
        G = np.concatenate([lab, lab[:, :1]], 1)
        s00, s01, s10, s11 = q[:-1, :-1], q[:-1, 1:], q[1:, :-1], q[1:, 1:]
        i, j = np.nonzero((s00 == s11) & (s01 == s10) & (s00 != s01))
        d = g[i, j]*g[i+1, j+1]-g[i, j+1]*g[i+1, j]
        size = np.maximum(np.abs(g[i, j]), np.abs(g[i, j+1]))+np.maximum(np.abs(g[i+1, j]), np.abs(g[i+1, j+1]))
        c1, c2 = d > 1e-10*M*size, d < -1e-10*M*size
        e.append(np.stack([G[i, j][c1], G[i+1, j+1][c1]]))
        e.append(np.stack([G[i, j+1][c2], G[i+1, j][c2]]))
        for row in (0, -1):  # near the poles: join equal signs along the first and last row if the row has one sign
            if pos[row].all() or not pos[row].any():
                u = np.unique(lab[row])
                e.append(np.stack([np.full(len(u), u[0]), u]))
        e = np.concatenate(e, 1)
        _, comp = connected_components(coo_matrix((np.ones(e.shape[1], np.int8), (e[0], e[1])), shape=(K, K)), directed=False)
        big = np.bincount(lab[a > 1e-9*M].ravel(), minlength=K) > 0
        return len(np.unique(comp[big]))


if __name__ == "__main__":
    eps = float(sys.argv[1])
    n, L, ppw, step = map(int, sys.argv[2:6])
    t0 = time.time()
    C = Counter(L, n, ppw)
    x, w = np.polynomial.legendre.leggauss(200)
    area = 4*np.pi*np.sum(w*coeff(0, 16/3*eps*(1-x*x)**2))/2
    res = []
    for kind in ("c", "s"):
        for pm in (0, 1):
            for pl in (0, 1):
                A, B, idx = class_problem(eps, L, kind, pm, pl)
                lam, V = eigh(A, B, subset_by_value=((n-1.)**2, (n+1.)**2))
                for q in range(0, len(lam), step):
                    N = C.count(C.field(kind, idx, V[:, q]))
                    res.append((np.sqrt(lam[q]), kind, pm, pl, N, N/(lam[q]*area/(4*np.pi))))
                print(f"# class {kind}{pm}{pl}: size {len(idx)}, {len(lam)} eigenvalues in the window, {time.time()-t0:.0f} s", flush=True)
    res.sort()
    for r in res:
        print("sqrt(lambda) %8.4f  class %s%d%d  D = %5d  D/(lambda Area/4pi) = %.4f" % r)
    v = np.array([r[5] for r in res])
    print(f"eps = {eps}, n = {n}, L = {L}, ppw = {ppw}: {len(v)} eigenfunctions, mean {v.mean():.4f}, median {np.median(v):.4f}, max {v.max():.4f}")
