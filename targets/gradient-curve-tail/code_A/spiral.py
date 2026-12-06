"""Coherent-state spiral model for long gradient curves of U = log|f| - |z|^2/2.

g(z) = int_0^L A(s) exp(i psi(s)) k_{p(s)}(z) ds,  k_p(z) = exp(z conj(p) - |p|^2/2),
p(s) = Archimedean spiral (arm spacing gap), traversed from the outer end inwards, s = arclength,
A(s) = exp(-v s), psi' = Im(conj(p) p') (Bohr-Sommerfeld phase: stationary along the arm).

Normalised evaluation: g(z) e^{-|z|^2/2} = int A e^{i psi + i Im(z conj p)} e^{-|z-p|^2/2} ds, and g' has an extra conj(p).
Evidence only (numerics are never proof).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from math import lgamma


class Spiral:
    def __init__(self, gap=3.5, rho_in=6.0, rho_out=20.0, v=0.05, ds=0.04):
        self.gap, self.v, self.rho_in, self.rho_out = gap, v, rho_in, rho_out
        b = gap / (2 * np.pi)
        self.b = b
        th_out, th_in = rho_out / b, rho_in / b
        th = np.linspace(th_out, th_in, 400001)
        dsdth = b * np.sqrt(1 + th ** 2)
        s = np.concatenate([[0.0], np.cumsum(0.5 * (dsdth[1:] + dsdth[:-1]) * np.abs(np.diff(th)))])
        self.L = s[-1]
        n = int(self.L / ds) + 1
        sg = np.linspace(0, self.L, n)
        thg = np.interp(sg, s, th)
        self.s, self.th = sg, thg
        self.p = b * thg * np.exp(1j * thg)
        self.pc = np.conj(self.p)
        psi = b ** 2 * (thg ** 3 - th_out ** 3) / 3.0
        w = np.full(n, sg[1] - sg[0])
        w[0] *= 0.5
        w[-1] *= 0.5
        self.amp = w * np.exp(-v * sg)
        self.psi = psi
        dp = b * (1 + 1j * thg) * np.exp(1j * thg)
        self.tang = -dp / np.abs(dp)  # unit tangent in the direction of increasing s (inwards)
        self.pert = None

    def depth_at_radius(self, rho):
        """Arclength-from-outer-end times v for the arm at radius rho (clipped to [0, vL])."""
        s = np.pi * (self.rho_out ** 2 - np.clip(rho, self.rho_in, self.rho_out) ** 2) / self.gap
        return self.v * s

    def GG1(self, z):
        d2 = np.abs(z - self.p) ** 2
        m = d2 < 100.0
        ph = self.psi[m] + np.imag(z * self.pc[m])
        t = self.amp[m] * np.exp(1j * ph - 0.5 * d2[m])
        G, G1 = t.sum(), (t * self.pc[m]).sum()
        if self.pert is not None:
            H, H1 = self.pert.HH1(z)
            G, G1 = G + H, G1 + H1
        return G, G1

    def U(self, z):
        G, _ = self.GG1(z)
        return np.log(abs(G))

    def grad(self, z):
        G, G1 = self.GG1(z)
        return np.conj(G1 / G) - z, G

    def taylor_coeffs(self, K):
        """c_k = <g, z^k/sqrt(k!)>_Fock = int A e^{i psi} conj(p)^k e^{-|p|^2/2}/sqrt(k!) ds, k < K."""
        lp, ap = np.log(np.abs(self.p)), np.angle(self.pc)
        c = np.zeros(K, complex)
        base = np.log(self.amp) - 0.5 * np.abs(self.p) ** 2
        for k in range(K):
            ex = base + k * lp - 0.5 * lgamma(k + 1)
            c[k] = np.sum(np.exp(ex + 1j * (self.psi + k * ap)))
        return c


class Perturbation:
    """h = sum_k eps_k zeta_k z^k/sqrt(k!), zeta_k iid in the closed unit disc (worst case) or Gaussian."""

    def __init__(self, eps, zeta):
        self.eps, self.zeta = np.asarray(eps, float), np.asarray(zeta, complex)
        self.k = np.arange(len(eps))
        self.lg = np.array([0.5 * lgamma(k + 1) for k in self.k])

    def terms(self, z):
        r = abs(z)
        lr = np.log(r) if r > 0 else -np.inf
        with np.errstate(divide="ignore", invalid="ignore"):
            ex = self.k * lr - self.lg - 0.5 * r * r
        ex[0] = -0.5 * r * r
        return np.exp(ex), np.angle(z)

    def HH1(self, z):
        mag, a = self.terms(z)
        t = self.eps * self.zeta * mag * np.exp(1j * self.k * a)
        H = t.sum()
        H1 = (t[1:] * self.k[1:] / z).sum() if z != 0 else self.eps[1] * self.zeta[1]
        return H, H1

    def bound(self, z):
        """Deterministic bounds for |h| e^{-|z|^2/2} and |h'| e^{-|z|^2/2} when all |zeta_k| <= 1."""
        mag, _ = self.terms(z)
        r = max(abs(z), 1e-12)
        return (self.eps * mag).sum(), (self.eps[1:] * mag[1:] * self.k[1:] / r).sum()


def rk4_path(sp, z0, sign=+1.0, h=0.1, nmax=20000, stop_grad=1e-3, rmax=None):
    """Unit-speed integration of dz/dsigma = sign * gradU/|gradU|. Returns array of points."""
    pts = [z0]
    z = z0

    def F(z):
        gU, _ = sp.grad(z)
        return sign * gU / abs(gU), abs(gU)

    for _ in range(nmax):
        k1, a1 = F(z)
        if a1 < stop_grad:
            break
        k2, _ = F(z + 0.5 * h * k1)
        k3, _ = F(z + 0.5 * h * k2)
        k4, _ = F(z + h * k3)
        z = z + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        pts.append(z)
        if rmax is not None and abs(z) > rmax:
            break
    return np.array(pts)
