"""Vectorised Morse-Smale tracer for GEF-like polynomials (exploration only; NOT a proof).

All separatrices are traced simultaneously with fixed-step RK4 in arc length.
"""
import numpy as np
from scipy.special import gammaln

P_ = np.polynomial.polynomial


def horner3(c, z):
    """g, g', g'' of polynomial with coeffs c (low->high) at array z."""
    g = np.zeros_like(z, dtype=complex)
    d1 = np.zeros_like(g)
    d2 = np.zeros_like(g)
    for ck in c[::-1]:
        d2 = d2 * z + 2 * d1
        d1 = d1 * z + g
        g = g * z + ck
    return g, d1, d2


class Field:
    def __init__(self, c):
        self.c = np.asarray(c, dtype=complex)

    def LLp(self, z):
        g, d1, d2 = horner3(self.c, z)
        L = d1 / g
        return L, d2 / g - L * L, g

    def grad(self, z):
        g, d1, _ = horner3(self.c, z)
        return np.conj(d1 / g) - z

    def U(self, z):
        g, _, _ = horner3(self.c, z)
        return np.log(np.abs(g)) - 0.5 * np.abs(z) ** 2


class QexpPField:
    """g = Q(z) exp(P(z)) with polynomials Q, P (coeffs low->high)."""

    def __init__(self, qc, pc):
        self.qc = np.asarray(qc, dtype=complex)
        self.pc = np.asarray(pc, dtype=complex)
        self.p1 = P_.polyder(self.pc)
        self.p2 = P_.polyder(self.pc, 2)

    def LLp(self, z):
        q, q1, q2 = horner3(self.qc, z)
        a1 = P_.polyval(z, self.p1)
        a2 = P_.polyval(z, self.p2)
        L = q1 / q + a1
        Lp = q2 / q - (q1 / q) ** 2 + a2
        return L, Lp, q * np.exp(P_.polyval(z, self.pc))

    def grad(self, z):
        L, _, _ = self.LLp(z)
        return np.conj(L) - z

    def U(self, z):
        q, _, _ = horner3(self.qc, z)
        return np.log(np.abs(q)) + P_.polyval(z, self.pc).real - 0.5 * np.abs(z) ** 2


def gef(K, rng):
    k = np.arange(K + 1)
    xi = (rng.standard_normal(K + 1) + 1j * rng.standard_normal(K + 1)) / np.sqrt(2)
    return xi * np.exp(-0.5 * gammaln(k + 1))


def crit_points(F, B, h=0.1, iters=40):
    xs = np.arange(-B, B + h / 2, h)
    X, Y = np.meshgrid(xs, xs)
    z = (X + 1j * Y).ravel()
    for _ in range(iters):
        L, Lp, _ = F.LLp(z)
        r = -(np.conj(L) - z)
        den = np.abs(Lp) ** 2 - 1
        dz = (np.conj(Lp * r) + r) / den
        big = np.abs(dz) > 0.2
        dz[big] *= 0.2 / np.abs(dz[big])
        dz[~np.isfinite(dz)] = 0
        z = z + dz
    G = np.abs(F.grad(z))
    ok = (G < 1e-8) & (np.abs(z.real) <= B) & (np.abs(z.imag) <= B)
    z = z[ok]
    # dedupe
    z = z[np.argsort(z.real)]
    out = []
    for q in z:
        if not out or min(abs(q - p) for p in out[-30:]) > 1e-6:
            if all(abs(q - p) > 1e-6 for p in out):
                out.append(q)
    out = np.array(out)
    _, Lp, _ = F.LLp(out)
    return out, Lp


def zeros_of(F, B, h=0.12, iters=60):
    xs = np.arange(-B, B + h / 2, h)
    X, Y = np.meshgrid(xs, xs)
    z = (X + 1j * Y).ravel()
    for _ in range(iters):
        g, d1, _ = horner3(F.c, z)
        dz = -g / d1
        big = np.abs(dz) > 0.2
        dz[big] *= 0.2 / np.abs(dz[big])
        dz[~np.isfinite(dz)] = 0
        z = z + dz
    g, d1, _ = horner3(F.c, z)
    ok = (np.abs(g) < 1e-10 * np.abs(d1)) & (np.abs(z.real) <= B) & (np.abs(z.imag) <= B)
    z = z[ok]
    out = []
    for q in z:
        if all(abs(q - p) > 1e-7 for p in out):
            out.append(q)
    return np.array(out)


def trace_all(F, z0, sign, zeros, crit, ds=0.01, nmax=6000, rz=0.03, rc=0.03, box=None):
    """Trace many curves at once; sign=-1 descending, +1 ascending. Returns end codes.
    code: ('z', j) zero j, ('c', j) critical point j, ('o',) out of box, ('n',) not finished."""
    z = np.array(z0, dtype=complex)
    n = len(z)
    alive = np.ones(n, bool)
    end = [("n",)] * n
    steps = np.zeros(n, int)

    def vel(q):
        G = F.grad(q)
        a = np.abs(G)
        return sign * G / a

    for it in range(nmax):
        idx = np.nonzero(alive)[0]
        if len(idx) == 0:
            break
        q = z[idx]
        k1 = vel(q); k2 = vel(q + 0.5 * ds * k1); k3 = vel(q + 0.5 * ds * k2); k4 = vel(q + ds * k3)
        q = q + ds * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        bad = ~np.isfinite(q)
        q[bad] = z[idx][bad]
        z[idx] = q
        steps[idx] += 1
        if sign < 0 and len(zeros):
            d = np.abs(q[:, None] - zeros[None, :])
            j = d.argmin(1)
            hit = d[np.arange(len(q)), j] < rz
            for t in np.nonzero(hit)[0]:
                end[idx[t]] = ("z", int(j[t])); alive[idx[t]] = False
        if len(crit):
            d = np.abs(q[:, None] - crit[None, :])
            j = d.argmin(1)
            hit = (d[np.arange(len(q)), j] < rc) & (steps[idx] > 2 * rc / ds + 2)
            for t in np.nonzero(hit)[0]:
                if alive[idx[t]]:
                    end[idx[t]] = ("c", int(j[t])); alive[idx[t]] = False
        if box is not None:
            out = (np.abs(q.real) > box) | (np.abs(q.imag) > box)
            for t in np.nonzero(out)[0]:
                if alive[idx[t]]:
                    end[idx[t]] = ("o",); alive[idx[t]] = False
    return end, z


def trace_all2(F, z0, sign, zeros, crit, ds=0.01, dtmax=0.25, nmax=20000, rz=0.03, rc=0.03, box=None):
    """Like trace_all but in natural time with step dt = min(ds/|grad|, dtmax): stable near stiff
    (nearly degenerate) critical points, where unit-speed RK4 oscillates."""
    z = np.array(z0, dtype=complex)
    z_start = z.copy()
    n = len(z)
    alive = np.ones(n, bool)
    end = [("n",)] * n
    left = np.zeros(n, bool)

    for it in range(nmax):
        idx = np.nonzero(alive)[0]
        if len(idx) == 0:
            break
        q = z[idx]
        G = F.grad(q)
        dt = np.minimum(ds / np.maximum(np.abs(G), 1e-300), dtmax)

        def v(p):
            return sign * F.grad(p)
        k1 = v(q); k2 = v(q + 0.5 * dt * k1); k3 = v(q + 0.5 * dt * k2); k4 = v(q + dt * k3)
        qn = q + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        bad = ~np.isfinite(qn)
        qn[bad] = q[bad]
        z[idx] = qn
        left[idx] |= np.abs(qn - z_start[idx]) > 2 * rc
        if sign < 0 and len(zeros):
            d = np.abs(qn[:, None] - zeros[None, :])
            j = d.argmin(1)
            hit = d[np.arange(len(qn)), j] < rz
            for t in np.nonzero(hit)[0]:
                end[idx[t]] = ("z", int(j[t])); alive[idx[t]] = False
        if len(crit):
            d = np.abs(qn[:, None] - crit[None, :])
            j = d.argmin(1)
            hit = (d[np.arange(len(qn)), j] < rc) & left[idx]
            for t in np.nonzero(hit)[0]:
                if alive[idx[t]]:
                    end[idx[t]] = ("c", int(j[t])); alive[idx[t]] = False
        if box is not None:
            out = (np.abs(qn.real) > box) | (np.abs(qn.imag) > box)
            for t in np.nonzero(out)[0]:
                if alive[idx[t]]:
                    end[idx[t]] = ("o",); alive[idx[t]] = False
    return end, z


def morse_smale2(F, B, Bt, delta=1e-6, zeros=None, h=0.1, **kw):
    """morse_smale with the natural-time tracer trace_all2."""
    crit, Lp = crit_points(F, B, h=h)
    zer = zeros_of(F, B + 1.0) if zeros is None else np.asarray(zeros, dtype=complex)
    sad = np.abs(Lp) > 1
    S = crit[sad]
    al = np.angle(Lp[sad])
    asc = np.exp(-0.5j * al)
    desc = 1j * asc
    endd, _ = trace_all2(F, np.concatenate([S + delta * desc, S - delta * desc]), -1, zer, crit, box=Bt, **kw)
    enda, _ = trace_all2(F, np.concatenate([S + delta * asc, S - delta * asc]), +1, zer, crit, box=Bt, **kw)
    ns = len(S)
    return dict(crit=crit, Lp=Lp, sad=sad, zeros=zer, S=S,
                desc=[(endd[i], endd[i + ns]) for i in range(ns)],
                asc=[(enda[i], enda[i + ns]) for i in range(ns)])


def morse_smale(F, B, Bt, delta=1e-5, zeros=None, h=0.1, **kw):
    crit, Lp = crit_points(F, B, h=h)
    zer = zeros_of(F, B + 1.0) if zeros is None else np.asarray(zeros, dtype=complex)
    sad = np.abs(Lp) > 1
    S = crit[sad]
    al = np.angle(Lp[sad])
    asc = np.exp(-0.5j * al)
    desc = 1j * asc
    ds_starts = np.concatenate([S + delta * desc, S - delta * desc])
    as_starts = np.concatenate([S + delta * asc, S - delta * asc])
    endd, _ = trace_all(F, ds_starts, -1, zer, crit, box=Bt, **kw)
    enda, _ = trace_all(F, as_starts, +1, zer, crit, box=Bt, **kw)
    ns = len(S)
    return dict(crit=crit, Lp=Lp, sad=sad, zeros=zer, S=S,
                desc=[(endd[i], endd[i + ns]) for i in range(ns)],
                asc=[(enda[i], enda[i + ns]) for i in range(ns)])
