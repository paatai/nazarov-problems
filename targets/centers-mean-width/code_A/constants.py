"""Constants D_n (MTY/MRTY), gamma_d = mean width of a unit segment, and M_d = D_d / gamma_d.

D_n = max over affine l >= 0 on [0,1] of I2/I1 - I1/I0, I_j = int_0^1 t^j l(t)^(n-2) dt.
We parametrize l(t) = (1-t) + b t, b in [0, inf], and also allow l(t) = t (b = inf).
"""
import mpmath as mp

mp.mp.dps = 30


def ratio(n, b):
    # b = inf  <->  l(t) = t
    if b == mp.inf:
        f = lambda t: t
    else:
        f = lambda t: (1 - t) + b * t
    I = [mp.quad(lambda t: t**j * f(t) ** (n - 2), [0, 1]) for j in range(3)]
    return I[2] / I[1] - I[1] / I[0]


def D(n):
    if n == 2:
        return mp.mpf(1) / 6
    # maximize over s in [0,1] with b = s/(1-s)
    g = lambda s: ratio(n, s / (1 - s)) if s < 1 else ratio(n, mp.inf)
    # coarse grid then golden-section refinement
    grid = [mp.mpf(k) / 400 for k in range(0, 401)]
    vals = [g(s) for s in grid]
    k = max(range(len(vals)), key=lambda i: vals[i])
    lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, 400)]
    phi = (mp.sqrt(5) - 1) / 2
    a, bb = lo, hi
    c, d = bb - phi * (bb - a), a + phi * (bb - a)
    for _ in range(120):
        if g(c) > g(d):
            bb = d
        else:
            a = c
        c, d = bb - phi * (bb - a), a + phi * (bb - a)
    s = (a + bb) / 2
    return g(s), s


def D_inf():
    # weight e^{lam t}: D_inf = max_lam m2/m1 - m1/m0
    def r(lam):
        m = [mp.quad(lambda t: t**j * mp.e ** (lam * t), [0, 1]) for j in range(3)]
        return m[2] / m[1] - m[1] / m[0]
    grid = [mp.mpf(k) / 10 for k in range(-200, 201) if k != 0]
    k = max(range(len(grid)), key=lambda i: r(grid[i]))
    a, b = grid[k] - mp.mpf(1) / 10, grid[k] + mp.mpf(1) / 10
    phi = (mp.sqrt(5) - 1) / 2
    for _ in range(150):
        c, d = b - phi * (b - a), a + phi * (b - a)
        if r(c) > r(d):
            b = d
        else:
            a = c
    lam = (a + b) / 2
    return r(lam), lam


def gamma(d):
    return mp.gamma(mp.mpf(d) / 2) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(d + 1) / 2))


if __name__ == "__main__":
    print("D_3 closed form 1 - sqrt(2/3) =", 1 - mp.sqrt(mp.mpf(2) / 3))
    for n in [2, 3, 4, 5, 6, 10, 20, 50, 100]:
        if n == 2:
            Dn, s = D(2), None
        else:
            Dn, s = D(n)
        g = gamma(n)
        print(f"n={n:4d}  D_n={mp.nstr(Dn, 15):>18}  gamma_n={mp.nstr(g, 12):>15}  M_n=D_n/gamma_n={mp.nstr(Dn / g, 15):>18}"
              f"  M_n/sqrt(n)={mp.nstr(Dn / g / mp.sqrt(n), 10)}")
    Di, lam = D_inf()
    print("D_inf =", mp.nstr(Di, 15), " at lambda =", mp.nstr(lam, 12))
    print("D_inf*sqrt(pi/2) =", mp.nstr(Di * mp.sqrt(mp.pi / 2), 12))
    print("M_3 closed form 2 - (2/3)sqrt(6) =", mp.nstr(2 - mp.mpf(2) / 3 * mp.sqrt(6), 20))
    print("M_2 = pi/12 =", mp.nstr(mp.pi / 12, 20))
