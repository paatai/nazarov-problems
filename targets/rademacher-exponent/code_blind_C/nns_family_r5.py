"""R5: the NNS extremal family consists of product sets.
E = X_N x [-eps, eps],  X_N = {xi_{2n} = 1, |n| <= N},  f_N = sum a_n phi_{2n},  f_N = sin^{2N}(2 pi theta) on X_N x T.
Exact quantities (mpmath, 50 digits):
   ||f_N||^2 = binom(4N,2N)/16^N,   int_E |f_N|^2 = 2^{-(2N+1)} int_{-eps}^{eps} sin^{4N}(2 pi theta) dtheta,
   mu(E) = 2^{-(2N+1)} * 2 eps.
Prints log(ratio) / log^2(2/mu(E)) for eps = e^{-N}/(2 pi) (one-parameter family, power 2), and
log(ratio) / (log(1/p) log(1/g)) for a two-parameter grid (sharpness of the form exp(C log(6/p) log(2A/g))).
"""
import mpmath as mp

mp.mp.dps = 50


def ratio(N, eps):
    normsq = mp.binomial(4 * N, 2 * N) / mp.mpf(16) ** N
    loc = mp.quad(lambda t: mp.sin(2 * mp.pi * t) ** (4 * N), [-eps, 0, eps])
    p = mp.mpf(2) ** (-(2 * N + 1))
    intE = p * loc
    mu = p * 2 * eps
    return normsq / intE, mu, p, 2 * eps


print("one-parameter family eps = e^{-N}/(2 pi):")
for N in [1, 2, 4, 8, 16, 32]:
    r, mu, p, g = ratio(N, mp.e ** (-N) / (2 * mp.pi))
    L = mp.log(2 / mu)
    print(f"  N={N:3d}  log ratio = {mp.nstr(mp.log(r), 8):>12}  log^2(2/mu) = {mp.nstr(L**2, 8):>12}"
          f"  quotient = {mp.nstr(mp.log(r) / L**2, 5)}")

print("two-parameter grid: log ratio / (log(1/p) * log(1/g))")
for N in [2, 8, 32]:
    row = []
    for eps in [mp.mpf("1e-2"), mp.mpf("1e-4"), mp.mpf("1e-8")]:
        r, mu, p, g = ratio(N, eps)
        row.append(mp.nstr(mp.log(r) / (mp.log(1 / p) * mp.log(1 / g)), 4))
    print(f"  N={N:3d}: ", row)
