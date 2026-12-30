# Curated by Paata Ivanisvili
# Own exact counts for Theorem 3 (written without using code_L).
# Position of level n: x = sum_{j<nq} e_j (t^{pj}-t^{p(j+1)}) + sum_{i<np} f_i (t^{qi}-t^{q(i+1)}),  t=1/theta.
# theta^{npq} x is an element of Z[theta]=Z[X]/(P).  Differences to the constructor's program: no recursion over levels and
# no digit set; ALL 2^{n(p+q)} words are listed as a sumset U+V of the two one-sided sets, the elements are coordinate
# vectors in an int64 array, equality is decided by sorting; the inequality N_n<theta^{npq} is proved with a rational
# lower bound of theta from bisection (Fractions), without floating point numbers.
import sys
from fractions import Fraction
import numpy as np

def powers_mod(P, K):
    """X^0..X^K modulo the monic P (coefficients from degree 0 up), lists of Python integers"""
    D = len(P) - 1
    out = []
    v = [1] + [0] * (D - 1)
    for _ in range(K + 1):
        out.append(v)
        c = v[-1]
        v = [(v[i - 1] if i else 0) - c * P[i] for i in range(D)]
    return out

def one_sided(words, gens, D):
    """all sums sum_j e_j gens[j], e in {0,1}^words, as an int64 array (2^words, D)"""
    A = np.zeros((1, D), dtype=np.int64)
    for g in gens:
        A = np.concatenate([A, A + np.array(g, dtype=np.int64)[None, :]])
    assert len(A) == 2 ** words
    return A

def count(P, p, q, n):
    D = len(P) - 1
    K = n * p * q
    pw = powers_mod(P, K)
    sub = lambda a, b: [x - y for x, y in zip(a, b)]
    ga = [sub(pw[K - p * j], pw[K - p * (j + 1)]) for j in range(n * q)]
    gb = [sub(pw[K - q * i], pw[K - q * (i + 1)]) for i in range(n * p)]
    # no overflow: bound by the sum of the absolute values
    bound = max(sum(abs(g[c]) for g in ga + gb) for c in range(D))
    assert bound < 2 ** 62 // 4, bound
    U = one_sided(n * q, ga, D); V = one_sided(n * p, gb, D)
    S = (U[:, None, :] + V[None, :, :]).reshape(-1, D)
    order = np.lexsort(S.T)
    S = S[order]
    N = 1 + int(np.count_nonzero(np.any(S[1:] != S[:-1], axis=1)))
    return N, bound, len(S)

def theta_bounds(P, digits=60):
    """largest real root >1 by exact bisection: P(lo)<0<P(hi), and P>0 on [hi,infinity) is checked with Taylor signs at hi"""
    f = lambda x: sum(c * x ** i for i, c in enumerate(P))
    lo, hi = Fraction(1), Fraction(1 + max(abs(c) for c in P))
    assert f(hi) > 0
    # all derivatives of P at hi are positive => no root above hi
    for _ in range(4 * digits):
        mid = (lo + hi) / 2
        # keep hi above the largest root: test positivity of all Taylor coefficients at mid
        co = list(P); tay = []
        for i in range(len(P)):
            r = Fraction(0); new = []
            for c in reversed(co):
                r = r * mid + c; new.append(r)
            tay.append(new[-1]); co = list(reversed(new[:-1]))
            if not co: break
        if all(c > 0 for c in tay): hi = mid
        else: lo = mid
        if hi - lo < Fraction(1, 10 ** digits): break
    assert f(lo) <= 0 < f(hi)
    return lo, hi

if __name__ == '__main__':
    cases = [('phi^2', [1, -3, 1], 1, 2, 4), ('2.5468', [-1, -1, -2, 1], 1, 2, 6), ('1.4656', [-1, 0, -1, 1], 3, 4, 3), ('phi', [-1, -1, 1], 2, 5, 2)]
    for name, P, p, q, nmax in cases:
        lo, hi = theta_bounds(P)
        t = float(lo)
        ds = np.log(2) / np.log(t) * (1 / p + 1 / q)
        print(f"theta={name} {t:.12f} (p,q)=({p},{q}) a={t**-p:.9f} b={t**-q:.9f} d_a+d_b={ds:.8f} (2^(p+q)-1)r={(2**(p+q)-1)*t**(-p*q):.6f}")
        # rational proof that the hypothesis of Theorem 1 fails and that d_a+d_b>1 : 2^{p+q} > theta^{pq} > ... ; (2^{p+q}-1) > theta^{pq}
        print("   d_a+d_b>1 exactly:", 2 ** (p + q) > hi ** (p * q), "; not covered by Theorem 1:", 2 ** (p + q) - 1 > hi ** (p * q), "; a,b<1/2:", lo ** p > 2 and lo ** q > 2)
        for n in range(1, nmax + 1):
            N, bound, words = count(P, p, q, n)
            T = lo ** (n * p * q)
            print(f"   n={n}: words {words}, N_n={N}, theta^(npq)>={float(T):.6f}, N_n<theta^(npq): {N < T}, N_n r^n={N/float(T):.6f}, max |coordinate|<={bound}", flush=True)
