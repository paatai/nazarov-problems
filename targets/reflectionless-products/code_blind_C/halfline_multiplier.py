"""Half-line Mellin multiplier M(z) = Gamma(1-b)[R(z) - R(b-z)], R(z) = Gamma(z)/Gamma(z+1-b).

M(z) is the Mellin transform  int_0^oo k(1-v) v^{z-1} dv  (0 < Re z < b), continued to the strip
b < Re z < 1+b.  Checks:
 (1) M(z) against the Mellin integral for 0<Re z<b and against the renormalized integral for b<Re z<1+b;
 (2) the closed form of Re M on the line Re z = 1 + b/2;
 (3) the sign of Re M(kappa + i w) on a grid of kappa in (b, 1+b/2], w in [0, 400];
 (4) the partial-fraction (Stieltjes) series of M.
Evidence only.
"""
import mpmath as mp

mp.mp.dps = 30


def M(z, b):
    R = lambda x: mp.gamma(x) * mp.rgamma(x + 1 - b)
    return mp.gamma(1 - b) * (R(z) - R(b - z))


def M_integral(z, b):
    """Renormalized Mellin integral, valid for 0<Re z<b (plain) and b<Re z<1+b (renormalized)."""
    if mp.re(z) < b:
        f = lambda v: (1 - v) ** (-b) * v ** (z - 1)
        g = lambda v: -(v - 1) ** (-b) * v ** (z - 1)
        return mp.quad(f, [0, 0.5, 1]) + mp.quad(g, [1, 2, mp.inf])
    # b < Re z < 1+b: int_0^1 u^{z-1}(1-u)^{-b} du - [int_0^1 u^{b-z-1}((1-u)^{-b}-1) du + 1/(b-z)]
    f = lambda u: u ** (z - 1) * (1 - u) ** (-b)
    g = lambda u: u ** (b - z - 1) * ((1 - u) ** (-b) - 1)
    return mp.quad(f, [0, 0.5, 1]) - (mp.quad(g, [0, 0.5, 1]) + 1 / (b - z))


def ReM_closed_critical(w, b):
    """Claimed closed form of Re M(1+b/2+iw)."""
    cb = 2 * mp.gamma(1 - b) * mp.cos(mp.pi * b / 2) / mp.pi
    D = (b / 2 - 1 - 1j * w) * (b / 2 - 1j * w)
    return cb * (1 - b) * w * mp.sinh(mp.pi * w) * abs(mp.gamma(1 + b / 2 + 1j * w)) ** 2 / abs(D) ** 2


def M_series(z, b, N=200000):
    """sum_n c_n [1/(z+n) - 1/(b-z+n)], c_n = (b)_n/n!, with tail estimate."""
    s = mp.mpf(0)
    c = mp.mpf(1)
    for n in range(N):
        s += c * (1 / (z + n) - 1 / (b - z + n))
        c *= (b + n) / (n + 1)
    return s


if __name__ == "__main__":
    out = []
    for b in [mp.mpf("0.2"), mp.mpf("0.5"), mp.mpf("0.8")]:
        out.append(f"beta={b}")
        for z in [b / 3 + 0.7j, b / 2 + 0.1 + 2.3j, b + 0.2 + 1.1j, 1 + b / 2 + 0.5j, 1 + b - 0.05 + 3j]:
            e = abs(M(z, b) - M_integral(z, b))
            out.append(f"  (1) z={mp.nstr(z, 6)}: |M - integral| = {mp.nstr(e, 3)}")
        for w in [0.01, 0.3, 1.0, 4.0, 15.0]:
            e = abs(mp.re(M(1 + b / 2 + 1j * w, b)) - ReM_closed_critical(w, b))
            out.append(f"  (2) w={w}: |Re M(1+b/2+iw) - closed form| = {mp.nstr(e, 3)},  Re M = {mp.nstr(mp.re(M(1 + b / 2 + 1j * w, b)), 8)}")
        e = abs(M(b + 0.3 + 0.4j, b) - M_series(b + 0.3 + 0.4j, b, 20000))
        out.append(f"  (4) |M - series(20000 terms)| = {mp.nstr(e, 3)} (tail ~ N^(b-1))")
        # (3) sign scan
        mp.mp.dps = 20
        worst = None
        nk, nw = 60, 800
        for i in range(1, nk + 1):
            kap = b + (1 - b / 2) * mp.mpf(i) / nk
            for j in range(nw + 1):
                w = mp.mpf(400) * (mp.mpf(j) / nw) ** 2
                if i == nk and j == 0:
                    continue
                v = mp.re(M(kap + 1j * w, b))
                if worst is None or v < worst[0]:
                    worst = (v, kap, w)
        mp.mp.dps = 30
        out.append(f"  (3) min Re M(kappa+iw) over grid kappa in (b,1+b/2], w in [0,400] (excl. kappa=1+b/2,w=0): "
                   f"{mp.nstr(worst[0], 6)} at kappa={mp.nstr(worst[1], 6)}, w={mp.nstr(worst[2], 6)}")
        # beyond 1+b/2 Re M at w=0 is negative:
        out.append(f"      M(1+b/2+0.05) = {mp.nstr(M(1 + b / 2 + 0.05, b), 8)} (negative expected)")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", "_out.txt"), "w") as fh:
        fh.write(txt + "\n")
