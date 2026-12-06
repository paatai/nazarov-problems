import numpy as np, sys
from explore import *
def zeros(delta, rho, n, t):
    Z = [delta] + [(rho + (t if k == 0 else 0.0)) * np.exp(2j * np.pi * k / n) for k in range(n)]
    return np.array(Z)
if __name__ == '__main__':
    delta, rho, n, t = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    Z = zeros(delta, rho, n, t)
    L = Land(Z)
    sad, mx = critical_points(L, (-1.8, 1.8), (-1.8, 1.8), h=0.03)
    for s in sad: print('  sad', np.round(s, 4), 'U=%.5f' % L.U(s), '|psi|=%.4f' % abs(L.psi(s)))
    for m in mx: print('  max', np.round(m, 4), 'U=%.5f' % L.U(m), '|psi|=%.4f' % abs(L.psi(m)))
