"""Exact check (evidence only) of the one-sided tail formula (Lemma 4 of blind_reconstruction_B.md):
for V(t) = sum_{s>=0} v_s e(s t) and d > 0,
    int_{-1/2}^{1/2} V(t) e(d t) dt = (sin(pi d)/pi) * int_0^inf e^{-d u} V(-e^{-u}) du,
where V(z) = sum v_s z^s.  Both sides are computed with mpmath quadrature at 30 digits.
"""
import mpmath as mp
import random

mp.mp.dps = 30
random.seed(7)
v = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) / (1 + s) for s in range(25)]


def V_t(t):
    return sum(c * mp.expjpi(2 * s * t) for s, c in enumerate(v))


def V_z(z):
    return sum(c * z ** s for s, c in enumerate(v))


for d in [mp.mpf("0.3"), mp.mpf("1.37"), mp.mpf("7.5"), mp.mpf("40.25")]:
    lhs = mp.quad(lambda t: V_t(t) * mp.expjpi(2 * d * t), mp.linspace(-0.5, 0.5, 41))
    rhs = mp.sin(mp.pi * d) / mp.pi * mp.quad(lambda u: mp.exp(-d * u) * V_z(-mp.exp(-u)), [0, 1 / d, 10 / d, mp.inf])
    print(f"d={mp.nstr(d, 5):>6}  lhs={mp.nstr(lhs, 15)}  rhs={mp.nstr(rhs, 15)}  diff={mp.nstr(abs(lhs - rhs), 3)}")
