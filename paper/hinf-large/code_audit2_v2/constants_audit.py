"""Independent recomputation of the constants of Section 9 (paper audit 2, version 2).

Single-threaded, mpmath at 30 digits. Evidence only.
  m_a   = int_0^inf (1+t^2)^(-a) dt
  p_a(x)= int_0^x (1+t^2)^(-a) dt = x * 2F1(1/2, a; 3/2; -x^2)
  q_a(1)= int_0^1 (1-t)(1+t^2)^(-a) dt
  sigma_a = a 2^a /(2 q_a(1)) + int_1^inf Psi_a''(x) * 2 m_a^2 /(p_a(x)^2 x) dx
  Psi_a''(x) = 2a(1+x^2)^(a-2)(1+(2a-1)x^2)
  C(a) = 2 m_a sqrt(2 sigma_a)   (constant of Theorem 1.8(b)); C(a)/2 for Theorem 1.8(a)
"""
import mpmath as mp

mp.mp.dps = 30


def m(a):
    return mp.sqrt(mp.pi) * mp.gamma(a - mp.mpf(1) / 2) / (2 * mp.gamma(a))


def p(a, x):
    return x * mp.hyp2f1(mp.mpf(1) / 2, a, mp.mpf(3) / 2, -x * x)


def q1(a):
    return mp.quad(lambda t: (1 - t) * (1 + t * t) ** (-a), [0, 1])


def Psi2(a, x):
    return 2 * a * (1 + x * x) ** (a - 2) * (1 + (2 * a - 1) * x * x)


def sigma(a):
    ma = m(a)
    A = 1 / (2 * q1(a))
    integrand = lambda x: Psi2(a, x) * 2 * ma ** 2 / (p(a, x) ** 2 * x)
    tail = mp.quad(integrand, [1, 2, 4, 8, 16, 64, 256, 1024, 10 ** 4, 10 ** 5, 10 ** 6, mp.inf])
    return a * 2 ** a * A + tail, A, tail


def C(a):
    s, _, _ = sigma(a)
    return 2 * m(a) * mp.sqrt(2 * s)


if __name__ == "__main__":
    a = mp.mpf(3) / 4
    s, A, tail = sigma(a)
    print("alpha = 3/4")
    print("  m        =", mp.nstr(m(a), 15), " (check direct quad:", mp.nstr(mp.quad(lambda t: (1 + t * t) ** (-a), [0, 1, 10, mp.inf]), 15), ")")
    print("  q(1)     =", mp.nstr(q1(a), 15))
    print("  A        =", mp.nstr(A, 15))
    print("  tail int =", mp.nstr(tail, 15))
    print("  sigma    =", mp.nstr(s, 15))
    print("  s=sqrt(2 sigma) =", mp.nstr(mp.sqrt(2 * s), 15))
    print("  2 m sqrt(2 sigma) =", mp.nstr(C(a), 15))
    print("  m sqrt(2 sigma)   =", mp.nstr(C(a) / 2, 15))
    a2 = mp.mpf("0.8407")
    print("alpha = 0.8407: C =", mp.nstr(C(a2), 15), " C/2 =", mp.nstr(C(a2) / 2, 15))
    # coarse scan and golden-section search for the minimum over alpha
    best = None
    for k in range(52, 100, 2):
        aa = mp.mpf(k) / 100
        c = C(aa)
        if best is None or c < best[1]:
            best = (aa, c)
    lo, hi = best[0] - mp.mpf("0.02"), best[0] + mp.mpf("0.02")
    gr = (mp.sqrt(5) - 1) / 2
    x1, x2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
    f1, f2 = C(x1), C(x2)
    for _ in range(40):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - gr * (hi - lo)
            f1 = C(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + gr * (hi - lo)
            f2 = C(x2)
    print("argmin alpha ~", mp.nstr((lo + hi) / 2, 8), " min C ~", mp.nstr(min(f1, f2), 12))
    # pi*sqrt(6) and other closed-form numbers quoted in the paper
    print("pi*sqrt6 =", mp.nstr(mp.pi * mp.sqrt(6), 12), " pi*sqrt6/2 =", mp.nstr(mp.pi * mp.sqrt(6) / 2, 12))
    print("3/(sqrt2 pi) =", mp.nstr(3 / (mp.sqrt(2) * mp.pi), 12), " sqrt2/pi =", mp.nstr(mp.sqrt(2) / mp.pi, 12))
    c1 = mp.pi / 4 - mp.log(2) / 2
    c2 = 1 / (2 * c1)
    print("c2 =", mp.nstr(c2, 12), " (pi/2)(17+2c2) =", mp.nstr(mp.pi / 2 * (17 + 2 * c2), 12), " 7pi/2 =", mp.nstr(7 * mp.pi / 2, 12))
    print("2 e^2 pi^2 =", mp.nstr(2 * mp.e ** 2 * mp.pi ** 2, 12))
    l = mp.mpf(1) / 25
    print("arctan^2(1/(pi l))/(pi^2 l) at l=1/25:", mp.nstr(mp.atan(1 / (mp.pi * l)) ** 2 / (mp.pi ** 2 * l), 12), " pi^2/2 =", mp.nstr(mp.pi ** 2 / 2, 12))
    e = mp.mpf("0.008")
    print("ell at eps=0.008:", mp.nstr(e * mp.log(1 / e), 12))
    print("sqrt(1+1.43^2) =", mp.nstr(mp.sqrt(1 + mp.mpf("1.43") ** 2), 12), " 1/(pi/2-1) =", mp.nstr(1 / (mp.pi / 2 - 1), 12))
    d = 1 / mp.mpf("1.43")
    print("last expression at delta=1/1.43:", mp.nstr(mp.pi / 2 - d - 2 / mp.pi * (1 + d * d / (1 + d * d)), 12))
