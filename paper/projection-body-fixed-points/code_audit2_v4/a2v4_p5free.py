#!/usr/bin/env python3
"""Paper auditor 2, version 4: Remark 4.43(b) with the residuals of a2v4_uniform.py (typeset formulas, masses and
t_lm variables, N = 4).  Reads cert_P5_free_homog.json as data; expands Q = sum lambda_r P_r exactly; checks the
printed counts and computes the weight of Q for the weights of Lemma 4.35 (paper's convention: s_l has (1,0;e_l))."""
import json, sys
from collections import Counter
from a2v4_uniform import Ring, Poly, build, certificate
from a2v4_extra import weight_of_var

D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '../code/cert_P5_free_homog.json'))
N = 4
R = Ring(N, mv=True)
P, _ = build(R)
ren = {'sq': 's0'}


def nm(v):
    if v in ren:
        return ren[v]
    if v[0] == 't':
        return f't{v[1]}_{v[2]}'
    if v[0] == 'e':
        return 'd' + v[1:]
    return v


def lab(s):
    if s in ('At0', 'D0'):
        return (s, 0)
    for pre, kd in (('L0_', 'L0'), ('At', 'At'), ('Lp', 'Lp'), ('Le', 'Le'), ('C', 'C'), ('D', 'D')):
        if s.startswith(pre):
            return (kd, int(s[len(pre):]))


vs = [nm(v) for v in D['variables']]
lam = {}
terms = 0
for eq, lst in D['multipliers'].items():
    d = {}
    for ex, c in lst:
        m = R.mono([(vs[i], e) for i, e in enumerate(ex) if e])
        d[m] = d.get(m, 0) + int(c)
        terms += 1
    lam[lab(eq)] = Poly({m: c for m, c in d.items() if c})
Q = certificate(R, P, lam)
co = list(Q.d.values())
W = [weight_of_var(n, N) for n in R.names]
wts = set(); degs = Counter()
for m in Q.d:
    a = b = 0; v = [0] * N; dg = 0
    for q, e in R.decode(m):
        a += e * W[q][0]; b += e * W[q][1]; dg += e
        for i in range(N):
            v[i] += e * W[q][2][i]
    wts.add((a, b, tuple(v))); degs[dg] += 1
d0 = lam.get(('D0', 0), Poly())
ok = (min(co) > 0 and len(Q.d) == 2208 and min(co) == 20 and max(co) == 30720 and min(degs) == 8 and max(degs) == 12
      and wts == {(8, 2, (1, 1, 1, 1))} and terms == 2701 and len(d0.d) == 0)
print(f'multiplier terms {terms}; multiplier of D0 has {len(d0.d)} terms; Q: {len(Q.d)} monomials, negative '
      f'{sum(1 for c in co if c < 0)}, coefficients [{min(co)}, {max(co)}], total degrees {dict(sorted(degs.items()))}; '
      f'weights of Q (paper convention): {wts}')
print('REMARK 4.43(b) CONFIRMED' if ok else 'REMARK 4.43(b) NOT CONFIRMED')
sys.exit(0 if ok else 1)
