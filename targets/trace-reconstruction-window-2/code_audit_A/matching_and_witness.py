# Curated by Paata Ivanisvili
# N203, hostile audit A. (1) Brute-force check of the Cauchy matching (UB2, Lemma 3.2) and of its mass, r = 2.12 and others.
# (2) Lemma 5.2: is the pair mass c(r)/2 also the best possible (dual certificate)?  (3) Lemma 5.3 by linear programming,
# an independent computation of the cheapest pair (g,q) without a witness, for all R and all centres |w| <= 2.0023.
import numpy as np
from scipy.optimize import linprog

w = lambda v: 1 / (np.pi * (1 + v * v))
c = lambda r: 1 - 4 / np.pi * np.arctan(np.exp(-np.pi / r))

print("(1) matching: chains v + j r, |j| <= J; edge weights by alternating tails")
for r in [0.3, 1.0, 2.0, 2.12]:
    N, J = 4001, 40000
    v = (np.arange(N) + 0.5) / N * r - r / 2
    e1 = np.zeros(N); f1 = np.zeros(N); min_edge = np.inf; mass = np.zeros(N)
    # run from the far tail towards 0: e_j = w_j - e_{j+1}
    ep = 0.5 * w(v + J * r); em = 0.5 * w(v - J * r)          # start value of the alternating tail
    for j in range(J - 1, 0, -1):
        ep = w(v + j * r) - ep; em = w(v - j * r) - em
        min_edge = min(min_edge, ep.min(), em.min()); mass += ep + em
    R = w(v) - ep - em
    print("  r=%.2f: min edge %.2e, min residual at the centre %.2e, 2*mass %.6f, c(r) %.6f, 1-int R %.6f"
          % (r, min_edge, R.min(), 2 * mass.mean() * r, c(r), 1 - R.mean() * r))

print("(2) dual certificate: h(v) = 1 if cos(pi v/r) ... : sup of pair mass under the marginal constraint")
# LP dual: minimise int w h, h >= 0, h(v)+h(v+r) >= 1.  Take h = 1/2 +- 1/2 sign pattern on the chain: h(v+jr)=1 for odd j, 0 for even j.
for r in [1.0, 2.0, 2.12]:
    N = 200001; v = (np.arange(N) + 0.5) / N * r - r / 2
    tot = sum(w(v + j * r) + w(v - j * r) for j in range(1, 4001, 2)).mean() * r
    print("  r=%.2f: dual value %.6f  vs c(r)/2 = %.6f" % (r, tot, c(r) / 2))

print("(3) Lemma 5.3 by linear programming (g-levels on a grid, exact masses of cells)")
rho, cp = 2.12, 0.7150
cdf = lambda a, w0: np.arctan(a - w0) / np.pi
def cheapest(Tp, w0, nR=401, levels=241):
    muW = cdf(rho, w0) - cdf(-rho, w0); best = (np.inf, None)
    for R in np.linspace(0, Tp / 2, nR):
        G = cp * R / 2
        g = np.append(np.linspace(0, Tp / 2, levels), Tp / 2)
        q = Tp - R - np.maximum(g, R); q[-1] = 0.0            # last level: 2g slightly above T', then q = 0 is allowed
        # variables: mass a_i of W on level i; outside of W: g-mass z >= 0 at cost 1
        cost = np.append(g + q, 1.0)
        A = np.vstack([np.append(np.ones(len(g)), 0), np.append(g, 1.0)])
        s = linprog(cost, A_eq=A, b_eq=[muW, G], bounds=[(0, None)] * (len(g) + 1), method="highs")
        if s.status == 0 and s.fun < best[0]: best = (s.fun, R)
    return min(best[0], cp * Tp / 4), best[1]
for w0 in [0.0, 1.0, 1.5, 2.0, 2.0023]:
    val, R = cheapest(5.79, w0)
    print("  centre %.4f: cheapest total without witness at T'=5.79: %.5f (needed > 1.002), at R = %.3f" % (w0, val, R))
lo, hi = 5.0, 6.5
for _ in range(25):
    mid = (lo + hi) / 2
    if cheapest(mid, 2.0023, nR=201, levels=61)[0] <= 1.002: lo = mid
    else: hi = mid
print("  threshold for T' at centre 2.0023: %.4f" % lo)
