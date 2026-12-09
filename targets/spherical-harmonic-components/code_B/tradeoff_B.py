"""Band/cap trade-off of the paper's remark rem:tradeoff, redone for mu' = 1/26 (and 1/28 as a check); heuristic, as there.
Keep only band rows with sin(theta) >= s, so the cap is {S(theta) > log(1/s)};
   net(s) = c_0(mu; theta_1(s)) - (1/pi) int_{pi/6}^{arcsin s} sqrt(1 - 1/(4 sin^2 theta)) dtheta.
Run:  timeout 900 nice -n 10 python3 tradeoff_B.py > tradeoff_B.txt
"""
import mpmath as mp

mp.mp.dps = 30


def S(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu)) + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu))


def theta1(s):
    return mp.re(mp.findroot(lambda t: S(t) - mp.log(1 / s), mp.mpf("0.097")))


def loss(s):
    if s <= mp.mpf(1) / 2:
        return mp.mpf(0)
    return mp.quad(lambda t: mp.sqrt(max(1 - 1 / (4 * mp.sin(t) ** 2), 0)), [mp.pi / 6, mp.asin(s)]) / mp.pi


for L in (13, 14):
    mu = mp.mpf(1) / (2 * L)
    f = lambda x: mp.re(2 * mu / mp.pi * G(mu, theta1(mp.mpf(1) / 2 + x)) - loss(mp.mpf(1) / 2 + x))
    base = f(mp.mpf(0))
    xs = max((mp.mpf(k) * mp.mpf("1e-6") for k in range(80, 181)), key=f)
    print("L = %d: c_0 = %s; optimum s - 1/2 = %s, net gain over s = 1/2: %s" % (
        L, mp.nstr(base, 15), mp.nstr(xs, 4), mp.nstr(f(xs) - base, 5)))
