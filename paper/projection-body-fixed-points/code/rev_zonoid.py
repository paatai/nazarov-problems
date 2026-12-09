"""Iteration of the projection body operator on zonoids of revolution in R^3.

A rotation-invariant even generating measure mu on S^2 is stored as
    A   : total mass at the poles {+-e3}          (segment summand  [-A e3, A e3])
    B   : total mass on the equator, uniform       (disc summand of radius 2B/pi)
    m[k]: diffuse mass of the polar-angle cell k   (theta in (0, pi/2), folded)
h_mu(u) = int |<u,v>| dmu(v).  The generating measure of Pi Z is nu = 2 Phi_#(|v x w| mu (x) mu),
Phi(v,w) = (v x w)/|v x w|.  Exact bookkeeping of the singular parts:
    A_nu = 4 B^2 / pi                       (equator x equator)
    B_nu = 4 A (B + sum_k m_k sin th_k)     (pole x non-pole)
    m_nu = 2 Phi_#(|v x w| [2 mu_E x mu_d + mu_d x mu_d])  (diffuse; binned)
Normalisation: T = diag(a,a,b) with a = h(e1), b = h(e3) of Pi Z; the new measure is T^{-1} * nu.
"""
import numpy as np


class RevGrid:
    def __init__(self, N=160, Nphi=384, sub=2):
        self.N = N
        self.edges = np.linspace(0.0, np.pi / 2, N + 1)
        self.th = 0.5 * (self.edges[1:] + self.edges[:-1])
        self.Nphi = Nphi
        # azimuth differences: midpoint rule on [0, 2pi)
        self.phi = (np.arange(Nphi) + 0.5) * 2 * np.pi / Nphi
        # sub-sampling of each cell for the source rings
        self.sub = sub
        w = self.edges[1] - self.edges[0]
        offs = (np.arange(sub) + 0.5) / sub - 0.5
        self.th_src = (self.th[:, None] + offs[None, :] * w)  # N x sub
        self._prep()

    def _prep(self):
        N, sub, Nphi = self.N, self.sub, self.Nphi
        ths = self.th_src.ravel()
        s, c = np.sin(ths), np.cos(ths)
        self.s_src, self.c_src = s, c
        # equator x ring(theta): v = (cos a, sin a, 0), w at polar theta, azimuth difference phi
        st, ct = s[:, None], c[:, None]
        sp = np.abs(np.sin(self.phi))[None, :]
        cross = np.sqrt(ct ** 2 + st ** 2 * sp ** 2)
        cosn = np.clip(st * sp / cross, 0, 1)
        thn = np.arccos(cosn)
        self.EQ_bins = np.clip(np.searchsorted(self.edges, thn) - 1, 0, N - 1)  # (N*sub) x Nphi
        self.EQ_w = cross / Nphi  # average over phi
        # ring x ring
        cp = np.cos(self.phi)
        c1 = c[:, None, None]; s1 = s[:, None, None]
        c2 = c[None, :, None]; s2 = s[None, :, None]
        dot = c1 * c2 + s1 * s2 * cp[None, None, :]
        cr = np.sqrt(np.clip(1 - dot ** 2, 0, None))
        num = s1 * s2 * np.abs(np.sin(self.phi))[None, None, :]
        with np.errstate(invalid='ignore', divide='ignore'):
            cosn = np.where(cr > 1e-14, num / np.maximum(cr, 1e-300), 0.0)
        thn = np.arccos(np.clip(cosn, 0, 1))
        self.RR_bins = np.clip(np.searchsorted(self.edges, thn) - 1, 0, N - 1).astype(np.int32)
        self.RR_w = (cr / Nphi).astype(np.float64)

    def src_masses(self, m):
        return np.repeat(m / self.sub, self.sub)

    def pi_step(self, A, B, m):
        """Generating measure of Pi Z (unnormalised)."""
        N = self.N
        ms = self.src_masses(m)
        sin_mean = np.sum(ms * self.s_src)
        A2 = 4 * B ** 2 / np.pi
        B2 = 4 * A * (B + sin_mean)
        md = np.zeros(N)
        # 2 * 2 * (B) * equator x diffuse
        wts = (ms[:, None] * self.EQ_w) * (4 * B)
        np.add.at(md, self.EQ_bins.ravel(), wts.ravel())
        # 2 * diffuse x diffuse
        wts2 = 2 * (ms[:, None, None] * ms[None, :, None]) * self.RR_w
        md += np.bincount(self.RR_bins.ravel(), weights=wts2.ravel(), minlength=N)[:N]
        return A2, B2, md

    def h_e1_e3(self, A, B, m):
        ms = self.src_masses(m)
        h1 = (2 / np.pi) * (B + np.sum(ms * self.s_src))
        h3 = A + np.sum(ms * self.c_src)
        return h1, h3

    def apply_T(self, A, B, m, a, b):
        """Generating measure of T Z for T = diag(a,a,b)."""
        N = self.N
        ms = self.src_masses(m)
        ths = self.th_src.ravel()
        newth = np.arctan2(a * np.sin(ths), b * np.cos(ths))
        wt = np.sqrt(a ** 2 * np.sin(ths) ** 2 + b ** 2 * np.cos(ths) ** 2)
        mass = ms * wt
        # cloud-in-cell deposit onto cell midpoints (keeps mass inside (0, pi/2))
        h = self.edges[1] - self.edges[0]
        x = newth / h - 0.5
        i0 = np.floor(x).astype(int)
        f = x - i0
        out = np.zeros(N)
        lo = np.clip(i0, 0, N - 1); hi = np.clip(i0 + 1, 0, N - 1)
        np.add.at(out, lo, mass * (1 - f))
        np.add.at(out, hi, mass * f)
        return b * A, a * B, out

    def normalised_step(self, A, B, m):
        A2, B2, m2 = self.pi_step(A, B, m)
        a, b = self.h_e1_e3(A2, B2, m2)
        A3, B3, m3 = self.apply_T(A2, B2, m2, 1 / a, 1 / b)
        return A3, B3, m3, (a, b)


def ball_measure(G, r=1.0):
    """Unit ball: generating measure (r/(2 pi))... h = r: uniform measure of total mass 2r (folded density sin th)."""
    # h_ball(u) = int |<u,v>| c dsigma = c * 2 pi  ->  c = r/(2 pi); folded polar density 2 * c * 2 pi sin th
    dens = 2 * (r / (2 * np.pi)) * 2 * np.pi * np.sin(G.th)
    m = dens * (G.edges[1] - G.edges[0])
    return 0.0, 0.0, m


def cylinder_measure(r=1.0, s=1.0):
    return s, np.pi * r / 2, None
