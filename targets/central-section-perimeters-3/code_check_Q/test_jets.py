# Curated by Paata Ivanisvili
"""Test of cellcheck.py: jets against finite differences (floating point), and point values inside a cell against the
bound of the cell (no part of a proof)."""
import qpoint as Q, cellcheck as K, random, sys
import numpy as np
from flint import arb
D = Q.HERE + '/..'
ce = Q.read_cert(D + '/code_Q2/certificate_56c.txt'); Lt = Q.read_L(D + '/code_Q2/lower_target_56.txt'); EL = arb('0.06')


def zhat(r, X):
    d = Q.evaluate_full(ce, Lt, arb(repr(r)), arb(repr(X)), EL=EL, nphi=64, nbeta=2)
    return {k: np.array([float(v.mid()) for v in d['zh'][k]]) for k in K.KEYS_Z}, {k: float(v.mid()) for k, v in d['l'].items()}


for r, X in ():
    h = 1e-3
    z0, l0 = zhat(r, X); zp, lp = zhat(r, X + h); zm, lm = zhat(r, X - h); rp, lrp = zhat(r + h, X); rm, lrm = zhat(r - h, X)
    rb, Xb = arb(repr(r)), arb(repr(X))
    mpb = Q.multipliers(ce, rb, Xb)
    B0 = K.strip_bound2(ce, K.mag_real(mpb, rb), arb(Xb.upper()), 1 - arb(Xb.upper()) / 8)
    B2 = {k: B0[k] * 10 ** 4 for k in B0}
    jX = K.jet_data2(ce, rb, K.Jet(Xb, arb(1), arb(0)), B2, B0); jR = K.jet_data2(ce, K.Jet(rb, arb(1), arb(0)), Xb, B2, B0)
    print('rho %g X %g' % (r, X))
    for k in K.KEYS_Z:
        print('  %-4s sup|d2 zhat/dX2|: differences %.5f, bound %.5f;   d2/drho2: %.5f, %.5f' %
              (k, np.abs((zp[k] - 2 * z0[k] + zm[k]) / h ** 2).max(), float(jX['d2'][k].upper()), np.abs((rp[k] - 2 * z0[k] + rm[k]) / h ** 2).max(), float(jR['d2'][k].upper())))
    for k in ('l0', 'l11', 'l22', 'ld'):
        print('  %-4s d2/dX2: differences %.5f, jet %.5f;   d2/drho2: %.5f, %.5f;   value %.9f, jet %.9f' %
              (k, (lp[k] - 2 * l0[k] + lm[k]) / h ** 2, float(jX['l'][k].c.mid()), (lrp[k] - 2 * l0[k] + lrm[k]) / h ** 2, float(jR['l'][k].c.mid()), l0[k], float(jX['l'][k].a.mid())))
    sys.stdout.flush()
random.seed(1)
for (r0, r1, X0, X1) in ((0.60, 0.602, 0.14, 0.145), (0.71, 0.712, 0.60, 0.605), (1.16, 1.162, 2.55, 2.555)):
    res = K.cell_check(ce, Lt, EL, r0, r1, X0, X1)
    v = [float(res[k].lower()) for k in ('Q0', 'Q1', 'Q2')]
    m = [9, 9, 9]
    for _ in range(6):
        r, X = random.uniform(r0, r1), random.uniform(X0, X1)
        q = Q.evaluate(ce, Lt, arb(repr(r)), arb(repr(X)), EL=EL)
        m = [min(m[i], float(q[i].lower())) for i in range(3)]
    print('cell [%g,%g]x[%g,%g]: bounds %.6f %.6f %.6f; smallest of 6 random points inside %.6f %.6f %.6f; %.1f s' % (r0, r1, X0, X1, *v, *m, res['info']['time']))
    print('   ', {k: res['info'][k] for k in ('ezc', 'El', 'DW')})
    sys.stdout.flush()
