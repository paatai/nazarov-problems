"""Check of constructor D's remark (section 1) on constructor C's numerics: at C's best point of the penalty search
(code_C/p3_penalty_seed11_tau0.02.json, read only) C's normalized (D_i)-residual is small, but the two sides of the
cancellation-free (D''_i), divided by sigma_i, differ by a factor of order one. Indices as in C: w[i][j] = w^i_j, s = 1.
"""
import json
import os
from mpmath import mp, mpf

mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
q = json.load(open(os.path.join(HERE, '..', 'code_C', 'p3_penalty_seed11_tau0.02.json')))['best']['q']
c = mpf(q['c'])
a = [mpf(x) for x in q['a']]
w = [[mpf(x) for x in r] for r in q['w']]
z = [mpf(x) for x in q['z']]
d = [mpf(x) for x in q['d']]
print('c = %.6g, w ~ %.6g, z ~ %.6g, a ~ %.3g, d ~ %.3g' % (c, w[0][1], z[0], a[0], d[0]))
for i in range(3):
    j, k = (i + 1) % 3, (i + 2) % 3
    A = a[i] + 4 * w[i][j] + 4 * w[i][k] + 4
    H = z[i] + w[j][i] + w[k][i] + 1
    sig = c / (4 * A)
    kap = sig - 4 * H
    lhs = z[i] * (16 * kap + 64 + 4 * a[i] * sig)
    rhs = a[i] * (sig ** 2 - 16) + 16 * sig * (w[k][i] * w[i][j] + w[j][i] * w[i][k]) + 64 * w[k][i] * w[j][i] - 16 * d[i]
    zeta = a[i] + d[i]
    nki, nji = z[i] + w[k][i], z[i] + w[j][i]
    cl = c * z[i]
    cr = sig ** 2 * a[i] - 16 * zeta + 16 * sig * (nki * w[i][j] + nji * w[i][k]) + 64 * nki * nji
    print("i=%d: C-form (D_i) relative residual %.3g; (D''_i)/sigma_i sides %.4g vs %.4g (difference %.4g); "
          "64 H_i z_i / sigma_i = %.4g" % (i, abs(cl - cr) / (abs(cl) + abs(cr)), lhs / sig, rhs / sig,
                                           (rhs - lhs) / sig, 64 * H * z[i] / sig))
