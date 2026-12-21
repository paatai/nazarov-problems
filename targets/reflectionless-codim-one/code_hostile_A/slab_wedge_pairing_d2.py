"""Hostile audit A, d = 2, s = 1, K(z) = z/|z|^2 (evidence only, not proof).

Two infinite AD-regular measures whose complements have the "wrong" topology for Theorem A or are non-flat:
  WEDGE  mu = H^1 on the two rays t u_1, t u_2 (t >= 0), u_{1,2} = (+-cos a, sin a): a Lipschitz graph;
  SLAB   mu = c_1 H^1|{x_2 = 0} + c_2 H^1|{x_2 = 1}: the boundary of a slab (excluded in Step 5).

For f in Lip_0 with int f dmu = 0 we evaluate the JN19 pairing straight from its definition,
    <T(f mu), 1> = (1/2) iint K(x-y) [f(y) psi(x) - psi(y) f(x)] dmu dmu + int T(f mu) (1 - psi) dmu,
psi a smooth radial cutoff (= 1 on B(0, L), = 0 off B(0, 2L)), for several L, and compare with
    -int f R~mu dmu,   R~mu(x) = p.v. int [K(x-y) - K(-y) 1{|y|>1}] dmu(y)
(Lemma A.4(2) of constructor_A.md), R~mu evaluated by separate principal-value quadrature.
A nonzero value means mu is not reflectionless.  Wedge: R~mu(t u_1) - R~mu(u_1) = log(t) (u_1 + u_2).
"""
import math

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad


def gl(a, b, n):
    x, w = leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def composite(breaks, n):
    xs, ws = zip(*(gl(a, b, n) for a, b in zip(breaks[:-1], breaks[1:])))
    return np.concatenate(xs), np.concatenate(ws)


def bump(t, c, w):
    z = (np.asarray(t, float) - c) / w
    out = np.zeros_like(z)
    m = np.abs(z) < 1
    out[m] = np.exp(-1.0 / (1.0 - z[m] ** 2))
    return out


def dbump(t, c, w):
    z = (np.asarray(t, float) - c) / w
    out = np.zeros_like(z)
    m = np.abs(z) < 1
    out[m] = np.exp(-1.0 / (1.0 - z[m] ** 2)) * (-2 * z[m] / (1 - z[m] ** 2) ** 2) / w
    return out


def H(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    m = x > 0
    out[m] = np.exp(-1.0 / x[m])
    return out


def eta(s):
    """Smooth step: 1 on [0, 1], 0 on [2, inf)."""
    return H(2 - s) / (H(2 - s) + H(s - 1))


def K(z):
    """z has shape (..., 2)."""
    return z / np.sum(z * z, axis=-1, keepdims=True)


class Piece:
    """x(t) = p + t v, t in [lo, hi] (lo/hi may be +-inf), density c, test function f(t) with derivative df."""

    def __init__(self, p, v, lo, hi, c, f=None, df=None, fbreaks=()):
        self.p, self.v = np.asarray(p, float), np.asarray(v, float)
        self.lo, self.hi, self.c = lo, hi, c
        self.f, self.df, self.fbreaks = f, df, list(fbreaks)

    def x(self, t):
        return self.p + np.multiply.outer(t, self.v)


def psi_nodes(piece, L, n):
    """Nodes on the part of the piece where psi or f is nonzero (|x| <= 2L), split at f-breaks."""
    lo = max(piece.lo, -2 * L)
    hi = min(piece.hi, 2 * L)
    geo = [b for k in range(-1, 8) for b in (3.0 * 2 ** k, -3.0 * 2 ** k)]
    cuts = sorted({lo, hi, L, -L, 1.5 * L, -1.5 * L, *geo, *piece.fbreaks})
    cuts = [b for b in cuts if lo <= b <= hi]
    return composite(cuts, n)


def f_nodes(piece, n):
    return composite(piece.fbreaks, n)


def jn_pairing(pieces, L, n=48):
    """<T(f mu), 1> from the JN19 definition with psi = eta(|x|/L)."""
    total = np.zeros(2)
    psi = lambda X: eta(np.linalg.norm(X, axis=-1) / L)
    for i, Pi in enumerate(pieces):
        ti, wi = psi_nodes(Pi, L, n)
        Xi = Pi.x(ti)
        for j, Pj in enumerate(pieces):
            if Pj.f is None:
                continue
            if i == j:
                # (1/2) c^2 v iint [f(t') psi(t) - psi(t') f(t)] / (t - t') dt dt'  (smooth integrand)
                tj, wj = psi_nodes(Pj, L, n + 3)
                Xj = Pj.x(tj)
                T, Tp = np.meshgrid(ti, tj, indexing="ij")
                B = np.outer(psi(Xi), Pj.f(tj)) - np.outer(Pi.f(ti), psi(Xj))
                D = T - Tp
                small = np.abs(D) < 1e-9
                Fv = np.where(small, 0.0, B / np.where(small, 1.0, D))
                Fv[small] = -np.broadcast_to(Pi.df(ti)[:, None], D.shape)[small]
                val = wi @ Fv @ wj
                total += 0.5 * Pi.c * Pi.c * Pi.v * val
            else:
                # i != j: symmetrized form  c_i c_j iint K(x_i(t) - x_j(t')) f_j(t') psi(x_i(t)) dt dt'
                tj, wj = f_nodes(Pj, n)
                Xj = Pj.x(tj)
                Kij = K(Xi[:, None, :] - Xj[None, :, :])
                wgt = (wi * psi(Xi))[:, None] * (wj * Pj.f(tj))[None, :]
                total += Pi.c * Pj.c * np.einsum("ab,abk->k", wgt, Kij)
    # tail  int T(f mu)(x) (1 - psi(x)) dmu(x)  over |x| >= L
    src = [(Pj, *f_nodes(Pj, n)) for Pj in pieces if Pj.f is not None]

    def Tf(X):
        out = np.zeros(X.shape)
        for Pj, tj, wj in src:
            Xj = Pj.x(tj)
            out += Pj.c * np.einsum("b,abk->ak", wj * Pj.f(tj), K(X[:, None, :] - Xj[None, :, :]))
        return out

    for Pi in pieces:
        for sgn in (+1, -1):
            lo, hi = (Pi.lo, Pi.hi)
            if sgn == +1 and hi < 0.5 * L:
                continue
            if sgn == -1 and lo > -0.5 * L:
                continue
            a = 0.5 * L
            t1, w1 = composite(np.linspace(a, 2.5 * L, 25), n)          # transition zone of psi
            tau, wt = composite(np.linspace(0.0, 1.0, 9), n)  # [2.5L, inf): t = 2.5L / tau
            t2, w2 = 2.5 * L / tau, wt * 2.5 * L / tau ** 2
            t = np.concatenate([t1, t2]) * sgn
            w = np.concatenate([w1, w2])
            X = Pi.x(t)
            g = (1 - psi(X))[:, None] * Tf(X)
            total += Pi.c * (w @ g)
    return total


def main():
    n = 48
    # ---------------- WEDGE ----------------
    a = 0.4
    u1 = np.array([math.cos(a), math.sin(a)])
    u2 = np.array([-math.cos(a), math.sin(a)])
    c1_, c2_, wd = 1.0, 3.0, 0.4
    f = lambda t: bump(t, c1_, wd) - bump(t, c2_, wd)
    df = lambda t: dbump(t, c1_, wd) - dbump(t, c2_, wd)
    fb = list(np.linspace(c1_ - wd, c1_ + wd, 9)) + list(np.linspace(c2_ - wd, c2_ + wd, 9))
    wedge = [Piece([0, 0], u1, 0.0, np.inf, 1.0, f, df, fb), Piece([0, 0], u2, 0.0, np.inf, 1.0)]

    def Rtilde_wedge(t):
        """R~mu(t u_1): self part p.v. int_0^inf [u_1/(t-t') + u_1 1{t'>1}/t'] dt' by Cauchy-weight quadrature,
        plus the absolutely convergent cross part from the ray u_2."""
        M = 50.0 * max(t, 1.0)
        pv = -quad(lambda s: 1.0, 0.0, M, weight="cauchy", wvar=t, limit=200)[0]  # p.v. int_0^M dt'/(t - t')
        # + int_1^M dt'/t' + int_M^inf [1/(t - t') + 1/t'] dt',  the last one being -log(M/(M - t))
        self_part = pv + math.log(M) - math.log(M / (M - t))
        cross = np.zeros(2)
        for k in range(2):
            g = lambda s, k=k: K((t * u1 - s * u2)[None, :])[0, k] + (u2[k] / s if s > 1 else 0.0)
            cross[k] = quad(g, 0, 1, limit=200)[0] + quad(g, 1, np.inf, limit=400)[0]
        return self_part * u1 + cross

    print("WEDGE (rays at angle a = 0.4 above the horizontal; h = 1)")
    R1 = Rtilde_wedge(1.0)
    for t in (0.5, 2.0, 4.0):
        Rt = Rtilde_wedge(t)
        print(f"  R~mu({t} u1) - R~mu(u1) = {Rt - R1}   log(t)(u1+u2) = {math.log(t) * (u1 + u2)}")
    tt, ww = composite(fb[:9], 24)
    tt2, ww2 = composite(fb[9:], 24)
    tq, wq = np.concatenate([tt, tt2]), np.concatenate([ww, ww2])
    pred = -sum(wq[k] * f(np.array([tq[k]]))[0] * Rtilde_wedge(tq[k]) for k in range(len(tq)))
    print(f"  -int f R~mu dmu (p.v. quadrature)     = {pred}")
    print(f"  -(u1+u2) int f(t) log t dt (homogeneity) = {-(u1 + u2) * (wq @ (f(tq) * np.log(tq)))}")
    for L in (10.0, 20.0, 40.0):
        val = jn_pairing(wedge, L, n)
        print(f"  JN pairing <T(f mu),1>, cutoff L = {L:5.1f}: {val}   |diff| = {np.abs(val - pred).max():.2e}")

    # ---------------- SLAB ----------------
    c1, c2 = 1.0, 0.5
    g = lambda t: bump(t, 0.0, 0.4)
    dg = lambda t: dbump(t, 0.0, 0.4)
    gb = list(np.linspace(-0.4, 0.4, 9))
    slab = [Piece([0, 0], [1, 0], -np.inf, np.inf, c1, lambda t: -(c2 / c1) * g(t), lambda t: -(c2 / c1) * dg(t), gb),
            Piece([0, 1], [1, 0], -np.inf, np.inf, c2, g, dg, gb)]
    tq, wq = composite(gb, 24)
    Ig = wq @ g(tq)
    print("\nSLAB (lines x_2 = 0, density 1, and x_2 = 1, density 1/2)")
    pred = np.array([0.0, -math.pi * c2 * (c1 + c2) * Ig])
    print(f"  -int f R~mu dmu = -pi c2 (c1+c2) int g e_2 = {pred}")
    for L in (10.0, 20.0, 40.0):
        val = jn_pairing(slab, L, n)
        print(f"  JN pairing <T(f mu),1>, cutoff L = {L:5.1f}: {val}   |diff| = {np.abs(val - pred).max():.2e}")


if __name__ == "__main__":
    main()
