import numpy as np, sys
from explore import *
from design_bigon import zeros
delta, rho, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
for t in map(float, sys.argv[4:]):
    Z = zeros(delta, rho, n, t)
    L = Land(Z)
    sk = skeleton(L, R=rho + 0.7)
    sad, mx = sk['sad'], sk['mx']
    print('== t=%.3f' % t)
    for k in range(len(sad)):
        if abs(np.angle(sad[k])) < 0.6:
            print('  sad', np.round(sad[k], 4), 'U=%.5f' % L.U(sad[k]), '|psi|=%.4f' % abs(L.psi(sad[k])), 'desc', sk['dplus'][k], sk['dminus'][k], 'asc', sk['aplus'][k], sk['aminus'][k])
    for i, m in enumerate(mx):
        if abs(m) < 1.7: print('  max', i, np.round(m, 4), 'U=%.5f' % L.U(m), '|psi|=%.4f' % abs(L.psi(m)))
