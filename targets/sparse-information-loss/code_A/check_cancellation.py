# Curated by Paata Ivanisvili
# Sanity check (not part of the proof), dimension 1, two levels of the construction of Section 4:
# quadratic mean of the Hilbert transform of sigma_N on P_N, divided by a^j, versus the sparse sum N+1.
import numpy as np
a = 4
def Hint(l, r, x):                      # integral of dy/(x-y) over [l,r]
    return np.log(np.abs((x - l) / (x - r)))
def cells(p, ell, N):
    s = ell * 2.0**-N
    pN = p + ell / 4                    # P_N = pN + [0,s)
    q = p + s * np.arange(2**N)
    core = np.abs(q - pN) < 1.5 * s     # C(P) = 3 P_N
    return s, pN, q, core
rng = np.random.default_rng(1)
for N in range(3, 10):
    s, pN, q, core = cells(0.0, 1.0, N)
    c0, G = q[core], q[~core]
    x = pN + s * (np.arange(40) + 0.5) / 40
    H0 = sum(Hint(l, l + s, x) for l in c0)
    H0 = H0 + (a * Hint(G[:, None] + s / 4, G[:, None] + s / 2, x[None, :])).sum(0)
    pick = np.arange(len(G)) if len(G) <= 128 else rng.choice(len(G), 128, replace=False)
    tot = 0.0
    for i in pick:                      # P = child of the cell G[i], level 1
        P, ell = G[i] + s / 4, s / 4
        s1, p1, q1, core1 = cells(P, ell, N)
        y = p1 + s1 * (np.arange(10) + 0.5) / 10
        H1 = sum(a * Hint(l, l + s1, y) for l in q1[core1])
        G1 = q1[~core1]
        H1 = H1 + (a * a * Hint(G1[:, None] + s1 / 4, G1[:, None] + s1 / 2, y[None, :])).sum(0)
        o = np.delete(G, i)
        H1 = H1 + (a * Hint(o[:, None] + s / 4, o[:, None] + s / 2, y[None, :])).sum(0)
        H1 = H1 + sum(Hint(l, l + s, y) for l in c0)
        tot += np.mean(H1**2)
    print("N=%d  level 0: %.3f   level 1 (mean over cells): %.3f   sparse sum: %d"
          % (N, np.sqrt(np.mean(H0**2)), np.sqrt(tot / len(pick)) / a, N + 1))
