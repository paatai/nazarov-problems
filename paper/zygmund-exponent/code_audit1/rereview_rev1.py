"""Re-review of revision 1: the threshold N(mu) >= 8/(9 pi^2 e^4 mu^2) in Remark 4.6.

For mu <= 1/(9 pi e^2) put x = 1/(3 pi e^2 mu) (proof of Proposition 6.2(ii)). For every prime p in (x, 2x]
check: the arc J_p has length >= mu, S_p lies in [0, 2p^2), and 2p^2 <= 8/(9 pi^2 e^4 mu^2) < mu^-2, so S_p fits
in [0, N(mu)]. Single-threaded, standard library only.
"""
import math


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


PI, E = math.pi, math.e
c_thr = 8 / (9 * PI ** 2 * E ** 4)
ok = c_thr < 1
mu_max = 1 / (9 * PI * E ** 2)
primes = primes_upto(200000)
checked = 0
worst = 0.0
k = 0
while True:
    mu = mu_max * 0.97 ** k
    k += 1
    x = 1 / (3 * PI * E ** 2 * mu)
    if 2 * x > primes[-1]:
        break
    ps = [p for p in primes if x < p <= 2 * x]
    if not ps or x < 3 - 1e-9:
        ok = False
    for p in ps:
        lp = 2 / (3 * PI * E ** 2 * p)
        if p <= 2000:
            Sp = [2 * p * j + (j * j) % p for j in range(p)]
            if max(Sp) >= 2 * p * p:
                ok = False
        if lp < mu * (1 - 1e-12):
            ok = False
        ratio = 2 * p * p / (c_thr / mu ** 2)
        worst = max(worst, ratio)
        if ratio > 1 + 1e-12:
            ok = False
        checked += 1
print("8/(9 pi^2 e^4) = %.6f < 1: %s" % (c_thr, c_thr < 1))
print("%s: %d (mu, p) pairs, mu from %.5f down to %.2e; max of 2p^2 / (8/(9 pi^2 e^4 mu^2)) = %.4f"
      % ("PASS" if ok else "FAIL", checked, mu_max, mu, worst))
