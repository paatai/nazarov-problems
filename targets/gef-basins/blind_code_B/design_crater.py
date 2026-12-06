import numpy as np, sys
from explore import *
delta, rho, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
Z = np.array([delta] + [rho * np.exp(2j * np.pi * k / n) for k in range(n)])
L = Land(Z)
sk = skeleton(L, R=rho + 0.6)
sad, mx = sk['sad'], sk['mx']
print('zeros:', len(Z))
for k in range(len(sad)):
    print('  sad %2d' % k, np.round(sad[k], 3), 'U=%.4f' % L.U(sad[k]), '|psi|=%.3f' % abs(L.psi(sad[k])), 'desc', sk['dplus'][k], sk['dminus'][k], 'asc', sk['aplus'][k], sk['aminus'][k])
for i, m in enumerate(mx):
    print('  max %2d' % i, np.round(m, 3), 'U=%.4f' % L.U(m), '|psi|=%.3f' % abs(L.psi(m)))
