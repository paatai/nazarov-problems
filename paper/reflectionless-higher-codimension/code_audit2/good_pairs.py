# Compares the inequality (1.6) with the list of good pairs given after it (30 digits, 3 <= d < 400),
# the constant b of (1.3) with its closed form, and the trace formula (3.1) for random planes.
from mpmath import mp, mpf, digamma, quad, inf, gamma, pi
import numpy as np
mp.dps = 30

def good(n, d):
    return digamma(mpf(n)/2) + digamma(mpf(d-n)/2) <= digamma(mpf(3)/2) + digamma(mpf(d+1)/2)

def listed(n, d):
    m = min(n, d-n)
    return d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)

print("pairs (n,d), 2 <= n < d < 400, where (1.6) and the list differ:",
      [(n, d) for d in range(3, 400) for n in range(2, d) if good(n, d) != listed(n, d)])
print("pairs that are not good, d <= 13:", [(n, d) for d in range(3, 14) for n in range(2, d) if not good(n, d)])
gap = min((abs(digamma(mpf(n)/2)+digamma(mpf(d-n)/2)-digamma(mpf(3)/2)-digamma(mpf(d+1)/2)), n, d)
          for d in range(3, 400) for n in range(2, d))
print("smallest distance between the two sides of (1.6):", mp.nstr(gap[0], 6), "at", gap[1:])
for n in (2, 3, 6):
    b = quad(lambda r: r**(n-1)/(1+r*r)**(mpf(n+1)/2), [0, 1, inf])*2*pi**(mpf(n)/2)/gamma(mpf(n)/2)
    print("b for n =", n, ":", mp.nstr(b, 15), "closed form", mp.nstr(pi**(mpf(n+1)/2)/gamma(mpf(n+1)/2), 15))
rng = np.random.default_rng(1)
for n, d in ((2, 4), (3, 6), (6, 12)):
    err = 0
    for _ in range(200):
        z = rng.normal(size=d); q, _r = np.linalg.qr(rng.normal(size=(d, n+1))); P = q @ q.T; r = np.linalg.norm(z)
        H = np.eye(d)/r**(n+1) - (n+1)*np.outer(z, z)/r**(n+3)
        err = max(err, abs(np.trace(P @ H)*r**(n+1) - (n+1)*np.linalg.norm(z - P @ z)**2/r**2))
    print("trace formula (3.1), n =", n, "d =", d, ": largest error", "%.1e" % err)
