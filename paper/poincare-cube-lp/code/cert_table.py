"""Rigorous upper bounds U(p) >= kappa_p at sample p (interval arithmetic, cert_upper.Cert), with known lower bounds."""
import json, sys
from mpmath import iv, mp, hyp1f1, findroot, sqrt, pi, mpf
from cert_upper import Cert, load_G
certs = []
for fn in sys.argv[1].split(','):
    for p, d in json.load(open(fn)).items():
        n = len(d['F']) - 1
        certs.append((f'n={n},p={p}', float(p), Cert(load_G(d['F'], n))))
mp.dps = 20
def s(alpha):   # smallest positive zero of 1F1(-alpha/2;1/2;x^2/2): first sign change above sqrt(2/alpha) (a lower bound)
    f = lambda x: hyp1f1(-alpha/2, 0.5, x**2/2)
    x = sqrt(2/mpf(alpha)) * mpf('0.999'); h = mpf('0.002')
    while f(x) * f(x + h) > 0:
        x += h
    return findroot(f, (x, x + h), solver='bisect')
print('| p | U(p) (rigorous, kappa_p <= U) | test function | s_{p\'} | 2^{-1/p}*2/pi |')
for p in [float(a) for a in sys.argv[2].split(',')]:
    best = None
    for name, pc, C in sorted(certs, key=lambda c: abs(c[1] - p))[:4]:
        Nup, Dlo = C.bounds(iv.mpf(p), iv.mpf(p))
        if Dlo > 0:
            U = ((Nup / Dlo) ** (iv.mpf(1) / p)).b
            if best is None or U < best[0]: best = (U, name)
    sp = s(p/(p-1)) if p > 1 else mpf(0)
    print(f'| {p} | {float(best[0]):.6f} | {best[1]} | {float(sp):.5f} | {float(2**(-1/p)*2/pi):.5f} |')
