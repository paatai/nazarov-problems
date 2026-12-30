# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Section 1, remark (1): first conjugate point for fixed K and growing N.
import sys
sys.path.insert(0, '/tmp/pylib')
from conj_points import *
ctx.prec = 1400
def run(Kp, zero, Ns, xmax):
    out = []
    for N in Ns:
        K = [arb(-t) for t in Kp]+([arb(0)] if zero else [])+[arb(t) for t in Kp]
        k = len(K); step = 0.02
        x, s, why = first_conj(K, N, xmax, step)
        if x is None: out.append('N=%d: >%.2f' % (N, xmax)); continue
        out.append('N=%d: %.5f (s=%d)' % (N, refine(K, N, x, step, s), s))
    print('K+ =', Kp, '+{0}' if zero else '', 'k =', k, ' first conjugate point/(2 pi):', '  '.join(out), flush=True)
for e in (.05, .125, .2, .25, .3, .4):
    run([e], False, (1, 2, 3, 4, 6, 8, 10, 12), 3.0)
for Kp, z in (([.1], True), ([.3], True), ([.45], True), ([.1, .4], False), ([.4828, .4865], False), ([.47, .49], False), ([.05, .02], False), ([.45, .48], True)):
    run(Kp, z, (2, 3, 4, 5, 6, 8), 5.0)
