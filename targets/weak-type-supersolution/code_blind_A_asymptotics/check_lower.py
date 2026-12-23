# Curated by Paata Ivanisvili
"""Checks for the lower bound (not used in the proof).
1. identities for U(f,l,y) = -y l + c f log(s/f) - f s, s = min(y,2c-y), c = 4/(8-e), along the moves J, II, S;
2. the finite strategy tree: total gain / (f0 log(fmax/f0)) and the lower bound for C(Q)/(Q log Q) that it gives."""
from math import log, e, exp, sqrt
import random
c = 4/(8-e)
s_ = lambda y: min(y, 2*c-y)
U = lambda f, l, y: -y*l+(c*f*log(s_(y)/f)-f*s_(y) if f > 0 else 0.)
random.seed(1)
m1 = m2 = m3 = 0
for _ in range(20000):
    f = exp(random.uniform(-20, 2)); l = random.uniform(-3, 3)*f
    y = random.uniform(.01, c); K = random.uniform(1, c/y)
    m1 = max(m1, abs(U(f, l, y)-U(K*f, l-(K-1)*f, K*y)/K)/f)
    y = random.uniform(c, 1); r1 = (2*c-1)/(2*c-y); r2 = c/(2*c-y)
    if r2-r1 > 1e-6:
        p1 = (r2-1)/(r2-r1)
        m2 = max(m2, abs(U(f, l, y)-p1*U(r1*f, l-(1-r1)*f, 1)-(1-p1)*U(r2*f, l+(r2-1)*f, c))/f)
    m3 = max(m3, abs(U(f, l, 1)-.5*U(2*f, l+f, c/2)+.5*(2-c/2)*(l-f))/f)
print('identities (should be 0): II %.1e  S %.1e  J %.1e' % (m1, m2, m3))


def tree(f0, fmax, d):
    """returns sum rho (terminal weight), gain = sum rho*(-sigma), sum rho' f', sum rho', number of A visits (weighted), max |sigma|"""
    K = 1+d/c; r1 = (2*c-1)/(c-d); r2 = c/(c-d); p1 = d/(1-c); p2 = 1-p1
    # states are merged by (type, number of 4e/4-steps, number of a2-steps): f is determined; keep mean of sigma only (gain is linear)
    from collections import defaultdict
    a2 = (c+d)/(c-d); a1 = a2*e/4
    layer = {('A', 0, 0): (1., 0.)}                       # (type,i,j): f = f0*e^i(or 4e^i)*a2^j -> (weight, weight*sigma)
    W = G = Ff = R = NA = 0.
    while layer:
        new = defaultdict(lambda: [0., 0.])
        for (ty, i, j), (w, ws) in layer.items():
            f = f0*exp(i)*a2**j*(4 if ty == 'C' else 1)
            if f >= fmax:
                Ff += w*f; R += w; continue
            if ty == 'A':
                NA += w
                mu = 2-c/2
                W += .5*mu*w; G += -.5*mu*(ws-f*w)
                n = new[('C', i, j)]; n[0] += w/4; n[1] += (ws-f*w)/4
            else:
                q = p1/K; n = new[('A', i+1, j+1)]; n[0] += q*w; n[1] += q*(ws+w*(f-(2-r1)*K*f))
                q = p2/K; n = new[('C', i, j+1)]; n[0] += q*w; n[1] += q*(ws+w*(f-(2-r2)*K*f))
        layer = {k: tuple(v) for k, v in new.items()}
    return W, G, Ff, R, NA


for d in (.1, .03, .01):
    for lq in (20, 100, 400):
        fmax = 10.; f0 = exp(-lq)*lq
        W, G, Ff, R, NA = tree(f0, fmax, d)
        L = log(fmax/f0)
        print('delta=%.2f log Q=%d: gain/(f0 log(fmax/f0)) = %.5f (c = %.5f), sum rho = %.6f, sum rho f/f0 = %.6f, weighted jumps = %.3f' % (d, lq, G/(f0*L), c, W, Ff/f0, NA))
