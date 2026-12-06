"""Numerical exploration (evidence only, not proof).

Potential U_g(z) = sum_j log|z - z_j| - |z|^2/2 for a polynomial g = prod (z - z_j).
Gradient (as a complex number): grad U = conj(phi) - z, phi = g'/g = sum 1/(z - z_j).
Flow: dZ/dt = V(Z) := -grad U = Z - conj(phi(Z)).
Hessian eigenvalues -1 +- |psi|, psi = phi' = -sum 1/(z - z_j)^2.
  saddle: |psi| > 1, maximum: |psi| < 1.
  ascending eigendirection  e^{-i theta/2}, descending  i e^{-i theta/2}, theta = arg psi.
"""
import numpy as np


def ginibre_zeros(n, seed):
    rng = np.random.default_rng(seed)
    A = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    return np.linalg.eigvals(A)


class Land:
    def __init__(self, Z):
        self.Z = np.asarray(Z, dtype=complex)

    def phi(self, w):
        w = np.asarray(w, dtype=complex)
        return np.sum(1.0 / (w[..., None] - self.Z), axis=-1)

    def psi(self, w):
        w = np.asarray(w, dtype=complex)
        return -np.sum(1.0 / (w[..., None] - self.Z) ** 2, axis=-1)

    def U(self, w):
        w = np.asarray(w, dtype=complex)
        return np.sum(np.log(np.abs(w[..., None] - self.Z)), axis=-1) - np.abs(w) ** 2 / 2

    def V(self, w):
        w = np.asarray(w, dtype=complex)
        return w - np.conj(self.phi(w))


def critical_points(L, xlim, ylim, h=0.07, iters=60):
    xs = np.arange(xlim[0], xlim[1] + 1e-12, h)
    ys = np.arange(ylim[0], ylim[1] + 1e-12, h)
    X, Y = np.meshgrid(xs, ys)
    W = (X + 1j * Y).ravel()
    for _ in range(iters):
        F = L.phi(W) - np.conj(W)
        ps = L.psi(W)
        den = np.abs(ps) ** 2 - 1
        den = np.where(np.abs(den) < 1e-14, 1e-14, den)
        st = -(np.conj(F) + np.conj(ps) * F) / den
        a = np.abs(st)
        st = np.where(a > 0.1, 0.1 * st / np.maximum(a, 1e-300), st)
        W = W + st
    F = np.abs(L.phi(W) - np.conj(W))
    ok = (F < 1e-9) & (W.real > xlim[0]) & (W.real < xlim[1]) & (W.imag > ylim[0]) & (W.imag < ylim[1])
    W = W[ok]
    # distance to zeros
    dz = np.min(np.abs(W[:, None] - L.Z[None, :]), axis=1)
    W = W[dz > 1e-3]
    out = []
    for w in W:
        if all(abs(w - u) > 1e-6 for u in out):
            out.append(w)
    out = np.array(out)
    ps = L.psi(out)
    sad = out[np.abs(ps) > 1]
    mx = out[np.abs(ps) < 1]
    return sad, mx


def rk4_paths(L, P0, sign, h=0.004, nsteps=6000, targets=None, rstop=0.02, box=None, exclude=None):
    """Integrate dZ/ds = sign*V/|V| for all starting points simultaneously.
    Returns final points and index of target hit (-1 if none).
    exclude[i] = index of a target that particle i must ignore (its own saddle)."""
    P = np.array(P0, dtype=complex)
    alive = np.ones(len(P), bool)
    hit = -np.ones(len(P), int)
    T = targets  # array of complex target points
    if exclude is None:
        exclude = -np.ones(len(P), int)
    exclude = np.asarray(exclude)
    for _ in range(nsteps):
        if not alive.any():
            break
        idx = np.where(alive)[0]
        Q = P[idx]

        def f(q):
            v = L.V(q)
            return sign * v / np.maximum(np.abs(v), 1e-300)

        k1 = f(Q)
        k2 = f(Q + 0.5 * h * k1)
        k3 = f(Q + 0.5 * h * k2)
        k4 = f(Q + h * k3)
        Q = Q + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        P[idx] = Q
        d = np.abs(Q[:, None] - T[None, :])
        ex = exclude[idx]
        okx = ex >= 0
        d[np.where(okx)[0], ex[okx]] = np.inf
        j = np.argmin(d, axis=1)
        close = d[np.arange(len(Q)), j] < rstop
        hit[idx[close]] = j[close]
        alive[idx[close]] = False
        if box is not None:
            out = (np.abs(Q.real) > box) | (np.abs(Q.imag) > box)
            alive[idx[out]] = False
    return P, hit


def skeleton(L, R=5.0, delta=1e-3):
    sad, mx = critical_points(L, (-R, R), (-R, R))
    ps = L.psi(sad)
    th = np.angle(ps)
    ea = np.exp(-1j * th / 2)        # ascending eigendirection
    ed = 1j * np.exp(-1j * th / 2)   # descending eigendirection
    # descending branches: +ed, -ed ; targets zeros + saddles + maxima
    zeros = L.Z
    ns = len(sad)
    tgt_d = np.concatenate([zeros, sad])
    P0 = np.concatenate([sad + delta * ed, sad - delta * ed])
    exd = np.concatenate([len(zeros) + np.arange(ns)] * 2)
    _, hd = rk4_paths(L, P0, +1.0, targets=tgt_d, box=R + 3, exclude=exd)
    tgt_a = np.concatenate([mx, sad])
    P0 = np.concatenate([sad + delta * ea, sad - delta * ea])
    exa = np.concatenate([len(mx) + np.arange(ns)] * 2)
    Pa, ha = rk4_paths(L, P0, -1.0, targets=tgt_a, box=R + 3, exclude=exa)
    return dict(sad=sad, mx=mx, ea=ea, ed=ed, dplus=hd[:ns], dminus=hd[ns:],
                aplus=ha[:ns], aminus=ha[ns:], Pa=Pa, nz=len(zeros))


def analyse(L, sk, Rin=3.0):
    sad, mx = sk['sad'], sk['mx']
    nz = sk['nz']
    res = {}
    # zeros
    Z = L.Z
    conf = []
    for ia, a in enumerate(Z):
        if abs(a) > Rin:
            continue
        S = 0
        others = []
        bad = False
        for k in range(len(sad)):
            e = [sk['dplus'][k], sk['dminus'][k]]
            if any(x < 0 or x >= nz for x in e):
                if ia in e:
                    bad = True
                continue
            c = e.count(ia)
            S += c
            if c == 1:
                others.append(e[0] if e[1] == ia else e[1])
        N = len(set(others))
        res[('zero', ia)] = (S, N, bad)
        if not bad and N < S:
            conf.append(('zero', ia, a, S, N, sorted(others)))
    return res, conf


def max_arcs(L, sk, im):
    """Arc zeros at maximum im from saddle data (cyclic order).
    Returns list of (angle, saddle, sign, zero_left, zero_right) sorted by angle, and
    the list of arc zeros (arc between branch i and i+1 counterclockwise), consistency flag."""
    sad, mx = sk['sad'], sk['mx']
    ns = len(sad)
    m = mx[im]
    branches = []
    for k in range(ns):
        for sgn, key, off in ((+1, 'aplus', 0), (-1, 'aminus', ns)):
            if sk[key][k] == im:
                u = sgn * sk['ea'][k]
                ed = sk['ed'][k]
                dl = 'dplus' if np.imag(np.conj(u) * ed) > 0 else 'dminus'
                dr = 'dminus' if dl == 'dplus' else 'dplus'
                ang = np.angle(sk['Pa'][off + k] - m)
                branches.append((ang, k, sgn, sk[dl][k], sk[dr][k]))
    branches.sort()
    nb = len(branches)
    arcs = []
    consistent = True
    for i in range(nb):
        zr = branches[i][4]
        zl_next = branches[(i + 1) % nb][3]
        if zr != zl_next:
            consistent = False
        arcs.append(zr)
    return branches, arcs, consistent


def analyse_max(L, sk, Rin=3.0):
    out = []
    for im, m in enumerate(sk['mx']):
        if abs(m) > Rin:
            continue
        br, arcs, cons = max_arcs(L, sk, im)
        deg = len(br)
        M = len(set(arcs)) if deg > 0 else None
        out.append((im, m, deg, M, cons, arcs, [b[1] for b in br]))
    return out


def max_circle_zeros(L, m, r=0.05, nth=720, zeros=None):
    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)
    P0 = m + r * np.exp(1j * th)
    _, hit = rk4_paths(L, P0, +1.0, targets=L.Z, h=0.004, nsteps=8000)
    return th, hit
