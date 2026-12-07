"""Paper audit 1: spot-check of Section 9.3(ii) at the configuration (eps, a, b, delta, h) = (3, 0.03, 0.1, 0.01, 10),
m = 1, V = max(1 - eps x, 1 + a x) on K = (-1000, h). The paper reports: c = 0 margin -5.44e-6, c = p(b) margin -6.72e-6,
interior levels up to +2.95e-5. Own implementation (mpmath, single-threaded); evidence only.
"""
import mpmath as mp

mp.mp.dps = 25
eps, a, b, d, lo, hi = mp.mpf(3), mp.mpf('0.03'), mp.mpf('0.1'), mp.mpf('0.01'), mp.mpf(-1000), mp.mpf(10)


def V(x):
    return max(1 - eps * x, 1 + a * x)


# unnormalized V^-2 integrals: int (1 - eps x)^-2 over (x1, x2) subset of (-inf, 0], int (1 + a x)^-2 over (x1, x2) subset of [0, inf)
def IL(x1, x2):
    return (1 / (1 - eps * x2) - 1 / (1 - eps * x1)) / eps


def IR(x1, x2):
    return (1 / (1 + a * x1) - 1 / (1 + a * x2)) / a


Zmu = IL(lo, 0) + IR(0, hi)
G = IR(b, hi) / Zmu
muJ = 1 - G
target = 1 / (d / G + 1 - d)
print("Z_mu =", mp.nstr(Zmu, 20), " G(b) =", mp.nstr(G, 20), " target =", mp.nstr(target, 20))

# c = 0: gamma mixture, W(ds) = s Z(s) / Z_mu ds
def Zs(s):
    return mp.exp(-s) * (-mp.expm1(-eps * (-lo) * s)) / (eps * s) + mp.exp(-s) * (-mp.expm1(-a * hi * s)) / (a * s)


def Rs(s):
    return (mp.exp(-s * (1 + a * b)) - mp.exp(-s * (1 + a * hi))) / (a * s)


val0 = mp.quad(lambda s: s * Rs(s) ** d * Zs(s) ** (1 - d), [0, mp.mpf('0.01'), mp.mpf('0.1'), 1, 10, 100, mp.inf]) / Zmu
print("c = 0     : val =", mp.nstr(val0, 20), " margin =", mp.nstr(val0 - target, 6))

# c = p(b): val = 1 - d mu(J) - (1-d) cap
Vb = V(b)
xl = -(Vb - 1) / eps
cap = (IL(xl, 0) + IR(0, b)) / Zmu - (b - xl) * Vb ** -2 / Zmu
valtop = 1 - d * muJ - (1 - d) * cap
print("c = p(b)  : val =", mp.nstr(valtop, 20), " margin =", mp.nstr(valtop - target, 6), " cap =", mp.nstr(cap, 8))


# interior level 0 < c < p(b): p = V^-2/Z_mu, V_c = (p - c)^(-1/2) on K_c = {p > c}; substitution v = V(x) on each piece
def val_level(frac):
    pb = Vb ** -2 / Zmu
    c = frac * pb
    vstar = 1 / mp.sqrt(c * Zmu)              # V < vstar  <=>  p > c
    def psi(v):
        q = v ** -2 / Zmu - c
        return 1 / mp.sqrt(q) if q > 0 else mp.inf    # quadrature nodes may round onto or past the end of K_c
    vL = min(vstar, V(lo))                       # left piece: v from 1 to vL (x from 0 down)
    vR = min(vstar, V(hi))                       # right piece: v from 1 to vR
    xL = (1 - vL) / eps
    xR = (vR - 1) / a
    # lambda_inc(J) = int_J min(p, c); lambda_0([b, hi)) = int_b^hi min(p, c)
    # on J: min(p,c) = c where p > c (i.e. on (xL, b) since b < xR), and p where p <= c (on (lo, xL])
    lam_inc = IL(lo, xL) / Zmu + c * (b - xL)
    lam_0 = c * (min(xR, hi) - b) + (IR(xR, hi) / Zmu if xR < hi else 0)

    def Zc(s):
        f = lambda v: mp.exp(-s * psi(v))
        return mp.quad(f, [1, vL]) / eps + mp.quad(f, [1, vR]) / a

    def Zrc(s):
        f = lambda v: mp.exp(-s * psi(v))
        return mp.quad(f, [Vb, vR]) / a

    mix = mp.quad(lambda s: s * Zrc(s) ** d * Zc(s) ** (1 - d), [0, 1, 10, 100, mp.inf])
    return (1 - d) * lam_inc + lam_0 + mix


mp.mp.dps = 18
for frac in [mp.mpf('0.5'), mp.mpf('0.9')]:
    v = val_level(frac)
    print("c = %s p(b): val = %s  margin = %s" % (mp.nstr(frac, 3), mp.nstr(v, 15), mp.nstr(v - target, 6)))
