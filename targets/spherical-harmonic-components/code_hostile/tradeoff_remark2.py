"""Remark (2) of constructor_A.md section 5.4: is the net gain maximal at resolver size s_* = 1/2?

Variant: keep only band rows with sin(theta) >= s (s >= 1/2); resolver at kept crossings >= s^n, so t ~ s^n n^-10
and the cap is {S(theta) > log(1/s)}. Net gain (units n^2), both hemispheres, mu = 1/28:
   net(s) = c0(mu; theta1(s)) - (1/pi) int_{pi/6}^{arcsin s} sqrt(1 - 1/(4 sin^2 theta)) dtheta,
where S(theta1(s)) = log(1/s).  (Band: m = n/2 negative faces per row, row density (n/pi) sqrt(Q)/n.)
"""
import mpmath as mp

mp.mp.dps = 30
MU = mp.mpf(1) / 28

def S(th):
    return mp.quad(lambda u: mp.sqrt(max(1 / (4 * mp.sin(u) ** 2) - 1, 0)), [th, mp.pi / 6])

def theta1(s):
    return mp.re(mp.findroot(lambda t: S(t) - mp.log(1 / s), mp.mpf("0.1")))

def c0(th1, mu=MU):
    a = mp.asin(mu)
    return 2 * mu / mp.pi * mp.quad(lambda t: mp.sqrt(max(1 - mu ** 2 / mp.sin(t) ** 2, 0)), [a, th1])

def loss(s):
    if s <= mp.mpf(1) / 2:
        return mp.mpf(0)
    return mp.quad(lambda t: mp.sqrt(max(1 - 1 / (4 * mp.sin(t) ** 2), 0)), [mp.pi / 6, mp.asin(s)]) / mp.pi

if __name__ == "__main__":
    base = c0(theta1(mp.mpf(1) / 2))
    print("s=1/2: c0 =", mp.nstr(base, 12))
    best = (mp.mpf(0), mp.mpf(1) / 2)
    for d in ["1e-6", "1e-5", "3e-5", "6e-5", "1e-4", "1.3e-4", "2e-4", "3e-4", "5e-4", "1e-3", "3e-3", "1e-2"]:
        s = mp.mpf(1) / 2 + mp.mpf(d)
        net = c0(theta1(s)) - loss(s)
        print(f"s = 1/2 + {d:7s}: net gain = {mp.nstr(net, 12)}   (net - c0(1/2) = {mp.nstr(net - base, 4)})")
        if net - base > best[0]:
            best = (net - base, s)
    print("best improvement over s=1/2 on this grid:", mp.nstr(best[0], 4), "at s - 1/2 =", mp.nstr(best[1] - mp.mpf(1) / 2, 4))
