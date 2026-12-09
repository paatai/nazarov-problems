"""Numerical check of the rim kernel bound (Problem prob:kernel).

Radial process R on (0, inf): generator L f = f'' + (1/r + H'(r)) f', symmetric w.r.t. m(dr) = r e^{H(r)} dr.
We work with the normalized measure mt(dr) = r e^{H(r)-H(0)} dr, so that the kernel w.r.t. mt equals e^{H(0)} q_u.

Discretization: finite volumes on a graded grid with exact cell masses and exact node-to-node resistances
(conductance c = 1/int dr/mt), i.e. a reversible birth-death chain with reversible measure (cell masses).
Kernel w.r.t. the cell masses: Q_u = M^{-1/2} exp(u A) M^{-1/2}, A = M^{-1/2} K M^{-1/2}.

Usage: python rim_kernel.py  (prints a table; small, single-threaded)
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

R1 = 2 ** -0.5


def Hrel(r, g):
    """H(r) - H(0) for the potential (4.11)."""
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    a = (r >= R1) & (r < 1)
    out[a] = (g / 4) * (np.log(r[a]) + 1 - r[a] ** 2) - (g / 8) * (1 - np.log(2))
    b = r >= 1
    out[b] = -(g / 4) * np.log(r[b]) - (g / 8) * (1 - np.log(2))
    return out


def make_grid(g, h0, grow=1.03, hin=0.004, hout_fac=0.15, rmax=None):
    """Graded grid with a node at r_1; spacing h0 at r_1, growing geometrically."""
    if rmax is None:
        # cut where H - H(0) < -700 or at 1.6
        rr = np.linspace(R1, 1.6, 200001)
        hr = Hrel(rr, g)
        idx = np.argmax(hr < -700) if np.any(hr < -700) else len(rr) - 1
        rmax = rr[idx]
    hout = min(hout_fac * g ** -0.5, 0.004)
    # inward
    pts_in = [R1]
    h = h0
    while pts_in[-1] - h > 1e-3:
        pts_in.append(pts_in[-1] - h)
        h = min(h * grow, hin)
    pts_out = [R1]
    h = h0
    while pts_out[-1] + h < rmax:
        pts_out.append(pts_out[-1] + h)
        h = min(h * grow, hout if pts_out[-1] < 1 else 4 * hout)
    r = np.array(sorted(set(pts_in[::-1] + pts_out[1:])))
    return r, rmax


def seg_integral(f, a, b, n=10):
    """Gauss-Legendre on [a,b] split at r_1 and 1 (kinks of H'')."""
    xs, ws = leggauss(n)
    cuts = [a] + [c for c in (R1, 1.0) if a < c < b] + [b]
    tot = 0.0
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        x = 0.5 * (hi - lo) * xs + 0.5 * (hi + lo)
        tot += 0.5 * (hi - lo) * np.sum(ws * f(x))
    return tot


def build_chain(g, r, rmax):
    N = len(r)
    edges = np.concatenate(([0.0], 0.5 * (r[1:] + r[:-1]), [rmax]))
    mt = lambda x: x * np.exp(Hrel(x, g))
    inv = lambda x: np.exp(-Hrel(x, g)) / x
    M = np.array([seg_integral(mt, edges[i], edges[i + 1]) for i in range(N)])
    # exact resistances between consecutive nodes
    Rs = np.array([seg_integral(inv, r[i], r[i + 1]) for i in range(N - 1)])
    c = 1.0 / Rs
    K = np.zeros((N, N))
    for i in range(N - 1):
        K[i, i + 1] = K[i + 1, i] = c[i]
        K[i, i] -= c[i]
        K[i + 1, i + 1] -= c[i]
    return M, K


def kernel_diag(g, us, h0=None, grow=1.03):
    if h0 is None:
        h0 = min(0.02 * g ** -0.5, 2e-4)
    r, rmax = make_grid(g, h0, grow=grow)
    M, K = build_chain(g, r, rmax)
    Ms = np.sqrt(M)
    A = K / Ms[:, None] / Ms[None, :]
    lam, U = np.linalg.eigh(A)
    i1 = int(np.argmin(abs(r - R1)))
    out = []
    for u in us:
        e = np.exp(u * lam)
        Q11 = np.sum(U[i1, :] ** 2 * e) / M[i1]
        out.append(Q11)
    return np.array(out), r, M, lam


if __name__ == "__main__":
    us = np.array([1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100])
    print("e^{H(0)} q_u(r1,r1)  [rows: gamma; columns: u]  and the bound 16+5.66/sqrt(u)")
    print("u:      " + " ".join(f"{u:9.0e}" for u in us))
    print("bound:  " + " ".join(f"{16 + 4 * 2 ** 0.5 / u ** 0.5:9.3g}" for u in us))
    for g in [1e2, 1e3, 1e4, 1e5, 1e6]:
        Q, r, M, lam = kernel_diag(g, us)
        print(f"g={g:7.0e} N={len(r):5d}  " + " ".join(f"{q:9.4g}" for q in Q))
        print("   sqrt(u)*val:    " + " ".join(f"{q * u ** 0.5:9.4f}" for q, u in zip(Q, us)))
        print(f"   total mass (normalized) = {M.sum():.6f}  ->  1/mass = {1 / M.sum():.4f}; spectral gap = {-np.sort(lam)[-2]:.4g}")
