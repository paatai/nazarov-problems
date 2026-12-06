import numpy as np, sys
from explore import *
from scan_bigon import zeros_gen
def run(delta, rho, n, t):
    Z = zeros_gen(delta, rho, n, t)
    L = Land(Z)
    sad, mx = critical_points(L, (-1.9, 1.9), (-1.9, 1.9), h=0.03)
    rs = [s for s in sad if s.imag > 1e-6 and abs(np.angle(s)) < 1.0 and abs(s) < 1.6]
    m0 = [m for m in mx if abs(m.imag) < 1e-6 and m.real > 0]
    res = 'none'
    if rs:
        s = rs[0]
        # descending ends of s
        lam = L.psi(s); th = np.angle(lam); ed = 1j * np.exp(-1j * th / 2)
        P0 = np.array([s + 1e-3 * ed, s - 1e-3 * ed])
        ends = rk4_paths(L, P0, +1, targets=np.concatenate([Z, sad]), rstop=0.02, exclude=np.array([-1, -1]))[0] if False else None
        res = 's=%s ang=%.1f |psi|-1=%.4f' % (np.round(s, 3), np.degrees(np.angle(s)), abs(lam) - 1)
        if m0: res += ' m0=%.3f 1-|psi|=%.4f dU=%.2e' % (m0[0].real, 1 - abs(L.psi(m0[0])), L.U(m0[0]) - L.U(s))
    return res
if __name__ == '__main__':
    delta, rho, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    for t in np.arange(float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])):
        print('t=%.3f' % t, run(delta, rho, n, t))
