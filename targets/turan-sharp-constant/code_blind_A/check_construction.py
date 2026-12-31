# Curated by Paata Ivanisvili
"""Numerical sanity check of the construction in blind_reconstruction_A.md (Sections 2-4).

For given frequencies lambda_j in the closed upper half-plane we build, in double precision,
  * the density sigma, the cells I_k (int sigma = 1), their centres of mass xi_k,
  * the entire function E (zeros lambda_j and xi_k + i),
  * the interpolating function F (contour integral over Im zeta = -h),
and we test
  (a) | log|E| - u |  <=  5 + 2 arcsinh(2L) in the closed lower half-plane,
  (b) sup |F| on the line used in the proof, compared with n^5 log(n) rho^{n-1},
  (c) F(lambda_j) = exp(i R lambda_j), where F is computed ONLY BELOW the contour (there F = -E Psi,
      a formula in which exp(iR lambda_j) does not appear) and is then continued to lambda_j by an
      oversampled sampling series for band-limited functions.  This is an independent test that F is
      entire, has type <= 1 + eps and interpolates.
Usage: `python3 check_construction.py` runs (a), (b); `python3 check_construction.py continuation` runs (c).
Nothing in the proof depends on this file.
"""
import sys
import numpy as np

TINY = 1e-300


def low(w):
    """push points of the real line to the lower side of the cut"""
    w = np.asarray(w, dtype=complex)
    return w.real + 1j * np.minimum(w.imag, -TINY)


def g(w):
    w = low(w)
    s = np.sqrt(1 - w * w)
    return s - np.log(1 + s)


def dg(w):
    w = low(w)
    s = np.sqrt(1 - w * w)
    # (s - 1)/w written without cancellation
    return -w / (1 + s)


class Construction:
    def __init__(self, lam, K=2500, nodes=12):
        self.lam = np.asarray(lam, dtype=complex)
        self.n = n = len(self.lam)
        self.L = 4 * n + 2 * np.pi
        self.K = K
        ks = np.arange(-K, K + 2)
        c0 = self.Wv(np.array([0.0]))[0].imag
        Sig = lambda x: (self.Wv(x).imag - c0) / np.pi
        lo = np.where(ks >= 0, np.pi * ks * 0.999 - 1, 2 * np.pi * ks - 4 * n - 1)
        hi = np.where(ks >= 0, 2 * np.pi * ks + 4 * n + 1, np.pi * ks * 0.999 + 1)
        for _ in range(70):
            mid = 0.5 * (lo + hi)
            up = Sig(mid) < ks
            lo = np.where(up, mid, lo)
            hi = np.where(up, hi, mid)
        tau = 0.5 * (lo + hi)
        self.tau = tau
        self.cell_len = np.diff(tau)
        # quadrature nodes: panels of length <= 1.2 with break points at the branch points x_j +- n
        br = np.concatenate([self.lam.real - n, self.lam.real + n])
        pts = [tau, br[(br > tau[0]) & (br < tau[-1])]]
        # graded refinement around the branch points
        for q in 2.0 ** -np.arange(0, 12):
            for sg in (-1, 1):
                b = br + sg * q
                pts.append(b[(b > tau[0]) & (b < tau[-1])])
        pts = np.unique(np.concatenate(pts))
        nsub = np.ceil(np.diff(pts) / 3.3).astype(int)
        near = np.min(np.abs(0.5 * (pts[1:] + pts[:-1])[:, None] - br[None, :]), axis=1) < 4 * n
        nsub = np.where(near, np.ceil(np.diff(pts) / 1.0).astype(int), nsub)
        P = np.concatenate([np.linspace(a, b, m, endpoint=False) for a, b, m in zip(pts[:-1], pts[1:], nsub)] + [[pts[-1]]])
        gx, gw = np.polynomial.legendre.leggauss(nodes)
        half = 0.5 * np.diff(P)
        midp = 0.5 * (P[1:] + P[:-1])
        X = (midp[:, None] + half[:, None] * gx[None, :]).ravel()
        W = (half[:, None] * gw[None, :]).ravel()
        self.X = X
        self.S = W * self.sigma(X)
        cell = np.clip(np.searchsorted(tau, X) - 1, 0, len(tau) - 2)
        mass = np.bincount(cell, self.S, minlength=len(tau) - 1)
        self.mass_err = np.max(np.abs(mass - 1))
        self.xi = np.bincount(cell, self.S * X, minlength=len(tau) - 1) / mass
        self.cell = cell
        self.m2 = np.bincount(cell, self.S * (X - self.xi[cell]) ** 2, minlength=len(tau) - 1)

    def Wv(self, z):
        """holomorphic completion of v in the closed lower half-plane"""
        z = np.asarray(z, dtype=complex)
        n = self.n
        return np.sum(g((z[..., None] - self.lam) / n) - self.lam.imag / n - np.log(n), axis=-1)

    def sigma(self, x):
        n = self.n
        x = np.asarray(x, dtype=complex)
        return np.mean(dg((x[..., None] - self.lam) / n).imag, axis=-1) / np.pi

    def u(self, z):
        z = np.asarray(z, dtype=complex)
        return np.sum(np.log(np.abs(z[..., None] - self.lam)), axis=-1) + self.Wv(z).real

    def logE1(self, z, width=8.0, reach=70.0):
        """log of the entire function E_1 (zeros xi_k) for Im z <= -1: W_v + sum_k delta_k.
        Cells farther than `reach` from the block of points are treated by their second moment
        (the first moment vanishes, the third-order term is below 1e-6 in total)."""
        z = np.asarray(z, dtype=complex)
        out = np.zeros(z.shape, dtype=complex)
        blk = np.floor(z.real / width).astype(int)
        for b in np.unique(blk):
            idx = np.nonzero(blk == b)[0]
            lo, hi = b * width - reach, (b + 1) * width + reach
            near = (self.tau[1:] >= lo) & (self.tau[:-1] <= hi)
            nn = near[self.cell]
            zz = z[idx]
            val = np.sum(np.log(zz[:, None] - self.xi[near][None, :]), axis=1)
            val = val - np.log(zz[:, None] - self.X[nn][None, :]) @ self.S[nn]
            val = val + (1.0 / (zz[:, None] - self.xi[~near][None, :]) ** 2) @ (0.5 * self.m2[~near])
            out[idx] = val
        return out + self.Wv(z)

    def E(self, z):
        z = np.asarray(z, dtype=complex)
        return np.prod(z[:, None] - self.lam[None, :], axis=1) * np.exp(self.logE1(z - 1j))


def kernel_sinc(w, eps):
    return np.sinc(eps * w / np.pi)


def kernel_sinc8(w, eps):
    return np.sinc(eps * w / 8 / np.pi) ** 8


def run(name, lam, Rs, K=800):
    C = Construction(lam, K=K)
    n = C.n
    Bn = 5 + 2 * np.arcsinh(2 * C.L)
    print("== %s : n = %d, cells: min len %.3f (>= pi), max len %.3f (<= 4n+2pi = %.3f), mass err %.1e" % (
        name, n, C.cell_len.min(), C.cell_len.max(), C.L, C.mass_err))
    span = max(np.abs(C.lam.real)) + 4 * n
    x = np.linspace(-span, span, 801)
    dev = []
    for y in [0.0, -1e-3, -0.3, -1.0, -5.0, -40.0]:
        z = x + 1j * y
        with np.errstate(divide="ignore", invalid="ignore"):
            dd = np.log(np.abs(C.E(z))) - C.u(z)
        dd = dd[np.isfinite(dd)]  # both terms are -inf at a real frequency
        dev.append((y, dd.min(), dd.max()))
    print("   (a) range of log|E| - u on lines Im z = y (allowed: |.| <= %.2f)" % Bn)
    print("       " + "; ".join("y=%g: [%.2f, %.2f]" % t for t in dev))
    for R in Rs:
        rho = R + np.sqrt(R * R - 1)
        h = n / np.sqrt(R * R - 1)
        # (b) kernel of the proof, eps = n^-2; trapezoidal rule on the contour (exponentially accurate)
        eps = n ** -2.0
        step = min(0.3, h / 3)
        Xmax = span + (350 if step > 0.05 else 60)
        zeta = np.arange(-Xmax, Xmax, step) - 1j * h
        wE = np.exp(1j * R * zeta) / C.E(zeta) * step / (2j * np.pi)
        c = 0.0 if h >= 0.5 else 1.0
        zl = np.linspace(-span, span, 401) - 1j * c
        El = C.E(zl)
        Psi = np.array([np.sum(wE * kernel_sinc(zeta - z, eps) / (zeta - z)) for z in zl])
        F = -El * Psi + (np.exp(1j * R * zl) if c == 0.0 else 0)
        supF = np.max(np.abs(F))
        print("   R = %-6g h = %-8.3g rho^(n-1) = %.3e  sup|F| on Im z = -%g: %.3e  ratio = %-8.3g [n^5 log n = %.3g]" % (
            R, h, rho ** (n - 1), c, supF, supF / rho ** (n - 1), n ** 5 * np.log(n)))
        sys.stdout.flush()


def continuation(name, lam, Rs, K=2500):
    """(c): F computed only below the contour, continued to lambda_j by oversampled band-limited sampling"""
    C = Construction(lam, K=K)
    print("== continuation test, %s : n = %d" % (name, C.n))
    for R in Rs:
        h = C.n / np.sqrt(R * R - 1)
        eps, d, q, T = 0.4, 0.3, 6, 420.0      # kernel k(w) = sinc(eps w/8)^8; F has spectrum in [-1-eps, 1+eps]
        c = h + 0.6                             # sampling line Im z = -c, below the contour Im z = -h
        Dl = 1.0
        m0 = np.round(np.mean(C.lam.real))
        step = min(0.25, h / 5, 0.6 / 5)
        zeta = m0 + np.arange(-T - 260, T + 260, step) - 1j * h
        wE = np.exp(1j * R * zeta) / C.E(zeta) * step / (2j * np.pi)
        zs = m0 + np.arange(-T, T + 0.5, Dl) - 1j * c
        Fs = np.array([-e * np.sum(wE * kernel_sinc8(zeta - z, eps) / (zeta - z)) for e, z in zip(C.E(zs), zs)])
        # interpolation kernel: spectrum = 1 on [-1-eps, 1+eps], = 0 off [-1-eps-2d, 1+eps+2d]
        errs = []
        for l in C.lam:
            w = l - zs
            ker = Dl * np.sin((1 + eps + d) * w) / (np.pi * w) * (np.sin(d * w / q) / (d * w / q)) ** q
            errs.append(abs(np.sum(Fs * ker) - np.exp(1j * R * l)))
        print("   R = %-6g h = %-8.3g rho^(n-1) = %.3e  max |F| at the samples (Im z = -%.3g): %.3e   max_j |F(lambda_j) - exp(iR lambda_j)| = %.2e" % (
            R, h, (R + np.sqrt(R * R - 1)) ** (C.n - 1), c, np.max(np.abs(Fs)), max(errs)))
        sys.stdout.flush()


def main():
    rng = np.random.default_rng(7)
    conf = [("all frequencies 0 (polynomials)", np.zeros(5), [1.1, 2.0, 5.0, 40.0]),
            ("real cluster", rng.uniform(-1, 1, 6), [1.1, 2.0, 5.0, 40.0]),
            ("real, spread n", rng.uniform(-6, 6, 6), [1.1, 2.0, 5.0, 40.0]),
            ("real, spread 5n", rng.uniform(-40, 40, 8), [1.1, 2.0, 5.0, 40.0]),
            ("complex, Im >= 0", rng.uniform(-6, 6, 6) + 1j * rng.exponential(1.0, 6), [1.1, 2.0, 5.0, 40.0]),
            ("complex, larger Im", rng.uniform(-10, 10, 6) + 1j * np.array([0, 0.5, 2, 3, 4, 5.0]), [1.1, 2.0, 5.0, 40.0]),
            ("two real clusters", np.concatenate([rng.uniform(-0.1, 0.1, 5) - 8, rng.uniform(-0.1, 0.1, 5) + 8]), [1.3, 3.0, 30.0])]
    if "continuation" in sys.argv[1:]:
        continuation("real", np.array([-2.0, 0.5, 3.0]), [3.0, 6.0, 40.0])
        continuation("real cluster", np.array([-0.3, -0.1, 0.05, 0.4]), [4.0, 40.0])
        continuation("complex", np.array([-2.0, 0.5 + 0.7j, 3.0 + 0.2j, 1.0 + 1.5j]), [4.0, 40.0])
    else:
        for name, lam, Rs in conf:
            run(name, lam, Rs)


if __name__ == "__main__":
    main()
