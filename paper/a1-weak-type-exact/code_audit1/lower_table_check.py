# Curated by Paata Ivanisvili
# Audit 1: hypotheses of Theorem 1.9(c) for the stored node files, in rational arithmetic.
# phi = sqrt(Q)*psi with rational psi; nodes (t_i, q_i, beta_i, G_i); last slope from int phi'^2 = 1/2.
import json, sys
DIR = sys.argv[1] if len(sys.argv) > 1 else '../../../targets/a1-weak-type-constant/code_F/certificates'
from fractions import Fraction as Fr
from math import isqrt
claimed = {'1.05':'2.107784','1.1':'2.222095','1.2':'2.460523','1.5':'3.218190','2':'4.571677','3':'7.503413','4':'10.650504'}
def up_sqrt(v):
    n = 10**24
    return Fr(isqrt(v.numerator*n*n//v.denominator)+1, n)
for q in claimed:
    d = json.load(open(DIR+'/certF_Q%s.json' % q)); Q = Fr(d['Q'])
    nodes = [[Fr(x) for x in r] for r in d['nodes']]
    psi, t0, energy = Fr(1), Fr(0), Fr(0)
    seg = []
    for (t, s, beta, G) in nodes:
        assert t > t0 and s > 0
        if seg: assert s >= seg[-1][2]
        seg.append((t0, t, s)); energy += s*s*(t-t0); psi -= s*(t-t0); t0 = t
        assert psi > 0
    rest = Fr(1,2)/Q - energy                      # int psi'^2 = 1/(2Q)
    s = rest/psi; assert s >= seg[-1][2]
    c = t0 + psi/s; seg.append((t0, c, s))
    assert sum(z*z*(v-u) for u, v, z in seg) == Fr(1,2)/Q and sum(z*(v-u) for u, v, z in seg) == 1
    slack, strict = None, 0
    for i, (t, sl, beta, G) in enumerate(nodes):
        sig = sum(z*z*(v-u) for u, v, z in seg[i+1:]); ps = sum(z*(v-u) for u, v, z in seg[i+1:])
        ci1 = t + ps/seg[i+1][2]
        assert 0 <= beta <= ci1
        m = G - Q*(ps*ps - (beta-t)*sig); assert m >= 0
        slack = m if slack is None else min(slack, m)
        strict += seg[i+1][2] > sl
    Qd = Fr(q); cd = c if Q <= Qd else c*(1-up_sqrt(2*(Q-Qd)/Q))**2
    assert cd >= Fr(claimed[q])
    print(q, 'nodes', len(nodes), 'strict slope changes', strict, 'Q-Qd %.1e' % float(Q-Qd), 'c = %.9f' % float(c), 'for the decimal Q: %.9f' % float(cd), 'claimed', claimed[q], 'min slack %.1e' % float(slack))
