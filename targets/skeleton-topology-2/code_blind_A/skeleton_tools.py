"""Critical points, separatrices and the skeleton of U = log|f| - |z|^2/2.

f is given through L(z) = f'/f and L'(z) (vectorised callables), and its zeros.
grad U = conj(L(z)) - z  (as a complex number),
Hessian: U_zz = L'/2 , U_{z zbar} = -1/2.
"""
import numpy as np


def newton_critical(L, dL, z, it=60, tol=1e-12, maxstep=.3):
    """solve conj(z) = L(z): F = L(z) - conj(z) = 0, dF = L' dz - conj(dz)"""
    z = np.array(z, complex)
    for _ in range(it):
        F = L(z) - np.conj(z)
        A = dL(z)
        det = abs(A) ** 2 - 1
        # solve A d - conj(d) = -F  =>  d = ( -conj(A) F - conj(F) ) / (|A|^2 - 1)
        with np.errstate(all='ignore'):
            d = (-np.conj(A) * F - np.conj(F)) / det
        bad = ~np.isfinite(d)
        d[bad] = 0
        s = np.minimum(1, maxstep / np.maximum(abs(d), 1e-300))
        z = z + s * d
    F = L(z) - np.conj(z)
    ok = np.isfinite(F) & (abs(F) < tol * (1 + abs(z)) * (1 + abs(dL(z))))
    return z[ok]


def dedupe(z, tol=1e-6):
    out = []
    for w in z:
        if all(abs(w - o) > tol for o in out):
            out.append(w)
    return np.array(out, complex)


def split(dL, crit):
    """maxima, saddles, and the unit descending direction at the saddles"""
    A = dL(crit)
    sad = abs(A) > 1
    s = crit[sad]
    # Re( (L'/2) e^{2i th} ) is minimal for th = (pi - arg L')/2 : descending direction
    e = np.exp(1j * (np.pi - np.angle(A[sad])) / 2)
    return crit[~sad], s, e


def trace(L, z0, sign, zeros=None, maxima=None, h=.01, nmax=20000, rz=.02, rm=.02, rout=np.inf):
    """follow sign*(-grad U)/|grad U| with RK4 (arclength step, shortened near targets).
    sign=+1: descend, stop within rz of a zero; sign=-1: ascend, stop within rm of a maximum.
    returns the index of the target (-1: none, -2: left |z|<rout) and the paths' last points"""
    z = np.array(z0, complex)
    n = len(z)
    tgt = np.full(n, -1)
    active = np.ones(n, bool)
    T = zeros if sign > 0 else maxima
    r = rz if sign > 0 else rm

    def dirf(w):
        g = -(np.conj(L(w)) - w) * sign
        a = abs(g)
        return g / np.where(a > 0, a, 1)

    for _ in range(nmax):
        k = np.nonzero(active)[0]
        if len(k) == 0:
            break
        w = z[k]
        if len(T):
            D = abs(w[:, None] - T[None, :])
            j = D.argmin(1)
            dm = D[np.arange(len(k)), j]
        else:
            j = np.zeros(len(k), int); dm = np.full(len(k), np.inf)
        hit = dm < r
        tgt[k[hit]] = j[hit]
        active[k[hit]] = False
        out = abs(w) > rout
        tgt[k[out & ~hit]] = -2
        active[k[out]] = False
        go = ~hit & ~out
        k = k[go]
        if len(k) == 0:
            continue
        w = z[k]
        hh = np.minimum(h, dm[go] / 4)
        k1 = dirf(w)
        k2 = dirf(w + hh / 2 * k1)
        k3 = dirf(w + hh / 2 * k2)
        k4 = dirf(w + hh * k3)
        z[k] = w + hh / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return tgt, z


def winding(path, p):
    d = np.diff(np.unwrap(np.angle(path - p)))
    return int(round(d.sum() / (2 * np.pi)))
