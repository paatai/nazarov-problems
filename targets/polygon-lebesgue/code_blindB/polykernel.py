"""Numerical sanity checks (evidence only) for the column decomposition of the Dirichlet kernel of a convex
polygon W:  D_lambda = Dtilde_lambda - sum_Gamma eps_Gamma e(lambda nu_Gamma s) beta_Gamma(t + alpha_Gamma s) + R.

Conventions: e(x) = exp(2 pi i x); D_lambda(t,s) = sum_{(m,n) in lambda W} e(mt+ns);
Dtilde_lambda(t,s) = lambda^2 F_W(lambda t, lambda s), F_W(xi) = int_W e(x.xi) dx (edge formula);
beta_Gamma(tau) = sum_{m in (a lambda, b lambda)} psi(alpha m + lambda nu) e(m tau), psi(x) = {x} - 1/2;
eps_Gamma = +1 for upper sides (W below), -1 for lower sides.
All double integrals are midpoint Riemann sums on [-1/2,1/2]^2 (grid offset by half a step).
Uses at most 2 threads.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import numpy as np
from scipy import fft as sfft

TOL = 1e-9


def e(x):
    return np.exp(2j * np.pi * x)


def E1(x):
    """(e(x)-1)/(2 pi i x), stable at 0."""
    return np.exp(1j * np.pi * x) * np.sinc(x)


class ConvexPolygon:
    def __init__(self, verts):
        v = np.asarray(verts, dtype=float)
        area2 = np.sum(v[:, 0] * np.roll(v[:, 1], -1) - np.roll(v[:, 0], -1) * v[:, 1])
        if area2 < 0:
            v = v[::-1]
        self.v = v
        self.k = len(v)
        self.edges = [(v[i], v[(i + 1) % self.k]) for i in range(self.k)]

    def sides(self):
        """non-vertical sides: (alpha, nu, a, b, eps) with y = alpha x + nu on [a,b], eps=+1 upper, -1 lower."""
        out = []
        for (p, q) in self.edges:
            d = q - p
            if abs(d[0]) < 1e-14:
                continue
            alpha = d[1] / d[0]
            nu = p[1] - alpha * p[0]
            a, b = min(p[0], q[0]), max(p[0], q[0])
            eps = +1 if d[0] < 0 else -1  # counterclockwise: moving left => interior below => upper side
            out.append((alpha, nu, a, b, eps))
        return out

    def columns(self, lam):
        """integer columns m and integer ranges [n1, n2] of lattice points of lam*W (closed)."""
        xs = self.v[:, 0] * lam
        mmin, mmax = int(np.ceil(xs.min() - TOL)), int(np.floor(xs.max() + TOL))
        ms = np.arange(mmin, mmax + 1)
        lo = np.full(ms.shape, -np.inf)
        hi = np.full(ms.shape, np.inf)
        for (alpha, nu, a, b, eps) in self.sides():
            y = alpha * ms + lam * nu
            inside = (ms >= a * lam - TOL) & (ms <= b * lam + TOL)
            if eps == +1:
                hi = np.where(inside, np.minimum(hi, y), hi)
            else:
                lo = np.where(inside, np.maximum(lo, y), lo)
        n1 = np.ceil(lo - TOL).astype(np.int64)
        n2 = np.floor(hi + TOL).astype(np.int64)
        keep = n2 >= n1
        return ms[keep], n1[keep], n2[keep]

    def F(self, x1, x2):
        """F_W(xi) = int_W e(x.xi) dx via the divergence-theorem edge formula (stable form)."""
        r2 = x1 * x1 + x2 * x2
        tot = np.zeros(np.broadcast(x1, x2).shape, dtype=complex)
        for (p, q) in self.edges:
            d = q - p
            cross = x1 * d[1] - x2 * d[0]          # [xi, d]
            tot += cross * e(p[0] * x1 + p[1] * x2) * E1(d[0] * x1 + d[1] * x2)
        return tot / (2j * np.pi * r2)


def l1_norm_1d(coef_m, ms, over=16):
    """int_0^1 |sum_m c_m e(m tau)| d tau by an oversampled Riemann sum."""
    L = len(ms)
    N = sfft.next_fast_len(over * max(L, 8))
    arr = np.zeros(N, dtype=complex)
    arr[(ms - ms.min())] = coef_m
    vals = sfft.ifft(arr) * N
    return np.mean(np.abs(vals))


def analyse(poly, lam, over=4, chunk=128, want_split=True):
    ms, n1, n2 = poly.columns(lam)
    mmin = ms.min()
    nlo, nhi = n1.min(), n2.max()
    Nt = 2 * sfft.next_fast_len(over * (ms.max() - mmin + 1) // 2 + 1)
    Ns = 2 * sfft.next_fast_len(over * (nhi - nlo + 1) // 2 + 1)
    t = (np.arange(Nt) + 0.5) / Nt - 0.5
    s_all = (np.arange(Ns) + 0.5) / Ns - 0.5
    sides = poly.sides()
    side_data = []
    for (alpha, nu, a, b, eps) in sides:
        mm = np.arange(int(np.floor(a * lam)) + 1, int(np.ceil(b * lam)))  # open window (a lam, b lam)
        mm = mm[(mm > a * lam + TOL) & (mm < b * lam - TOL)]
        y = alpha * mm + lam * nu
        c = (y - np.floor(y)) - 0.5
        side_data.append((alpha, nu, eps, mm, y, c))
    # accumulators
    acc = dict(L=0.0, Dt=0.0, R=0.0, DtB=0.0, Bsum=0.0, Dt_far=0.0)
    acc_B = [0.0] * len(sides)
    for k0 in range(0, Ns, chunk):
        s = s_all[k0:k0 + chunk]
        K = len(s)
        # discrete kernel: D(t,s) = sum_m e(m t) C_m(s), C_m(s) = sum_{n1..n2} e(n s)
        Lm = (n2 - n1 + 1)[None, :]
        es = e(s)[:, None]
        Cm = e(n1[None, :] * s[:, None]) * (e(Lm * s[:, None]) - 1) / (es - 1)
        W = np.zeros((K, Nt), dtype=complex)
        W[:, ms - mmin] = Cm * e(ms * (0.5 / Nt - 0.5))[None, :]
        D = sfft.ifft(W, axis=1) * Nt * e(mmin * np.arange(Nt) / Nt)[None, :]
        # continuous kernel
        TT, SS = np.meshgrid(t, s)
        Dt = lam * lam * poly.F(lam * TT, lam * SS)
        # boundary sums
        Btot = np.zeros((K, Nt), dtype=complex)
        for i, (alpha, nu, eps, mm, y, c) in enumerate(side_data):
            if len(mm) == 0:
                continue
            m0 = mm.min()
            Wb = np.zeros((K, Nt), dtype=complex)
            Wb[:, mm - m0] = c[None, :] * e(y[None, :] * s[:, None]) * e(mm * (0.5 / Nt - 0.5))[None, :]
            B = sfft.ifft(Wb, axis=1) * Nt * e(m0 * np.arange(Nt) / Nt)[None, :]
            acc_B[i] += np.abs(B).sum()
            Btot += eps * B
        acc["L"] += np.abs(D).sum()
        acc["Dt"] += np.abs(Dt).sum()
        acc["R"] += np.abs(D - Dt + Btot).sum()
        acc["DtB"] += np.abs(Dt - Btot).sum()
        acc["Bsum"] += np.abs(Btot).sum()
    npts = Nt * Ns
    out = {key: val / npts for key, val in acc.items()}
    out["B_each_2d"] = [val / npts for val in acc_B]
    out["beta_l1"] = [l1_norm_1d(c, mm) if len(mm) else 0.0 for (alpha, nu, eps, mm, y, c) in side_data]
    out["alphas"] = [sd[0] for sd in side_data]
    out["grid"] = (Nt, Ns)
    return out
