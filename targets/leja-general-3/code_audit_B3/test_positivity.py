# Curated by Paata Ivanisvili
# Lemma 5: min over all pairs of J rho^{2+s} for growing generation m.  Is it bounded below uniformly in m for small s?
import sys
import numpy as np
from cantor import Model, points_line, points_four, offdiag

ss = (0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5)
for name, mk, ms in (('line, ratio 1/4', lambda m: points_line(0.25, m), range(2, 11)),
                     ('line, ratio 1/3', lambda m: points_line(1 / 3, m), range(2, 11)),
                     ('line, ratio 0.45', lambda m: points_line(0.45, m), range(2, 11)),
                     ('four corners, ratio 0.20', lambda m: points_four(0.20, m, 0.04 * 0.2 ** (m - 1) * 0.6), range(2, 6))):
    print(name)
    print('  m  points   sup j rho^2   inf j rho^2 | inf J rho^(2+s) for s =', *ss)
    for m in ms:
        M = Model(*mk(m))
        o = offdiag(M.n)
        jr = (M.j * M.rho ** 2)[o]
        row = [np.min((M.J(s) * M.rho ** (2 + s))[o]) for s in ss]
        print(f'  {m:2d} {M.n:6d} {jr.max():12.3f} {jr.min():12.3f} | ' + ' '.join(f'{v:8.3f}' for v in row))
        sys.stdout.flush()
