"""Sanity check (numerical, not used in proofs): drift of U_{g_*} at points of the strip, L = 1e12,
computed by direct quadrature of g_*^flat and g_*^sharp over the local window |s - s0| <= 40 (other arms are
negligible, < 1e-12 relative, by the far-field lemma). High precision (mpmath) avoids cancellation in the phases.
Usage: nice -n 10 python3 drift_check.py > drift_check.txt
"""
import mpmath as mp

mp.mp.dps = 40
pi = mp.pi
L = mp.mpf(10) ** 12
g = 2 * mp.sqrt(mp.log(L)); b = g / (2 * pi)
rin = L ** mp.mpf('0.25'); rout = mp.sqrt(g * L / pi); v = 1 / mp.sqrt(g * L)
thin, thout = rin / b, rout / b
F = lambda u: b / 2 * (u * mp.sqrt(1 + u * u) + mp.asinh(u))
P = lambda th: b * th * mp.e ** (1j * th)
dP = lambda th: b * mp.e ** (1j * th) * (1 + 1j * th)


def drift(th0, y, W=40):
    p0 = P(th0)
    t0 = -dP(th0) / abs(dP(th0))        # s increases when theta decreases
    n0 = 1j * t0
    z = p0 + y * n0
    s0 = F(thout) - F(th0)
    dth = W / (b * mp.sqrt(1 + th0 ** 2))

    def common(th):
        p = P(th)
        ds = s0 - (F(thout) - F(th))       # = -(s - s0)
        dpsi = b * b / 3 * (th ** 3 - th0 ** 3)   # psi(s)-psi(s0) = (b^2/3)(theta^3 - theta0^3)
        kflat = mp.e ** (-abs(z - p) ** 2 / 2 + 1j * mp.im(z * mp.conj(p - p0)))   # phase relative to s0
        return mp.e ** (v * ds) * mp.e ** (1j * dpsi) * kflat * b * mp.sqrt(1 + th * th), p
    Ff = mp.quad(lambda th: common(th)[0], mp.linspace(th0 - dth, th0 + dth, 9))
    Fs = mp.quad(lambda th: (lambda c: c[0] * (mp.conj(c[1]) - mp.conj(z)))(common(th)), mp.linspace(th0 - dth, th0 + dth, 9))
    q = Fs / Ff                     # = conj(grad U)
    grad = mp.conj(q)
    tang = mp.re(-grad * mp.conj(t0))
    norm = mp.re(-grad * mp.conj(n0))
    R0 = 1 / ((2 + th0 ** 2) / (b * (1 + th0 ** 2) ** mp.mpf(1.5)))
    return s0, abs(Ff), tang / v, norm, y * (2 * R0 + y) / (R0 + y)


if __name__ == '__main__':
    pts = {'inner (s0 ~ L_arm-50)': thin + 50 / (b * mp.sqrt(1 + thin ** 2)),
           'r0 = 1e4': mp.mpf(10) ** 4 / b,
           'r0 = 1e5': mp.mpf(10) ** 5 / b,
           'outer (s0 ~ 50)': thout - 50 / (b * mp.sqrt(1 + thout ** 2))}
    print('L = 1e12, v = %s' % mp.nstr(v, 8))
    print('columns: s0, |g^flat| e^{v s0}, <-grad U,t>/v, <-grad U,n>, y(2R0+y)/(R0+y), sqrt(2pi)e^{-y^2}')
    for name, th0 in pts.items():
        for y in (-0.5, 0, 0.5):
            s0, Ff, tv, nn, pred = drift(th0, mp.mpf(y))
            print('%-24s y=%5.2f  s0=%.6e  |F|=%.6f  tang/v=%.6f  norm=%.6f  pred=%.6f  ref=%.6f' % (
                name, y, float(s0), float(Ff), float(tv), float(nn), float(pred), float(mp.sqrt(2 * pi) * mp.e ** (-y * y))))
