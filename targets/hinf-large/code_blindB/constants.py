"""Constants for blind reconstruction B (target hinf-large). Single-threaded, evidence/bookkeeping only.

Route of the reconstruction: Phi_s(z) = s^2 Phi_1(z/s), Phi_1 radial with phi_1' = arctan.
  M_s = s*pi/2 (bound of the gradient),
  Lemma L2:  int v^2 <= 2 M_s^2 ||f||^2,  v = |g| s arctan(|g|/s)  =>  int h_s(|g|^2) <= pi^2/2,
             h_s(y) = y arctan(sqrt(y)/s)^2 (convex), Jensen => ||g||_2^2 <= Y_s := h_s^{-1}(pi^2/2).
  W_s = 1 + 2 Y_s / s^2,   K(s) = M_s W_s = (pi/2)(s + 2 Y_s/s).
With x = sqrt(Y_s)/s:  s = pi/(sqrt2 x arctan x),  K = pi^2 (1+2x^2) / (2 sqrt2 x arctan x).
"""
import mpmath as mp

mp.mp.dps = 30


def Y_of_s(s):
    h = lambda y: y * mp.atan(mp.sqrt(y) / s) ** 2 - mp.pi ** 2 / 2
    return mp.findroot(h, (mp.mpf('0.01'), mp.mpf(400)), solver='bisect')


def K_of_x(x):
    return mp.pi ** 2 * (1 + 2 * x ** 2) / (2 * mp.sqrt(2) * x * mp.atan(x))


def main():
    # optimise over x
    xopt = mp.findroot(lambda x: mp.diff(K_of_x, x), mp.mpf('1.28'))
    sopt = mp.pi / (mp.sqrt(2) * xopt * mp.atan(xopt))
    print('optimal x =', mp.nstr(xopt, 12), ' s =', mp.nstr(sopt, 12), ' K =', mp.nstr(K_of_x(xopt), 12))
    for s in [mp.mpf(1), mp.mpf('1.5'), mp.mpf(2), mp.mpf('2.5'), sopt]:
        Y = Y_of_s(s)
        K = mp.pi / 2 * (s + 2 * Y / s)
        print('s=%s  Y_s=%s  W_s=%s  K=%s  K/2=%s' % (mp.nstr(s, 8), mp.nstr(Y, 10), mp.nstr(1 + 2 * Y / s ** 2, 10),
                                                    mp.nstr(K, 10), mp.nstr(K / 2, 10)))
    # check: second derivative of h_s in y is positive on a grid (analytic proof in the md file)
    s = mp.mpf(2)
    hs = lambda y: y * mp.atan(mp.sqrt(y) / s) ** 2
    mins = min(mp.diff(hs, y, 2) for y in [mp.mpf(10) ** (k / mp.mpf(4)) for k in range(-16, 17)])
    print('min h_2\'\' on log-grid 1e-4..1e4:', mp.nstr(mins, 6))

    # E4 numbers
    print('3*sqrt2/(2pi) =', mp.nstr(3 * mp.sqrt(2) / (2 * mp.pi), 12), ' sqrt2/pi =', mp.nstr(mp.sqrt(2) / mp.pi, 12))
    # min over alpha of m(alpha) = max_{x in [0,1]} |cos a| x + |sin a| (1-x^2)
    def m_alpha(a):
        c, si = abs(mp.cos(a)), abs(mp.sin(a))
        if c >= 2 * si:
            return c
        return si + c ** 2 / (4 * si)
    mm = min(m_alpha(mp.pi * k / 20000) for k in range(0, 20001))
    print('min_alpha m(alpha) =', mp.nstr(mm, 10), ' sqrt3/2 =', mp.nstr(mp.sqrt(3) / 2, 10))
    # check lower bound 1/(sqrt2 sin(pi/2n)) >= 0.675 beta^-2 - 0.451 with n = floor(3/(2 beta^2))
    worst = mp.inf
    for k in range(1, 4001):
        beta = mp.sqrt(3) / 2 * k / 4000
        n = int(mp.floor(3 / (2 * beta ** 2)))
        lhs = 1 / (mp.sqrt(2) * mp.sin(mp.pi / (2 * n)))
        rhs = mp.mpf('0.675') / beta ** 2 - mp.mpf('0.451')
        worst = min(worst, lhs - rhs)
    print('min over beta grid of [1/(sqrt2 sin(pi/2n)) - (0.675 beta^-2 - 0.451)] =', mp.nstr(worst, 8))


if __name__ == '__main__':
    main()
