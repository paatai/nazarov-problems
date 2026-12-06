"""Numerical check of the period-3 counterexample with f*conj(g) == 1 (evidence only).

zeta = e^{3it}, a = (1+zeta)^{-1/3}, b = (1+zeta)^{-2/3} (principal branches)
f = a + e^{-2it} conj(a)                       claimed spec f in 3Z_{>=0} u (1+3Z_{<0})
g = e^{-3it} conj(b) + e^{it} b - e^{-it}|1+zeta|^{-2/3}
                                               claimed spec g in 3Z_{<0} u (1+3Z_{>=0}) u (2+3Z)
"""
import mpmath as mp

mp.mp.dps = 30
I = mp.mpc(0, 1)
third = mp.mpf(1) / 3


def parts(t):
    z = mp.e ** (3 * I * t)
    a = (1 + z) ** (-third)
    b = (1 + z) ** (-2 * third)
    return z, a, b


def f(t):
    z, a, b = parts(t)
    return a + mp.e ** (-2 * I * t) * mp.conj(a)


def g(t):
    z, a, b = parts(t)
    return mp.e ** (-3 * I * t) * mp.conj(b) + mp.e ** (I * t) * b - mp.e ** (-I * t) * abs(1 + z) ** (-2 * third)


def g_alt(t):
    # the form produced by the construction: g2 = e^{2it} G2, G2 = -conj(zeta) a conj(b)/conj(a)
    z, a, b = parts(t)
    return mp.e ** (-3 * I * t) * mp.conj(b) + mp.e ** (I * t) * b - mp.e ** (-I * t) * a * mp.conj(b) / mp.conj(a)


PTS = [-mp.pi / 3, mp.pi / 3, mp.pi, 5 * mp.pi / 3]


def coeff(h, n):
    return mp.quad(lambda t: h(t) * mp.e ** (-I * n * t), PTS) / (2 * mp.pi)


if __name__ == "__main__":
    import random
    random.seed(2)
    m1 = m2 = 0
    for _ in range(300):
        t = mp.mpf(random.uniform(-1.047, 5.236))
        m1 = max(m1, abs(f(t) * mp.conj(g(t)) - 1))
        m2 = max(m2, abs(g(t) - g_alt(t)))
    print("max |f conj(g) - 1| on 300 random points:", mp.nstr(m1, 5))
    print("max |g - g_alt|:", mp.nstr(m2, 5))
    print("int |f| dm =", mp.nstr(mp.quad(lambda t: abs(f(t)), PTS) / (2 * mp.pi), 10),
          "  int |g| dm =", mp.nstr(mp.quad(lambda t: abs(g(t)), PTS) / (2 * mp.pi), 10))
    A = {n for n in range(-60, 61) if (n % 3 == 0 and n >= 0) or (n % 3 == 1 and n < 0)}
    print(" n   |fhat(n)|        |ghat(n)|      n in spec-set of f?")
    for n in range(-10, 11):
        print(f"{n:3d}  {mp.nstr(abs(coeff(f, n)), 8):>16} {mp.nstr(abs(coeff(g, n)), 8):>16}   {n in A}")
