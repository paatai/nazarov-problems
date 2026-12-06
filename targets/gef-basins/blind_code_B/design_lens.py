import numpy as np, sys
from explore import *
def run(Z, R=4.0, verbose=True):
    L = Land(np.array(Z))
    sk = skeleton(L, R=R)
    sad, mx = sk['sad'], sk['mx']; nz = len(Z)
    out = []
    for k in range(len(sad)):
        out.append((np.round(sad[k], 3), round(float(L.U(sad[k])), 3), sk['dplus'][k], sk['dminus'][k], sk['aplus'][k], sk['aminus'][k]))
    if verbose:
        for o in out: print('  sad', o)
        for i, m in enumerate(mx): print('  max', i, np.round(m, 3), round(float(L.U(m)), 3))
    return L, sk
if __name__ == '__main__':
    d, dc, t = map(float, sys.argv[1:4])
    Z = [-d, d, -dc + 1j*t, dc + 1j*t, -dc - 1j*t, dc - 1j*t]
    run(Z)
