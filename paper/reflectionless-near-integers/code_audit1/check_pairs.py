# Curated by Paata Ivanisvili
# Paper audit 1: the list of integer pairs with (1.3), for 4 <= d < 400 (mpmath).
import mpmath as mp
def diff(n, d):
    return mp.digamma(mp.mpf(n)/2) + mp.digamma(mp.mpf(d-n)/2) - mp.digamma(1.5) - mp.digamma(mp.mpf(d+1)/2)
bad, small = 0, (1, None)
for d in range(4, 400):
    for n in range(2, d-1):
        v, m = diff(n, d), min(n, d-n)
        claim = d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)
        bad += (v < 0) != claim
        if d > 11 and m > 3 and abs(v) < small[0]: small = (abs(v), (n, d))
print("mismatches with the printed list:", bad)
print("smallest |difference| for d > 11, min(n,d-n) > 3: %.5f at" % small[0], small[1])
