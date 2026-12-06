"""Numerical check of the period-2 counterexample (evidence only).

Phi(t) = (1+e^{2it})^{-1/2} (principal branch),
f = Phi + e^{-it} conj(Phi),      claimed spec f in {0,2,4,...} u {-1,-3,...}
g = e^{it} Phi + e^{-2it} conj(Phi), claimed spec g in {1,3,5,...} u {-2,-4,...}
f*conj(g) = 1 + sgn(cos t), mean 1.
"""
import mpmath as mp

mp.mp.dps = 30
I = mp.mpc(0, 1)


def Phi(t):
    return (1 + mp.e ** (2 * I * t)) ** mp.mpf(-0.5)


def f(t):
    p = Phi(t)
    return p + mp.e ** (-I * t) * mp.conj(p)


def g(t):
    p = Phi(t)
    return mp.e ** (I * t) * p + mp.e ** (-2 * I * t) * mp.conj(p)


def f_piece(t):
    # closed form on [-pi/2, 3pi/2)
    if -mp.pi / 2 < t < mp.pi / 2:
        return mp.sqrt(2) * mp.cos(t) ** mp.mpf(-0.5) * mp.e ** (-I * t / 2)
    return mp.mpf(0)


def g_piece(t):
    if -mp.pi / 2 < t < mp.pi / 2:
        return mp.sqrt(2) * mp.cos(t) ** mp.mpf(0.5) * mp.e ** (-I * t / 2)
    return -mp.sqrt(2) * mp.sin(t) * abs(mp.cos(t)) ** mp.mpf(-0.5) * mp.e ** (-I * t / 2)


def coeff(h, n):
    pts = [-mp.pi / 2, mp.pi / 2, 3 * mp.pi / 2]
    val = mp.quad(lambda t: h(t) * mp.e ** (-I * n * t), pts)
    return val / (2 * mp.pi)


if __name__ == "__main__":
    # pointwise agreement of the two descriptions
    import random
    random.seed(1)
    md = 0
    for _ in range(200):
        t = mp.mpf(random.uniform(-1.5707, 4.7123))
        md = max(md, abs(f(t) - f_piece(t)), abs(g(t) - g_piece(t)))
    print("max |definition - closed form| over 200 random points:", mp.nstr(md, 5))
    # product
    mean = mp.quad(lambda t: f(t) * mp.conj(g(t)), [-mp.pi / 2, mp.pi / 2, 3 * mp.pi / 2]) / (2 * mp.pi)
    print("mean of f*conj(g):", mp.nstr(mean, 20))
    A = set(range(0, 60, 2)) | set(range(-1, -60, -2))
    print(" n   |fhat(n)|            |ghat(n)|            n in A?")
    for n in range(-12, 13):
        fn = coeff(f, n)
        gn = coeff(g, n)
        print(f"{n:3d}  {mp.nstr(abs(fn), 8):>20} {mp.nstr(abs(gn), 8):>20}   {n in A}")
    # closed form for fhat: sqrt(pi)/(Gamma((1-n)/2) Gamma(1+n/2))
    print("closed form check for fhat:")
    for n in range(-6, 7):
        cf = mp.sqrt(mp.pi) * mp.rgamma(mp.mpf(1 - n) / 2) * mp.rgamma(1 + mp.mpf(n) / 2)
        print(n, mp.nstr(cf, 12), mp.nstr(coeff(f, n), 12))
