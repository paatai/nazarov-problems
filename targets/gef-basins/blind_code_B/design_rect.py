import numpy as np, sys
from explore import *
def lattice(r, eps, K=4, Kp=5, extra=None):
    L1 = np.sqrt(np.pi * r); L2 = np.pi / L1
    Z = []
    for k in range(-K - 1, K + 1):
        for l in range(-Kp, Kp + 1):
            x = k * L1 + L1 / 2; y = l * L2
            Z.append(complex(x, y))
    Z = np.array(Z)
    ia = np.argmin(abs(Z - complex(-L1 / 2, 0))); ib = np.argmin(abs(Z - complex(L1 / 2, 0)))
    Z[ia] -= eps; Z[ib] += eps
    return Z, ia, ib, L1, L2
def analyse_center(Z, ia, ib, R=3.5):
    L = Land(Z)
    sk = skeleton(L, R=R)
    sad, mx = sk['sad'], sk['mx']
    info = []
    for k in range(len(sad)):
        e = {sk['dplus'][k], sk['dminus'][k]}
        if e == {ia, ib}:
            info.append((np.round(sad[k], 3), round(float(L.U(sad[k])), 3), sk['aplus'][k], sk['aminus'][k]))
    return L, sk, info
if __name__ == '__main__':
    r, eps = float(sys.argv[1]), float(sys.argv[2])
    Z, ia, ib, L1, L2 = lattice(r, eps)
    L, sk, info = analyse_center(Z, ia, ib)
    print('L1 %.3f L2 %.3f' % (L1, L2), 'saddles joining a,b:', info)
    for i, m in enumerate(sk['mx']):
        if abs(m) < 1.5: print('   max', i, np.round(m, 3), round(float(L.U(m)), 3), '|psi| %.3f' % abs(L.psi(m)))
