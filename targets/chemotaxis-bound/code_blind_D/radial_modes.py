"""Radial kernels with angular killing, as evidence for R2-R4 (blind_reconstruction_D.md).

For a start x = r0 (angle 0) the planar density at angle 0 is
    p_t(x, r) = (1/2pi) * sum_{l in Z} D^(l)_t(r0, r),
    D^(l)_t(r0, r) = E_{r0}[exp(-l^2 A_t); R_t in dr] / (r dr)   (all >= 0, decreasing in l),
and by positivity of the coefficients this is also sup_theta p_t(x, r e^{i theta}).
D^(0) = D is the radial kernel of the statements. The R2 intermediate bound with s = 1, t = 2 is
    B(r) = (1/2pi) * sum_l int D^(l)_1(r0, r') D_1(r', r) r' dr'.

Scheme: cell masses U_i, speed-measure masses M_i = int_cell r e^H dr, conductances
c = 1 / int_{r_i}^{r_{i+1}} e^{-H}/r dr (all integrals by Gauss-Legendre in log space), forward
generator dU_i = c+(U_{i+1}/M_{i+1} - U_i/M_i) - c-(U_i/M_i - U_{i-1}/M_{i-1}) - l^2/r_i^2 U_i,
backward Euler (an M-matrix: positive, no cancellation). Evidence only.
"""
import sys
import time
import numpy as np
from scipy.sparse import diags, identity
from scipy.sparse.linalg import splu

R1 = 2 ** -0.5


def H(r, g):
    r = np.asarray(r, float)
    out = np.empty_like(r)
    m0 = r < R1
    out[m0] = g / 8 * (1 - np.log(2))
    m1 = (r >= R1) & (r < 1)
    out[m1] = g / 4 * (np.log(r[m1]) + 1 - r[m1] ** 2)
    m2 = r >= 1
    out[m2] = -g / 4 * np.log(r[m2])
    return out


def logint(flog, a, b, n=10):
    x, w = np.polynomial.legendre.leggauss(n)
    mid, half = (a + b) / 2, (b - a) / 2
    r = mid[:, None] + half[:, None] * x[None, :]
    v = flog(r) + np.log(w)[None, :] + np.log(half)[:, None]
    mx = v.max(1)
    return mx + np.log(np.exp(v - mx[:, None]).sum(1))


def grid(g, rmax):
    hl = min(0.0025, 0.05 / np.sqrt(g))
    segs = [(0.0, 0.6, 0.01), (0.6, 1.2, hl), (1.2, 4.0, 0.01), (4.0, rmax, 0.05)]
    e = [0.0]
    for a, b, h in segs:
        n = max(1, int(round((b - a) / h)))
        e += list(np.linspace(a, b, n + 1)[1:])
    e = np.array(e)
    return e


class Radial:
    def __init__(self, g, rmax):
        self.g = g
        e = grid(g, rmax)
        self.e = e
        self.r = (e[:-1] + e[1:]) / 2
        self.dr = np.diff(e)
        self.N = len(self.r)
        self.logM = logint(lambda r: np.log(r) + H(r, g), e[:-1], e[1:])
        self.logc = -logint(lambda r: -H(r, g) - np.log(r), self.r[:-1], self.r[1:])
        lc, lM = self.logc, self.logM
        self.up = np.exp(lc - lM[1:])     # G[i, i+1]
        self.lo = np.exp(lc - lM[:-1])    # G[i+1, i]
        d = np.zeros(self.N)
        d[:-1] -= np.exp(lc - lM[:-1])
        d[1:] -= np.exp(lc - lM[1:])
        self.d0 = d

    def gen(self, l):
        d = self.d0 - (l * l) / self.r ** 2
        return diags([self.lo, d, self.up], [-1, 0, 1], format="csc")

    def evolve(self, U, l, t, nsteps):
        dt = t / nsteps
        A = (identity(self.N, format="csc") - dt * self.gen(l)).tocsc()
        lu = splu(A)
        for _ in range(nsteps):
            U = lu.solve(U)
        return U

    def dens(self, U):
        return U / (self.r * self.dr)[:, None]


def far_field(g, mults, nsteps=2000):
    """(1 + sqrt(pi) r0) * max_{r >= r1/2} D_2(r0, r) for r0 = mult * sqrt(g); also sup_r D_1(r0, r)."""
    r0s = np.array(mults) * np.sqrt(g)
    rad = Radial(g, r0s.max() + 15)
    js = np.searchsorted(rad.e, r0s) - 1
    U0 = np.zeros((rad.N, len(js)))
    U0[js, np.arange(len(js))] = 1.0
    U1 = rad.evolve(U0, 0, 1.0, nsteps // 2)
    U2 = rad.evolve(U1, 0, 1.0, nsteps // 2)
    D1, D2 = rad.dens(U1), rad.dens(U2)
    sel = rad.r >= R1 / 2
    Kg = max(640 * np.pi, 66.9 + 60.9 * g ** 0.25)
    print(f"# far field, gamma={g:g}, N={rad.N}, K_gamma={Kg:.1f}")
    print("#  r0/sqrt(g)      r0   max_{r>=r1/2} D_2   r_argmax   (1+sqrt(pi) r0)*max/g^(1/4)   sup_r D_1")
    for k, m in enumerate(mults):
        i = np.argmax(D2[sel, k])
        mx = D2[sel, k][i]
        print(f"{m:10.2f} {r0s[k]:9.2f} {mx:18.4e} {rad.r[sel][i]:9.4f} {(1 + np.sqrt(np.pi) * r0s[k]) * mx / g ** 0.25:20.4f}"
              f" {D1[:, k].max():14.4f}", flush=True)


def fourier(g, r0s, nsteps=2000, tol=1e-7, lmax=2000):
    """sup over the target of p_2(x, .) (exact mode sum) and of the R2 bound B, for |x| = r0."""
    rad = Radial(g, max(r0s) + 15)
    js = np.searchsorted(rad.e, r0s) - 1
    n = len(js)
    U0 = np.zeros((rad.N, n))
    U0[js, np.arange(n)] = 1.0
    S_exact = np.zeros((rad.N, n))
    S_bound = np.zeros((rad.N, n))
    t0 = time.time()
    for l in range(lmax):
        w = 1.0 if l == 0 else 2.0
        U1 = rad.evolve(U0, l, 1.0, nsteps // 2)
        U2 = rad.evolve(U1, l, 1.0, nsteps // 2)
        V2 = rad.evolve(U1, 0, 1.0, nsteps // 2)
        de, db = w * rad.dens(U2), w * rad.dens(V2)
        S_exact += de
        S_bound += db
        rel = (de.max(0) / S_exact.max(0)).max()
        relb = (db.max(0) / S_bound.max(0)).max()
        if l % 10 == 0:
            print(f"#   l={l} rel={rel:.2e} relb={relb:.2e} ({time.time() - t0:.0f}s)", flush=True)
        if l > 0 and max(rel, relb) < tol:
            break
    Kg = max(640 * np.pi, 66.9 + 60.9 * g ** 0.25)
    C1, C2 = 1 + 2 * np.sqrt(3 * np.pi), np.sqrt(np.pi)
    print(f"# Fourier sum, gamma={g:g}, N={rad.N}, modes used={l + 1}")
    print("#     r0   sup_y p_2   r_argmax   sup_y B   R2-final   sup p_2/g^(3/4)   sup B/sup p_2")
    out = []
    for k in range(n):
        pe = S_exact[:, k] / (2 * np.pi)
        pb = S_bound[:, k] / (2 * np.pi)
        i = np.argmax(pe)
        fin = Kg / (2 * np.pi) * (C1 + C2 * r0s[k])
        print(f"{r0s[k]:8.3f} {pe[i]:11.4f} {rad.r[i]:9.4f} {pb.max():9.4f} {fin:10.1f} {pe[i] / g ** 0.75:16.5f}"
              f" {pb.max() / pe[i]:14.3f}", flush=True)
        out.append(pe[i])
    print(f"# max over r0 of sup_y p_2 = {max(out):.4f}  ( / g^(1/2) = {max(out) / g ** 0.5:.4f},"
          f" / g^(3/4) = {max(out) / g ** 0.75:.5f})")


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "far":
        for g in (100.0, 400.0, 1600.0):
            far_field(g, [0.5, 1, 2, 3, 4, 5, 6, 8])
    elif which == "fourier":
        g = float(sys.argv[2])
        sg = np.sqrt(g)
        r0s = sorted(set([0.3, R1 + 0.01, 1.0, 1.5, 2.0] + list(np.round(sg * np.array(
            [0.3, 0.5, 0.7, 0.85, 1.0, 1.15, 1.3, 1.5, 2.0, 2.5, 3.0]), 3))))
        fourier(g, np.array(r0s))
