import numpy as np, sys
from explore import *
def zeros_gen(delta, rho, n, t, remove=()):
    Z = [delta]
    for k in range(n):
        if k in remove or (n - k) in remove: continue
        Z.append((rho + (t if k == 0 else 0.0)) * np.exp(2j * np.pi * k / n))
    return np.array(Z)
def classify(delta, rho, n, t, remove=()):
    Z = zeros_gen(delta, rho, n, t, remove)
    iZ0 = int(np.argmin(abs(Z - (rho + t))))
    L = Land(Z)
    sk = skeleton(L, R=rho + 0.7)
    sad, mx = sk['sad'], sk['mx']
    out = None
    for k in range(len(sad)):
        s = sad[k]
        if s.imag > 1e-6 and abs(s) < 1.5 and abs(np.angle(s)) < 1.2:
            e = {sk['dplus'][k], sk['dminus'][k]}
            ms = [m for m in mx if abs(m.imag) < 1e-6 and m.real > 0 and abs(m) < 1.6]
            m0 = ms[0] if ms else None
            out = dict(s=s, ends=e, bigon=(e == {0, iZ0}), psis=abs(L.psi(s)), Us=L.U(s),
                       m0=m0, psim=abs(L.psi(m0)) if m0 is not None else None, dU=(L.U(m0) - L.U(s)) if m0 is not None else None)
    return out
if __name__ == '__main__':
    delta, rho, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rem = tuple(int(x) for x in sys.argv[4].split(',')) if sys.argv[4] != '-' else ()
    for t in np.arange(float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])):
        o = classify(delta, rho, n, t, rem)
        if o is None: print('t=%.4f no off-axis rim saddle' % t); continue
        print('t=%.4f s=%s ends=%s bigon=%s |psi_s|-1=%.4f 1-|psi_m0|=%s dU=%s' % (t, np.round(o['s'], 3), o['ends'], o['bigon'], o['psis'] - 1,
              None if o['psim'] is None else '%.4f' % (1 - o['psim']), None if o['dU'] is None else '%.2e' % o['dU']))
