"""Truncated GEF-type polynomial f(z) = sum_k xi_k z^k / sqrt(k!) with given coefficients,
plus tracing utilities for U = log|f| - |z|^2/2 that identify sinks by Newton refinement."""
import numpy as np
from math import lgamma
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


class Poly:
    def __init__(self, xi):
        self.xi = np.asarray(xi)
        n = len(xi)
        self.c = np.array([xi[k] * np.exp(-0.5 * lgamma(k + 1)) for k in range(n)])
        k = np.arange(n)
        self.c1 = (self.c * k)[1:]
        self.c2 = (self.c * k * (k - 1))[2:]

    @staticmethod
    def _horner(c, z):
        r = np.zeros_like(z, dtype=complex) if np.ndim(z) else 0j
        for a in c[::-1]:
            r = r * z + a
        return r

    def f(self, z):
        return self._horner(self.c, z)

    def f1(self, z):
        return self._horner(self.c1, z)

    def f2(self, z):
        return self._horner(self.c2, z)

    def L(self, z):
        return self.f1(z) / self.f(z)

    def q(self, z):
        F, F1, F2 = self.f(z), self.f1(z), self.f2(z)
        return F2 / F - (F1 / F) ** 2

    def grad(self, z):
        return np.conj(self.L(z)) - z

    def U(self, z):
        return np.log(np.abs(self.f(z))) - np.abs(z) ** 2 / 2

    def newton_zero(self, z, it=50):
        for _ in range(it):
            dz = self.f(z) / self.f1(z)
            z = z - dz
            if abs(dz) < 1e-14:
                break
        return z

    def newton_crit(self, z, it=60):
        for _ in range(it):
            F = self.L(z) - np.conj(z)
            A = self.q(z)
            det = abs(A) ** 2 - 1
            u = (-F * np.conj(A) - np.conj(F)) / det
            z = z + u
            if abs(u) < 1e-14:
                break
        return z

    def trace_desc(self, z0, rmax=7.0, smax=60.0, gstop=1e4, rtol=1e-10, atol=1e-12,
                   max_step=0.02, direction=-1, crit=(), crit_tol=1e-5):
        """Arclength-normalised flow. Descending (direction=-1) stops near a zero
        (|grad U|>gstop) and returns the zero found by Newton; ascending stops near
        listed critical points or by stagnation."""
        def rhs(s, y):
            z = y[0] + 1j * y[1]
            G = self.grad(z)
            n = abs(G)
            v = direction * G / n
            return [v.real, v.imag]

        def ev_zero(s, y):
            return gstop - abs(self.grad(y[0] + 1j * y[1]))
        ev_zero.terminal = True
        ev_zero.direction = -1

        def ev_far(s, y):
            return rmax - abs(y[0] + 1j * y[1])
        ev_far.terminal = True
        ev_far.direction = -1
        evs = [ev_zero, ev_far]
        for c in crit:
            def ev(s, y, c=c):
                return abs(y[0] + 1j * y[1] - c) - crit_tol
            ev.terminal = True
            ev.direction = -1
            evs.append(ev)
        sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], method='DOP853', rtol=rtol,
                        atol=atol, events=evs, max_step=max_step)
        path = sol.y[0] + 1j * sol.y[1]
        if len(sol.t_events[0]) and direction == -1:
            a = self.newton_zero(path[-1])
            return path, 'zero', a
        if len(sol.t_events[1]):
            return path, 'far', None
        for k in range(len(crit)):
            if len(sol.t_events[2 + k]):
                return path, 'crit', crit[k]
        return path, 'smax', None

    def real_crit(self, xmin, xmax, n=4000):
        """Real critical points: zeros of h(x) = f'(x) - x f(x) on [xmin,xmax]."""
        xs = np.linspace(xmin, xmax, n)
        h = lambda x: (self.f1(x + 0j) - x * self.f(x + 0j)).real
        hv = np.array([h(x) for x in xs])
        roots = []
        for i in range(n - 1):
            if hv[i] == 0:
                roots.append(xs[i])
            elif hv[i] * hv[i + 1] < 0:
                roots.append(brentq(h, xs[i], xs[i + 1], xtol=1e-15))
        return roots

    def real_zeros(self, xmin, xmax, n=4000):
        xs = np.linspace(xmin, xmax, n)
        fr = lambda x: self.f(x + 0j).real
        fv = np.array([fr(x) for x in xs])
        roots = []
        for i in range(n - 1):
            if fv[i] * fv[i + 1] < 0:
                roots.append(brentq(fr, xs[i], xs[i + 1], xtol=1e-15))
        return roots
