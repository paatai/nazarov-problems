import numpy as np, sys
from explore import *
from design_diag import zeros_diag
r, rho, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
for d in np.arange(float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])):
    Z = zeros_diag(d, r, rho, n)
    L = Land(Z)
    sk = skeleton(L, R=3.0)
    line = 'd=%.4f' % d
    for k, s in enumerate(sk['sad']):
        if abs(s.real) < 1e-6 and s.imag > 0 and abs(s) < 2.0:
            line += ' sig=%.4fi U=%.5f |psi|-1=%.4f desc=%s' % (s.imag, L.U(s), abs(L.psi(s)) - 1, sorted([int(sk['dplus'][k]), int(sk['dminus'][k])]))
    for m in sk['mx']:
        if abs(m) < 1e-6: line += ' m0: 1-|psi|=%.4f U=%.5f' % (1 - abs(L.psi(m)), L.U(m))
    print(line, flush=True)
