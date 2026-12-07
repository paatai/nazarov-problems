"""Generic model g = prod(z - a_j) * exp(H(z)), H polynomial (complex coefficients allowed).
U = log|g| - |z|^2/2, G = 2 d_z U = g'/g - conj(z), grad U = conj(G), w = (g'/g)'.  Evidence only."""
import numpy as np
from scipy.integrate import solve_ivp


class PModel:
    def __init__(self, zeros, hcoef):
        """hcoef[k] = coefficient of z^k in H."""
        self.zeros = np.array(zeros, dtype=complex)
        self.h = np.array(hcoef, dtype=complex)
        k = np.arange(len(self.h))
        self.h1 = (self.h * k)[1:]              # H'
        self.h2 = (self.h1 * np.arange(len(self.h1)))[1:]  # H''

    def _poly(self, c, z):
        r = np.zeros_like(z, dtype=complex)
        for a in c[::-1]:
            r = r * z + a
        return r

    def U(self, z):
        z = np.asarray(z, dtype=complex)
        u = np.real(self._poly(self.h, z)) - 0.5 * np.abs(z) ** 2
        for a in self.zeros:
            u = u + np.log(np.abs(z - a))
        return u

    def G(self, z):
        z = np.asarray(z, dtype=complex)
        L = self._poly(self.h1, z) if self.h1.size else 0 * z
        w = self._poly(self.h2, z) if self.h2.size else 0 * z
        for a in self.zeros:
            L = L + 1.0 / (z - a)
            w = w - 1.0 / (z - a) ** 2
        return L - np.conj(z), w

    def grad(self, z):
        return np.conj(self.G(z)[0])

    def newton(self, z0, it=80, tol=1e-13):
        z = complex(z0)
        for _ in range(it):
            G, w = self.G(z)
            V = np.conj(G)
            H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
            try:
                d = np.linalg.solve(H, [V.real, V.imag])
            except np.linalg.LinAlgError:
                return None
            dz = d[0] + 1j * d[1]
            if abs(dz) > 0.5:
                dz *= 0.5 / abs(dz)
            z = z - dz
            if abs(dz) < tol:
                break
        return z if abs(self.G(z)[0]) < 1e-9 else None

    def critical_points(self, center, R, h=0.05):
        xs = np.arange(-R, R + h, h)
        X, Y = np.meshgrid(xs, xs)
        Zg = center + (X + 1j * Y).ravel()
        Zg = Zg[np.abs(Zg - center) < R]
        G, w = self.G(Zg)
        A = np.abs(G).reshape(-1)
        seeds = Zg[A < 0.3]
        found = []
        for s in seeds:
            if self.zeros.size and np.min(np.abs(self.zeros - s)) < 0.03:
                continue
            r = self.newton(s)
            if r is None or abs(r - center) > R:
                continue
            if all(abs(r - f[0]) > 1e-7 for f in found):
                _, ww = self.G(r)
                found.append((r, 'max' if abs(ww) < 1 else 'saddle', complex(ww)))
        return found

    def directions(self, s):
        _, w = self.G(s)
        H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
        ev, V = np.linalg.eigh(H)
        return V[0, 0] + 1j * V[1, 0], V[0, 1] + 1j * V[1, 1]

    def trace(self, z0, sign=-1, smax=40.0, targets=(), rad=0.02, Rmax=50.0):
        def f(s, y):
            g = self.grad(y[0] + 1j * y[1]) * sign
            a = abs(g) + 1e-300
            return [g.real / a, g.imag / a]
        evs = []
        for t in targets:
            def ev(s, y, t=t):
                return abs(y[0] + 1j * y[1] - t) - rad
            ev.terminal = True
            evs.append(ev)
        def far(s, y):
            return Rmax - abs(y[0] + 1j * y[1])
        far.terminal = True
        evs.append(far)
        sol = solve_ivp(f, [0, smax], [z0.real, z0.imag], events=evs, rtol=1e-10, atol=1e-12, max_step=0.02)
        zend = sol.y[0, -1] + 1j * sol.y[1, -1]
        hit = None
        for t in targets:
            if abs(zend - t) < rad * 1.05:
                hit = t
        return hit, zend, sol.y[0] + 1j * sol.y[1]

    def separatrices(self, s, maxima=(), smax=40.0):
        """descending endpoints (zeros) and ascending endpoints (maxima) of saddle s."""
        d, a = self.directions(s)
        out = {}
        for nm, v, sg, tg in (('d+', d, -1, self.zeros), ('d-', -d, -1, self.zeros),
                              ('a+', a, 1, maxima), ('a-', -a, 1, maxima)):
            hit, zend, path = self.trace(s + 1e-5 * v, sign=sg, targets=list(tg), smax=smax)
            out[nm] = (hit, zend, path)
        return out
