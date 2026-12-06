"""Gradient-flow tools for U(z) = log|g(z)| - |z|^2/2, g entire.

The user supplies L(z) = g'(z)/g(z) and dL(z) = (g'/g)'(z) (meromorphic).
grad U (as a complex number U_x + i U_y) = conj(L(z)) - z.
Hessian quadratic form: D^2U[h,h] = Re(dL(z) h^2) - |h|^2, eigenvalues -1 +- |dL|.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve


class Landscape:
    def __init__(self, L, dL, zeros, logabs=None):
        self.L = L
        self.dL = dL
        self.zeros = list(zeros)
        self.logabs = logabs  # optional: log|g(z)|

    def grad(self, z):
        return np.conj(self.L(z)) - z

    def U(self, z):
        return self.logabs(z) - abs(z) ** 2 / 2

    def newton(self, z0, tol=1e-14, maxit=100):
        """Newton for F(z)=L(z)-conj(z)=0 (critical points), as a real 2D map."""
        z = complex(z0)
        for _ in range(maxit):
            F = self.L(z) - np.conj(z)
            A = self.dL(z)  # dF/dz
            B = -1.0  # dF/dzbar
            # solve A dz + B conj(dz) = -F
            # write dz = u; A u + B conj(u) = -F  -> conj: conj(B) u + conj(A) conj(u) = -conj(F)
            # => u = (-F*conj(A) + B*conj(F)) / (|A|^2 - |B|^2)
            det = abs(A) ** 2 - abs(B) ** 2
            u = (-F * np.conj(A) + B * np.conj(F)) / det
            z = z + u
            if abs(u) < tol:
                break
        return z

    def classify(self, z):
        q = self.dL(z)
        lam_plus = -1 + abs(q)
        lam_minus = -1 - abs(q)
        kind = 'saddle' if abs(q) > 1 else 'max'
        # eigenvectors: Re(q h^2) - |h|^2 ; max of Re(q h^2) when h^2 ~ conj(q)/|q|
        # ascending (eigenvalue -1+|q|) direction h_a = exp(-i arg(q)/2)
        h_a = np.exp(-0.5j * np.angle(q))
        h_d = 1j * h_a  # descending direction (eigenvalue -1-|q|)
        return dict(kind=kind, q=q, lam_plus=lam_plus, lam_minus=lam_minus,
                    h_asc=h_a, h_desc=h_d)

    def trace(self, z0, direction=-1, tmax=200.0, rmax=50.0, zero_tol=1e-3,
              crit=(), crit_tol=1e-4, rtol=1e-11, atol=1e-13, max_step=0.05):
        """Integrate the arclength-normalised flow dz/ds = direction*gradU/|gradU|.

        direction=-1: descending (towards zeros); +1: ascending.
        Stops when within zero_tol of a zero, beyond rmax, or within crit_tol of
        a listed critical point.
        Returns (path array, status string, info).
        """
        zeros = self.zeros

        def rhs(s, y):
            z = y[0] + 1j * y[1]
            G = self.grad(z)
            n = abs(G)
            if n == 0:
                return [0.0, 0.0]
            v = direction * G / n
            return [v.real, v.imag]

        events = []

        def mk_zero_event(a):
            def ev(s, y):
                return abs(y[0] + 1j * y[1] - a) - zero_tol
            ev.terminal = True
            ev.direction = -1
            return ev

        for a in zeros:
            events.append(mk_zero_event(a))

        def ev_far(s, y):
            return rmax - abs(y[0] + 1j * y[1])
        ev_far.terminal = True
        ev_far.direction = -1
        events.append(ev_far)

        def mk_crit_event(c):
            def ev(s, y):
                return abs(y[0] + 1j * y[1] - c) - crit_tol
            ev.terminal = True
            ev.direction = -1
            return ev

        for c in crit:
            events.append(mk_crit_event(c))

        sol = solve_ivp(rhs, (0, tmax), [z0.real, z0.imag], method='DOP853',
                        rtol=rtol, atol=atol, events=events, max_step=max_step,
                        dense_output=False)
        path = sol.y[0] + 1j * sol.y[1]
        status = 'tmax'
        info = None
        nz = len(zeros)
        for k, te in enumerate(sol.t_events):
            if len(te) > 0:
                if k < nz:
                    status = 'zero'
                    info = zeros[k]
                elif k == nz:
                    status = 'far'
                else:
                    status = 'crit'
                    info = crit[k - nz - 1]
                break
        return path, status, info
