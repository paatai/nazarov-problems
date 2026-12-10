"""Is sup_{x,y} sqrt(y) p1(x,y) <= 0.1962 (paper, l.1002, numerical remark)?  Along x = y -> infinity,
sqrt(x) p1(x,x) = sqrt(x)/2 e^{-x} I_mu(x) -> 1/(2 sqrt(2 pi)) = 0.199471.  Check, and maximize over y for large x."""
import mpmath as mp

mp.mp.dps = 30


def sp1(x, y, mu):
    x, y, mu = mp.mpf(x), mp.mpf(y), mp.mpf(mu)
    z = mp.sqrt(x * y)
    # e^{-(x+y)/2} I_mu(z) = e^{-(sqrt x - sqrt y)^2/2} * e^{-z} I_mu(z)
    return mp.sqrt(y) / 2 * (x / y) ** (mu / 2) * mp.e ** (-(mp.sqrt(x) - mp.sqrt(y)) ** 2 / 2) * mp.besseli(mu, z, maxterms=10**7) * mp.e ** (-z)


for mu in [12.5, 125]:
    for x in [1e3, 1e4, 1e5, 1e6, 1e8]:
        x = mp.mpf(x)
        f = lambda y: -sp1(x, y, mu)
        # maximize over y near x + (2-2mu)
        best = max((sp1(x, x + (2 - 2 * mu) + k * mp.sqrt(x) / 10, mu), k) for k in range(-20, 21))
        print(f"mu={mu} x={mp.nstr(x,3)}: sqrt(x)p1(x,x)={mp.nstr(sp1(x,x,mu),8)}  max_y sqrt(y)p1 ~ {mp.nstr(best[0],8)}  (1/(2sqrt(2pi))={mp.nstr(1/(2*mp.sqrt(2*mp.pi)),8)})")
