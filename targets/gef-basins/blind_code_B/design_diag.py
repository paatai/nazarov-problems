import numpy as np, sys
from explore import *
def zeros_diag(d, r, rho, n, phi0=0.0):
    Z = [-d, d] + [r * np.exp(1j * a) for a in (np.pi/4, 3*np.pi/4, -np.pi/4, -3*np.pi/4)]
    Z += [rho * np.exp(1j * (2 * np.pi * k / n + phi0)) for k in range(n)] if n > 0 else []
    return np.array(Z)
if __name__ == '__main__':
    d, r, rho, n = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    phi0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
    Z = zeros_diag(d, r, rho, n, phi0)
    L = Land(Z)
    sk = skeleton(L, R=min(rho - 0.3, 3.0) if n > 0 else 3.0)
    for k, s in enumerate(sk['sad']):
        if abs(s) < 2.2:
            print('  sad', np.round(s, 3), 'U=%.4f' % L.U(s), '|psi|=%.3f' % abs(L.psi(s)), 'desc', sk['dplus'][k], sk['dminus'][k], 'asc', sk['aplus'][k], sk['aminus'][k])
    for i, m in enumerate(sk['mx']):
        if abs(m) < 2.2: print('  max', i, np.round(m, 3), 'U=%.4f' % L.U(m), '|psi|=%.3f' % abs(L.psi(m)))
