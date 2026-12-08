"""Non-rigorous float scan (hostile audit B): approximate min of Re(G n)/|n| over every tube/P1 segment
(inward normals; outward for exit gates), to pick the genuinely tightest segments for the mpmath check.
Usage: python3 float_scan.py OUT.txt"""
import sys, pickle
import numpy as np

S = pickle.load(open('/tmp/hb_state.pkl', 'rb'))
C = np.array([float(x) for x in open('g125_coeffs.txt').read().split()])
P = np.polynomial.Polynomial(C); P1d = P.deriv()


def G(z):
    return P1d(z) / P(z) - np.conj(z)


rows = []
for key, pcs in S['TUBES'].items():
    sc, ep, kap, A, P1 = S['CONES'][key]
    for k, q in [(-1, P1)] + list(enumerate(pcs)):
        Am, Bm, Bp, Ap = q
        for e, (V, V2, sg) in {'R': (Am, Bm, 1), 'X': (Bm, Bp, -1), 'L': (Bp, Ap, 1), 'E': (Ap, Am, 1)}.items():
            n = sg * 1j * (V2 - V)
            t = np.linspace(0, 1, 129)
            z = V + t * (V2 - V)
            v = np.min((G(z) * n).real) / abs(n)
            rows.append((v, key, k, e))
rows.sort()
with open(sys.argv[1], 'w') as f:
    f.write('approximate min Re(G n)/|n| over each segment (float, 129 samples); %d segments; 20 smallest:\n' % len(rows))
    for v, key, k, e in rows[:20]:
        f.write('%.4e %s %s %d %s\n' % (v, key[0], key[1], k, e))
print(open(sys.argv[1]).read())
