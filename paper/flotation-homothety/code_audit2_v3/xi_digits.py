"""Audit 2 (v3): full-precision values of the Lemma X suprema of code/constants_c4.py,
and the closed form of xi_1 (Lemma 5.8) in interval arithmetic."""
import sys, math
src = open('/workspace/paper/flotation-homothety/code/constants_c4.py').read()
head = src.split('# ---------------------------------------------------------------- (E2)-(E4)')[0]
for lam0 in ('0.4', '0.5'):
    sys.argv = ['x', '0.01', lam0, '_audit']
    ns = {'__file__': '/tmp/none.py'}
    exec(compile(head, 'cc4', 'exec'), ns)
    print('lambda_0 =', lam0)
    print('   xi_1 (c9) = %r  xi_2 (c10) = %r  xi_3 (c11) = %r' % (ns['c9'], ns['c10'], ns['c11']))
    print('   sup|G_P| = %r  sup|G_P1| = %r  sup|G_P2| = %r  sup|G_alpha| = %r  L_ac = %r' % (ns['sGP'], ns['sGP1'], ns['sGP2'], ns['sGal'], ns['L_ac']))
    from mpmath import iv
    iv.dps = 40
    eta = iv.mpf('0.01'); rm = 1 - eta; lam = iv.mpf(lam0)
    Cp = lam * (1 + eta) + eta
    Sm = iv.sqrt(1 - Cp ** 2)
    xi1 = 1 / (rm ** 2 * Sm ** 3) + eta / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
    print('   closed form xi_1 in [%s, %s]' % (iv.nstr(xi1.a, 12) if hasattr(iv,'nstr') else xi1.a, xi1.b))
