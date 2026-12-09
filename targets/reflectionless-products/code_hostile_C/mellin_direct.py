#!/usr/bin/env python3
"""Hostile audit C: (4.1) closed form of M(kappa) vs direct quadrature at complex kappa (scipy, double precision),
and the phase claim of Lemma 4.4, 0 < arg M(1 - i xi) < pi/2, on a wide grid of (d, beta, xi) via loggamma.

phi is computed by direct angular quadrature (independent of the constructor's hypergeometric formulas).
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma as G
import mpmath as mp


def omega(n):
    return 2 * np.pi ** (n / 2) / G(n / 2)


def make_phi(d, s):
    om1 = omega(d - 1)

    def phi(u):
        if u == 1.0:
            raise ValueError
        dl = abs(u - 1)
        if d == 2:
            f = lambda th: (u - np.cos(th)) / (1 + u * u - 2 * u * np.cos(th)) ** ((s + 1) / 2)
            pts = [p for p in (dl / 10, dl, 10 * dl) if p < np.pi]
            return 2 * quad(f, 0, np.pi, points=pts, limit=400, epsabs=1e-14, epsrel=1e-12)[0]
        w = (d - 3) / 2
        f = lambda t: (u - t) * (1 - t * t) ** w / (1 + u * u - 2 * u * t) ** ((s + 1) / 2)
        pts = [1 - p for p in (0.5, 10 * dl * dl, dl * dl) if p < 1]
        return om1 * quad(f, -1, 1, points=pts, limit=400, epsabs=1e-14, epsrel=1e-12)[0]
    return phi


def M_closed(d, s, kap):
    b = s - d + 1
    C0 = 2 * mp.pi ** (mp.mpf(d) / 2) * mp.gamma(1 - b / 2) / ((s - 1) * mp.gamma((s - 1) / 2))
    return C0 * mp.gamma((d - 1 + kap) / 2) * mp.gamma((b + 1 - kap) / 2) * mp.rgamma((1 - kap) / 2) * mp.rgamma((2 * d - s + kap) / 2)


def M_quad(d, s, kap):
    """Direct Mellin quadrature with the cancellation-free mpmath sphere field of sphere_direct.py
    (the naive double-precision make_phi above divides by zero near u=1, t=1)."""
    import sphere_direct as sd
    S = sd.Sphere(d, str(s))
    mp.mp.dps = 15
    b = S.beta
    kap = mp.mpc(kap.real, kap.imag)
    f = lambda u: u ** (b - kap - 1) * S.phi(u)
    pts = [0, mp.mpf('1e-6'), mp.mpf('1e-3'), mp.mpf('0.1'), mp.mpf('0.5'), mp.mpf('0.9'), mp.mpf('0.99'), 1,
           mp.mpf('1.01'), mp.mpf('1.1'), 2, 10, 1000, mp.mpf('1e6'), mp.inf]
    return complex(mp.quad(f, pts))


def phase_check():
    lines = []
    worst_lo, worst_hi = 10.0, -10.0
    n = 0
    for d in range(2, 11):
        for b in [0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99]:
            s = d - 1 + b
            for xi in np.logspace(-4, 5, 91):
                m = M_closed(d, mp.mpf(s), mp.mpc(1, -xi))
                a = float(mp.arg(m))
                worst_lo = min(worst_lo, a)
                worst_hi = max(worst_hi, a)
                n += 1
                if not (0 < a < np.pi / 2):
                    lines.append(f"  VIOLATION d={d} beta={b} xi={xi}: arg={a}")
    lines.append(f"  phase grid: {n} points (d=2..10, 7 betas, xi in [1e-4,1e5]); min arg={worst_lo:.3e}, max arg={worst_hi:.6f} (pi/2={np.pi/2:.6f})")
    return lines


if __name__ == "__main__":
    out = ["# mellin_direct.py (hostile audit C)"]
    for (d, s) in [(2, '1.5'), (3, '2.5'), (2, '1.8'), (3, '2.9')]:
        for kap in [complex(0.3, 1.5), complex(1.0, -2.0), complex(1.2, 0.7), complex(1.0, 0.0)]:
            mq = M_quad(d, s, kap)
            mp.mp.dps = 20
            mc = complex(M_closed(d, mp.mpf(s), mp.mpc(kap.real, kap.imag)))
            out.append(f"d={d} s={s} kappa={kap}: closed={mc:.10f} quad={mq:.10f} |diff|={abs(mc-mq):.2e}")
    out += phase_check()
    print("\n".join(out))
