"""Remark 4.6 check (d = 2, m = 1, 0 < s < 1): s-homogeneous density |y|^{s-1} on the line R x {0} in R^2.

c_1(s): inward in-line field at x = 1 (pairing the masses at +-t, which makes the integral absolutely convergent);
c'_1(s): normal field at (0,1). Compares c_1(s) with pi*cot(pi*s/2) and c'_1/c_1 with
Gamma(s/2) tan(pi s/2)/(sqrt(pi) Gamma((s+1)/2)) = Gamma((1-s)/2)/(sqrt(pi) Gamma(1-s/2)).
"""
import mpmath as mp

mp.mp.dps = 30


def c1_numeric(s):
    p = 1 / (1 - s)
    # t = 1 -+ w^p removes the |t-1|^{-s} singularity: |t-1|^{-s} dt = p dw
    near = (mp.quad(lambda w: p * (1 - w ** p) ** (s - 1), [0, mp.mpf(0.5) ** (1 - s)])
            - mp.quad(lambda w: p * (1 + w ** p) ** (s - 1), [0, 1]))
    rest = (mp.quad(lambda t: t ** (s - 1) * (t + 1) ** (-s), [0, 1, 2])
            + mp.quad(lambda t: t ** (s - 1) * (1 - t) ** (-s), [0, 0.5])
            + mp.quad(lambda t: t ** (s - 1) * ((t + 1) ** (-s) - (t - 1) ** (-s)), [2, 10, mp.inf]))
    return near + rest


def c1prime_numeric(s):
    return 2 * mp.quad(lambda y: y ** (s - 1) * (y * y + 1) ** (-(s + 1) / 2), [0, 1, mp.inf])


for s in (0.25, 0.5, 0.75, 0.9, 0.99):
    s = mp.mpf(s)
    c1 = c1_numeric(s)
    c1p = c1prime_numeric(s)
    c1_closed = mp.pi * mp.cot(mp.pi * s / 2)
    rho_closed = mp.gamma((1 - s) / 2) / (mp.sqrt(mp.pi) * mp.gamma(1 - s / 2))
    print("s=%.2f  c1=%s  pi*cot=%s  c1'=%s  B=%s  ratio=%s  rho_closed=%s" % (
        s, mp.nstr(c1, 12), mp.nstr(c1_closed, 12), mp.nstr(c1p, 12), mp.nstr(mp.beta(s / 2, 0.5), 12),
        mp.nstr(c1p / c1, 12), mp.nstr(rho_closed, 12)))
