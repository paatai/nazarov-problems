# Curated by Paata Ivanisvili
# Fresh reader N189/N190: exact count of N_n for Proposition F. Elements of Z[theta] = integer vectors (exact), S_{n+1} = theta^{pq} S_n + D.
import numpy as np
from itertools import product
from mpmath import mp, mpf, polyroots, log, floor
mp.dps = 60
def setup(P):                                  # P = [1, c1, ..., cD], monic
    D = len(P)-1; C = np.zeros((D, D), dtype=object)
    for i in range(D-1): C[i+1, i] = 1
    for i in range(D): C[i, D-1] = -P[D-i]
    return D, C
def power(C, m):
    R = np.array([[int(i == j) for j in range(len(C))] for i in range(len(C))], dtype=object)
    for _ in range(m): R = C.dot(R)
    return R
def digits(P, p, q):
    D, C = setup(P); e = [0]*D; e[0] = 1; e = np.array(e, dtype=object); T = lambda m: power(C, m).dot(e)     # coordinates of theta^m
    pq = p*q; out = set()                      # theta^{pq} tau = sum e_i (theta^{pq-pi}-theta^{pq-p(i+1)}) + sum f_j (theta^{pq-qj}-theta^{pq-q(j+1)})
    A = [T(pq-p*i)-T(pq-p*(i+1)) for i in range(q)]; B = [T(pq-q*j)-T(pq-q*(j+1)) for j in range(p)]
    for bits in product((0, 1), repeat=p+q): out.add(tuple(int(v) for v in sum((b*g for b, g in zip(bits, A+B)), np.array([0]*D, dtype=object))))
    return D, power(C, pq), out
def counts(P, p, q, nmax):
    D, M, dig = digits(P, p, q); dig = np.array(sorted(dig), dtype=np.int64); M = np.array(M, dtype=np.int64)
    S = np.zeros((1, D), dtype=np.int64); res = []
    for n in range(1, nmax+1):
        S = S @ M.T; assert np.abs(S).max(initial=0) < 2**60
        S = np.unique((S[:, None, :]+dig[None]).reshape(-1, D), axis=0); res.append(len(S))
    return res, len(dig)
def theta(P): return max(z.real for z in polyroots([mpf(c) for c in P], maxsteps=200, extraprec=200) if abs(z.imag) < mpf(10)**-40)
def disc(P):
    r = polyroots([mpf(c) for c in P], maxsteps=200, extraprec=200); t = theta(P); return max(abs(z) for z in r if abs(z-t) > mpf(10)**-20)
def show(x, k): return str(floor(x*mpf(10)**k)/mpf(10)**k)
if __name__ == "__main__":
    for P, p, q, n in (([1, -3, 1], 1, 2, 4), ([1, -2, -1, -1], 1, 2, 6), ([1, 0-1, 0, -1], 3, 4, 3), ([1, -1, -1], 2, 5, 2), ([1, -2, -1, -1, -1], 1, 2, 4)):
        t = theta(P); a, b = t**-p, t**-q; N, nd = counts(P, p, q, n); r = t**(-p*q)
        print("P", P, "(p,q)", (p, q), "theta %.8f, other roots <= %.4f" % (float(t), float(disc(P))), "| a", show(a, 6), "b", show(b, 6), "d_a+d_b", show(log(2)/log(1/a)+log(2)/log(1/b), 6), "| 2^(p+q) %d digits->%d values" % (2**(p+q), nd))
        print("   N_1..N_n", N, " theta^{kpq}", [show(t**(k*p*q), 2) for k in range(1, n+1)], " N_k<theta^{kpq}:", [bool(N[k-1] < t**(k*p*q)) for k in range(1, n+1)], " r<1/(2^(p+q)-1):", bool(r < mpf(1)/(2**(p+q)-1)), " dim bound %.5f" % float(log(N[-1])/log(t**(n*p*q))))
