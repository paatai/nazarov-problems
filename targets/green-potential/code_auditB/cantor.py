"""Cantor-measure tools for hostile audit B (float64; evidence only).

omega = middle-thirds Cantor measure on [0,1].  Integrals against omega are evaluated by adaptive
recursion over Cantor intervals; an interval [a,a+L] of mass m with L < tau*dist is replaced by the
2-point rule with nodes c +- L/(2 sqrt 2), weights m/2 (matches the moments of order <= 3).
"""
import math

TAU = 0.05
S8 = 1.0 / (2.0 * math.sqrt(2.0))


def _dist_to_interval(x0, dz, a, L):
    """Distance from the point x0+dz (dz complex, x0 real) to the real interval [a, a+L]."""
    re = (x0 - a) + dz.real
    if re < 0:
        dx = -re
    elif re > L:
        dx = re - L
    else:
        dx = 0.0
    return math.hypot(dx, dz.imag)


def cauchy_sums(x0, dz, a=0.0, L=1.0, m=1.0, tau=TAU):
    """Return (S1, S2) with S1 = int dmu(y)/(y - zeta), S2 = int dmu(y)/(y - zeta)^2,
    zeta = x0 + dz, mu = m * (omega pushed to [a, a+L]).  y - zeta is computed as (y - x0) - dz."""
    S1 = 0j
    S2 = 0j
    stack = [(a, L, m)]
    while stack:
        a_, L_, m_ = stack.pop()
        d = _dist_to_interval(x0, dz, a_, L_)
        if L_ < tau * d:
            c = a_ + 0.5 * L_
            h = L_ * S8
            for y in (c - h, c + h):
                w = (y - x0) - dz
                S1 += 0.5 * m_ / w
                S2 += 0.5 * m_ / (w * w)
        else:
            L3 = L_ / 3.0
            stack.append((a_, L3, 0.5 * m_))
            stack.append((a_ + 2 * L3, L3, 0.5 * m_))
    return S1, S2


def hilbert_omega(x):
    """H omega(x) = int dω(y)/(x-y) for real x off the Cantor set."""
    S1, _ = cauchy_sums(x, 0j)
    return -S1.real


def gaps(kmax):
    """Gaps of generations 0..kmax-1 as (k, left, right); generated from the Cantor intervals."""
    out = []
    ivs = [(0.0, 1.0)]
    for k in range(kmax):
        new = []
        for (a, L) in ivs:
            L3 = L / 3.0
            out.append((k, a + L3, a + 2 * L3, a, L))
            new.append((a, L3))
            new.append((a + 2 * L3, L3))
        ivs = new
    return out
