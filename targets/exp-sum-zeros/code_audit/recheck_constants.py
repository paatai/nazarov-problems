"""Independent re-evaluation (mpmath, exact piecewise breakpoints) of the constants used in A4, A6, A6', A6u, A6s, A7 of
constructor_A.md.  Written from the formulas in the text, not from code_A/."""
import mpmath as mp

mp.mp.dps = 30


def tail_pieces(s, kappa=12):
    """T(t) = min{1, v/t^2, exp(-(t-m1)_+^2/(4 kappa s^2))}, v = (4/3)s^2, m1 = sqrt(v).  Return breakpoints."""
    v = mp.mpf(4) / 3 * s * s
    m1 = mp.sqrt(v)
    g = lambda t: mp.e ** (-(max(t - m1, 0)) ** 2 / (4 * kappa * s * s))
    cheb = lambda t: v / t ** 2 if t > 0 else mp.inf
    T = lambda t: min(1, cheb(t), g(t))
    # crossing of v/t^2 and gaussian beyond m1
    f = lambda t: mp.log(v) - 2 * mp.log(t) + (t - m1) ** 2 / (4 * kappa * s * s)
    # f decreases then increases; find crossings on (m1, inf)
    pts = [mp.mpf(0), m1]
    grid = [m1 * (1 + mp.mpf(k) / 50) for k in range(1, 50)] + [m1 + k * s for k in range(1, 400)]
    for a, b in zip(grid[:-1], grid[1:]):
        if f(a) * f(b) < 0:
            pts.append(mp.findroot(f, (a, b), solver='bisect'))
    up = m1 + 80 * s * mp.sqrt(kappa)
    pts = sorted(set(pts + [up]))
    return T, pts, v


def beta_B2(s, kappa=12):
    s = mp.mpf(s)
    T, pts, v = tail_pieces(s, kappa)
    I3 = mp.quad(lambda t: (mp.e ** t - 1 - t) * T(t), pts)
    I2 = mp.quad(lambda t: mp.e ** t * T(t), pts)
    return 1 - v / 2 - I3, 1 + I2


def B_dirichlet(c, n):
    c = mp.mpf(c)
    return 2 * mp.sqrt(2) * c ** 2 * mp.sqrt(3 + mp.mpf(24) / n) * mp.e ** (8 * c ** 2)


def saddle_margin(c, n):
    c = mp.mpf(c); eps = 3 * c
    v_lo = 1 - (2 * eps + eps ** 2) / (1 - eps) ** 2
    v_hi = 1 / (1 - eps) ** 2
    x0 = 12 * c / (1 - eps)
    n2beta = 1 / (3 * (1 - x0) * (1 - eps) ** 3)
    ok = (12 * c <= v_lo / (4 * n2beta)) and x0 < 1 and v_lo > 0
    err1 = 8 * n2beta / (mp.pi * v_lo ** 2)
    gt = mp.e ** (-(12 * c) ** 2 * n * v_lo / 2) / (12 * mp.pi * c * v_lo)
    lt = (8 * (1 + eps) ** 2 / (24 * c) * mp.e ** (-(12 * c) ** 2 * n / (8 * (1 + eps) ** 2))
          + mp.mpf(2) ** (-(n - 2) / mp.mpf(2)) * (mp.pi / mp.sqrt(2)) * (1 + eps) * n) / mp.pi
    main = mp.sqrt(n / (2 * mp.pi * v_hi))
    return ok, main, err1, gt, lt, main - err1 - gt - lt


if __name__ == "__main__":
    print("A4: K=25 ratio, C:", mp.log(2 * mp.e * 26) / mp.log(mp.mpf(626) / 50), 26 / mp.log(mp.mpf(626) / 50))
    print("A4: Nazarov R=6r: 1/log(37/12)*log(14e), 7/log(37/12):", mp.log(14 * mp.e) / mp.log(mp.mpf(37) / 12),
          7 / mp.log(mp.mpf(37) / 12))
    for s in (0.05, 0.1, 0.25, 0.26, 0.265, 0.267, 0.268):
        b, B2 = beta_B2(s)
        print("A6/A7: s=%.3f beta=%s  B2=%s  log(B2/beta)=%s" % (s, mp.nstr(b, 6), mp.nstr(B2, 6),
                                                               mp.nstr(mp.log(B2 / b), 6) if b > 0 else '-'))
    for n in (64, 65, 100, 10 ** 6):
        print("A6'(iii)/A6u: n=%d B(0.29)=%s B(0.2)=%s" % (n, mp.nstr(B_dirichlet(0.29, n), 6),
                                                        mp.nstr(B_dirichlet(0.2, n), 6)))
    b2 = B_dirichlet(0.2, 64)
    print("A6u(b) constant c=0.2:", mp.log((1 + mp.mpf(0.2) + b2) / (1 - b2)))
    for n in (116, 117, 120, 140, 200, 1000):
        ok, main, e1, gt, lt, m = saddle_margin(mp.mpf(1) / 40, n)
        print("A6s c=1/40 n=%d ok=%s main=%s err1=%s gauss=%s ltail=%s margin=%s" %
              (n, ok, mp.nstr(main, 6), mp.nstr(e1, 6), mp.nstr(gt, 4), mp.nstr(lt, 6), mp.nstr(m, 6)))
    for c, n in ((mp.mpf(1) / 50, 140), (mp.mpf(1) / 50, 137), (mp.mpf(1) / 100, 371)):
        print("A6s c=%s n=%d margin=%s" % (mp.nstr(c, 4), n, mp.nstr(saddle_margin(c, n)[-1], 6)))
    print("A7 delta = 1/(2e + 0.28/0.26) =", 1 / (2 * mp.e + mp.mpf(0.28) / mp.mpf(0.26)))
