"""Bigrading of the (P_4) system (scalings diag(alpha, alpha, t)): bidegrees of variables and residuals, and the
bidegree profile of the columns used by the slice certificate."""
import json
import sys
import sympy as sp
import sysn
from polyE import from_sympy

BIDEG = {'k0': (0, 1), 'a0': (2, 0), 'd0': (2, 0), 'z3': (0, 1), 'sq': (0, 1)}
for l in (1, 2, 3):
    BIDEG.update({f'k{l}': (1, 0), f'x{l}': (1, 0), f'y{l}': (1, 0), f'w{l}': (1, 0), f's{l}': (1, 0),
                  f'v{l}': (0, 1), f'a{l}': (1, 1), f'e{l}': (1, 1)})


def bideg_mono(m, names):
    da = sum(e * BIDEG[n][0] for e, n in zip(m, names))
    dt = sum(e * BIDEG[n][1] for e, n in zip(m, names))
    return da, dt


if __name__ == '__main__':
    R, I = sysn.build(3, sysn.theta_ones(3))
    V = I['V']
    allv = sysn.body_vars(V) + [V['sq'], *V['s']]
    names = [str(v) for v in allv]
    RB = {}
    for key, val in R.items():
        p = from_sympy(val, allv)
        bd = {bideg_mono(m, names) for m in p}
        RB[key] = bd
        print(f'{key:6s} bidegrees {bd}  total degree {max(sum(m) for m in p)}')
    if len(sys.argv) > 1:
        cert = json.load(open(sys.argv[1]))
        bn = cert['variables']
        prof = {}
        for key, terms in cert['multipliers'].items():
            (rb,) = RB[key]
            for m, cf in terms:
                b = bideg_mono(m, bn)
                tot = (rb[0] + b[0], rb[1] + b[1])
                prof[tot] = prof.get(tot, 0) + 1
        print('bidegree of m * P_r over the certificate terms:', dict(sorted(prof.items())))
