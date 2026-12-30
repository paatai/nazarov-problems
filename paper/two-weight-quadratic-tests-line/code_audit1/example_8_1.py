# Curated by Paata Ivanisvili
# Proposition 8.1: sup over intervals of |sum F_m| / ||F||_2 for F_m = sum_l c_l 2^{m(theta-l)}, l = 0..N, theta = j(p'-1).
# The constant is bounded if theta is not in {0,...,N}; for theta = l the choice F = 1 gives sqrt(length).
# Version 0.9 of the paper: j = 1 for every p.  Version 1.0: j = 1 for p > 2, j = N for p < 2.
import numpy as np
def largest(theta, N, K):                      # largest ratio over all intervals with N+1 to K points
    best = 0
    for L in range(N+1, K+1):
        m = np.arange(L); V = []
        for l in range(N+1):
            e = theta-l
            v = 2.0**(e*(m-(L-1 if e > 0 else 0))); V.append(v/np.linalg.norm(v))
        Q, _ = np.linalg.qr(np.array(V).T)     # norm of the projection of (1,...,1) onto the span
        best = max(best, np.linalg.norm(Q.T @ np.ones(L)))
    return best
for p, N in ((1.5, 2), (4/3, 3), (1.25, 4), (1.2, 2), (1.9, 3), (3, 2), (4, 2), (2.2, 3)):
    q = p/(p-1); new = 1 if p > 2 else N
    print("p = %.3f, N = %d, p'-1 = %.3f:" % (p, N, q-1), "j = 1:", *("%.2f" % largest(q-1, N, K) for K in (10, 100, 400)), "| j = %d:" % new, *("%.2f" % largest(new*(q-1), N, K) for K in (10, 100, 400)), "| square roots: 3.16 10.00 20.00")
