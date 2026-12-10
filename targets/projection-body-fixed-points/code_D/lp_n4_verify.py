"""Rationalize the n = 4 LP solution (lp_n4.py) and verify the identity sum_r lambda_r P_r = Q EXACTLY
(Fractions); success iff every coefficient of Q is >= 0 and Q != 0.  Writes cert_F4_slice.json on success.

Usage: python3 lp_n4_verify.py [DEG]
"""
import sys
import json
from fractions import Fraction
import numpy as np
import sympy as sp
from pn_system import build
from pn_check import theta4
from polyd import from_sympy, add, mul

DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 2
R1 = sp.Integer(1)
R, VARS, I = build(3, theta4(), s_vals={'sq': R1, 's': (R1, R1, R1)})
names = list(R)
P = [from_sympy(R[n], VARS) for n in names]
lam = np.load(f'/tmp/lp_n4_deg{DEG}.npy')
cols = json.load(open(f'/tmp/lp_n4_deg{DEG}_cols.json'))['cols']
nz = [(i, x) for i, x in enumerate(lam) if abs(x) > 1e-10]
print('nonzero multiplier coefficients:', len(nz), 'of', len(lam))
scale = max(abs(x) for _, x in nz)
for den in (8, 40, 200, 1000, 5000, 25000, 10 ** 6):
    mult = {}
    for i, x in nz:
        r, m = cols[i]
        q = Fraction(x / scale).limit_denominator(den)
        if q != 0:
            mult.setdefault(r, {})[tuple(m)] = mult.get(r, {}).get(tuple(m), 0) + q
    Q = {}
    for r, lp in mult.items():
        Q = add(Q, mul(lp, P[r]))
    neg = [cf for cf in Q.values() if cf < 0]
    print(f'denominator limit {den}: Q terms {len(Q)}, negative {len(neg)}', flush=True)
    if Q and not neg:
        out = {'variables': [str(v) for v in VARS], 'equations': names,
               'slice': 's_q = s_1 = s_2 = s_3 = 1, p_1 = e_1, p_2 = e_2, p_3 = (3/5, 4/5)',
               'multipliers': {names[r]: [[list(m), str(cf)] for m, cf in lp.items()] for r, lp in mult.items()},
               'Q_terms': [[list(m), str(cf)] for m, cf in sorted(Q.items())]}
        json.dump(out, open('cert_F4_slice.json', 'w'))
        print('VERIFIED: exact certificate written to cert_F4_slice.json; Q(1,...,1) =', sum(Q.values()))
        break
else:
    print('rationalization failed')
