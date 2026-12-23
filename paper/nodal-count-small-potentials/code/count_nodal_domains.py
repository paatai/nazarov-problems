# Curated by Paata Ivanisvili
"""Numerical evidence for the paper "Small potentials on the sphere and eigenfunctions with few nodal domains" (not used in the proofs).

Number of nodal domains of the real eigenfunctions of Pi_n V Pi_n on the spherical harmonics of degree n, where V = V_0 is the even polynomial
whose mean over great circles is b_p = (w1^2 - w3^2)(1 + w2^2 + ... + w2^(2p-2)).
Method: polar axis e2, V = sin(theta)^2 h_p(cos theta) cos(2 phi); Pi_n V Pi_n splits into four tridiagonal blocks (cos/sin, m even/odd).
The function is sampled on a grid with ppw points per wavelength 2 pi/n; grid points of equal sign are joined; at a grid cell with alternating
signs the sign of the bilinear interpolation at its saddle point decides (exact crossings, which occur by symmetry, are not joined).
Regions with |f| <= 1e-10 max|f| are not counted; their share of the area of the sphere is printed.

usage: count_nodal_domains.py n p ppw step            every step-th eigenfunction, ordered by the eigenvalue of Pi_n V Pi_n
       count_nodal_domains.py n 0 ppw samples random  Gaussian random spherical harmonics"""
import sys
import time
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def coefficients(p):
    g = []
    for k in range(p):
        if k == 0:
            g.append([F(-1, 2)])
            continue
        I = F(comb(2*k, k), 4**k)/(2*k+2)
        q = [F(0)]*(k+1)
        for m in range(k):
            t = F((-1)**m*comb(k-1, m))
            q[m] += -t*I
            q[m+1] += (2*k+1)*t*I
        g.append(q)
    rest, out = [F(1)]*p, [F(0)]*p
    for k in range(p-1, -1, -1):
        out[k] = rest[k]/g[k][k]
        for m in range(k+1):
            rest[m] -= out[k]*g[k][m]
    return out


def h_values(p, x):
    """sum c_k x^(2k), exact rational arithmetic on the binary values of x (no cancellation)"""
    co = coefficients(p)
    res = []
    for v in x:
        y, s = F(float(v)).limit_denominator(10**9)**2, F(0)
        for c in reversed(co):
            s = s*y+c
        res.append(float(s))
    return np.array(res)


def legendre(n, x):
    """Theta[m] = normalised associated Legendre function of degree n (int Theta^2 dx = 1), m = 0..n"""
    s = np.sqrt(1-x*x)
    T = np.zeros((n+1, len(x)))
    lead = np.full(len(x), np.sqrt(.5))
    for m in range(n+1):
        if m:
            lead = lead*s*np.sqrt((2*m+1)/(2*m))
        a, b = np.zeros(len(x)), lead
        for l in range(m+1, n+1):
            A = np.sqrt((4*l*l-1)/(l*l-m*m))
            B = np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)) if l-1 > m else 0.
            a, b = b, A*(x*b-B*a)
        T[m] = b
    return T


def blocks(n, p):
    x, w = np.polynomial.legendre.leggauss(n+p+4)
    T = legendre(n, x)
    rad = (1-x*x)*h_values(p, x)*w
    out = []
    for kind in ("c", "s"):
        for par in (0, 1):
            ms = [m for m in range(par, n+1, 2) if not (kind == "s" and m == 0)]
            H = np.zeros((len(ms), len(ms)))
            for i in range(len(ms)-1):
                m, k = ms[i], ms[i+1]
                H[i, i+1] = H[i+1, i] = np.sum(T[m]*T[k]*rad)*(np.sqrt(.5) if m == 0 else .5)
            if par == 1:
                H[0, 0] = np.sum(T[1]**2*rad)*(.5 if kind == "c" else -.5)
            e, v = np.linalg.eigh(H)
            out += [(e[j], kind, ms, v[:, j]) for j in range(len(ms))]
    return sorted(out, key=lambda t: t[0])


class Counter:
    def __init__(self, n, ppw):
        self.n = n
        self.Nt, self.Np = n*ppw//2, n*ppw
        th = (np.arange(self.Nt)+.5)*np.pi/self.Nt
        self.T = legendre(n, np.cos(th))
        self.w = np.sin(th)/np.sin(th).sum()  # area weights of the rows
        ph = (np.arange(self.Np)+.5)*2*np.pi/self.Np
        m = np.arange(n+1)[:, None]
        self.C, self.S = np.cos(m*ph)/np.sqrt(np.pi), np.sin(m*ph)/np.sqrt(np.pi)
        self.C[0] /= np.sqrt(2)
        self.pole = np.sqrt((2*n+1)/2)/np.sqrt(2*np.pi)

    def count(self, cc, cs):
        f = (self.T.T*cc)@self.C+(self.T.T*cs)@self.S
        a = np.abs(f)
        M = a.max()
        pos = f > 0
        lab, k1 = ndimage.label(pos)
        lab2, k2 = ndimage.label(~pos)
        lab = np.where(pos, lab, lab2+k1)-1
        K = k1+k2
        e = [np.stack([lab[:, 0], lab[:, -1]])[:, pos[:, 0] == pos[:, -1]]]
        # cells with alternating corners (periodic in phi)
        g, q, L = np.concatenate([f, f[:, :1]], 1), np.concatenate([pos, pos[:, :1]], 1), np.concatenate([lab, lab[:, :1]], 1)
        s00, s01, s10, s11 = q[:-1, :-1], q[:-1, 1:], q[1:, :-1], q[1:, 1:]
        i, j = np.nonzero((s00 == s11) & (s01 == s10) & (s00 != s01))
        d = g[i, j]*g[i+1, j+1]-g[i, j+1]*g[i+1, j]
        size = np.maximum(np.abs(g[i, j]), np.abs(g[i, j+1]))+np.maximum(np.abs(g[i+1, j]), np.abs(g[i+1, j+1]))
        c1, c2 = d > 1e-12*M*size, d < -1e-12*M*size
        e.append(np.stack([L[i, j][c1], L[i+1, j+1][c1]]))
        e.append(np.stack([L[i, j+1][c2], L[i+1, j][c2]]))
        for row, val in ((0, cc[0]*self.pole), (-1, cc[0]*self.pole*(-1)**self.n)):
            if abs(val) > 1e-10*M:
                u = np.unique(lab[row][pos[row] == (val > 0)])
                if len(u):
                    e.append(np.stack([np.full(len(u), u[0]), u]))
        e = np.concatenate(e, 1)
        _, comp = connected_components(coo_matrix((np.ones(e.shape[1], np.int8), (e[0], e[1])), shape=(K, K)), directed=False)
        big = np.bincount(lab[a > 1e-10*M].ravel(), minlength=K) > 0
        return len(np.unique(comp[big])), float(np.mean(a <= 1e-10*M, axis=1)@self.w)


if __name__ == "__main__":
    n, p, ppw, step = map(int, sys.argv[1:5])
    t0 = time.time()
    C = Counter(n, ppw)
    if len(sys.argv) > 5:
        rng = np.random.default_rng(1)
        d = []
        for _ in range(step):
            cs = rng.normal(size=n+1)
            cs[0] = 0
            d.append(C.count(rng.normal(size=n+1), cs)[0]/n**2)
        print(f"random harmonics n={n}: {step} samples, D/n^2 mean {np.mean(d):.4f}, min {min(d):.4f}, max {max(d):.4f} [{time.time()-t0:.0f}s]", flush=True)
        sys.exit()
    ev = blocks(n, p)
    res = []
    for e, kind, ms, v in ev[::step]:
        cc, cs = np.zeros(n+1), np.zeros(n+1)
        (cc if kind == "c" else cs)[ms] = v
        D, small = C.count(cc, cs)
        res.append((e, D, small))
    r = np.array(res)
    d = r[:, 1]/n**2
    print(f"V_p, p={p}, n={n}, {ppw} points per wavelength, {len(r)} of {len(ev)} eigenfunctions, shifts in [{ev[0][0]:.3f},{ev[-1][0]:.3f}]: D/n^2 mean {d.mean():.4f}, "
          f"median {np.median(d):.4f}, 75% {np.quantile(d,.75):.4f}, 90% {np.quantile(d,.9):.4f}, max {d.max():.4f}; share with D/n^2 < 0.03: {np.mean(d<.03):.2f}; "
          f"share of the sphere (by area) not counted: mean {r[:,2].mean():.4f}, max {r[:,2].max():.4f} [{time.time()-t0:.0f}s]", flush=True)
    for a, b in ((-1.1, -.9), (-.9, -.5), (-.5, -.1), (-.1, .1), (.1, .5), (.5, .9), (.9, 1.1)):
        m = (r[:, 0] >= a) & (r[:, 0] < b)
        if m.any():
            print(f"    shift in [{a},{b}): {m.sum():3d} functions, D/n^2 mean {d[m].mean():.4f}, max {d[m].max():.4f}; D/n mean {r[m,1].mean()/n:.2f}", flush=True)
