"""Paper audit 2: the limit L of (1/s_p - s_{p'})/delta^2 as delta -> 0 (the paper prints '0.1188...').
N_alpha(x) = sum_j c_j x^{2j}, c_0 = 1, c_{j+1} = c_j (2j - alpha)/((2j+1)(2j+2))  (Lemma 2.5(a) of the paper).
The ratio has an expansion L + a*delta + ..., so Richardson extrapolation in delta gives L."""
import mpmath as mp

mp.mp.dps = 60


def N(a, x):
    c, tot, j, x2 = mp.mpf(1), mp.mpf(1), 0, x * x
    while True:
        c = c * (2 * j - a) / ((2 * j + 1) * (2 * j + 2)) * x2
        tot += c
        j += 1
        if j > 10 and abs(c) < mp.mpf(10) ** (-mp.mp.dps - 5):
            return tot


def s(a):
    return mp.findroot(lambda x: N(a, x), mp.mpf(1) - (a - 2) * mp.mpf('0.2053'), tol=mp.mpf(10) ** (-55))


def ratio(d):
    p = 2 - d
    return (1 / s(p) - s(p / (p - 1))) / d ** 2


sigma = (mp.sqrt(mp.e * mp.pi / 2) * mp.erf(1 / mp.sqrt(2)) - 1) / 2
print('sigma =', mp.nstr(sigma, 25))
print('check s(2) =', mp.nstr(s(mp.mpf(2)), 20), '; s(1) (Davis p=1) =', mp.nstr(s(mp.mpf(1)), 12))
ds = [mp.mpf(10) ** (-k) for k in range(3, 8)]
vals = [ratio(d) for d in ds]
for d, v in zip(ds, vals):
    print(f'delta={mp.nstr(d, 2)}: (1/s_p - s_pprime)/delta^2 = {mp.nstr(v, 15)}')
rich = [(10 * vals[i + 1] - vals[i]) / 9 for i in range(len(vals) - 1)]
for d, v in zip(ds[1:], rich):
    print(f'Richardson (delta={mp.nstr(d, 2)}): {mp.nstr(v, 15)}')
h = mp.mpf(10) ** (-12)
s2 = (s(2 + h) - 2 * s(mp.mpf(2)) + s(2 - h)) / h ** 2
print("s''(2) (central difference, h=1e-12) =", mp.nstr(s2, 15))
print("L = sigma + sigma^2 - s''(2) =", mp.nstr(sigma + sigma ** 2 - s2, 15))
