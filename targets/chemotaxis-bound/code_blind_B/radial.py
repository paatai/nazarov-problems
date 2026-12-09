"""Radial diffusion R = |X| for the flat-top potential (blind reconstruction B, evidence only).

Generator L f = f'' + b f',  b = H' + 1/r,  L = (1/w) d/dr (w d/dr),  w(r) = r e^{H(r)}.
Speed (symmetrising) measure m(dr) = w(r) dr, scale s' = 1/w.  We normalise by e^{H(0)}:
  w~(r) = r e^{-h(r)},  h = H(0) - H >= 0,
so the discrete kernel computed below is  e^{H(0)} q_u(r, r').

Discretisation: cells [e_i, e_{i+1}], masses m_i = int_cell w~, conductances between neighbouring
cell centres kappa_i = 1 / int_{c_i}^{c_{i+1}} dr / w~ (exact scale-function distance).  The chain
(L f)_i = (kappa_i (f_{i+1}-f_i) + kappa_{i-1}(f_{i-1}-f_i)) / m_i is reversible w.r.t. (m_i),
and e^{H(0)} q_u(c_i, c_j) ~ [M^{-1/2} exp(-u S) M^{-1/2}]_{ij},  S = M^{-1/2} A M^{-1/2}.
"""
import numpy as np

R1 = 2.0 ** -0.5


def h_of_r(r, gamma):
    """h(r) = H(0) - H(r) >= 0."""
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    mid = (r > R1) & (r <= 1.0)
    out[mid] = 0.25 * gamma * (r[mid] ** 2 - 0.5 - np.log(r[mid] * np.sqrt(2.0)))
    far = r > 1.0
    h1 = gamma / 8.0 * (1.0 - np.log(2.0))
    out[far] = h1 + 0.25 * gamma * np.log(r[far])
    return out


def drift(r, gamma):
    r = np.asarray(r, dtype=float)
    b = 1.0 / r
    mid = (r > R1) & (r <= 1.0)
    b[mid] = 1.0 / r[mid] - gamma * (r[mid] ** 2 - 0.5) / (2 * r[mid])
    far = r > 1.0
    b[far] = (1.0 - gamma / 4.0) / r[far]
    return b


_GL_X, _GL_W = np.polynomial.legendre.leggauss(12)


def _log_int(a, b, logf):
    """log of int_a^b exp(logf(r)) dr for arrays a<b, via 12-point Gauss-Legendre on each interval,
    split at the kinks r1 and 1 of h."""
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    res = np.full(a.shape, -np.inf)
    pts = [a, np.clip(R1, a, b), np.clip(1.0, a, b), b]
    for j in range(3):
        p, q = pts[j], pts[j + 1]
        ok = q > p
        if not np.any(ok):
            continue
        pp, qq = p[ok], q[ok]
        mid = 0.5 * (pp + qq)
        half = 0.5 * (qq - pp)
        nodes = mid[:, None] + half[:, None] * _GL_X[None, :]
        lv = logf(nodes) + np.log(_GL_W)[None, :]
        mx = lv.max(axis=1)
        val = mx + np.log(np.exp(lv - mx[:, None]).sum(axis=1)) + np.log(half)
        cur = res[ok]
        m2 = np.maximum(cur, val)
        with np.errstate(invalid="ignore"):
            comb = m2 + np.log(np.exp(cur - m2) + np.exp(val - m2))
        comb[np.isneginf(cur)] = val[np.isneginf(cur)]
        res[ok] = comb
    return res


def make_grid(gamma, r_min=1e-4, r_max=None, d_plateau=1e-3, rel_small=0.02, rim_fac=0.05,
              growth=0.04, d_far=None, pe_far=0.5):
    """Cell edges.  Spacing: geometric near 0, d_plateau in the plateau, fine (rim_fac/sqrt(gamma))
    at the rim, growing linearly away from it, and limited by a Peclet condition |b| d <= pe_far."""
    g12 = gamma ** -0.5
    d_rim = min(d_plateau, rim_fac * g12)
    if r_max is None:
        r_max = R1 + 12.0 * g12 + 0.05
    edges = [r_min]
    r = r_min
    while r < r_max:
        if r <= R1:
            d = min(d_plateau, max(rel_small * r, 1e-6))
        else:
            d = np.inf
        d = min(d, d_rim + growth * abs(r - R1))
        if r > R1:
            bb = abs(drift(np.array([r]), gamma)[0])
            if bb > 0:
                d = min(d, pe_far / bb)
            if d_far is not None:
                d = min(d, d_far)
        r = r + d
        edges.append(r)
    return np.array(edges)


class RadialChain:
    def __init__(self, gamma, edges):
        self.gamma = gamma
        e = np.asarray(edges, float)
        self.edges = e
        self.c = 0.5 * (e[1:] + e[:-1])
        g = gamma
        logw = lambda r: np.log(r) - h_of_r(r, g)
        loginvw = lambda r: -np.log(r) + h_of_r(r, g)
        self.logm = _log_int(e[:-1], e[1:], logw)
        self.logkap = -_log_int(self.c[:-1], self.c[1:], loginvw)
        n = len(self.c)
        self.n = n
        # generator rows: up[i] = kappa_i/m_i (i -> i+1), lo[i] = kappa_{i-1}/m_i (i -> i-1)
        self.up = np.zeros(n)
        self.lo = np.zeros(n)
        self.up[:-1] = np.exp(self.logkap - self.logm[:-1])
        self.lo[1:] = np.exp(self.logkap - self.logm[1:])

    def sym_matrix(self):
        """S = M^{-1/2} A M^{-1/2} (dense, symmetric, PSD)."""
        n = self.n
        S = np.zeros((n, n))
        diag = self.up + self.lo
        S[np.arange(n), np.arange(n)] = diag
        off = np.exp(self.logkap - 0.5 * (self.logm[:-1] + self.logm[1:]))
        S[np.arange(n - 1), np.arange(1, n)] = -off
        S[np.arange(1, n), np.arange(n - 1)] = -off
        return S

    def index(self, r):
        return int(np.argmin(np.abs(self.c - r)))
