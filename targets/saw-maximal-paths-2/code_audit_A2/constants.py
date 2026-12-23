# Curated by Paata Ivanisvili
# Hostile audit A of saw-maximal-paths-2, part 2: the numerical conditions used in Sections 3-7.
from math import log10
# Peierls sums: x = 81 * P^(1/25), P the probability of one bad site or block; sum l x^l = x/(1-x)^2
x = 1/402
assert x/(1 - x)**2 < 1/400
print("Lemma 3.2 holds for q <= 10^%.0f" % (25*log10(x/81) - log10(5)))
print("5.3 (blocks with an open 120 x 120 neighbourhood): 81 (14400 q)^(1/25) <= 1/2 for q <= 10^%.0f" % (25*log10(1/162) - log10(14400)))
# Lemma 5.5
lo, hi = 10200, 968000
shell = 8*1000 + 130 + 24 + 10
assert shell <= 8200 and lo - 8200 >= 1978 and hi <= 968254
assert 2*(hi - lo) > 1.9e6 > 1e6            # neighbouring ranges overlap when one more square is changed (loss <= 10^6)
assert 2*(10**6 - hi) + 2 <= 64100
print("Lemma 5.5: ranges overlap; largest total >= |z| - %d; smallest total <= (0.02 + 0.02) K^2 + 2*10^6" % (2*(10**6 - hi) + 2))
# 5.4, 5.6 with theta <= 1/1000: 16 theta, 5 theta, kept strands 24 * 4 theta / 1600
assert 24*4/1600 < 1 and 0.1 - 5/1000 >= 0.05 and 0.65 - 4/1000 >= 0.1
# 7.2: n >= ((1-3e)v - 18)(lam - 2e)K^2 and n <= v(lam - 198 e)K^2 + 2K^2 + ev
for e in (1/200, 1e-3, 1e-6):
    for lam in (0.98, 1.0):
        assert (1 - 3*e)*(lam - 2*e) >= lam - 5*e
print("7.2: (1-3e)(lambda-2e) >= lambda-5e; 32 rho n <= e v for rho = e/(1000 K^2), v >= n/K^2")
# 7.1: sum over connected sets of v squares: 64^v 2^v pi^(ev/25) <= 2^(-v)
print("7.1: 128 pi^(e/25) <= 1/2, i.e. pi_K <= 256^(-25/e)")
