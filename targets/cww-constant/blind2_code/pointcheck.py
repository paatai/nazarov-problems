"""Independent high-precision (mpmath, 50 digits) evaluation of D(a,b) for U = W((1-2^-p) .),
used to cross-check the certified negative points reported by verify.py.  W is the PL function
(in t = Phi(x)) through the kept hull nodes, c_W Phi beyond x_v.

usage: python3 pointcheck.py a b [p1 p2 ...]     (p = 0 means lambda = 1)
"""
import sys, bisect
import mpmath as mp
from wmodel import WModel

mp.mp.dps = 50
Wm = WModel(verbose=False)
X = [mp.mpf(float(x)) for x in Wm.X]
V = [mp.mpf(float(v)) for v in Wm.V]


def Phi(x):
    return mp.sqrt(mp.pi / 2) * mp.erfc(x / mp.sqrt(2))


T = [Phi(x) for x in X]
cW = V[-1] / T[-1]


def W(x):
    if x >= X[-1]:
        return cW * Phi(x)
    assert x >= 1
    k = bisect.bisect_left(X, x)
    k = min(max(k, 1), len(X) - 1)
    t = Phi(x)
    return V[k] + (V[k - 1] - V[k]) * (t - T[k]) / (T[k - 1] - T[k])


def D(a, b, p):
    lam = mp.mpf(1) - (mp.mpf(2) ** (-p) if p > 0 else 0)
    m = (a + b) / mp.sqrt(4 + (b - a) ** 2 / lam ** 2)
    return W(m) - (W(a) + W(b)) / 2, m


if __name__ == '__main__':
    a, b = mp.mpf(sys.argv[1]), mp.mpf(sys.argv[2])
    ps = [int(s) for s in sys.argv[3:]] or [0, 21, 22, 30]
    ka, kb = bisect.bisect_left(X, a), bisect.bisect_left(X, b)
    print('a=%s in cell [%s,%s];  b=%s in cell [%s,%s]' % (
        mp.nstr(a, 17), mp.nstr(X[ka - 1], 12), mp.nstr(X[ka], 12),
        mp.nstr(b, 17), mp.nstr(X[kb - 1], 12), mp.nstr(X[kb], 12)))
    y = (a + b) / mp.sqrt(4 + (b - a) ** 2)
    tau = (b - a) / mp.sqrt(4 + (b - a) ** 2)
    print('y=%s tau=%s' % (mp.nstr(y, 12), mp.nstr(tau, 12)))
    for p in ps:
        d, m = D(a, b, p)
        print('  p=%s  m=%s  D=%s' % (p if p else 'inf (lambda=1)', mp.nstr(m, 15), mp.nstr(d, 8)))
