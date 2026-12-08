"""Remark 8.4: the resolver threshold 1/2 is not optimal (corrects an earlier claim).

Heuristic variant (not proved in the paper): keep only band rows with sin(theta) >= s (s >= 1/2),
so the resolver at kept crossings is ~ s^n, and use the cap {S(theta) > log(1/s)}.
Net gain in units of n^2 (both hemispheres, mu = 1/28):
   net(s) = c_0(mu; theta_1(s)) - (1/pi) int_{pi/6}^{arcsin s} sqrt(1 - 1/(4 sin^2 theta)) dtheta,
where S(theta_1(s)) = log(1/s).  Closed forms for S and G from constants.py.
Run:  nice -n 10 python3 tradeoff.py > tradeoff.txt
"""
import mpmath as mp

mp.mp.dps = 30
MU = mp.mpf(1) / 28


def S(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


def G(mu, t):
    s, c = mp.sin(t), mp.cos(t)
    return (mp.pi / 2 * (1 - mu) - mp.asin(c / mp.sqrt(1 - mu * mu))
            + mu * mp.atan(mu * c / mp.sqrt(s * s - mu * mu)))


def theta1(s):
    return mp.re(mp.findroot(lambda t: S(t) - mp.log(1 / s), mp.mpf("0.097")))


def c0(s):
    return 2 * MU / mp.pi * G(MU, theta1(s))


def loss(s):
    if s <= mp.mpf(1) / 2:
        return mp.mpf(0)
    return mp.quad(lambda t: mp.sqrt(max(1 - 1 / (4 * mp.sin(t) ** 2), 0)), [mp.pi / 6, mp.asin(s)]) / mp.pi


base = c0(mp.mpf(1) / 2)
print("s = 1/2: c_0 =", mp.nstr(base, 15))
for d in ["1e-5", "5e-5", "1e-4", "1.2e-4", "1.3e-4", "1.4e-4", "2e-4", "3e-4", "1e-3"]:
    s = mp.mpf(1) / 2 + mp.mpf(d)
    net = mp.re(c0(s) - loss(s))
    print("s = 1/2 + %-7s net - c_0(1/2) = %s" % (d, mp.nstr(net - base, 5)))
f = lambda x: mp.re(c0(mp.mpf(1) / 2 + x) - loss(mp.mpf(1) / 2 + x))
grid = [mp.mpf(k) * mp.mpf("1e-6") for k in range(100, 161)]
xs = max(grid, key=f)
print("optimum on the grid 1e-6*[100..160]: s - 1/2 = %s, gain over s = 1/2: %s" % (mp.nstr(xs, 5), mp.nstr(f(xs) - base, 5)))
