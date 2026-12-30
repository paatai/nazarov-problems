# Curated by Paata Ivanisvili
"""Inspection of the certificate files of the joint matrix system for 90<=n<=123, independent of its checker: exact cover of (0,a_n], sign of the parameters tau of the one-sided
rows (remark R1 of REVIEW_n90.md), size of the a priori bound of u_+ (remark R2).      usage: python3 review_n90_certs.py CERTDIR      CERTDIR = folder with the files n<n>.json"""
import sys, glob, json, re
from fractions import Fraction as Fr
from flint import arb, fmpq
def a_end(n): N = arb(n); return N/2*(arb.pi()*(n+2)).log()-(1+N/2).lgamma()-arb(fmpq(12296, 10000))*n
tot = 0; mt = None; mr = 0; bad = 0; ns = []
for fn in sorted(glob.glob(sys.argv[1]+'/n*.json'), key=lambda s: int(re.findall(r'n(\d+)\.json', s)[0])):
    S = json.load(open(fn)); n = S['n']; L = S['intervals']; last = Fr(L[-1][1])
    ok = Fr(L[0][0]) == 0 and all(Fr(a[1]) == Fr(b[0]) for a, b in zip(L, L[1:])) and all(Fr(a[0]) < Fr(a[1]) for a in L) and bool(arb(fmpq(last.numerator, last.denominator)) >= a_end(n))
    kinds = {}; tau = []; rat = 0
    for Q, P, steps in L:
        for s in steps:
            kinds[s[0]] = kinds.get(s[0], 0)+1
            if s[0] == 'os': tau += [r[1] for r in s[3]]; rat = max(rat, float(Fr(P)/Fr(Q)))
    tot += len(L); mt = min(tau+([] if mt is None else [mt])) if tau or mt is not None else None; mr = max(mr, rat); bad += not ok; ns.append(n)
    print('n=%d: %d intervals, exact cover %s, steps %s%s' % (n, len(L), ok, kinds, ', min tau %.4f, max P/Q %.3f' % (min(tau), rat) if tau else ''), flush=True)
print('files n=%d..%d (%d), intervals %d, covers failed %d, min tau %s, max P/Q in one-sided steps %.3f' % (min(ns), max(ns), len(ns), tot, bad, mt, mr))
