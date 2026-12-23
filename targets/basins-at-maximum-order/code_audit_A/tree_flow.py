# Curated by Paata Ivanisvili
"""Audit test of the construction (own code, independent of code_A).

f = tree of bars + junction corrections + lam * (Gaussian entire function).
Everything is a finite sum of normalized kernels k_v(z) = exp(z conj(v) - |v|^2/2).
 * bar: sum over s of e^{-g(s)} k_s (ds/sqrt(2 pi)), moved by the Fock isometry M_{c,u};
 * junction correction: element P of the Fock space (kernels |v| <= rho0) found by regularised least squares such that
   e^{z^2/2} + e^{-h-z^2/2} + P is close to T_h = e^{z^2/2}(1+e^{-n(z^2+h)})^{1/n} near the two crests (Theorem 3);
 * noise: independent standard complex Gaussians on a lattice of spacing 0.8 (covariance e^{z conj z'} up to 1e-6).
Then: zeros, critical points (Newton), and for a grid of points the end points of the ascending and the descending
gradient curves.  A(p) = points whose ascending curve ends at p;  M(p) >= number of zeros reached from A(p).
"""
import sys
import numpy as np

SQ2PI = np.sqrt(2 * np.pi)


def Tlog(z, n, h):
    X = z * z
    a = X / 2 + np.log1p(np.exp(-n * (X + h))) / n
    b = -h - X / 2 + np.log1p(np.exp(n * (X + h))) / n
    return np.where((X + h).real > 0, a, b)


def junction(n, h, reg=1e-2, dv=0.6, rho0=9.0, decay=0.45):
    """Correction P of small Fock norm (Theorem 3), from junction_gradient.py, rewritten as a sum of kernels:
    P = (1/pi) int P(v) e^{-|v|^2/2} k_v dv, lattice sum with spacing 0.6 (error about e^{-27})."""
    from math import lgamma
    import junction_gradient as jg
    from correction_tail import solve_decay
    c = solve_decay(n, h, reg, decay) if decay else jg.solve(n, h, reg)
    a = jg.adverse(c, n, h)
    g = np.arange(-15, 16) * dv
    V = (g[:, None] + 1j * g[None, :]).ravel()
    V = V[(np.abs(V) <= rho0)] + 0.013
    k = np.arange(len(c))
    lf = np.array([lgamma(2 * j + 1) / 2 for j in k])
    val = (np.exp(2 * k[None, :] * np.log(V)[:, None] - lf[None, :] - np.abs(V)[:, None] ** 2 / 2) * c[None, :]).sum(1)
    cv = val * dv * dv / np.pi
    keep = np.abs(cv) > 1e-13
    return V[keep], cv[keep], a, np.linalg.norm(c)


class Tree:
    """collects kernels (position v, coefficient c in the normalized system)."""

    def __init__(self):
        self.v, self.c = [], []
        self.bars, self.junc = [], []

    def add(self, v, c):
        self.v.append(np.asarray(v, complex))
        self.c.append(np.asarray(c, complex))

    def place(self, local_v, local_c, c0, u, amp):
        """M_{c0,u}: k_v -> phase * k_{c0+u v};  k_v(conj(u)(z-c0)) e^{z conj c0 - |c0|^2/2}."""
        # exp(conj(u)(z-c0) conj(v) - |v|^2/2 + z conj(c0) - |c0|^2/2) = phase * k_w(z), w = c0 + u v
        w = c0 + u * local_v
        lead = -np.conj(u) * c0 * np.conj(local_v) - np.abs(local_v) ** 2 / 2 - abs(c0) ** 2 / 2 + np.abs(w) ** 2 / 2
        self.add(w, amp * local_c * np.exp(lead))

    def bar(self, c0, u, amp, ell, mu, ds=0.2):
        s = np.arange(-round(ell / ds), round(ell / ds) + 1) * ds
        g = mu * (np.sqrt(s * s + 0.25) - 0.5)
        self.place(s, np.exp(-g) * ds / SQ2PI, c0, u, amp)
        self.bars.append((c0, u, ell, abs(amp)))


def build(levels, n, h, corr=True, **kw):
    """levels = [(half length, slope, [junction positions])...] from the root to the leaves."""
    tr = Tree()
    V, c, err, nrm = junction(n, h, **kw)

    def rec(k, c0, u, amp):
        ell, mu, pos = levels[k]
        tr.bar(c0, u, amp, ell, mu)
        for s in pos:
            cj = c0 + u * s
            loc = amp * np.exp(-mu * (np.sqrt(s * s + 0.25) - 0.5))
            # near cj the bar is loc * M_{c0,u} e^{zeta^2/2} = loc * phase * M_{cj,u} e^{w^2/2}
            ph = np.exp(1j * np.imag(cj * np.conj(c0)))
            if corr:
                tr.place(V, c, cj, u, loc * ph)
            rec(k + 1, cj, 1j * u, loc * ph * np.exp(-h))
            tr.junc.append(cj)

    rec(0, 0j, 1 + 0j, 1.0)
    return tr, err, nrm


class Field:
    """local Taylor expansions of T_w f on cells of side d."""

    def __init__(self, v, c, Rx, Ry, d=0.8, K=22):
        self.d, self.K = d, K
        self.nx, self.ny = int(np.ceil(Rx / d)), int(np.ceil(Ry / d))
        gx = np.arange(-self.nx, self.nx + 1) * d
        gy = np.arange(-self.ny, self.ny + 1) * d
        W = (gx[:, None] + 1j * gy[None, :])
        self.C = np.zeros(W.shape + (K,), complex)
        fac = np.cumprod(np.concatenate([[1.0], np.arange(1, K)]))
        for ix in range(W.shape[0]):
            near = np.abs(v.real - gx[ix]) < 9.5
            vv, cc = v[near], c[near]
            if len(vv) == 0:
                continue
            w = W[ix][:, None]
            D = np.conj(vv)[None, :] - np.conj(w)
            E = cc[None, :] * np.exp(1j * np.imag(w * np.conj(vv)[None, :]) - np.abs(w - vv[None, :]) ** 2 / 2)
            P = E.copy()
            for k in range(K):
                self.C[ix, :, k] = P.sum(1) / fac[k]
                P *= D
        self.W = W

    def local(self, z):
        ix = np.clip(np.rint(z.real / self.d).astype(int), -self.nx, self.nx) + self.nx
        iy = np.clip(np.rint(z.imag / self.d).astype(int), -self.ny, self.ny) + self.ny
        return ix, iy, z - self.W[ix, iy]

    def eval(self, z, order=1):
        ix, iy, t = self.local(z)
        C = self.C[ix, iy]
        K = self.K
        f0 = C[..., K - 1].copy()
        f1 = np.zeros_like(f0)
        f2 = np.zeros_like(f0)
        for k in range(K - 2, -1, -1):
            f2 = f2 * t + 2 * f1
            f1 = f1 * t + f0
            f0 = f0 * t + C[..., k]
        return f0, f1, f2, t

    def grad(self, z):
        f0, f1, _, t = self.eval(z)
        return np.conj(f1 / f0) - t

    def U(self, z):
        f0, _, _, t = self.eval(z)
        return np.log(np.abs(f0)) - np.abs(t) ** 2 / 2


def flow(F, z, sign, ds=0.06, steps=1500, eps=0.004, Rx=1e9, Ry=1e9):
    z = z.copy()
    act = np.ones(len(z), bool)

    def fld(y):
        g = sign * F.grad(y)
        return g / np.sqrt(eps ** 2 + np.abs(g) ** 2)
    for it in range(steps):
        idx = np.nonzero(act)[0]
        if len(idx) == 0:
            break
        y = z[idx]
        k1 = fld(y)
        k2 = fld(y + ds / 2 * k1)
        k3 = fld(y + ds / 2 * k2)
        k4 = fld(y + ds * k3)
        dz = ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        z[idx] = y + dz
        act[idx] = (np.abs(dz) > ds * 0.02) & (np.abs(z[idx].real) < Rx) & (np.abs(z[idx].imag) < Ry)
    return z


def uniq(z, tol=1e-4):
    z = z[np.argsort(z.real)]
    out = []
    for a in z:
        if not any(abs(a - b) < tol for b in out[-60:]):
            out.append(a)
    return np.array(out)


def specials(F, Rx, Ry, step=0.2):
    x = np.arange(-Rx, Rx + 1e-9, step)
    y = np.arange(-Ry, Ry + 1e-9, step)
    z0 = (x[:, None] + 1j * y[None, :]).ravel()
    z = z0.copy()
    for _ in range(40):
        f0, f1, _, _ = F.eval(z)
        s = f0 / f1
        s = np.where(np.abs(s) > 0.3, 0.3 * s / np.abs(s), s)
        z = z - s
    ok = (np.abs(s) < 1e-9) & (np.abs(z - z0) < 1.5)
    zeros = uniq(z[ok])
    z = z0.copy()
    for _ in range(60):
        f0, f1, f2, t = F.eval(z)
        G = f1 / f0
        a = f2 / f0 - G * G            # (f'/f)'
        e = G - np.conj(t)             # want e = 0;  de = a dz - conj(dz)
        # solve a s - conj(s) = -e
        s = (-e * np.conj(a) - np.conj(e)) / (np.abs(a) ** 2 - 1)
        s = np.where(np.abs(s) > 0.2, 0.2 * s / np.abs(s), s)
        z = z + s
    ok = (np.abs(s) < 1e-9) & (np.abs(e) < 1e-7) & (np.abs(z - z0) < 1.5)
    cr = uniq(z[ok])
    f0, f1, f2, _ = F.eval(cr)
    a = np.abs(f2 / f0 - (f1 / f0) ** 2)
    return zeros, cr[a < 1], cr[a > 1]


def analyse(tr, lam, seed, Rx, Ry, grid=0.2, verbose=True, name=""):
    v = np.concatenate(tr.v)
    c = np.concatenate(tr.c)
    rng = np.random.default_rng(seed)
    dl = 0.8
    gx = np.arange(-int((Rx + 9) / dl), int((Rx + 9) / dl) + 1) * dl
    gy = np.arange(-int((Ry + 9) / dl), int((Ry + 9) / dl) + 1) * dl
    vn = (gx[:, None] + 1j * gy[None, :]).ravel()
    cn = lam * (rng.normal(size=len(vn)) + 1j * rng.normal(size=len(vn))) / np.sqrt(2) * dl / np.sqrt(np.pi)
    F = Field(np.concatenate([v, vn]), np.concatenate([c, cn]), Rx + 2, Ry + 2)
    zeros, mx, sd = specials(F, Rx + 1, Ry + 1)
    x = np.arange(-Rx, Rx + 1e-9, grid)
    y = np.arange(-Ry, Ry + 1e-9, grid)
    Z = (x[:, None] + 1j * y[None, :]).ravel()
    up = flow(F, Z, +1, Rx=Rx + 1, Ry=Ry + 1)
    D = np.abs(up[:, None] - mx[None, :])
    lab = D.argmin(1)
    good = D.min(1) < 0.25
    lab = np.where(good, lab, -1)
    # maximum with the largest attraction area
    cnt = np.bincount(lab[lab >= 0], minlength=len(mx))
    p = cnt.argmax()
    A = lab == p
    dn = flow(F, Z[A], -1, ds=0.03, steps=1500, Rx=Rx + 1, Ry=Ry + 1)
    Dz = np.abs(dn[:, None] - zeros[None, :])
    lz = Dz.argmin(1)
    gz = Dz.min(1) < 0.1
    basins = np.unique(lz[gz])
    # maxima of U within 0.35 of the crests
    near = 0
    for a in mx:
        for (c0, u, ell, _) in tr.bars:
            w = np.conj(u) * (a - c0)
            if abs(w.imag) < 0.35 and abs(w.real) < ell - 1:
                near += 1
                break
    area = A.sum() * grid ** 2
    if verbose:
        print("  %s lam=%.1e seed=%d: zeros %d, maxima %d, saddles %d; maxima near the crests: %d; p=%.3f%+.3fi" % (
            name, lam, seed, len(zeros), len(mx), len(sd), near, mx[p].real, mx[p].imag))
        print("      |A(p)| = %.1f, |A(p)|/pi = %.1f, basins met by A(p): %d (undecided up %.2f%%, down %.2f%%)" % (
            area, area / np.pi, len(basins), 100 * (~good).mean(), 100 * (~gz).mean()))
    return dict(F=F, zeros=zeros, mx=mx, sd=sd, p=mx[p], area=area, M=len(basins), near=near, A=A, Z=Z)


def crest_fraction(R, tr, off=0.15):
    """share of the points on the crests (offset 0, +-off; 1.5 away from the ends) whose ascending curve ends at p."""
    pts = []
    for (c0, u, ell, _) in tr.bars:
        t = np.arange(-ell + 1.5, ell - 1.5 + 1e-9, 0.25)
        for o in (-off, 0, off):
            pts.append(c0 + u * (t + 1j * o))
    z = np.concatenate(pts)
    e = flow(R["F"], z, +1)
    return np.mean(np.abs(e - R["p"]) < 0.25)


TREES = {
    "D: one bar of half-length 3": ([(3, .06, [])], 7, 5),
    "E: root 5, 2 children of half-length 3 at +-3": ([(5, .06, [-3, 3]), (3, .06, [])], 9, 7),
    "A: root 9, 2 children of half-length 5": ([(9, .06, [-5, 5]), (5, .06, [])], 13, 9),
    "B: root 16, 4 children of half-length 5": ([(16, .06, [-12, -4, 4, 12]), (5, .06, [])], 19, 9),
    "C: root 12, 2 children (8), 4 grandchildren (4)": ([(12, .06, [-8, 8]), (8, .06, [-4, 4]), (4, .06, [])], 15, 12),
}

if __name__ == "__main__":
    h = 2.0
    for name, (lev, Rx, Ry) in TREES.items():
        print(name)
        for corr, n in ((False, 1.5), (True, 1.5)):
            tr, a, nrm = build(lev, n, h, corr=corr)
            v, c = np.concatenate(tr.v), np.concatenate(tr.c)
            for lam in ((1e-5, 1e-4, 1e-3) if corr else (1e-5,)):
                R = analyse(tr, lam, 7, Rx, Ry, name="with P" if corr else "without P")
                print("      share of crest points that ascend to p: %.3f" % crest_fraction(R, tr))
        print(flush=True)
