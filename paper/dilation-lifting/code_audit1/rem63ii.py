"""Paper audit 1: Remark 6.3(ii) gamma-certificate value on K = (-inf, 10) and on (-1000, 10) (F8). Evidence only."""
import mpmath as mp
mp.mp.dps = 30
d, b, a, h = mp.mpf('0.01'), mp.mpf('0.01'), mp.mpf('0.01'), mp.mpf(10)
for lo in [mp.inf, mp.mpf(1000)]:
    left = (lambda s: mp.exp(-s) / s) if lo == mp.inf else (lambda s: mp.exp(-s) * (-mp.expm1(-lo * s)) / s)
    Z = lambda s: left(s) + mp.exp(-s) * (-mp.expm1(-a * h * s)) / (a * s)
    R = lambda s: (mp.exp(-s * (1 + a * b)) - mp.exp(-s * (1 + a * h))) / (a * s)
    Zmu = (1 if lo == mp.inf else 1 - 1 / (1 + lo)) + (1 - 1 / (1 + a * h)) / a
    G = (1 / (1 + a * b) - 1 / (1 + a * h)) / a / Zmu
    val = mp.quad(lambda s: s * R(s) ** d * Z(s) ** (1 - d), [0, mp.mpf('0.01'), mp.mpf('0.1'), 1, 10, 100, mp.inf]) / Zmu
    tgt = 1 / (d / G + 1 - d)
    print("K = (-%s, 10): value %s  target %s  difference %s" % (lo, mp.nstr(val, 12), mp.nstr(tgt, 12), mp.nstr(val - tgt, 4)))
