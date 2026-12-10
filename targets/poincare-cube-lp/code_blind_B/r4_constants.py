"""R4 constants (blind_reconstruction_B.md, section R4).
B1 = sup_y E|K(Z,y)|, K(x,y) = (1_{x>y} - Phibar(y))/phi(y) - x  (L^1(gamma) norm of the operator g -> f, f' = g - Eg, Ef = 0).
C_p = sup_s (|1+s|^p - 1 - p s)/|s|^p  (sharp constant in D_p(c+h,c) <= C_p |h|^p).
Bound: K_p <= B1^{2-p} 2^{1-p}; R4 holds if C_p * B1^{2-p} * 2^{1-p} <= 1."""
import mpmath as mp

mp.mp.dps = 25


def EK(y):
    y = mp.mpf(y)
    Pb = mp.ncdf(-y)
    ph = mp.npdf(y)
    f = lambda x: abs(((1 if x > y else 0) - Pb) / ph - x) * mp.npdf(x)
    # breakpoints: x = y (jump) and zeros of the two linear pieces
    z1 = (1 - Pb) / ph  # zero of (1-Pb)/ph - x  (x>y branch)
    z2 = -Pb / ph       # zero of -Pb/ph - x     (x<y branch)
    pts = sorted(set([-mp.inf, y, z1, z2, mp.inf]))
    return mp.quad(f, pts)


def Cp(p):
    p = mp.mpf(p)
    g = lambda s: (abs(1 + s) ** p - 1 - p * s) / abs(s) ** p
    best = mp.mpf(1)
    arg = None
    for i in range(1, 4000):
        s = -mp.mpf(i) / 100  # s in (-40, 0)
        v = g(s)
        if v > best:
            best, arg = v, s
    # refine
    if arg is not None:
        sol = mp.findroot(lambda s: mp.diff(g, s), arg)
        best = max(best, g(sol))
        arg = sol
    return best, arg


if __name__ == "__main__":
    best = (0, None)
    for i in range(-60, 61):
        y = mp.mpf(i) / 10
        v = EK(y)
        if v > best[0]:
            best = (v, y)
    # refine around the best
    y0 = best[1]
    for j in range(-10, 11):
        y = y0 + mp.mpf(j) / 100
        v = EK(y)
        if v > best[0]:
            best = (v, y)
    print("B1 = sup_y E|K(Z,y)| ~", mp.nstr(best[0], 10), "at y =", mp.nstr(best[1], 5))
    for y in [0, 1, 2, 3, 5, 8, 12]:
        print(f"   E|K(Z,{y})| = {mp.nstr(EK(y), 8)}")
    B1 = best[0]
    print("C_p and the R4 test quantity C_p * B1^(2-p) * 2^(1-p):")
    for p in ["1.2", "1.3", "1.4", "1.5", "1.6", "1.7", "1.769", "1.8", "1.9", "1.95", "1.99"]:
        c, s = Cp(p)
        P = mp.mpf(p)
        q = c * B1 ** (2 - P) * 2 ** (1 - P)
        print(f"  p={p}: C_p={mp.nstr(c,8)} (at s={mp.nstr(s,5)}),  K_p bound={mp.nstr(B1**(2-P)*2**(1-P),8)},  product={mp.nstr(q,8)}")
