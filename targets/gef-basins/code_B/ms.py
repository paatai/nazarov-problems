"""
Numerical Morse-Smale explorer for U(z) = log|g(z)| - |z|^2/2   (exploration only; NOT a proof).

Conventions
  L(z)  = g'(z)/g(z)         (holomorphic off the zeros of g)
  grad U = conj(L(z)) - z    (as a complex number U_x + i U_y)
  Hess U = -I + M(w),  w = L'(z),  M(w) v = conj(w v);  eigenvalues -1 +- |w|
  saddle <=> |w| > 1,  local max <=> |w| < 1.
  w = |w| e^{i alpha}:  ascending eigendirection e^{-i alpha/2}, descending i e^{-i alpha/2}.
Gradient curves are traced with unit speed  dZ/ds = -+ grad U / |grad U|.
"""
import numpy as np
from scipy.integrate import solve_ivp


class Potential:
    """g given through callables for g, g', g'' (complex numpy-vectorised)."""

    def __init__(self, g, dg, d2g, zeros=None, name=""):
        self.g, self.dg, self.d2g = g, dg, d2g
        self.zeros_hint = zeros
        self.name = name

    def U(self, z):
        return np.log(np.abs(self.g(z))) - 0.5 * np.abs(z) ** 2

    def L(self, z):
        return self.dg(z) / self.g(z)

    def Lp(self, z):
        gz = self.g(z)
        return self.d2g(z) / gz - (self.dg(z) / gz) ** 2

    def grad(self, z):
        return np.conj(self.L(z)) - z


def poly_potential(coeffs_low_to_high, name=""):
    c = np.asarray(coeffs_low_to_high, dtype=complex)
    p = np.polynomial.polynomial
    c1 = p.polyder(c)
    c2 = p.polyder(c1)
    return Potential(lambda z: p.polyval(z, c), lambda z: p.polyval(z, c1),
                     lambda z: p.polyval(z, c2), name=name)


def gef_coeffs(K, rng):
    from scipy.special import gammaln
    k = np.arange(K + 1)
    xi = (rng.standard_normal(K + 1) + 1j * rng.standard_normal(K + 1)) / np.sqrt(2)
    return xi * np.exp(-0.5 * gammaln(k + 1)), xi


# ---------------------------------------------------------------- critical points
def newton_crit(P, z0, maxit=60, tol=1e-13):
    z = complex(z0)
    for _ in range(maxit):
        r = -P.grad(z)
        w = P.Lp(z)
        den = abs(w) ** 2 - 1.0
        if abs(den) < 1e-14 or not np.isfinite(den):
            return None
        dz = (np.conj(w * r) + r) / den
        if abs(dz) > 0.25:
            dz *= 0.25 / abs(dz)
        z += dz
        if not np.isfinite(z):
            return None
        if abs(dz) < tol:
            return z
    return z if abs(P.grad(z)) < 1e-9 else None


def find_critical_points(P, xlim, ylim, h=0.1, mindist=1e-6):
    xs = np.arange(xlim[0], xlim[1] + h / 2, h)
    ys = np.arange(ylim[0], ylim[1] + h / 2, h)
    X, Y = np.meshgrid(xs, ys)
    Z = (X + 1j * Y).ravel()
    with np.errstate(all="ignore"):
        G = np.abs(P.grad(Z))
    # seed only from points where |grad| is a local candidate (cheap filter)
    seeds = Z[G < 3.0]
    found = []
    for z0 in seeds:
        with np.errstate(all="ignore"):
            z = newton_crit(P, z0)
        if z is None:
            continue
        if not (xlim[0] - 1e-9 <= z.real <= xlim[1] + 1e-9 and ylim[0] - 1e-9 <= z.imag <= ylim[1] + 1e-9):
            continue
        if all(abs(z - q) > mindist for q in found):
            found.append(z)
    out = []
    for z in found:
        w = P.Lp(z)
        out.append(dict(z=z, w=w, kind="saddle" if abs(w) > 1 else "max", U=float(P.U(z))))
    return out


def newton_zero(P, z0, maxit=60, tol=1e-14):
    z = complex(z0)
    for _ in range(maxit):
        gz, dgz = P.g(z), P.dg(z)
        if dgz == 0:
            return None
        dz = -gz / dgz
        if abs(dz) > 0.25:
            dz *= 0.25 / abs(dz)
        z += dz
        if abs(dz) < tol * max(1, abs(z)):
            return z
    return z if abs(P.g(z)) < 1e-8 * abs(P.dg(z)) else None


def find_zeros(P, xlim, ylim, h=0.15, mindist=1e-7):
    xs = np.arange(xlim[0], xlim[1] + h / 2, h)
    ys = np.arange(ylim[0], ylim[1] + h / 2, h)
    X, Y = np.meshgrid(xs, ys)
    Z = (X + 1j * Y).ravel()
    with np.errstate(all="ignore"):
        Uz = P.U(Z)
    # zeros are where U is very low relative to neighbourhood; seed from low U points
    seeds = Z[Uz < np.percentile(Uz, 35)]
    found = []
    for z0 in seeds:
        with np.errstate(all="ignore"):
            z = newton_zero(P, z0)
        if z is None:
            continue
        if not (xlim[0] - 1e-9 <= z.real <= xlim[1] + 1e-9 and ylim[0] - 1e-9 <= z.imag <= ylim[1] + 1e-9):
            continue
        if all(abs(z - q) > mindist for q in found):
            found.append(z)
    return found


# ---------------------------------------------------------------- separatrices
def trace(P, z0, sign, crit, zeros, box, smax=60.0, rz=0.02, rc=0.02, max_step=0.02):
    """sign=-1: descending (follow -grad U); sign=+1 ascending. Unit speed."""

    def rhs(s, y):
        z = y[0] + 1j * y[1]
        G = P.grad(z)
        a = abs(G)
        if a == 0 or not np.isfinite(a):
            return [0.0, 0.0]
        v = sign * G / a
        return [v.real, v.imag]

    events = []

    def ev_box(s, y):
        x, yy = y
        return min(x - box[0], box[1] - x, yy - box[2], box[3] - yy)

    ev_box.terminal = True
    events.append(ev_box)
    if sign < 0:
        def ev_zero(s, y):
            z = y[0] + 1j * y[1]
            return min(abs(z - a) for a in zeros) - rz if zeros else 1.0
        ev_zero.terminal = True
        events.append(ev_zero)
    def ev_crit(s, y):
        z = y[0] + 1j * y[1]
        if s < 3 * rc:
            return 1.0
        return min(abs(z - c["z"]) for c in crit) - rc if crit else 1.0
    ev_crit.terminal = True
    events.append(ev_crit)
    sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], events=events, max_step=max_step,
                    rtol=1e-9, atol=1e-11)
    path = sol.y[0] + 1j * sol.y[1]
    zend = path[-1]
    # classify endpoint
    end = ("none", None)
    if sign < 0 and zeros:
        d = [abs(zend - a) for a in zeros]
        j = int(np.argmin(d))
        if d[j] <= rz * 1.5:
            end = ("zero", j)
    if end[0] == "none" and crit:
        d = [abs(zend - c["z"]) for c in crit]
        j = int(np.argmin(d))
        if d[j] <= rc * 1.5:
            end = (crit[j]["kind"], j)
    if end[0] == "none":
        if ev_box(0, [zend.real, zend.imag]) < 1e-6:
            end = ("out", None)
    return path, end


def separatrices(P, crit, zeros, box, delta=1e-4, **kw):
    """For each saddle return its 2 descending and 2 ascending separatrices."""
    res = []
    for i, c in enumerate(crit):
        if c["kind"] != "saddle":
            continue
        s, w = c["z"], c["w"]
        al = np.angle(w)
        asc = np.exp(-0.5j * al)
        desc = 1j * asc
        item = dict(i=i, z=s, desc=[], asc=[])
        for sg in (+1, -1):
            path, end = trace(P, s + sg * delta * desc, -1, crit, zeros, box, **kw)
            item["desc"].append((path, end))
            path, end = trace(P, s + sg * delta * asc, +1, crit, zeros, box, **kw)
            item["asc"].append((path, end))
        res.append(item)
    return res
