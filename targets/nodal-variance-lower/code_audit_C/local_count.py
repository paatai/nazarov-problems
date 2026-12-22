# Curated by Paata Ivanisvili
"""Number N_rho of nodal components of diameter <= rho/n (sphere) or <= rho per unit area (plane wave + T cos(y_1+phi)).

A closed nodal curve gamma of small diameter is the outer boundary of exactly one nodal domain, and this domain has
the same diameter.  So nodal domains of small diameter are counted.  Domains: signs on a triangulated grid; diameters:
largest width of the set of zero crossings on the grid edges over many directions."""
import sys
import time
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

STR = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])      # triangulation, the same for both signs


def widths(P, lab, U, nl):
    """P: points (K,d), lab: labels 0..nl-1, U: directions; largest width for every label (0 if no point)"""
    o = np.argsort(lab, kind='stable'); lab = lab[o]; Q = P[o] @ U.T
    st = np.flatnonzero(np.r_[True, lab[1:] != lab[:-1]])
    w = (np.maximum.reduceat(Q, st, axis=0) - np.minimum.reduceat(Q, st, axis=0)).max(1)
    out = np.zeros(nl); out[lab[st]] = w
    return out


class Sphere:
    def __init__(self, n, ppw=20):
        self.n = n
        self.Nt = Nt = int(np.ceil(ppw * n / 2)); self.Np = Np = 2 * Nt
        self.th = th = (np.arange(Nt) + 0.5) * np.pi / Nt
        # normalised associated Legendre functions, sum_m |Y_m|^2 = 1
        ct, st = np.cos(th), np.sin(th)
        prev = np.zeros((n + 1, Nt)); cur = np.zeros((n + 1, Nt)); cur[0] = 1
        smm = 1.0; mm = np.arange(n + 1)
        for l in range(1, n + 1):
            k = mm[:l]
            den = np.sqrt(l * l - k * k * 1.0)[:, None]
            c2 = np.sqrt(np.maximum((l - 1.0) ** 2 - k * k, 0))[:, None]
            new = np.zeros((n + 1, Nt))
            new[:l] = ((2 * l - 1.0) * ct * cur[:l] - c2 * prev[:l]) / den
            smm *= np.sqrt((2 * l - 1.0) / (2 * l))
            new[l] = smm * st ** l
            prev, cur = cur, new
        self.P = cur
        self.ph = np.arange(Np) * 2 * np.pi / Np
        i = np.arange(150) + 0.5
        z = 1 - i / 150; r = np.sqrt(1 - z * z); a = np.pi * (1 + 5 ** 0.5) * i
        self.U = np.stack([r * np.cos(a), r * np.sin(a), z], 1)

    def sample(self, rng):
        n = self.n
        c = np.zeros((self.Np // 2 + 1, self.Nt), complex)
        a = (rng.standard_normal(n + 1) + 1j * rng.standard_normal(n + 1)) / np.sqrt(2)
        a[0] = rng.standard_normal()
        c[: n + 1] = a[:, None] * self.P
        f = (np.fft.irfft(c, n=self.Np, axis=0) * self.Np).T
        return f, a[0].real, (-1) ** n * a[0].real

    def xyz(self, th, ph):
        return np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], 1)

    def diameters(self, f, north, south):
        Nt, Np = f.shape
        pos = f > 0
        L1, k1 = ndimage.label(pos, STR); L2, k2 = ndimage.label(~pos, STR)
        L = np.where(pos, L1 - 1, L2 - 1 + k1); nl = k1 + k2
        e, g = [], []
        # seam: neighbours (i,Np-1)-(i,0) and the diagonal of the triangulation (i,Np-1)-(i+1,0)
        for a, b in ((L[:, -1], L[:, 0]), (L[:-1, -1], L[1:, 0])):
            pa, pb = (a < k1), (b < k1)
            s = pa == pb
            e.append(a[s]); g.append(b[s])
        for row, val in ((0, north), (-1, south)):
            r = np.unique(L[row][pos[row] == (val > 0)])
            if len(r) > 1:
                e.append(np.repeat(r[0], len(r) - 1)); g.append(r[1:])
        e = np.concatenate(e); g = np.concatenate(g)
        nc, l = connected_components(coo_matrix((np.ones(len(e)), (e, g)), shape=(nl, nl)), directed=False)
        L = l[L]
        # zero crossings on the edges
        f2 = np.concatenate([f, f[:, :1]], 1); LL = np.concatenate([L, L[:, :1]], 1)
        i, j = np.nonzero((f2[:, 1:] > 0) != (f2[:, :-1] > 0))
        t = f2[i, j] / (f2[i, j] - f2[i, j + 1])
        A = self.xyz(self.th[i], (j + t) * 2 * np.pi / Np); la, lb = LL[i, j], LL[i, j + 1]
        i, j = np.nonzero((f[1:] > 0) != (f[:-1] > 0))
        t = f[i, j] / (f[i, j] - f[i + 1, j])
        B = self.xyz(self.th[0] + (i + t) * np.pi / Nt, self.ph[j]); lc, ld = L[i, j], L[i + 1, j]
        X = np.vstack([A, A, B, B]); lab = np.concatenate([la, lb, lc, ld])
        w = widths(X, lab, self.U, nc)
        return 2 * np.arcsin(np.minimum(w / 2, 1)), nc


def sphere(n, k, seed, rhos=(6, 8, 12, 20), ppw=20):
    S = Sphere(n, ppw); rng = np.random.default_rng(seed)
    M = np.zeros((k, len(rhos) + 1)); t = time.time()
    for s in range(k):
        d, nc = S.diameters(*S.sample(rng))
        M[s, :-1] = [(d <= r / n).sum() for r in rhos]; M[s, -1] = nc - 1
    v = M.var(0, ddof=1) / n ** 2
    m4 = ((M - M.mean(0)) ** 4).mean(0) / M.var(0) ** 2
    print("n=%d, %d samples (%d pts/wavelength), %.0f s" % (n, k, ppw, time.time() - t))
    for r, a, b, c in zip(list(rhos) + ["all"], M.mean(0) / n ** 2, v, m4):
        print("   rho=%s: mean/n^2 = %.4f, Var/n^2 = %.4f +- %.4f" % (r, a, b, b * np.sqrt(max(c - 1, 0) / k)), flush=True)


class Plane:
    def __init__(self, side=110.0, h=0.3, J=600):
        self.x = np.arange(0, side, h); self.h = h; self.J = J; self.side = side
        a = np.arange(48) * np.pi / 48
        self.U = np.stack([np.cos(a), np.sin(a)], 1)

    def field(self, rng):
        th = 2 * np.pi * (np.arange(self.J) + rng.random()) / self.J
        c = (rng.standard_normal(self.J) + 1j * rng.standard_normal(self.J)) / np.sqrt(self.J)
        return ((np.exp(1j * np.outer(self.x, np.cos(th))) * c) @ np.exp(1j * np.outer(np.sin(th), self.x))).real

    def count(self, f, rhos, rmax):
        """per unit area: number of domains with diameter <= rho whose lowest crossing (in x) lies in the inner strip"""
        pos = f > 0
        L1, k1 = ndimage.label(pos, STR); L2, k2 = ndimage.label(~pos, STR)
        L = np.where(pos, L1 - 1, L2 - 1 + k1); nl = k1 + k2
        i, j = np.nonzero(pos[:, 1:] != pos[:, :-1]); t = f[i, j] / (f[i, j] - f[i, j + 1])
        A = np.stack([self.x[i], (j + t) * self.h], 1); la, lb = L[i, j], L[i, j + 1]
        i, j = np.nonzero(pos[1:] != pos[:-1]); t = f[i, j] / (f[i, j] - f[i + 1, j])
        B = np.stack([(i + t) * self.h, self.x[j]], 1); lc, ld = L[i, j], L[i + 1, j]
        X = np.vstack([A, A, B, B]); lab = np.concatenate([la, lb, lc, ld])
        w = widths(X, lab, self.U, nl)
        touch = np.zeros(nl, bool)
        for e in (L[0], L[-1], L[:, 0], L[:, -1]):
            touch[e] = True
        o = np.lexsort((X[:, 0], lab)); fl = np.flatnonzero(np.r_[True, lab[o][1:] != lab[o][:-1]])
        ref = np.full((nl, 2), -1.0); ref[lab[o][fl]] = X[o][fl]
        S = self.x[-1]
        inn = (ref[:, 0] > 0.5) & (ref[:, 0] < S - rmax - 0.5) & (ref[:, 1] > rmax + 0.5) & (ref[:, 1] < S - rmax - 0.5) & ~touch & (w > 0)
        ar = (S - rmax - 1) * (S - 2 * rmax - 1)
        return np.array([(inn & (w <= r)).sum() for r in rhos]) / ar


def plane(k, seed, Ts, rhos=(6, 8, 12)):
    Q = Plane(); rng = np.random.default_rng(seed); t0 = time.time()
    R = np.zeros((k, len(Ts), len(rhos)))
    for s in range(k):
        g = Q.field(rng); ph = 2 * np.pi * rng.random(); a = 2 * np.pi * rng.random()
        c = np.cos(np.add.outer(np.cos(a) * Q.x, np.sin(a) * Q.x) + ph)
        for q, T in enumerate(Ts):
            R[s, q] = Q.count(g + T * c, rhos, max(rhos))
    print("plane wave + T cos: %d boxes, %.0f s; densities nu_rho(T) and nu_rho(T)-nu_rho(0)" % (k, time.time() - t0))
    for q, T in enumerate(Ts):
        d = R[:, q] - R[:, 0]
        print("  T=%.2f " % T, "  ".join("rho=%d: %.5f +- %.5f (diff %+.5f +- %.5f)" % (
            r, R[:, q, i].mean(), R[:, q, i].std() / np.sqrt(k), d[:, i].mean(), d[:, i].std() / np.sqrt(k)) for i, r in enumerate(rhos)), flush=True)


def fit(k, seed, Ts=(0, 0.6, 0.75, 0.9, 1.0, 1.1, 1.2), rhos=(6, 8, 12, 20)):
    """[T^4] nu_rho from differences with common random numbers: least squares a T^4 + b T^6 + c T^8; b_4 = 64 a"""
    Q = Plane(side=130.0); rng = np.random.default_rng(seed); t0 = time.time()
    R = np.zeros((k, len(Ts), len(rhos)))
    for s in range(k):
        g = Q.field(rng); ph = 2 * np.pi * rng.random(); a = 2 * np.pi * rng.random()
        c = np.cos(np.add.outer(np.cos(a) * Q.x, np.sin(a) * Q.x) + ph)
        for q, T in enumerate(Ts):
            R[s, q] = Q.count(g + T * c, rhos, max(rhos))
    d = R[:, 1:] - R[:, :1]
    t = np.array(Ts[1:]); X = np.stack([t ** 4, t ** 6, t ** 8], 1)
    sd = d.std(0)
    print("fit: %d boxes, %.0f s" % (k, time.time() - t0))
    for i, r in enumerate(rhos):
        W = 1 / sd[:, i] ** 2
        H = np.linalg.solve((X.T * W) @ X, X.T * W)
        est = d[:, :, i] @ H.T
        a, e = est.mean(0), est.std(0) / np.sqrt(k)
        print("  rho=%d: nu(0)=%.5f, differences %s; [T^4]nu = %.5f +- %.5f, b_4 = %.4f +- %.4f, b_4^2 = %.5f" % (
            r, R[:, 0, i].mean(), np.round(d[:, :, i].mean(0), 5), a[0], e[0], 64 * a[0], 64 * e[0], (64 * a[0]) ** 2), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "fit":
        fit(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "sphere":
        sphere(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), ppw=int(sys.argv[5]) if len(sys.argv) > 5 else 20)
    else:
        plane(int(sys.argv[2]), int(sys.argv[3]), [0, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0])
