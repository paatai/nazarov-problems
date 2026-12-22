# Evidence only.  Exact (floating point) laws of one and two letters of the trace for the words of Section 2.4.
# One nested scale hides the sign from single letters but not from pairs; two scales hide it from pairs (and triples, not computed) as well.
import numpy as np

def words(b, K, sigma):
    P, M = [0], [1]
    for _ in range(b):
        s = len(P)
        mk = lambda t: P * (K * s) + sum(((P if (c == 0 or c * t > 0) else M) for c in sigma), []) + P * (K * s)
        P, M = mk(1), mk(-1)
    return np.array(P), np.array(M)

def nus(mmax, n, p):                                         # nu_m(d) for m = 1..mmax, d = 0..n, by convolution with one step
    out = np.zeros((mmax + 1, n + 1)); out[0, 0] = 1
    for m in range(1, mmax + 1):                             # nu_m(d) = q nu_m(d-1) + p nu_{m-1}(d-1)
        a, prev = out[m], out[m - 1]; v = 0.
        for d in range(1, n + 1): v = (1 - p) * v + p * prev[d - 1]; a[d] = v
    return out

def sup_dist(x, y, p, gaps):
    n = len(x); mm = int(p * n + 5 * np.sqrt(n)) ; nu = nus(min(mm, n), n, p)
    A = nu[1:, 1:n + 1]                                      # P(rho_s = a), a = 0..n-1
    one = np.abs(A @ (x - y)).max()
    two = 0.
    for g in gaps:
        hx = np.correlate(np.r_[x, np.zeros(n)], nu[g][1:n + 1], 'full')      # sum_b nu_g(b-a) x_b
        hx = np.array([np.dot(nu[g][1:n - a], x[a + 1:n]) for a in range(n)]); hy = np.array([np.dot(nu[g][1:n - a], y[a + 1:n]) for a in range(n)])
        two = max(two, np.abs(A @ (x * hx - y * hy)).max())
    return one, two

p = .5
tm = (1, -1, -1, 1)
print('p = 1/2, signs (1,-1,-1,1) (vanishing moments of order 0 and 1)')
for name, b, K in (('one scale', 1, 598), ('two scales', 2, 4)):
    x, y = words(b, K, tm); o, t = sup_dist(x, y, p, [1, 2, 3, 5, 8, 12, 20, 40, 80, 160, 300])
    print('%-10s length %d: largest |P(Y_s=1)| difference %.2e; largest |P(Y_s=Y_t=1)| difference over the tested gaps %.2e' % (name, len(x), o, t))
for K in (3, 5, 7):
    x, y = words(2, K, tm); o, t = sup_dist(x, y, p, [1, 2, 3, 5, 8, 12, 20, 40, 80])
    print('two scales K = %d, length %d: one letter %.2e, two letters %.2e' % (K, len(x), o, t))
