"""Lower bound example (Section 4 of Nazarov-Nishry-Sodin), evaluated with logarithms.

g_N(theta) = sin(2 pi theta)^{2N} = sum_{|n|<=N} a_n e(2 n theta),  f_N = sum xi_n a_n e(2 n theta),
E = {xi_n = +1 for |n|<=N} x {|theta| <= h},  mu(E) = 2^{-(2N+1)} * 2h.
Prints  R = log( ||f_N||^2 / int_E |f_N|^2 ) / log^2(2/mu(E))  for the best h, and for h = exp(-2N).
"""
import mpmath as mp

mp.mp.dps = 30


def ratio(N, h):
    norm2 = mp.binomial(4 * N, 2 * N) / mp.mpf(4) ** (2 * N)
    # int_{|theta|<=h} sin^{4N}(2 pi theta) d theta <= 2h (2 pi h)^{4N}/(4N+1)  (upper bound, sharp for small h)
    logint = mp.log(2 * h) + 4 * N * mp.log(2 * mp.pi * h) - mp.log(4 * N + 1) - (2 * N + 1) * mp.log(2)
    logmu = -(2 * N + 1) * mp.log(2) + mp.log(2 * h)
    return (mp.log(norm2) - logint) / (mp.log(2) - logmu) ** 2


if __name__ == "__main__":
    print("limit of the best ratio: 1/(2 log 2) =", mp.nstr(1 / (2 * mp.log(2)), 6))
    for N in (1, 2, 5, 10, 30, 100, 1000, 10000):
        best = max((ratio(N, mp.exp(-x)), x) for x in [mp.mpf(k) * N / 50 + 2 for k in range(0, 400)])
        print(N, "best R =", mp.nstr(best[0], 6), " at h = exp(-%s)" % mp.nstr(best[1], 5),
              "  R at h=exp(-2N):", mp.nstr(ratio(N, mp.exp(-2 * N)), 6),
              "  ||f||^2*sqrt(N) =", mp.nstr(mp.binomial(4 * N, 2 * N) / mp.mpf(4) ** (2 * N) * mp.sqrt(N), 6))
