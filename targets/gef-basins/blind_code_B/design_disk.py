import numpy as np, sys
from explore import *
def lattice_disk(r, eps, Rp=9.0, shift=(0.5, 0.0)):
    L1 = np.sqrt(np.pi * r); L2 = np.pi / L1
    Z = []
    K = int(Rp / min(L1, L2)) + 2
    for k in range(-K, K + 1):
        for l in range(-K, K + 1):
            x = (k + shift[0]) * L1; y = (l + shift[1]) * L2
            if x * x + y * y < Rp * Rp: Z.append(complex(x, y))
    Z = np.array(Z)
    ia = np.argmin(abs(Z - complex(-L1 / 2, 0))); ib = np.argmin(abs(Z - complex(L1 / 2, 0)))
    Z[ia] -= eps; Z[ib] += eps
    return Z, ia, ib, L1, L2
if __name__ == '__main__':
    r, eps = float(sys.argv[1]), float(sys.argv[2])
    Z, ia, ib, L1, L2 = lattice_disk(r, eps)
    L = Land(Z)
    sad, mx = critical_points(L, (-1.6, 1.6), (-2.0, 2.0), h=0.05)
    print('n=%d L1 %.3f L2 %.3f' % (len(Z), L1, L2))
    for s in sad: print('  sad', np.round(s, 3), 'U-U0 %.4f' % (L.U(s) - L.U(0)), '|psi| %.3f' % abs(L.psi(s)))
    for m in mx: print('  max', np.round(m, 3), 'U-U0 %.4f' % (L.U(m) - L.U(0)), '|psi| %.3f' % abs(L.psi(m)))
