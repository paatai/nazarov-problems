"""Numerical sanity checks (evidence, not proof) for R1 and R4.
s_alpha = smallest positive zero of N_alpha(x) = 1F1(-alpha/2; 1/2; x^2/2)."""
import mpmath as mp

mp.mp.dps = 40


def N(alpha, x):
    # power series of the even solution: c_{j+1} = c_j (2j - alpha) / ((2j+1)(2j+2))
    c, tot, x2, j = mp.mpf(1), mp.mpf(1), x * x, 0
    while True:
        c = c * (2 * j - alpha) / ((2 * j + 1) * (2 * j + 2)) * x2
        tot += c
        j += 1
        if j > 10 and abs(c) < mp.mpf(10) ** (-mp.mp.dps - 5):
            return tot


def s(alpha):
    # bracket the first sign change on a fine grid, then refine
    x, h = mp.mpf(0), mp.mpf(1) / 200
    v = N(alpha, x)
    while True:
        x2 = x + h
        v2 = N(alpha, x2)
        if v2 == 0:
            return x2
        if v * v2 < 0:
            return mp.findroot(lambda t: N(alpha, t), (x, x2), solver="anderson")
        x, v = x2, v2


sigma = (mp.sqrt(mp.e) * mp.quad(lambda t: mp.exp(-t * t / 2), [0, 1]) - 1) / 2
print("sigma =", mp.nstr(sigma, 20))
I0 = mp.quad(lambda t: mp.exp(-t * t / 2), [0, 1])
print("check int_0^1 e^{-x^2/2}(1-x^2)^2 dx =", mp.nstr(mp.quad(lambda t: mp.exp(-t * t / 2) * (1 - t * t) ** 2, [0, 1]), 15),
      " vs 2 I0 - 2 e^{-1/2} =", mp.nstr(2 * I0 - 2 * mp.exp(-0.5), 15))
print("s_2 =", mp.nstr(s(mp.mpf(2)), 15))
print("ds/dalpha at 2 (central difference) =", mp.nstr((s(2 + mp.mpf('1e-6')) - s(2 - mp.mpf('1e-6'))) / mp.mpf('2e-6'), 12))
print()
print(" delta      p'        (1-s_{p'})/delta     p=2-delta: (1-1/s_p)/delta    s_{p'} vs 1/s_p")
for d in ["0.1", "0.03", "0.01", "0.003", "0.001", "0.0001"]:
    dl = mp.mpf(d)
    p = 2 - dl
    pp = p / (p - 1)
    a = s(pp)
    b = s(p)
    print(f"{d:>8}  {mp.nstr(pp, 8):>10}  {mp.nstr((1 - a) / dl, 12):>18}   {mp.nstr((1 - 1 / b) / dl, 12):>18}"
          f"     {mp.nstr(a, 10)}  {mp.nstr(1 / b, 10)}")
print()
print("monotonicity / s_p > 1 for p<2 (Sturm):")
for p in ["1.01", "1.1", "1.5", "1.9", "1.99", "2", "2.5", "3"]:
    print(f"  s_{p} = {mp.nstr(s(mp.mpf(p)), 12)}")
