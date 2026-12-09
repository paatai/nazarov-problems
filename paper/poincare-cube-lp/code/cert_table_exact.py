"""Rigorous upper bounds U(p) >= kappa_p at exact decimal values of p.

Same computation as cert_table.py (cert_upper.Cert, nearest stored test functions), except that p is read as a
decimal string, so iv.mpf(p) is an interval containing the exact decimal number (and not only its binary64
neighbour). Cert.bounds(P, P) then encloses N(p) from above and D(p) from below for every p in that interval.
Usage: python3 cert_table_exact.py file1.json,file2.json,... 1.0,1.02,...
"""
import json
import sys
from mpmath import iv
from cert_upper import Cert, load_G

certs = []
for fn in sys.argv[1].split(','):
    for p, d in json.load(open(fn)).items():
        n = len(d['F']) - 1
        certs.append((f'n={n},p={p}', float(p), Cert(load_G(d['F'], n))))
print('| p | U(p) (rigorous upper endpoint, kappa_p <= U) | test function |')
for ps in sys.argv[2].split(','):
    P = iv.mpf(ps)
    best = None
    for name, pc, C in sorted(certs, key=lambda c: abs(c[1] - float(ps)))[:4]:
        Nup, Dlo = C.bounds(P, P)
        if Dlo > 0:
            U = ((Nup / Dlo) ** (iv.mpf(1) / P)).b
            if best is None or U < best[0]:
                best = (U, name)
    print(f'| {ps} | {iv.nstr(best[0], 12)} | {best[1]} |')
