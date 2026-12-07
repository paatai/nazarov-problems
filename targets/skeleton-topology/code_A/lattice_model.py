"""Lattice model for U = log|g| - |z|^2/2 with g = sigma_Lambda(z - c) * prod (z-b_j)/(z-a_j).

Lambda = sqrt(pi)(Z + iZ) has covolume pi, and U_sigma(z) = log|theta_1(sqrt(pi) z, e^{-pi})| - y^2 (+const)
is exactly Lambda-periodic.  Zeros a_j (removed) must lie in c + Lambda; zeros b_j are added.
Evidence only: double precision numerics.
"""
import numpy as np
from scipy.integrate import solve_ivp

SP = np.sqrt(np.pi)
Q = np.exp(-np.pi)
NT = 12
_n = np.arange(NT)
_c = 2.0 * (-1.0) ** _n * Q ** ((_n + 0.5) ** 2)
_k = 2 * _n + 1


def _theta(v):
    """theta1, theta1', theta1'' at complex array v (|Im v| <= ~pi)."""
    v = np.asarray(v, dtype=complex)[..., None]
    s = np.sin(_k * v)
    co = np.cos(_k * v)
    t0 = (_c * s).sum(-1)
    t1 = (_c * _k * co).sum(-1)
    t2 = -(_c * _k ** 2 * s).sum(-1)
    return t0, t1, t2


def _reduce(z):
    m = np.round(z.real / SP)
    n = np.round(z.imag / SP)
    return z - SP * (m + 1j * n)


class Model:
    def __init__(self, c=0.0, add=(), remove=()):
        self.c = complex(c)
        self.add = np.array(add, dtype=complex)
        self.remove = np.array(remove, dtype=complex)

    def zeros_near(self, R, center=0.0):
        """All zeros of g in the disc |z-center|<R."""
        ks = np.arange(-int(R / SP) - 3, int(R / SP) + 4)
        K1, K2 = np.meshgrid(ks, ks)
        lat = (self.c + SP * (K1 + 1j * K2)).ravel()
        keep = np.ones(lat.size, bool)
        for a in self.remove:
            keep &= np.abs(lat - a) > 1e-9
        Z = np.concatenate([lat[keep], self.add])
        return Z[np.abs(Z - center) < R]

    def U(self, z):
        z = np.asarray(z, dtype=complex)
        zr = _reduce(z - self.c)
        t0, _, _ = _theta(SP * zr)
        u = np.log(np.abs(t0)) - zr.imag ** 2
        for b in self.add:
            u = u + np.log(np.abs(z - b))
        for a in self.remove:
            u = u - np.log(np.abs(z - a))
        return u

    def G(self, z):
        """G = 2 d_z U ; grad U = conj(G).  Also returns w = L' (so Hess U from w)."""
        z = np.asarray(z, dtype=complex)
        zr = _reduce(z - self.c)
        t0, t1, t2 = _theta(SP * zr)
        r1 = t1 / t0
        G = SP * r1 + 2j * zr.imag
        w = 1.0 + np.pi * (t2 / t0 - r1 ** 2)
        for b in self.add:
            G = G + 1.0 / (z - b)
            w = w - 1.0 / (z - b) ** 2
        for a in self.remove:
            G = G - 1.0 / (z - a)
            w = w + 1.0 / (z - a) ** 2
        return G, w

    def grad(self, z):
        G, _ = self.G(z)
        return np.conj(G)

    def newton(self, z0, it=60, tol=1e-13):
        z = complex(z0)
        for _ in range(it):
            G, w = self.G(z)
            V = np.conj(G)
            H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
            try:
                d = np.linalg.solve(H, [V.real, V.imag])
            except np.linalg.LinAlgError:
                return None
            z = z - (d[0] + 1j * d[1])
            if abs(d[0] + 1j * d[1]) < tol:
                return z
        return z if abs(self.G(z)[0]) < 1e-9 else None

    def critical_points(self, R, center=0.0, h=0.12):
        """Newton from a grid; returns list of (z, type, w)."""
        xs = np.arange(center.real - R, center.real + R + h, h) if isinstance(center, complex) else np.arange(-R, R + h, h) + np.real(center)
        ys = np.arange(-R, R + h, h) + np.imag(center)
        X, Y = np.meshgrid(xs, ys)
        Zg = (X + 1j * Y).ravel()
        Zg = Zg[np.abs(Zg - center) < R]
        G, w = self.G(Zg)
        # seeds: local minima of |G| on the grid (cheap filter)
        seeds = Zg[np.abs(G) < 0.6]
        found = []
        zeros = self.zeros_near(R + 2, center)
        for s in seeds:
            if np.min(np.abs(zeros - s)) < 0.05:
                continue
            r = self.newton(s)
            if r is None or abs(r - center) > R:
                continue
            if np.min(np.abs(zeros - r)) < 1e-6:
                continue
            if all(abs(r - f[0]) > 1e-7 for f in found):
                _, ww = self.G(r)
                typ = 'max' if abs(ww) < 1 else 'saddle'
                found.append((r, typ, complex(ww)))
        return found

    def directions(self, s):
        """unit eigenvectors (descending, ascending) of Hess U at a saddle s."""
        _, w = self.G(s)
        H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
        ev, V = np.linalg.eigh(H)
        d = V[:, 0][0] + 1j * V[:, 0][1]  # eigenvalue -1-|w| (descending)
        a = V[:, 1][0] + 1j * V[:, 1][1]  # eigenvalue -1+|w| (ascending)
        return d, a

    def trace(self, z0, sign=-1, smax=60.0, zeros=None, maxima=None, saddles=None, rstop=1e-3, h0=None):
        """Follow sign*grad U by arclength from z0.  sign=-1 descending, +1 ascending.
        Stops near a zero (desc), near a max (asc), near a saddle, or at smax."""
        def f(s, y):
            g = self.grad(y[0] + 1j * y[1]) * sign
            a = abs(g)
            return [g.real / a, g.imag / a]

        events = []
        targets = []
        if sign < 0 and zeros is not None:
            targets += [('zero', z) for z in zeros]
        if sign > 0 and maxima is not None:
            targets += [('max', z) for z in maxima]
        if saddles is not None:
            targets += [('saddle', z) for z in saddles]

        def mk(t, rad):
            def ev(s, y):
                return abs(y[0] + 1j * y[1] - t) - rad
            ev.terminal = True
            return ev
        for kind, t in targets:
            rad = 0.02 if kind != 'zero' else 0.02
            if abs(z0 - t) > 2 * rad:
                events.append(mk(t, rad))
        sol = solve_ivp(f, [0, smax], [z0.real, z0.imag], events=events, rtol=1e-10, atol=1e-12, max_step=0.05)
        zend = sol.y[0, -1] + 1j * sol.y[1, -1]
        hit = None
        for i, kind_t in enumerate([kt for kt in targets if abs(z0 - kt[1]) > 0.04]):
            pass
        # identify which target was hit
        best = None
        for kind, t in targets:
            if abs(zend - t) < 0.021:
                best = (kind, t)
        path = sol.y[0] + 1j * sol.y[1]
        return best, zend, path
