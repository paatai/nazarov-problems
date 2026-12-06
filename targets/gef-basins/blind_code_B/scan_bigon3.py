import numpy as np, sys
from explore import *
def zeros_b(delta, rho, n, t, beta):
    Z = [delta]
    for k in range(n):
        ang = 2 * np.pi * k / n
        if k == 1: ang += beta
        if k == n - 1: ang -= beta
        Z.append((rho + (t if k == 0 else 0.0)) * np.exp(1j * ang))
    return np.array(Z)
def classify(Z, iZ0=1):
    L = Land(Z)
    sk = skeleton(L, R=3.2)
    sad, mx = sk['sad'], sk['mx']
    res = []
    for k in range(len(sad)):
        s = sad[k]
        if s.imag > 1e-6 and abs(s) < 1.6 and abs(np.angle(s)) < 1.2:
            e = {int(sk['dplus'][k]), int(sk['dminus'][k])}
            res.append((s, e, abs(L.psi(s)) - 1, L.U(s)))
    ms = [m for m in mx if abs(m.imag) < 1e-6 and m.real > 0 and abs(m) < 1.6]
    return L, res, ms
if __name__ == '__main__':
    delta, rho, n, beta = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), np.radians(float(sys.argv[4]))
    for t in np.arange(float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])):
        Z = zeros_b(delta, rho, n, t, beta)
        L, res, ms = classify(Z)
        line = 't=%.4f' % t
        for (s, e, dpsi, Us) in res:
            line += ' s=%s ang=%.1f ends=%s |psi|-1=%.4f' % (np.round(s, 3), np.degrees(np.angle(s)), sorted(e), dpsi)
            if ms: line += ' m0: 1-|psi|=%.4f dU=%.2e' % (1 - abs(L.psi(ms[0])), L.U(ms[0]) - Us)
        print(line, flush=True)
