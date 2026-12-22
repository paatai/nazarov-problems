# Evidence only.  Laws of one and of two letters of the trace for the words of Section 2.4, p = 1/2, sign patterns with r vanishing moments.
# Expected decay in the length n:  one letter, one scale: n^{-(r+1)/2};  two letters, one scale: n^{-1/2} (the sign is visible for pairs);
# two letters, two scales: Delta_S^r nu_m with S = S_1 ~ n^{1/3}, m ~ n, so S^r n^{-(r+1)/2} = n^{-(r+3)/6}, that is n^{-5/6} for r = 2 and n^{-7/6} for r = 4.
import numpy as np
from scipy.signal import lfilter
from scipy.stats import nbinom

def words(b, K, sigma):
    P, M = [0], [1]
    for _ in range(b):
        s = len(P)
        mk = lambda t: P * (K * s) + sum(((P if (c == 0 or c * t > 0) else M) for c in sigma), []) + P * (K * s)
        P, M = mk(1), mk(-1)
    return np.array(P, float), np.array(M, float)

def sup_dist(x, y, p, gaps):
    n = len(x); fs = [x - y]
    for g in gaps:                                           # pair (s, s+g): h_g(a) = x_a sum_d nu_g(d) x_{a+d} - the same for y
        d = np.arange(0, min(n, int(g / p + 12 * np.sqrt(g) / p) + 40)); w = nbinom.pmf(d - g, g, p); w[d < g] = 0
        tail = lambda z: np.convolve(np.r_[z, np.zeros(len(w))][::-1], w)[:n + len(w)][::-1][:n]   # sum_d w(d) z(a+d)
        fs.append(x * tail(x) - y * tail(y))
    F = np.array(fs); out = np.zeros(len(fs))
    nu = np.zeros(n + 1); nu[0] = 1                          # nu_0; nu_m = lfilter(p z, 1 - q z) applied to nu_{m-1}
    for m in range(1, int(p * n + 5 * np.sqrt(n)) + 1):
        nu = lfilter([0, p], [1, -(1 - p)], nu); out = np.maximum(out, np.abs(F @ nu[1:]))
    return out[0], out[1:].max()

p = .5; gaps = [1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 22, 30, 45, 70, 110]
# Both patterns are symmetric.  (For a skew-symmetric pattern, for instance the Thue-Morse signs with r = 3, the two sets of ones are reflections of each other
# and have the same number of pairs with each distance; then pairs see the sign of a one-scale word only in the next order, n^{-1}.)
pats = {2: (1, -1, -1, 1), 4: (1, -1, -1, 0, 1, 0, 0, 1, 0, -1, -1, 1)}
assert all(sum(v * c ** i for c, v in enumerate(s)) == 0 for r, s in pats.items() for i in range(r))
for r in (2, 4):
    rows = []
    for K2 in (3, 5, 8, 11):
        x, y = words(2, K2, pats[r]); n = len(x); o2, t2 = sup_dist(x, y, p, gaps)
        x, y = words(1, (n - len(pats[r])) // 2, pats[r]); o1, t1 = sup_dist(x, y, p, gaps)
        rows.append((n, o1, t1, o2, t2)); print('r = %d, n = %5d | one scale: one letter %.1e, two letters %.1e | two scales: one letter %.1e, two letters %.1e' % (r, n, o1, t1, o2, t2), flush=True)
    a, b = rows[1], rows[-1]; e = [-np.log(b[i] / a[i]) / np.log(b[0] / a[0]) for i in range(1, 5)]
    print('   exponents between the last three lengths: one scale %.2f (expected %.2f), %.2f (0.50); two scales, two letters %.2f (%.2f)' % (e[0], (r + 1) / 2, e[1], e[3], (r + 3) / 6))
