"""Radial diffusion R with generator f'' + b f' = m^{-1}(m f')', m(r) = r e^{H(r)}, on a truncated interval with reflecting
ends (optionally Dirichlet/killing at a level a'). Finite volumes with exact scale-function conductances (exponential fitting),
symmetric w.r.t. the discrete speed measure, so the discrete kernel is symmetric and e^H-weighted equilibrium is exact.
Kernel w.r.t. m: q_u(i,j) = sum_k e^{lam_k u} v_k(i) v_k(j) / sqrt(M_i M_j);  D_u(i,j) = e^{H(r_j)} q_u(i,j)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal

R1 = 2 ** -0.5


def H(r, g):
    r = np.asarray(r, dtype=float)
    out = np.empty_like(r)
    a = r < R1
    b = (r >= R1) & (r < 1)
    c = r >= 1
    out[a] = g / 8 * (1 - np.log(2))
    out[b] = g / 4 * (np.log(r[b]) + 1 - r[b] ** 2)
    out[c] = -g / 4 * np.log(r[c])
    return out


def logm(r, g):
    return np.log(r) + H(r, g)


def make_grid(rmin, rmax, pts, n_per=200):
    """pts: list of (location, local spacing) refinement points; geometric grading between."""
    # build a spacing function h(r) = min over refinement points of (h0 + 0.03*|r-p|) capped at hmax
    hmax = (rmax - rmin) / n_per
    r = [rmin]
    while r[-1] < rmax:
        x = r[-1]
        h = hmax
        for (p, h0) in pts:
            h = min(h, h0 + 0.02 * abs(x - p))
        # relative spacing cap in log scale for large r
        h = min(h, 0.01 * x + 1e-4)
        r.append(x + h)
    r = np.array(r)
    r[-1] = rmax
    return r


def gl_inv_m_integral(ra, rb, g, n=8):
    """int_ra^rb dr/m(r) by Gauss-Legendre on each interval (vectorized), computed relative to a reference scale."""
    xg, wg = np.polynomial.legendre.leggauss(n)
    mid = 0.5 * (ra + rb)
    half = 0.5 * (rb - ra)
    rr = mid[:, None] + half[:, None] * xg[None, :]
    lm = logm(rr.ravel(), g).reshape(rr.shape)
    return lm, half[:, None] * wg[None, :]


class Radial:
    def __init__(self, g, r, kill_below=None):
        self.g = g
        if kill_below is not None:
            # Dirichlet at the node closest to kill_below: keep nodes strictly above it; the first kept node is coupled to a
            # zero node at r_kill
            k = np.searchsorted(r, kill_below)
            r = np.concatenate([[kill_below], r[k:][r[k:] > kill_below + 1e-14]])
            self.dirichlet = True
        else:
            self.dirichlet = False
        self.r_all = r
        N = len(r)
        # cell boundaries
        rb = np.empty(N + 1)
        rb[1:-1] = 0.5 * (r[1:] + r[:-1])
        rb[0] = r[0]
        rb[-1] = r[-1]
        # masses M_i = int_cell m dr  (log-scaled)
        xg, wg = np.polynomial.legendre.leggauss(8)
        mid = 0.5 * (rb[1:] + rb[:-1])
        half = 0.5 * (rb[1:] - rb[:-1])
        rr = mid[:, None] + half[:, None] * xg[None, :]
        lm = logm(rr.ravel(), g).reshape(rr.shape)
        lmax = lm.max(axis=1, keepdims=True)
        logM = np.log(np.sum(half[:, None] * wg[None, :] * np.exp(lm - lmax), axis=1)) + lmax[:, 0]
        # conductances C_{i+1/2} = 1/int_{r_i}^{r_{i+1}} dr/m
        mid = 0.5 * (r[1:] + r[:-1])
        half = 0.5 * (r[1:] - r[:-1])
        rr = mid[:, None] + half[:, None] * xg[None, :]
        lm = logm(rr.ravel(), g).reshape(rr.shape)
        lmin = lm.min(axis=1, keepdims=True)
        logS = np.log(np.sum(half[:, None] * wg[None, :] * np.exp(-(lm - lmin)), axis=1)) - lmin[:, 0]
        logC = -logS
        if self.dirichlet:
            # node 0 is the absorbing node: drop it from the unknowns, keep its conductance as killing on node 1
            logM = logM[1:]
            logCk = logC[0]
            logC = logC[1:]
            self.r = r[1:]
        else:
            logCk = None
            self.r = r
        n = len(self.r)
        self.logM = logM
        diag = np.zeros(n)
        # off-diagonal: C_{i+1/2}/sqrt(M_i M_{i+1})
        off = -np.exp(logC - 0.5 * (logM[:-1] + logM[1:]))
        diag[:-1] += np.exp(logC - logM[:-1])
        diag[1:] += np.exp(logC - logM[1:])
        if logCk is not None:
            diag[0] += np.exp(logCk - logM[0])
        # S = -(generator) symmetrized, positive semidefinite
        w, v = eigh_tridiagonal(diag, off)
        self.lam = w  # eigenvalues of -L
        self.v = v
        self.H = H(self.r, g)

    def idx(self, x):
        return int(np.argmin(np.abs(self.r - x)))

    def D(self, u, i, j):
        """D_u(r_i, r_j) = e^{H(r_j)} q_u(r_i, r_j)."""
        e = np.exp(-self.lam * u)
        q = np.sum(e * self.v[i, :] * self.v[j, :]) / np.exp(0.5 * (self.logM[i] + self.logM[j]))
        return np.exp(self.H[j]) * q

    def survival(self, i, s):
        """P_{r_i}(not killed by time s) (only meaningful with Dirichlet)."""
        s = np.atleast_1d(s)
        w = self.v.T @ np.exp(0.5 * self.logM)  # sum_j v_k(j) sqrt(M_j)
        out = []
        for t in s:
            out.append(np.sum(np.exp(-self.lam * t) * self.v[i, :] * w) / np.exp(0.5 * self.logM[i]))
        return np.array(out)

    def hit_density(self, i, s):
        s = np.atleast_1d(s)
        w = self.v.T @ np.exp(0.5 * self.logM)
        out = []
        for t in s:
            out.append(np.sum(self.lam * np.exp(-self.lam * t) * self.v[i, :] * w) / np.exp(0.5 * self.logM[i]))
        return np.array(out)
