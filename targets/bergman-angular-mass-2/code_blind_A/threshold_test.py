"""
Theorem 2: test of the threshold p(2-2*eps/pi) = 2+beta on the explicit functions

    f_r(z) = 1 - w^alpha,   w = (1+rz)/(1-rz),   alpha = 2-2*eps/pi.

Coordinates.  W = log w = R + i*Phi, i.e. r z = tanh(W/2).  Then
    |z| < 1        <=>  cos(Phi) > cosh(R) (1-r^2)/(1+r^2),
    dA(z)           =   dR dPhi / (r^2 (cosh R + cos Phi)^2),
    1-|z|^2         =   ((1+r^2) cos Phi - (1-r^2) cosh R) / (r^2 (cosh R + cos Phi)),
    f_r in Sigma_eps <=> exp(alpha R) sin(alpha|Phi|+eps) < sin(eps)
(the last line is the exact form of the computation in Step 1 of the proof of (b)).
All integrands are symmetric in Phi, so only Phi >= 0 is used.  With psi = pi/2 - Phi the factor
(1-|z|^2)^beta behaves like (psi-psi_min)^beta at the boundary; it is removed by psi = psi_min + L*y^m.
"""
import numpy as np

XG, WG = np.polynomial.legendre.leggauss(48)
XG = 0.5 * (XG + 1.0)
WG = 0.5 * WG


def phi_integral(R, r, p, beta, eps, psi_lo, psi_hi, psi_min, m):
    """int over psi in (psi_lo, psi_hi) of |f|^p (1-|z|^2)^beta dA-density, vectorised over R."""
    # graded towards psi_min:  psi = psi_min + s,  s = s_lo + ... ; use s = s_hi*y^m on [y_lo,1]
    s_lo = np.maximum(psi_lo - psi_min, 0.0)
    s_hi = np.maximum(psi_hi - psi_min, 0.0)
    ok = s_hi > s_lo
    out = np.zeros_like(R)
    if not ok.any():
        return out
    R, s_lo, s_hi, pm = R[ok], s_lo[ok], s_hi[ok], psi_min[ok]
    al = 2 - 2 * eps / np.pi
    # dyadic panels in s so that several scales are resolved
    total = np.zeros_like(R)
    edges_hi = s_hi.copy()
    npan = 40
    for k in range(npan):
        last = (k == npan - 1)
        edges_lo = np.maximum(edges_hi / 4.0, s_lo) if not last else s_lo.copy()
        act = edges_hi > edges_lo * (1 + 1e-15)
        if not act.any():
            break
        if last:
            # innermost panel: graded for the (psi-psi_min)^beta singularity
            y = XG[None, :]
            s = edges_lo[:, None] + (edges_hi - edges_lo)[:, None] * y ** m
            ds = (edges_hi - edges_lo)[:, None] * m * y ** (m - 1)
        else:
            s = edges_lo[:, None] + (edges_hi - edges_lo)[:, None] * XG[None, :]
            ds = (edges_hi - edges_lo)[:, None] * np.ones_like(s)
        psi = pm[:, None] + s
        cosphi = np.sin(psi)
        ch = np.cosh(R)[:, None]
        # (1+r^2)(sin psi - sin psi_min), written without cancellation
        num = (1 + r * r) * 2 * np.cos(pm[:, None] + 0.5 * s) * np.sin(0.5 * s)
        den = ch + cosphi
        om = num / (r * r * den)
        ph = np.pi / 2 - psi
        eaR = np.exp(al * R)[:, None]
        f2 = 1 - 2 * eaR * np.cos(al * ph) + eaR ** 2
        # near w=1 use a cancellation-free form of |1-zeta|^2
        f2 = np.maximum((1 - eaR) ** 2 + 4 * eaR * np.sin(0.5 * al * ph) ** 2, 0 * f2)
        dens = f2 ** (p / 2) * om ** beta / (r * r * den ** 2)
        total += (dens * ds) @ WG * act
        edges_hi = edges_lo
    out[ok] = total
    return out


def masses(one_minus_r, p, beta, eps, nR=4000):
    r = 1 - one_minus_r
    al = 2 - 2 * eps / np.pi
    q0 = one_minus_r * (2 - one_minus_r) / (1 + r * r)      # (1-r^2)/(1+r^2)
    Rmax = np.log((1 + np.sqrt(1 - q0 * q0)) / q0)          # arccosh(1/q0)
    m = max(2, int(np.ceil(4 / (1 + beta))))
    # composite Gauss in R, panels of length <= 0.25, graded at the ends +-Rmax
    edges = [0.0]
    n = max(8, int(np.ceil((Rmax - 1e-9) / 0.25)))
    base = np.linspace(0, Rmax, n + 1)
    fine = Rmax - (base[-1] - base[-2]) * 0.5 ** np.arange(1, 14)
    e = np.concatenate([base[:-1], fine, [Rmax]])
    x10, w10 = np.polynomial.legendre.leggauss(10)
    x10 = 0.5 * (x10 + 1)
    w10 = 0.5 * w10
    Rp = (e[:-1, None] + np.diff(e)[:, None] * x10[None, :]).ravel()
    Wp = (np.diff(e)[:, None] * w10[None, :]).ravel()
    tot = sec = 0.0
    for sgn in (+1, -1):
        R = sgn * Rp
        psi_min = np.arcsin(np.minimum(q0 * np.cosh(R), 1.0))
        half = np.full_like(R, np.pi / 2)
        c = np.exp(-al * R) * np.sin(eps)
        # second branch: alpha*Phi+eps > pi - arcsin(c)  <=>  psi < pi/2 - (pi-eps-asin c)/alpha = asin(c)/alpha
        asc = np.arcsin(np.minimum(c, 1.0))
        psi_1 = np.where(c >= 1, half, np.minimum(asc / al, half))
        # first branch (only if R<0): alpha*Phi+eps < arcsin(c)  <=> Phi < (asin c - eps)/alpha
        phi_1 = np.where(c >= 1, 0.0, np.maximum((asc - eps) / al, 0.0))
        psi_2 = np.maximum(half - phi_1, psi_1)
        if beta == 0 and False:
            pass
        a = phi_integral(R, r, p, beta, eps, psi_min, np.maximum(psi_1, psi_min), psi_min, m)
        b = phi_integral(R, r, p, beta, eps, np.maximum(psi_1, psi_min), np.maximum(psi_2, psi_min), psi_min, m)
        d = phi_integral(R, r, p, beta, eps, np.maximum(psi_2, psi_min), half, psi_min, m)
        tot += 2 * np.dot(Wp, a + b + d)
        sec += 2 * np.dot(Wp, a + d)
    return sec, tot


def check_area():
    """p -> 0 gives the weighted area pi/(1+beta) of the disc (checks coordinates and quadrature)."""
    for beta in (0.0, -0.5, 1.0):
        for omr in (0.3, 1e-3, 1e-6):
            s, t = masses(omr, 1e-14, beta, 1.0)
            print(f"  area check beta={beta:5.2f} 1-r={omr:7.0e}: {t:.8f} vs {np.pi/(1+beta):.8f}")


def check_montecarlo():
    rng = np.random.default_rng(1)
    n = 2_000_000
    z = np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    for (p, beta, eps, omr) in [(1, 0.0, 0.7, 0.1), (2, 0.0, 1.0, 0.2), (1, 1.0, 2.2, 0.1)]:
        r = 1 - omr
        al = 2 - 2 * eps / np.pi
        w = (1 + r * z) / (1 - r * z)
        f = 1 - w ** al
        g = np.abs(f) ** p * (1 - np.abs(z) ** 2) ** beta
        S = np.abs(np.angle(f)) < eps
        s, t = masses(omr, p, beta, eps)
        print(f"  MC check p={p} beta={beta} eps={eps}: total {np.pi*g.mean():.4f} vs {t:.4f};"
              f" ratio {g[S].sum()/g.sum():.4f} vs {s/t:.4f}")


if __name__ == "__main__":
    print("checks")
    check_area()
    check_montecarlo()
    cases = [
        # p, beta, eps/pi
        (1, 0.0, 1 / 2), (1, 0.0, 1 / 4), (1, 0.0, 1 / 8), (1, 0.0, 1 / 32),       # Theorem 1: always below
        (2, 0.0, 2 / 3), (2, 0.0, 1 / 2), (2, 0.0, 1 / 3),                         # below / at / above
        (1, -0.5, 1 / 3), (1, -0.5, 1 / 4), (1, -0.5, 1 / 6),                      # below / at / above
        (1.5, 0.0, 1 / 2), (1.5, 0.0, 1 / 3), (1.5, 0.0, 1 / 4),                   # below / at / above
        (3, 4.0, 1 / 16), (0.5, -0.9, 1 / 16),                                     # always below
        (3, 1.0, 3 / 4), (3, 1.0, 1 / 2), (3, 1.0, 1 / 4),                         # below / at / above
    ]
    ds = [1e-1, 1e-2, 1e-3, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12]
    print("\nratio m(f_r; f_r in Sigma_eps)/m(f_r; D)")
    print("   p   beta  eps/pi     q   2+beta        " + " ".join(f"{d:9.0e}" for d in ds) + "   <- 1-r")
    for p, beta, e in cases:
        eps = e * np.pi
        q = p * (2 - 2 * e)
        lab = "below" if q < 2 + beta - 1e-12 else ("AT   " if abs(q - 2 - beta) < 1e-12 else "ABOVE")
        row = []
        for d in ds:
            s, t = masses(d, p, beta, eps)
            row.append(s / t)
        print(f"{p:5.2f} {beta:5.2f} {e:7.4f} {q:6.3f} {2+beta:6.2f} {lab} " + " ".join(f"{x:9.2e}" for x in row))
