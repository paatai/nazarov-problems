"""The profile psi(v) = exp(-1/(v(1-v))) on (0,1) and the responses Z_rho used in the constructions.

Z_rho(tau) = rho * int_{-inf}^{tau} exp(-rho (tau - v)) psi(v) dv solves Z' + rho Z = rho psi, vanishes for
tau <= 0 and equals J_rho exp(-rho tau) for tau >= 1, where J_rho = rho int_0^1 exp(rho v) psi(v) dv.
Z_rho is tabulated on [0,1] by the cumulative trapezoidal rule; J_rho is taken from the same table, so the
tabulated Z_rho is continuous at tau = 1.  Shared by the check_*.py scripts.
"""
import numpy as np

GRID = np.linspace(0.0, 1.0, 400001)


def psi(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    w = v[m] * (1.0 - v[m])
    out[m] = np.exp(-1.0 / w)
    return out


def dpsi(v):
    v = np.asarray(v, dtype=float)
    out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    w = v[m] * (1.0 - v[m])
    out[m] = np.exp(-1.0 / w) * (1.0 - 2.0 * v[m]) / w**2
    return out


M0 = float(np.exp(-4.0))
m1 = float(np.abs(dpsi(np.linspace(0.0, 1.0, 2000001))).max())


class Response:
    """Tabulated Z_rho for a fixed rho >= 1."""

    def __init__(self, rho=1.0):
        self.rho = float(rho)
        f = np.exp(self.rho * GRID) * psi(GRID)
        cum = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(GRID))])
        self.table = self.rho * np.exp(-self.rho * GRID) * cum
        self.J = self.rho * cum[-1]

    def Z(self, tau):
        tau = np.asarray(tau, dtype=float)
        out = np.zeros_like(tau)
        inside = (tau > 0) & (tau < 1)
        out[inside] = np.interp(tau[inside], GRID, self.table)
        late = tau >= 1
        out[late] = self.J * np.exp(-self.rho * tau[late])
        return out

    def dZ(self, tau):
        return self.rho * (psi(tau) - self.Z(tau))

    def diff(self, tau_s, tau_t):
        """Z(tau_s) - Z(tau_t), computed without cancellation when both arguments are >= 1."""
        tau_s = np.asarray(tau_s, dtype=float)
        tau_t = np.asarray(tau_t, dtype=float)
        out = self.Z(tau_s) - self.Z(tau_t)
        late = (tau_s >= 1) & (tau_t >= 1)
        lo = np.minimum(tau_s[late], tau_t[late])
        gap = np.abs(tau_t[late] - tau_s[late])
        sign = np.where(tau_s[late] <= tau_t[late], -1.0, 1.0)
        out[late] = sign * self.J * np.exp(-self.rho * lo) * np.expm1(-self.rho * gap)
        return out


J = Response(1.0).J
