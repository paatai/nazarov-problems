# Curated by Paata Ivanisvili
"""Independent tools for the hostile audit A of targets/nodal-count-small-potentials.

* multiplication by x1, x2, x3 in the orthonormal basis of real spherical harmonics (degrees l0..l1);
* -Delta + t V for polynomial V, in the span of the degrees n-L..n+L (L = 0: the compression Pi_n V Pi_n);
* evaluation of eigenfunctions on a latitude-longitude grid (half-shifted, so that the coordinate planes lie between grid lines);
* count of nodal domains.  The two sign sets are labelled with 4-connectivity.  In every grid cell whose corners
  alternate in sign the connection is decided by the value of the function at the saddle point in the cell
  (bilinear position, value by 4 x 4 Lagrange interpolation).  If the value is 0 up to rounding (exact crossing) nothing is connected.
"""
import numpy as np
import scipy.sparse as sp
import scipy.ndimage as ndi


# ---------------------------------------------------------------- matrices
class Basis:
    """Complex harmonics Y_l^m, l0 <= l <= l1, index (l, m)."""

    def __init__(self, l0, l1):
        self.l0, self.l1 = max(l0, 0), l1
        self.off = {}
        k = 0
        for l in range(self.l0, l1 + 1):
            self.off[l] = k
            k += 2 * l + 1
        self.dim = k

    def idx(self, l, m):
        return self.off[l] + l + m


def x_mats(B):
    """x3 and x1 + i x2 (Condon-Shortley phase) as sparse matrices."""
    r3, c3, v3, rp, cp, vp = [], [], [], [], [], []
    for l in range(B.l0, B.l1 + 1):
        m = np.arange(-l, l + 1)
        col = B.off[l] + l + m
        if l + 1 <= B.l1:
            a = np.sqrt(((l + 1.0) ** 2 - m ** 2) / ((2 * l + 1.0) * (2 * l + 3.0)))
            r3.append(B.off[l + 1] + l + 1 + m); c3.append(col); v3.append(a)
            b = -np.sqrt((l + m + 1.0) * (l + m + 2.0) / ((2 * l + 1.0) * (2 * l + 3.0)))
            rp.append(B.off[l + 1] + l + 1 + m + 1); cp.append(col); vp.append(b)
        if l - 1 >= B.l0:
            ok = np.abs(m) <= l - 1
            a = np.sqrt((l ** 2 - m[ok] ** 2) / ((2 * l - 1.0) * (2 * l + 1.0)))
            r3.append(B.off[l - 1] + l - 1 + m[ok]); c3.append(col[ok]); v3.append(a)
            ok = np.abs(m + 1) <= l - 1
            b = np.sqrt((l - m[ok]) * (l - m[ok] - 1.0) / ((2 * l - 1.0) * (2 * l + 1.0)))
            rp.append(B.off[l - 1] + l - 1 + m[ok] + 1); cp.append(col[ok]); vp.append(b)
    cat = np.concatenate
    X3 = sp.csr_matrix((cat(v3), (cat(r3), cat(c3))), shape=(B.dim, B.dim))
    XP = sp.csr_matrix((cat(vp), (cat(rp), cat(cp))), shape=(B.dim, B.dim))
    X1 = 0.5 * (XP + XP.T)
    X2 = (XP - XP.T) / 2j
    return X1.tocsr().astype(complex), X2.tocsr(), X3.astype(complex)


def real_transform(B):
    """Unitary U: columns are the real harmonics (m > 0: cos type, m < 0: sin type) in the complex basis."""
    r, c, v = [], [], []
    for l in range(B.l0, B.l1 + 1):
        r.append(B.idx(l, 0)); c.append(B.idx(l, 0)); v.append(1.0)
        for m in range(1, l + 1):
            s = (-1) ** m
            # conj(Y_l^m) = (-1)^m Y_l^{-m};  sqrt2 Re Y_l^m, sqrt2 Im Y_l^m, multiplied by (-1)^m to remove the phase
            r += [B.idx(l, m), B.idx(l, -m)]; c += [B.idx(l, m)] * 2; v += [s / np.sqrt(2), 1 / np.sqrt(2)]
            r += [B.idx(l, m), B.idx(l, -m)]; c += [B.idx(l, -m)] * 2; v += [s / (1j * np.sqrt(2)), -1 / (1j * np.sqrt(2))]
    return sp.csr_matrix((np.array(v, complex), (r, c)), shape=(B.dim, B.dim))


def poly_V(X, terms):
    """terms: list of (coef, (a1, a2, a3)) for coef * x1^a1 x2^a2 x3^a3."""
    d = X[0].shape[0]
    out = sp.csr_matrix((d, d), dtype=complex)
    for c, (a1, a2, a3) in terms:
        M = sp.identity(d, format="csr", dtype=complex)
        for i, a in enumerate((a1, a2, a3)):
            for _ in range(a):
                M = X[i] @ M
        out = out + c * M
    return out


def hamiltonian(n, terms, t=1.0, L=0):
    """Real symmetric sparse matrix of (-Delta - n(n+1)) + t V on the degrees n-L..n+L (L = 0: t Pi_n V Pi_n); returns (H, Basis)."""
    deg = max(sum(a) for _, a in terms)
    big = Basis(n - L - deg, n + L + deg)
    V = poly_V(x_mats(big), terms)
    U = real_transform(big)
    V = (U.conj().T @ V @ U)
    V = V.real.tocsr() if abs(V.imag).max() < 1e-11 else None
    small = Basis(n - L, n + L)
    keep = np.arange(big.off[small.l0], big.off[small.l0] + small.dim)
    V = V[keep][:, keep]
    diag = np.concatenate([np.full(2 * l + 1, float(l * (l + 1) - n * (n + 1))) for l in range(small.l0, small.l1 + 1)])
    H = sp.diags(diag) + t * V
    return H.tocsr(), small


def parity_classes(B):
    """class index 0..7 of the real harmonics: parities in x1, x2, x3."""
    cl = np.zeros(B.dim, int)
    for l in range(B.l0, B.l1 + 1):
        m = np.arange(-l, l + 1)
        am = np.abs(m)
        px2 = (m < 0).astype(int)
        px1 = (am + (m < 0)) % 2
        px3 = (l + am) % 2
        cl[B.off[l] + l + m] = px1 + 2 * px2 + 4 * px3
    return cl


# ---------------------------------------------------------------- evaluation
def fourier_rows(B, C, theta):
    """C: (dim, nvec) coefficients in the real basis.  Returns Fc, Fs of shape (nvec, len(theta), M+1):
    phi = sum_m Fc[m] cos(m phi) + Fs[m] sin(m phi)."""
    C = np.atleast_2d(C.T).T
    nv, M = C.shape[1], B.l1
    x, s = np.cos(theta), np.sin(theta)
    Fc = np.zeros((nv, len(theta), M + 1)); Fs = np.zeros_like(Fc)
    pmm = np.full(len(theta), np.sqrt(1 / (4 * np.pi)))
    for m in range(0, M + 1):
        if m > 0:
            pmm = pmm * s * np.sqrt((2 * m + 1.0) / (2.0 * m))
        p0 = np.zeros_like(pmm); p1 = pmm
        w = 1.0 if m == 0 else np.sqrt(2.0)
        for l in range(m, M + 1):
            if l > m:
                a = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
                b = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1) ** 2 - 1)) if l - 1 > m else 0.0
                p0, p1 = p1, a * (x * p1 - b * p0)
            if l >= B.l0:
                cc = C[B.idx(l, m)]
                for k in range(nv):
                    if cc[k] != 0.0:
                        Fc[k, :, m] += w * cc[k] * p1
                if m > 0:
                    cs = C[B.idx(l, -m)]
                    for k in range(nv):
                        if cs[k] != 0.0:
                            Fs[k, :, m] += w * cs[k] * p1
    return Fc, Fs


def grid_values(Fc, Fs, Nphi, chunk=512, dtype=np.float32):
    """Values on the longitudes (k+1/2) 2 pi / Nphi for one function."""
    Nt, M1 = Fc.shape
    out = np.empty((Nt, Nphi), dtype)
    m = np.arange(M1)
    ph = np.exp(1j * m * np.pi / Nphi)
    for i in range(0, Nt, chunk):
        z = (Fc[i:i + chunk] - 1j * Fs[i:i + chunk]) * ph * 0.5 * Nphi
        z[:, 0] *= 2
        full = np.zeros((z.shape[0], Nphi // 2 + 1), complex)
        full[:, :M1] = z
        out[i:i + chunk] = np.fft.irfft(full, Nphi, axis=1)
    return out


def eval_points(B, c, theta, phi):
    """Values at arbitrary points (for tests)."""
    Fc, Fs = fourier_rows(B, c[:, None], np.asarray(theta))
    m = np.arange(B.l1 + 1)
    return np.sum(Fc[0] * np.cos(np.outer(phi, m)) + Fs[0] * np.sin(np.outer(phi, m)), axis=1)


# ---------------------------------------------------------------- nodal domains
CORNER_TO_AMPLITUDE = 100.0
RESOLVED = 1e-10

class DSU:
    def __init__(self, n):
        self.p = np.arange(n)

    def find(self, a):
        p = self.p
        while p[a] != a:
            p[a] = p[p[a]]
            a = p[a]
        return a

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[max(a, b)] = min(a, b)


def _lag(t):
    """Weights of cubic Lagrange interpolation at the nodes -1, 0, 1, 2."""
    return np.stack([-t * (t - 1) * (t - 2) / 6, (t + 1) * (t - 1) * (t - 2) / 2, -(t + 1) * t * (t - 2) / 2, (t + 1) * t * (t - 1) / 6])


def nodal_domains(f, north, south, tol=1e-9, want_labels=False, ctol=1e-7):
    """f: values on the half-shifted latitude-longitude grid; north, south: values at the poles.
    ctol: a saddle value below ctol * (local amplitude) counts as an exact crossing (no connection).
    Returns the number of nodal domains (and a dict with diagnostics)."""
    Nt, Np = f.shape
    scale = float(np.abs(f).max())
    pos = f > 0
    lp, kp = ndi.label(pos)
    ln, kn = ndi.label(~pos)
    lab = np.where(pos, lp, ln + kp).astype(np.int32)
    del lp, ln
    d = DSU(kp + kn + 1)
    # periodicity
    a, b = lab[:, -1], lab[:, 0]
    same = pos[:, -1] == pos[:, 0]
    for u, v in np.unique(np.stack([a[same], b[same]], 1), axis=0):
        d.union(u, v)
    # poles
    for row, val in ((0, north), (Nt - 1, south)):
        if abs(val) > tol * scale:
            u = np.unique(lab[row][pos[row] == (val > 0)])
            for v in u[1:]:
                d.union(u[0], v)
    # cells with alternating corners
    pr = np.roll(pos, -1, axis=1)
    alt = (pos[:-1] == pr[1:]) & (pr[:-1] == pos[1:]) & (pos[:-1] != pr[:-1])
    i, k = np.nonzero(alt)
    k1 = (k + 1) % Np
    f00, f01, f10, f11 = (f[i, k].astype(float), f[i, k1].astype(float), f[i + 1, k].astype(float), f[i + 1, k1].astype(float))
    den = f00 + f11 - f01 - f10
    tu = (f00 - f01) / den            # position in the latitude direction
    tv = (f00 - f10) / den            # position in the longitude direction
    val = (f00 * f11 - f01 * f10) / den
    ok = (i >= 1) & (i + 2 < Nt)
    wu, wv = _lag(tu), _lag(tv)
    v4 = np.zeros(len(i))
    ii = np.clip(i, 1, Nt - 3)
    for p in range(4):
        for q in range(4):
            v4 += wu[p] * wv[q] * f[ii + p - 1, (k + q - 1) % Np]
    changed = int(np.sum(ok & (np.sign(v4) != np.sign(val))))
    val = np.where(ok, v4, val)
    # local amplitude: |f_theta theta| etc. are of the size n^2 |f|; the corner values of a cell at a crossing are ~ (spacing)^2 * amplitude
    corner = np.maximum(np.maximum(abs(f00), abs(f01)), np.maximum(abs(f10), abs(f11)))
    crossing = np.abs(val) <= ctol * corner * CORNER_TO_AMPLITUDE
    for a_, k_, kk, v_, cr in zip(i, k, k1, val, crossing):
        if cr:
            continue
        if (v_ > 0) == pos[a_, k_]:
            d.union(lab[a_, k_], lab[a_ + 1, kk])
        else:
            d.union(lab[a_, kk], lab[a_ + 1, k_])
    roots = np.array([d.find(q) for q in range(1, kp + kn + 1)])
    D = len(np.unique(roots))
    # domains on which |f| exceeds RESOLVED * max|f| somewhere (the others lie in a region where f is rounding noise)
    mx = ndi.maximum(np.abs(f), lab, np.arange(1, kp + kn + 1))
    res = np.zeros(kp + kn + 1); np.maximum.at(res, roots, mx)
    small = float(np.mean((np.abs(f) < RESOLVED * scale) * np.sin((np.arange(Nt) + 0.5) * np.pi / Nt)[:, None]) * np.pi / 2)
    info = dict(cells=len(i), changed=changed, crossings=int(crossing.sum()), raw=kp + kn,
                resolved=int(np.sum(res > RESOLVED * scale)), unresolved_area=small)
    if want_labels:
        return D, info, lab, np.concatenate([[0], roots])
    return D, info


def count(B, c, ppw=40, ctol=1e-7):
    """Nodal domains of the function with coefficients c; ppw = grid points per 2 pi / n."""
    n = B.l1
    Np = int(4 * np.ceil(ppw * n / 4)); Nt = Np // 2
    theta = (np.arange(Nt) + 0.5) * np.pi / Nt
    Fc, Fs = fourier_rows(B, c[:, None], theta)
    f = grid_values(Fc[0], Fs[0], Np)
    pn = fourier_rows(B, c[:, None], np.array([0.0, np.pi]))[0][0]
    return nodal_domains(f, pn[0, 0], pn[1, 0], ctol=ctol)


if __name__ == "__main__":
    # self tests
    rng = np.random.default_rng(1)
    B = Basis(3, 9)
    X = x_mats(B)
    H, b = hamiltonian(6, [(1.0, (1, 0, 0))], t=1.0, L=3)
    U = real_transform(B)
    print("unitarity", abs((U.conj().T @ U - sp.identity(B.dim))).max())
    # x1^2+x2^2+x3^2 = 1 on interior degrees
    big = Basis(2, 12); Y = x_mats(big)
    S = (Y[0] @ Y[0] + Y[1] @ Y[1] + Y[2] @ Y[2]).tocsr()
    kk = np.arange(big.off[4], big.off[4] + sum(2 * l + 1 for l in range(4, 11)))
    print("x^2+y^2+z^2-1", abs(S[kk][:, kk] - sp.identity(len(kk))).max())
    # matrix elements against pointwise multiplication
    n = 7
    terms = [(0.7, (1, 0, 0)), (-0.3, (0, 1, 1)), (0.5, (2, 0, 1)), (1.1, (0, 0, 3)), (0.4, (1, 1, 2))]
    H, sm = hamiltonian(n, terms, t=1.0, L=4)
    th, ph = np.arccos(rng.uniform(-1, 1, 40)), rng.uniform(0, 2 * np.pi, 40)
    x = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
    V = sum(c * x[0] ** a * x[1] ** b_ * x[2] ** e for c, (a, b_, e) in terms)
    c = np.zeros(sm.dim); sel = np.arange(sm.off[n], sm.off[n] + 2 * n + 1); c[sel] = rng.normal(size=2 * n + 1)
    lhs = V * eval_points(sm, c, th, ph)
    rhs = eval_points(sm, (H @ c), th, ph)
    print("V*phi pointwise, error", np.abs(lhs - rhs).max())
