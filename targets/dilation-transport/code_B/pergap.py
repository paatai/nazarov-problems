"""per-gap bounds from the ray information (I2), split at the BB centres.
psi(Tm, Um) = Tm (1 - phi(Um/Tm)): P3 bound for B inside an interval of mu-mass Tm - Um adjacent to a one-sided anchor,
where the P3-measure is mu restricted to the half-line part of mass Tm and the anchored side has mass Um."""
import numpy as np
from common import M
from ray_lp2 import bb_centres

def psi(Tm, Um, delta, kappa):
    if Tm <= 0: return 0.0
    return Tm * (1.0 - float(M(min(Um / Tm, 1.0), 1.0, delta, kappa)))

def gap_data(mu, Cints):
    al, be = mu.al, mu.be
    s, zs = bb_centres(mu, Cints)
    gaps = []
    if Cints[0][0] > al + 1e-12: gaps.append((al, Cints[0][0], al, 'Lb'))
    for k in range(len(Cints) - 1):
        a, b, z = Cints[k][1], Cints[k + 1][0], zs[k]
        typ = 'I' if a < z < b else ('L' if z <= a else 'R')
        gaps.append((a, b, z, typ))
    if Cints[-1][1] < be - 1e-12: gaps.append((Cints[-1][1], be, be, 'Rb'))
    return s, gaps

def pergap_sum(mu, Cints, delta, kappa):
    s, gaps = gap_data(mu, Cints)
    tot = 0.0; types = []
    for (a, b, z, typ) in gaps:
        types.append(typ)
        if typ in ('L', 'I', 'Lb'):     # suffix piece (max(z,a)?) -> P3 on (z, beta) with anchor b
            tot += psi(1 - mu.F(z), 1 - mu.F(b), delta, kappa)
        if typ in ('R', 'I', 'Rb'):
            tot += psi(mu.F(z), mu.F(a), delta, kappa)
    chi = 1.0 - float(M(s, 1.0, delta, kappa))
    return tot, chi, types, s, gaps
