"""Write an exact certificate (orbit multipliers from an exact LP vertex) as per-residual integer multipliers.

Usage: python3 save_cert.py LP_PICKLE EXACT_PICKLE OUT_JSON SYSTEM_DESCRIPTION [LINES THETA_JSON [THETA_VARIABLE]]
The JSON contains: variables, equations (names), system description, and for each equation the multiplier as a list
of [exponent list, integer coefficient]; optionally the number of lines on E_3 and the matrix Theta (see verify_cert.py).
"""
import sys
import json
import math
import pickle
from fractions import Fraction
import sympy as sp

lpf, exf, outf, desc = sys.argv[1:5]
d = pickle.load(open(lpf, 'rb'))
e = pickle.load(open(exf, 'rb'))
cols, names, VARS = d['cols'], d['names'], d['VARS']
lam = e['lam']
den = 1
for v in lam.values():
    if v != 0:
        den = den * v.denominator // math.gcd(den, v.denominator)
lamI = {j: int(v * den) for j, v in lam.items() if v != 0}
g = 0
for v in lamI.values():
    g = math.gcd(g, v)
lamI = {j: v // g for j, v in lamI.items()}
mult = {n: {} for n in names}
for j, v in lamI.items():
    for r, m in cols[j]:
        dct = mult[names[r]]
        dct[m] = dct.get(m, 0) + v
mult = {n: {m: c for m, c in dct.items() if c != 0} for n, dct in mult.items()}
out = {'description': desc, 'variables': VARS, 'equations': names,
       'multipliers': {n: [[list(m), c] for m, c in sorted(dct.items())] for n, dct in mult.items()}}
if len(sys.argv) > 6:
    out['lines'] = int(sys.argv[5])
    out['theta'] = json.loads(sys.argv[6])
    if len(sys.argv) > 7:
        out['theta_variable'] = sys.argv[7]
json.dump(out, open(outf, 'w'), separators=(',', ':'))
nterms = sum(len(v) for v in mult.values())
print(f'wrote {outf}: {len(lamI)} orbit multipliers, {nterms} multiplier terms, max |coef| {max(abs(c) for c in lamI.values())}')
