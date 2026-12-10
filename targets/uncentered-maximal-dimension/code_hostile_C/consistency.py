"""Hostile audit C: constants and consistency checks (evidence only; closed forms checked by quadrature).
Usage: python3 consistency.py > consistency.txt
"""
import numpy as np
from mpmath import mp, mpf, quad, log, zeta

mp.dps = 30


def kappa(n):
    return quad(lambda u: n * u ** (n - 1) / (1 + u), [0, 1])


def gamma(n, lam):
    lam = mpf(lam)
    return lam ** n * quad(lambda u: n * u ** (n - 1) / (1 + u), [0, 1 / lam])


def gamma_t(n, lam):
    lam = mpf(lam)
    return n * lam ** n * quad(lambda t: t ** (n - 1) * (1 + lam - t) ** (-n), [0, 1])


print("closed forms of kappa_n:")
cf = {1: log(2), 2: 2 - 2 * log(2), 3: 3 * log(2) - mpf(3) / 2, 4: mpf(10) / 3 - 4 * log(2), 5: 5 * (log(2) - mpf(7) / 12)}
for n in range(1, 6):
    k = kappa(n)
    print(n, mp.nstr(k, 12), "closed", mp.nstr(cf[n], 12), "1/kappa", mp.nstr(1 / k, 8))

print("\nbounds 1/2+1/(4(n+1)) <= kappa_n <= 1/2+1/(n+1), 1/(1-kappa_n) >= 2+2/(2n+1), 2kappa_n-1 >= 1/(2(n+1)):")
bad = 0
for n in list(range(1, 60)) + [100, 200, 400, 1000]:
    k = kappa(n)
    ok = (mpf(1) / 2 + mpf(1) / (4 * (n + 1)) <= k <= mpf(1) / 2 + mpf(1) / (n + 1)) and (1 / (1 - k) >= 2 + mpf(2) / (2 * n + 1)) \
        and (2 * k - 1 >= mpf(1) / (2 * (n + 1)))
    bad += (not ok)
print("violations:", bad, " n*(2kappa_n-1) at n=1000:", mp.nstr(1000 * (2 * kappa(1000) - 1), 8), "(-> 1/2)")

print("\ngamma_n(lambda): two formulas, and quoted values")
for (n, lam) in [(2, 0.5), (10, 0.5), (100, 0.5), (3, 0.1), (50, 0.01)]:
    a, b = gamma(n, lam), gamma_t(n, lam)
    print(n, lam, mp.nstr(a, 10), mp.nstr(b, 10), "lam/(1+lam)", mp.nstr(mpf(lam) / (1 + lam), 6))

print("\nmonotonicity of gamma_n in lambda and gamma_n(lambda) <= kappa_n (grid):")
viol = 0
for n in (2, 3, 5, 10, 40):
    prev = mpf(0)
    for lam in np.linspace(0.02, 1, 50):
        g = gamma(n, lam)
        viol += (g < prev) or (g > kappa(n) + mpf(10) ** -20)
        prev = g
print("violations:", viol)

print("\nlattice corner count (2^n-1) sum_{m>=1} (2m+1)^-n  vs  run minima 0.362, 0.220, 0.140 (n=3,4,5):")
for n in (3, 4, 5):
    print(n, mp.nstr((2 ** n - 1) * ((1 - mpf(2) ** -n) * zeta(n) - 1), 6))


def kappaG(n, lam):
    v = np.linspace(lam, 1 + lam, 20001)
    return np.max(0.5 * v ** (n - 2) * (n - (n - 2) * (v - lam) ** 2))


print("\nconsistency with Theorem G(b) (balls, p > n/(n-2)): need gamma_n(lam) p/(p-1) <= kappa^G_n(lam)^p;")
print("worst case p -> n/(n-2): ratio gamma_n(lam)*(n/2) / kappaG^(n/(n-2)) (must be <= 1)")
worst = (0, None)
for n in (3, 4, 5, 6, 8, 10, 20, 50, 100, 200):
    for lam in np.concatenate([np.geomspace(1e-4, 1, 60)]):
        g = float(gamma(n, lam))
        r = g * n / 2 / kappaG(n, lam) ** (n / (n - 2))
        if r > worst[0]:
            worst = (r, (n, float(lam)))
print("max ratio", round(worst[0], 6), "at (n, lambda) =", worst[1])

print("\ncentred fixed point f=min(1,|x|^(2-n)) at lambda=0: level-set ratio int_{f>t} f / (t|{f>t}|) -> n/2 as t->0,")
print("so no lambda-uniform level-set constant exists for balls; C3's 1/gamma_n(lambda) ~ (n-1)/(n lambda) blows up as lambda->0.")
for n in (3, 10, 50):
    for lam in (0.5, 0.1, 0.01, 0.001):
        print(n, lam, "1/gamma", round(1 / float(gamma(n, lam)), 4), " n/2*kappaG^(-n/(n-2))", round(n / 2 / kappaG(n, lam) ** (n / (n - 2)), 4))

print("\np = 2: C4(a) gives c_K(n,2,1) >= 2 kappa_n; IJN for cubes gives <= 1 + 2^-n (B(n) >= 2^n):")
for n in (1, 2, 3, 4, 5, 10, 20):
    print(n, "2kappa_n-1 =", mp.nstr(2 * kappa(n) - 1, 6), " 2^-n =", mp.nstr(mpf(2) ** -n, 6))

print("\nrange of p where C4(a) beats IJN for cubes with B(n)=2^n (an upper bound for the IJN gain): p < (1-2^-n)/(1-kappa_n)")
for n in (2, 3, 5, 10, 20, 50):
    k = kappa(n)
    print(n, mp.nstr((1 - mpf(2) ** -n) / (1 - k), 8), " threshold 1/(1-kappa_n) =", mp.nstr(1 / (1 - k), 8))
