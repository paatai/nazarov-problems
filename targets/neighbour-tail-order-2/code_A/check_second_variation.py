# Curated by Paata Ivanisvili
# N066: numerical check of (1) the flux law  X ^ d_t gamma_t(a) = e^{2a} Im N_a  and (2) the exact second-variation identity
#   d/dt M_a (direction h) + d/dt M_a (direction ih)
#     = -4 int_{-inf}^a e^{2r}|X|^{-2}|V|^2 d arg(VX) + boundary term at a,
# for f_t = f + t g, h = g/f, V(r) = int_{-inf}^r e^{-2u} dh(gamma(u)).
import numpy as np
from math import pi

DEG = 160


from scipy.special import gammaln

KK = np.arange(DEG + 1)
LG = 0.5 * gammaln(KK + 1)
S1 = np.sqrt(KK[1:])
S2 = np.sqrt(KK[2:] * (KK[2:] - 1.0))


def series(xi, z):
    t = np.exp(KK * np.log(z + 0j) - LG)
    f = np.dot(xi, t)
    f1 = np.dot(xi[1:] * S1, t[:-1])
    f2 = np.dot(xi[2:] * S2, t[:-2])
    return f, f1, f2


class Field:
    """f_t = f (1 + t h), h given with two derivatives"""

    def __init__(self, xi, h, t):
        self.xi, self.h, self.t = xi, h, t

    def LF(self, z):
        f, f1, f2 = series(self.xi, z)
        L = f1 / f
        F = f2 / f - L * L
        h, h1, h2 = self.h(z)
        d = 1 + self.t * h
        q = self.t * h1 / d
        return L + q, F + self.t * h2 / d - q * q

    def X(self, z):
        return z - np.conj(self.LF(z)[0])

    def saddle(self, z):
        for _ in range(50):
            L, F = self.LF(z)
            X = z - np.conj(L)
            eta = -(X + np.conj(F * X)) / (1 - abs(F) ** 2)
            z = z + eta
            if abs(eta) < 1e-15:
                break
        return z, F


def path(fld, s, F, sign, a, rho=0.02, nstep=1500):
    """trajectory with clock r = 0 at distance rho from s; returns r, gamma, X, dh_t"""
    lam = 1 + abs(F)
    e = np.exp(1j * (pi - np.angle(F)) / 2) * sign
    delta = 1e-5
    # start very close to s, then find the exit time from D(s,rho)
    z = s + delta * e
    r0 = np.log(delta / rho) / lam
    # integrate up to exit
    dt = 1e-2
    r = r0
    def step(z, dt):
        k1 = fld.X(z); k2 = fld.X(z + dt / 2 * k1); k3 = fld.X(z + dt / 2 * k2); k4 = fld.X(z + dt * k3)
        return z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    while True:
        z1 = step(z, dt)
        if not abs(z1 - s) < rho:
            break
        z = z1; r += dt
    lo, hi = 0.0, dt
    for _ in range(60):
        mid = (lo + hi) / 2
        if abs(step(z, mid) - s) < rho: lo = mid
        else: hi = mid
    shift = -(r + (lo + hi) / 2)          # true clock = r + shift
    z = s + delta * e
    rr = np.linspace(r0 + shift, a, nstep + 1)
    dt = rr[1] - rr[0]
    g = np.empty(nstep + 1, complex); g[0] = z
    for i in range(nstep):
        z = step(z, dt); g[i + 1] = z
    return rr, g, lam


def first_variation(fld, h, rr, g, s, lam):
    """V(r) = int_{-inf}^r e^{-2u} d h_t(gamma), h_t = h/(1+t h)"""
    ht = lambda z: h(z)[0] / (1 + fld.t * h(z)[0])
    H = np.array([ht(z) for z in g])
    Hs = ht(s)
    # integration by parts: V = e^{-2r}(H-Hs) + 2 int e^{-2u}(H-Hs)
    y = np.exp(-2 * rr) * (H - Hs)
    dt = rr[1] - rr[0]
    # Simpson-type cumulative integral (cubic): use cumulative trapezoid with end corrections by spline
    from scipy.interpolate import CubicSpline
    cr = CubicSpline(rr, y.real).antiderivative()
    ci = CubicSpline(rr, y.imag).antiderivative()
    tail = y[0] / (lam - 2)
    I = cr(rr) - cr(rr[0]) + 1j * (ci(rr) - ci(rr[0])) + tail
    return y + 2 * I


def test(seed, n, p_off, a):
    rng = np.random.default_rng(seed)
    xi = (rng.normal(size=DEG + 1) + 1j * rng.normal(size=DEG + 1)) / np.sqrt(2)
    zero = lambda z: (0j, 0j, 0j)
    f0 = Field(xi, zero, 0.0)
    best = None
    seen = []
    for x in np.arange(-2, 2.01, 0.5):
        for y in np.arange(-2, 2.01, 0.5):
            s, F = f0.saddle(x + 0.013 + 1j * (y + 0.007))
            if not (abs(s) < 2.5 and abs(F) > 1.05 and abs(f0.X(s)) < 1e-10):
                continue
            if any(abs(s - t) < 1e-6 for t in seen):
                continue
            seen.append(s)
            for sign in (1, -1):
                try:
                    rr, g, lam = path(f0, s, F, sign, a, nstep=200)
                except Exception:
                    continue
                if np.all(np.isfinite(g)) and np.max(np.abs(np.diff(g))) < 0.1:
                    m = np.max(np.abs(g - s))
                    if best is None or m > best[0]:
                        best = (m, s, F, sign)
    if best is None:
        print("seed", seed, ": no separatrix with life > a"); return
    m, s, F, sign = best
    p = s + p_off
    out = []
    for c in (1.0, 1j):
        h = lambda z, c=c: (c * (z - p) ** n, c * n * (z - p) ** (n - 1), c * n * (n - 1) * (z - p) ** (n - 2) if n > 1 else 0j)
        eps = 1e-4
        M, G, S = [], [], []
        for t in (-eps, 0.0, eps):
            fl = Field(xi, h, t)
            st, Ft = fl.saddle(s)
            rr, g, lam = path(fl, st, Ft, sign, a)
            V = first_variation(fl, h, rr, g, st, lam)
            M.append(V[-1].imag); G.append(g[-1]); S.append((rr, g, V, fl))
        xiv = (G[2] - G[0]) / (2 * eps)
        rr, g, V, fl = S[1]
        Xa = fl.X(g[-1])
        flux = (np.conj(Xa) * xiv).imag
        dM = (M[2] - M[0]) / (2 * eps)
        out.append((dM, xiv, flux, M[1]))
        if c == 1.0:
            base = (rr, g, V, fl, h)
    rr, g, V, fl, h = base
    X = np.array([fl.X(z) for z in g])
    ang = np.unwrap(np.angle(V * X))
    w = np.exp(2 * rr) * np.abs(V) ** 2 / np.abs(X) ** 2
    integral = -4 * np.sum(0.5 * (w[1:] + w[:-1]) * np.diff(ang))
    # part r < rr[0]: the integrand decays like exp((lam-2) r)
    integral += -4 * w[0] * (ang[1] - ang[0]) / (rr[1] - rr[0]) / (lam - 2)
    # boundary term at a
    Xa, Va = X[-1], V[-1]
    Vd = np.exp(-2 * rr[-1]) * h(g[-1])[1] * Xa
    kap = (out[0][1] * np.conj(Xa)).real / abs(Xa) ** 2
    kap2 = (out[1][1] * np.conj(Xa)).real / abs(Xa) ** 2
    q, qd, pr, pd = Va.imag, Vd.imag, Va.real, Vd.real
    bd = kap * (qd + 2 * q) + kap2 * (pd + 2 * pr) - np.exp(2 * rr[-1]) / abs(Xa) ** 2 * (np.conj(Va) * Vd).imag
    print("seed %d n=%d |F|=%.3f maxdist=%.3f" % (seed, n, abs(F), m))
    for lab, o in zip(("h ", "ih"), out):
        print("   %s flux X^xi = % .8e   e^{2a} M_a = % .8e" % (lab, o[2], np.exp(2 * rr[-1]) * o[3]))
    print("   Q by differences = % .8e   integral + boundary = % .8e   (integral % .8e, boundary % .8e)" % (out[0][0] + out[1][0], integral + bd, integral, bd))


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    for seed in range(1, 6):
        for n in (1, 4):
            test(seed, n, 0.05 + 0.03j, 1.2)
