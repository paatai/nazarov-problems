# Curated by Paata Ivanisvili
# Faster version of two_int_bound.py: for given (gamma, sigma, l2) solve V(0)=0 for a1, then 2D search. Prints ratio bound/w(gamma) and the allowed ratio (1+e^{-gamma})^2
# (needed for (M) with 4 e^{-gamma}).
import sys, time
import numpy as np
w = lambda g: 1 / np.cosh(g / 2) ** 2
GX, GW = np.polynomial.legendre.leggauss(40)
CS = np.sin(np.pi / 2 * GX); CC = np.cos(np.pi / 2 * GX) * np.pi / 2 * GW

def drop(a1, ap, a2):
    x = (ap + a2) / 2 + (a2 - ap) / 2 * CS
    return (np.sqrt((x - ap) / ((x - a1) * (a2 - x) * (1 - x))) * (a2 - ap) / 2 * CC).sum()

def rise(a1, ap, a2):
    x = a1 / 2 + a1 / 2 * CS
    return (np.sqrt((ap - x) / ((a1 - x) * (a2 - x) * (1 - x))) * a1 / 2 * CC).sum()

def bis(f, lo, hi, it=44):
    flo = f(lo)
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0): lo = mid
        else: hi = mid
    return (lo + hi) / 2

def V0(a1, a2, gam, sig):
    d = gam - sig
    if np.arccosh(2 * (1 - a1) / (1 - a2) - 1) <= d:
        return np.arccosh(2 / (1 - a2) - 1) - gam
    ap = bis(lambda s: drop(a1, s, a2) - d, a1 + 1e-13, a2 - 1e-13)
    return rise(a1, ap, a2) - sig

def total(gam, sig, l2):
    W = w(gam); d = gam - sig; wd = w(d); a2 = 1 - l2
    x1 = min(1 - l2 / wd, a2)
    if x1 <= 0: return 0.0, None
    hi = min(x1, a2) - 1e-9
    if V0(hi, a2, gam, sig) < 0: return 0.0, None   # infeasible
    lo = 1e-9
    a1 = lo if V0(lo, a2, gam, sig) >= 0 else bis(lambda a: V0(a, a2, gam, sig), lo, hi, 36)
    # l1 <= (x1-a1) wd and l1 <= a1 W/(1-W): the second increases in a1, the first decreases
    f = lambda a: min((x1 - a) * wd, a * W / (1 - W))
    a_star = x1 * wd / (wd + W / (1 - W))
    a = max(a1, a_star)
    return l2 + f(a), (a, x1, f(a))

if __name__ == '__main__':
    for gam in [float(s) for s in sys.argv[1:]] or [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0]:
        t0 = time.time(); W = w(gam)
        S = np.linspace(0.02, 0.98, 25); L = np.linspace(0.03, 0.999, 25)
        best = (0,)
        for rnd in range(4):
            for s in S:
                for l in L:
                    v, info = total(gam, s * gam, l * W)
                    if v > best[0]: best = (v, s, l, info)
            if best[0] == 0: break
            ds = (S[1] - S[0]); dl = (L[1] - L[0])
            S = np.clip(np.linspace(best[1] - ds, best[1] + ds, 9), 1e-3, 0.999); L = np.clip(np.linspace(best[2] - dl, best[2] + dl, 9), 1e-3, 0.99999)
        print('gamma %.2f: bound/w = %.5f, allowed (1+e^-g)^2 = %.5f  %s ; sigma/gamma %.3f l2/w %.3f info %s  time %.0f' % (gam, best[0] / W, (1 + np.exp(-gam)) ** 2, 'OK' if best[0] / W <= (1 + np.exp(-gam)) ** 2 else 'FAIL', best[1], best[2], best[3], time.time() - t0))
        sys.stdout.flush()
