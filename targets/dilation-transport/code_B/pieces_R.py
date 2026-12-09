"""Theorem R piece bounds: every gap J=(a,b) of C, with t = F_C(a), u = F(a), m = mu(J), v = 1-u-m, z = F^{-1}(t):
 type L (t <= u): one suffix piece J,  weight W = m + v = mu((a,beta));
 type R (t >= 1-v): one prefix piece J, weight W = u + m = mu((alpha,b));
 type I: prefix piece (a,z) weight t, suffix piece (z,b) weight 1-t.
Bound: mu(B cap piece) <= W chi(w/W) (P3), and W >= w/(1-s) so W chi(w/W) <= (w/(1-s)) chi(1-s)."""
import numpy as np
from common import M

def chi(x, delta, kappa):
    return 1.0 - float(M(max(1.0 - x, 0.0), 1.0, delta, kappa))

def pieces(mu, Cints):
    s = sum(mu.mass(c0, c1) for (c0, c1) in Cints)
    al, be = mu.al, mu.be
    gaps = []; cum = 0.0
    if Cints[0][0] > al + 1e-12: gaps.append((al, Cints[0][0], 0.0))
    for k in range(len(Cints) - 1):
        cum += mu.mass(*Cints[k]); gaps.append((Cints[k][1], Cints[k + 1][0], cum / s))
    if Cints[-1][1] < be - 1e-12: gaps.append((Cints[-1][1], be, 1.0))
    out = []
    for (a, b, t) in gaps:
        u = float(mu.F(a)); m = float(mu.F(b)) - u; v = 1.0 - u - m
        if t <= u + 1e-15:   out.append(('L', a, b, m, m + v))
        elif t >= 1 - v - 1e-15: out.append(('R', a, b, m, u + m))
        else:
            z = float(mu.Finv(t)); out.append(('I-', a, z, t - u, t)); out.append(('I+', z, b, 1 - t - v, 1 - t))
    return s, out

def R_bound(mu, Cints, delta, kappa):
    s, P = pieces(mu, Cints)
    tot = sum(W * chi(w / W, delta, kappa) for (_, _, _, w, W) in P if W > 0)
    share_ok = min((W - w / (1 - s)) for (_, _, _, w, W) in P)
    return s, tot, chi(1 - s, delta, kappa), share_ok, P
