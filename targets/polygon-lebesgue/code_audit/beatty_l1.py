"""Hostile audit, literature cross-check: L^1 norms of Beatty exponential sums.

For alpha > 1 irrational and gamma = 1/alpha, n in B(alpha,0) = {floor(m alpha): m >= 1} iff
   1_B(n) = floor((n+1) gamma) - floor(n gamma) = gamma + {n gamma} - {(n+1) gamma},
so  sum_{n<=N} 1_B(n) e(n t) = gamma D_N(t) + (e(-t) - 1) sum_{n<=N} {n gamma} e(n t) + O(1)  (summation by parts).
The peak picture of constructor_A.md (Theorem 1/2 with the smooth weight |e(-t)-1| = 2|sin(pi t)|, averaged over
the equidistributed peak positions -j gamma mod 1) predicts  ||B_N||_1 = (8/pi^4) log^2 N + O(log N loglog N)
for gamma of bounded type, i.e. order log^2 N for every N (heuristic prediction only; not a claim of the constructor).
Usage: python3 beatty_l1.py
"""
import numpy as np
from l1tools import big_convergent, frac_exact, l1_norm

C_B = 8 / np.pi ** 4
C_D = 4 / np.pi ** 2


def beatty_coef(P, Q, N):
    f = frac_exact(P, Q, 0, N + 1)
    gamma = P / Q
    ind = np.rint(gamma + f[:-1] - f[1:])
    assert np.all((ind == 0) | (ind == 1))
    ind[0] = 0.0
    return ind[: N + 1]


if __name__ == "__main__":
    cases = [("alpha = golden ratio, gamma = [0;1,1,1,...]", [0] + [1] * 120),
             ("alpha = sqrt 2, gamma = 1/sqrt2 = [0;1,2,2,...]", [0, 1] + [2] * 80)]
    for name, a in cases:
        P, Q = big_convergent(a)
        print("# %s ; P/Q = %d/%d" % (name, P, Q))
        print("# %10s %10s %10s %10s %10s %10s" % ("N", "||B_N||_1", "/log^2N", "/logN", "8/pi^4 L^2", "4/pi^2 L"))
        for e10 in np.arange(3.0, 7.51, 0.5):
            N = int(round(10 ** e10))
            c = beatty_coef(P, Q, N)
            I = l1_norm(c, R=8)
            L = np.log(N)
            print("%12d %10.4f %10.5f %10.5f %10.4f %10.4f" % (N, I, I / L ** 2, I / L, C_B * L ** 2, C_D * L), flush=True)
