"""Paper audit 1, confirmation round (revision 1): the limit of (1/s_p - s_{p'})/delta^2 as delta -> 0.

1/s_p - s_{p'} = (sigma^2 + sigma - 2 s_2) delta^2 + O(delta^3), where s_alpha = 1 - sigma (alpha-2) + s_2 (alpha-2)^2 + ...
(p = 2 - delta, p' - 2 = delta/(1-delta)).  Computed (i) from s''(2) by a central difference and (ii) directly at small
delta with Richardson extrapolation, at 60 digits.
"""
import mpmath as mp

mp.mp.dps = 120


def N(alpha, x):
    """series of Lemma 2.5(a): c_0 = 1, c_{j+1} = c_j (2j - alpha)/((2j+1)(2j+2))."""
    c, tot, x2, j = mp.mpf(1), mp.mpf(1), x * x, 0
    while True:
        c = c * (2 * j - alpha) / ((2 * j + 1) * (2 * j + 2))
        j += 1
        t = c * x2**j
        tot += t
        if abs(t) < mp.mpf(10) ** (-75) and j > 5:
            return tot


def s(alpha):
    alpha = mp.mpf(alpha)
    return mp.findroot(lambda x: N(alpha, x), mp.mpf(1), tol=mp.mpf(10) ** (-110))


sigma = (mp.e ** mp.mpf(0.5) * mp.quad(lambda t: mp.e ** (-t**2 / 2), [0, 1]) - 1) / 2
h = mp.mpf(10) ** (-25)
s1 = (s(2 + h) - s(2 - h)) / (2 * h)
s2 = (s(2 + h) - 2 * s(2) + s(2 - h)) / (2 * h**2)
print(f"s(2) = {mp.nstr(s(2), 20)}, s'(2) = {mp.nstr(s1, 20)}, -sigma = {mp.nstr(-sigma, 20)}")
print(f"s''(2)/2 = {mp.nstr(s2, 20)}")
print(f"limit sigma^2 + sigma - 2 s_2 = {mp.nstr(sigma**2 + sigma - 2 * s2, 15)}")
vals = []
for k in range(3, 7):
    d = mp.mpf(10) ** (-k)
    p = 2 - d
    r = (1 / s(p) - s(p / (p - 1))) / d**2
    vals.append((d, r))
    print(f"delta=1e-{k}: (1/s_p - s_p')/delta^2 = {mp.nstr(r, 15)}")
(d1, r1), (d2, r2) = vals[-2], vals[-1]
print(f"Richardson (linear in delta) from the last two: {mp.nstr((r2 * d1 - r1 * d2) / (d1 - d2), 15)}")
