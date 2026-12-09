"""R6: phi = sum_{i<=d} (1/4)(1 - xi_{k_i}) M^{-i}, k_j = M^j, X = Omega (p = 1).
eta_k = xi_k e(k phi).  For k not in {k_j}, xi_k is independent of phi and of the other eta's, so the matrix of S^phi_W
(window W = [M, M^d]) is block diagonal: identity on k not in {k_j}, and on {k_j} the d x d Gram matrix
G_{jl} = E[eta_{k_j} conj(eta_{k_l})], computed exactly by enumerating the 2^d sign patterns.
Checks: (i) eta_{k_j} = e(r_j) with 0 <= r_j < 1/(2(M-1)) for every sign pattern (exact rational arithmetic);
(ii) number of eigenvalues of G below 1/2 is >= d-1 when M-1 > pi sqrt(2d).
"""
import itertools, math
from fractions import Fraction
import numpy as np

def run(M, d):
    ks = [M ** j for j in range(1, d + 1)]
    pats = list(itertools.product([1, -1], repeat=d))
    vals = np.zeros((len(pats), d), dtype=complex)
    rmax = Fraction(0)
    for a, xi in enumerate(pats):
        phi = sum(Fraction(1 - x, 4) * Fraction(1, M ** (i + 1)) for i, x in enumerate(xi))
        for j, k in enumerate(ks):
            t = (k * phi) % 1
            # eta = xi_j * e(t); check it equals e(r) with small r >= 0
            # xi_j = -1 contributes e(1/2)
            r = (t + (Fraction(1, 2) if xi[j] == -1 else 0)) % 1
            assert 0 <= r < Fraction(1, 2 * (M - 1)), (M, d, xi, j, r)
            rmax = max(rmax, r)
            vals[a, j] = np.exp(2j * np.pi * float(r))
    G = vals.T @ vals.conj() / len(pats)
    ev = np.linalg.eigvalsh(G)
    nbelow = int(np.sum(ev < 0.5))
    N = M ** d - M + 1
    return dict(M=M, d=d, N=N, cond=M - 1 > math.pi * math.sqrt(2 * d), rmax=float(rmax),
                bound_r=1 / (2 * (M - 1)), eig_min=float(ev.min()), n_eig_below_half=nbelow,
                d_minus_1=d - 1, logN_over_loglogN=math.log(N) / math.log(math.log(N)))

if __name__ == '__main__':
    for d in range(2, 9):
        M = 4
        while not (M - 1 > math.pi * math.sqrt(2 * d)):
            M += 2
        r = run(M, d)
        print(r, flush=True)
        assert r['n_eig_below_half'] >= d - 1
    # also a case violating the condition, to see the count can still be >= d-1 or not
    print(run(4, 6))
