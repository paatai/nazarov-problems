"""Paper audit 1: re-run of the Section 9.3(ii) scan at the two endpoint levels c = 0 and c = p(b) (360 configurations),
and the nine-level best value at the configuration with the reported smallest relative margin. Evidence only.
"""
import itertools
import mpmath as mp

mp.mp.dps = 20


def setup(eps, a, b, d, h):
    eps, a, b, d, h = map(mp.mpf, (eps, a, b, d, h))
    lo = mp.mpf(-1000)
    IL = lambda x1, x2: (1 / (1 - eps * x2) - 1 / (1 - eps * x1)) / eps
    IR = lambda x1, x2: (1 / (1 + a * x1) - 1 / (1 + a * x2)) / a
    Zmu = IL(lo, 0) + IR(0, h)
    G = IR(b, h) / Zmu
    target = 1 / (d / G + 1 - d)
    return eps, a, b, d, h, lo, IL, IR, Zmu, G, target


def val_c0(cfg):
    eps, a, b, d, h, lo, IL, IR, Zmu, G, target = setup(*cfg)
    Zs = lambda s: mp.exp(-s) * (-mp.expm1(eps * lo * s)) / (eps * s) + mp.exp(-s) * (-mp.expm1(-a * h * s)) / (a * s)
    Rs = lambda s: (mp.exp(-s * (1 + a * b)) - mp.exp(-s * (1 + a * h))) / (a * s)
    v = mp.quad(lambda s: s * Rs(s) ** d * Zs(s) ** (1 - d), [0, mp.mpf('0.001'), mp.mpf('0.01'), mp.mpf('0.1'), 1, 10, 100, mp.inf]) / Zmu
    return v, target, G


def val_top(cfg):
    eps, a, b, d, h, lo, IL, IR, Zmu, G, target = setup(*cfg)
    Vb = 1 + a * b
    xl = -(Vb - 1) / eps
    cap = (IL(xl, 0) + IR(0, b)) / Zmu - (b - xl) * Vb ** -2 / Zmu
    return 1 - d * (1 - G) - (1 - d) * cap, target, G


def val_level(cfg, frac):
    eps, a, b, d, h, lo, IL, IR, Zmu, G, target = setup(*cfg)
    Vb = 1 + a * b
    pb = Vb ** -2 / Zmu
    c = frac * pb
    vstar = 1 / mp.sqrt(c * Zmu)

    def psi(v):
        q = v ** -2 / Zmu - c
        return 1 / mp.sqrt(q) if q > 0 else mp.inf    # quadrature nodes may round onto or past the end of K_c
    vL, vR = min(vstar, 1 - eps * lo), min(vstar, 1 + a * h)
    xL, xR = (1 - vL) / eps, (vR - 1) / a
    lam_inc = IL(lo, xL) / Zmu + c * (b - xL)
    lam_0 = c * (min(xR, h) - b) + (IR(xR, h) / Zmu if xR < h else 0)
    f = lambda s: (lambda v: mp.exp(-s * psi(v)))
    Zc = lambda s: mp.quad(f(s), [1, vL]) / eps + mp.quad(f(s), [1, vR]) / a
    Zrc = lambda s: mp.quad(f(s), [Vb, vR]) / a
    mix = mp.quad(lambda s: s * Zrc(s) ** d * Zc(s) ** (1 - d), [0, 1, 10, 100, mp.inf])
    return (1 - d) * lam_inc + lam_0 + mix, target, G


if __name__ == "__main__":
    import sys

    ONLY_BEST = len(sys.argv) > 1 and sys.argv[1] == 'best'
    grid = [] if ONLY_BEST else list(itertools.product([1, 3], ['0.003', '0.01', '0.03', '0.1', '0.3'], ['0.003', '0.01', '0.03', '0.1', '0.3', '1'],
                                  ['0.01', '0.05', '0.2'], [10, 1000]))
    assert ONLY_BEST or len(grid) == 360
    f0 = ft = both = 0
    worst0 = worstt = None
    for cfg in grid:
        v0, t, G = val_c0(cfg)
        vt, _, _ = val_top(cfg)
        m0, mt = v0 - t, vt - t
        f0 += m0 < 0
        ft += mt < 0
        if m0 < 0 and mt < 0:
            both += 1
            print("both fail:", cfg, mp.nstr(m0, 4), mp.nstr(mt, 4))
    print("c = 0 fails in", f0, "; c = p(b) fails in", ft, "; both in", both)

    cfg = (3, '0.003', '0.003', '0.2', 1000)
    best = None
    for k in range(9):
        frac = mp.mpf(k) / 8
        if k == 0:
            v, t, G = val_c0(cfg)
        elif k == 8:
            v, t, G = val_top(cfg)
        else:
            v, t, G = val_level(cfg, frac)
        rel = (v - t) / (1 - t)
        print("cfg", cfg, "c = %d/8 p(b): margin %s  relative %s" % (k, mp.nstr(v - t, 5), mp.nstr(rel, 5)))
        best = rel if best is None else max(best, rel)
    print("best relative margin at", cfg, "=", mp.nstr(100 * best, 4), "%")
