"""Hybrid certificate for kappa = -1/m, p = V^{-(m+1)} (V convex, piecewise linear), gap (lo, b):
    mu = min(p, c) 1_{(lo,b)}  [monotone part; c <= p(b) and p nondecreasing left of the mode]
       + min(p, c) 1_{[b,hi)}  [neutral part]
       + (p - c)_+             [= Vc^{-(m+1)}, Vc = (V^{-(m+1)} - c)^{-1/(m+1)} convex; Laplace (gamma) mixture of e^{-s Vc}]
value(c) = (1-delta) int_lo^b min(p,c) + int_b^hi min(p,c) + int rho_s([b,hi))^delta W_c(ds).
c = 0 is the gamma mixture of Lemma M'; c = p(b) leaves no right mass in (p - c)_+ (monotone envelope).
Numerical quadrature (Gauss-Legendre in x on a graded mesh, trapezoid in log s); evidence only."""
import sys
import numpy as np
from scipy.special import gammaln

XG, WG = np.polynomial.legendre.leggauss(24)


def mesh(lo, hi, feats, n_lin=40):
    pts = [lo, hi]
    for z in feats:
        if lo < z < hi:
            pts.append(z)
            for sgn in (-1, 1):
                pts += list(z + sgn * np.geomspace(1e-9, max(hi - lo, 1.0), 120))
    pts = np.array(pts)
    pts = np.unique(pts[(pts >= lo) & (pts <= hi)])
    return pts


def quad_nodes(pts):
    a, b = pts[:-1, None], pts[1:, None]
    x = (a + b) / 2 + (b - a) / 2 * XG[None, :]
    w = (b - a) / 2 * WG[None, :]
    return x.ravel(), w.ravel()


def value(pairs, lo, hi, m, b, delta, c):
    V = lambda x: np.max(np.stack([cc + kk * x for cc, kk in pairs]), axis=0)
    p = lambda x: V(x) ** (-(m + 1.0))
    bps = [(pairs[j][0] - pairs[i][0]) / (pairs[i][1] - pairs[j][1]) for i in range(len(pairs))
           for j in range(i + 1, len(pairs)) if pairs[i][1] != pairs[j][1]]
    # crossing points of p = c
    xs = np.linspace(lo, hi, 400001)
    feats = [b] + bps
    if c > 0:
        s_ = np.sign(p(xs) - c)
        idx = np.nonzero(np.diff(s_))[0]
        for i in idx:  # bisection
            u, v = xs[i], xs[i + 1]
            for _ in range(80):
                mid = (u + v) / 2
                if np.sign(p(np.array([mid]))[0] - c) == s_[i]:
                    u = mid
                else:
                    v = mid
            feats.append((u + v) / 2)
    pts = mesh(lo, hi, feats)
    x, w = quad_nodes(pts)
    px = p(x)
    Zp = np.sum(w * px)
    px, Zp = px / Zp, 1.0  # normalize mu
    cn = c  # c is given relative to the normalized density
    G = np.sum(w * px * (x >= b))
    kappa = -1.0 / m
    target = (delta * G ** kappa + 1 - delta) ** (1 / kappa)
    mono = np.sum(w * np.minimum(px, cn) * (x < b))
    neut = np.sum(w * np.minimum(px, cn) * (x >= b))
    q = np.clip(px - cn, 0, None)
    pos = q > 0
    xq, wq, qq = x[pos], w[pos], q[pos]
    Vc = qq ** (-1.0 / (m + 1))
    right = xq >= b
    svals = np.geomspace(1e-7, 400.0, 1500)
    ls = np.log(svals)
    E = np.exp(-np.outer(svals, Vc - Vc.min()))  # scaled by e^{s Vmin}
    ZL = E[:, ~right] @ wq[~right]
    ZR = E[:, right] @ wq[right]
    Z = ZL + ZR
    logw = (m + 1.0) * ls + np.log(Z) - svals * Vc.min() - gammaln(m + 1.0)  # W(ds) = s^m Z ds/Gamma(m+1), ds = s dlogs
    Wd = np.exp(logw)
    g = ZR / Z
    mass = np.trapezoid(Wd, ls)
    Gn = np.trapezoid(Wd * g, ls)
    val_pieces = np.trapezoid(Wd * g ** delta, ls)
    val = (1 - delta) * mono + neut + val_pieces
    return dict(G=G, target=target, val=val, mono=mono, neut=neut, mass=mass, qmass=np.sum(wq * qq), Gn=Gn,
                Gq=np.sum(wq * qq * right), pb=float(p(np.array([b]))[0] / np.sum(w * p(x))))


if __name__ == "__main__":
    cases = {
        "CE2": ([(1, -1), (1, 0.01)], -1000, 10, 1, 0.01, 0.01),
        "vee100": ([(1, -100), (1, 1.0)], -1000, 1000, 1, 1.0, 0.5),
        "vee3": ([(1, -3), (1, 1.0)], -1000, 1000, 1, 1.0, 0.5),
        "mid1": ([(1, -1), (1, 0.3)], -1000, 1000, 1, 0.5, 0.05),
        "mid2": ([(1, -1), (1, 1.0)], -1000, 1000, 1, 0.3, 0.02),
        "mid3": ([(1, -1), (1, 0.1)], -1000, 100, 1, 1.0, 0.02),
    }
    names = sys.argv[1:] or list(cases)
    for name in names:
        pairs, lo, hi, m, b, delta = cases[name]
        r0 = value(pairs, lo, hi, m, b, delta, 0.0)
        pb = r0["pb"]
        print(f"{name}: m={m} b={b} delta={delta} G={r0['G']:.8f} target={r0['target']:.10f} p(b)={pb:.6g}", flush=True)
        for frac in [0.0, 0.25, 0.5, 0.75, 0.9, 0.97, 1.0]:
            r = value(pairs, lo, hi, m, b, delta, frac * pb)
            print(f"   c={frac:.2f} p(b): val={r['val']:.10f} val-target={r['val'] - r['target']:+.3e} "
                  f"(mono {r['mono']:.6f}, neutral {r['neut']:.6f}, pieces mass {r['mass']:.6f}/{r['qmass']:.6f}, "
                  f"right {r['Gn']:.6f}/{r['Gq']:.6f})", flush=True)
