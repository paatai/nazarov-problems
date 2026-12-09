"""Dense scan: is Re h(kappa + i theta) < 0 for all theta when beta < kappa < 1 + beta/2 ?  (numerical evidence)

h(z) = C Gamma(z) Gamma(beta - z) sin(pi (z - beta/2)), C = 2 cos(pi b/2) Gamma(1-b)/pi.
Equivalent normalized form: h = -C pi G(w) G(1-w)/(w - b/2), w = z - b/2, G(x) = Gamma(x + b/2)/Gamma(x).
Asymptotics: Re h = -C pi (1-b)(kappa - b/2) theta^{b-2} (1 + O(1/theta)).
Reports max over the grid of Re h / |h| (should be < 0) and the ratio to the asymptotic at theta = 1e4.
"""
import mpmath as mp

mp.mp.dps = 20


def h(z, b):
    C = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) / mp.pi
    return C * mp.gamma(z) * mp.gamma(b - z) * mp.sin(mp.pi * (z - b / 2))


def h_alt(z, b):
    C = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) / mp.pi
    w = z - b / 2
    G = lambda x: mp.gamma(x + b / 2) / mp.gamma(x)
    return -C * mp.pi * G(w) * G(1 - w) / (w - b / 2)


thetas = [mp.mpf(0)] + [mp.mpf(10) ** (mp.mpf(e) / 20) for e in range(-60, 81)]  # 1e-3 .. 1e4
worst_overall = -mp.inf
for bi in range(1, 20):
    b = mp.mpf(bi) / 20
    worst = -mp.inf
    for ki in range(1, 40):
        kap = b + (1 - b / 2) * mp.mpf(ki) / 40  # strictly inside (b, 1 + b/2)
        for th in thetas:
            v = h(kap + 1j * th, b)
            r = mp.re(v) / abs(v)
            if r > worst:
                worst, arg = r, (kap, th)
    th = mp.mpf(10) ** 4
    kap = b + (1 - b / 2) / 2
    C = 2 * mp.cos(mp.pi * b / 2) * mp.gamma(1 - b) / mp.pi
    asym = -C * mp.pi * (1 - b) * (kap - b / 2) * th ** (b - 2)
    chk = abs(h(kap + 1j * th, b) - h_alt(kap + 1j * th, b)) / abs(h(kap + 1j * th, b))
    print(f"beta={mp.nstr(b,3)}: max Re h/|h| over grid = {mp.nstr(worst, 6)} at (kappa,theta)=({mp.nstr(arg[0],4)},{mp.nstr(arg[1],4)});"
          f"  Re h/asymptotic at theta=1e4: {mp.nstr(mp.re(h(kap + 1j*th, b))/asym, 8)};  alt-form rel.diff {mp.nstr(chk,2)}")
    worst_overall = max(worst_overall, worst)
print("overall max Re h/|h| =", mp.nstr(worst_overall, 6))
