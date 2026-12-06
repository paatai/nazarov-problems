"""High-precision recheck of near-degenerate brute-force configurations of Phi."""
from mpmath import mp, mpf, findroot

mp.dps = 60
KAPPA = mpf('0.0902865829580702808890140910479573487991')


def G_h(s, p):
    return (1 + s) * (p + mpf(1) / 2 - s / 2) if s <= p else p + mpf(1) / 2 + s * s / 2


def Phi(c0, ws, ss):
    A = c0 + sum(w * (1 - s**2) / 2 for w, s in zip(ws, ss))
    M = -c0 / 2 - sum(w * (1 + s**3) / 6 for w, s in zip(ws, ss))
    g = lambda p: c0 * (1 + p) + sum(w * G_h(s, p) for w, s in zip(ws, ss))
    lo, hi = mpf(-1), mpf(0)
    for _ in range(400):
        mid = (lo + hi) / 2
        if g(mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo / 2 - M / A


tau = mpf('0.2228210516304186383938151785709557758452')
# area shares 0.730630258 (kink at -tau) and 0.269369742 (near-constant)
for eps in [mpf('4e-9'), mpf('1e-6'), mpf('1e-3'), mpf(0)]:
    s2 = -1 + eps
    sh1, sh2 = mpf('0.730630258'), mpf('0.269369742')
    w1 = sh1 / ((1 - tau**2) / 2)
    if eps == 0:
        val = Phi(sh2, [w1], [-tau])
    else:
        w2 = sh2 / ((1 - s2**2) / 2)
        val = Phi(mpf(0), [w1, w2], [-tau, s2])
    print(f"eps={mp.nstr(eps, 3):>6}: Phi - kappa = {mp.nstr(val - KAPPA, 8)}")
