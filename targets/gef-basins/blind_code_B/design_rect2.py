import numpy as np, sys
from explore import *
from design_rect import lattice
r, eps = float(sys.argv[1]), float(sys.argv[2])
Z, ia, ib, L1, L2 = lattice(r, eps)
L = Land(Z)
sad, mx = critical_points(L, (-1.5, 1.5), (-2.5, 2.5), h=0.05)
print('L1 %.3f L2 %.3f  a=%s b=%s' % (L1, L2, Z[ia], Z[ib]))
for s in sad: print('  sad', np.round(s, 3), 'U-U0 %.4f' % (L.U(s) - L.U(0)), '|psi| %.3f' % abs(L.psi(s)))
for m in mx: print('  max', np.round(m, 3), 'U-U0 %.4f' % (L.U(m) - L.U(0)), '|psi| %.3f' % abs(L.psi(m)))
