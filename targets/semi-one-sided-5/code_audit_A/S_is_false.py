# Curated by Paata Ivanisvili
"""Inequality (S) of Proposition 4 is FALSE.  Exact rational check from the definitions (no floating point in the inequalities).
K = {3}, n = 1, mubar = ((1+a)/2) delta_1 + ((1-a)/2) delta_{-1}, mass M.  Psi_1(s) = s + 2 sqrt(s-1), because D(t,1)^2 = 1 + 4 t^2 and E_0 + E_1 = 1 + 2 t.
(S) says  X := int |v|^2 dmubar - |v|^2 <= 2 sqrt(|v|^2 - 1), that is X <= 0 or X^2 <= 4 (|v|^2 - 1)."""
from fractions import Fraction as Q
def gram_solve(rows):                                   # exact Gauss elimination
    n = len(rows); A = [r[:] for r in rows]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i] != 0); A[i], A[p] = A[p], A[i]; A[i] = [x/A[i][i] for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0: f = A[r][i]; A[r] = [x-f*y for x, y in zip(A[r], A[i])]
    return [r[-1] for r in A]
def minimizer(atoms, K):                                # atoms: list of (mass, +1 or -1), all real; v = coefficients of the minimizer of |v|, v(0) = 1, (delta v)^(k) = 0 on K
    m = max(K); mu = [sum(w*e**q for w, e in atoms) for q in range(m+1)]; d = [Q(1)]
    for q in range(1, m+1): d.append(-Q(2, q)*sum(j*mu[j]*d[q-j] for j in range(1, q+1)))
    vec = {k: [d[k-i] if i <= k else Q(0) for i in range(m+1)] for k in [0]+list(K)}; ip = lambda x, y: sum(s*t for s, t in zip(x, y))
    p = gram_solve([[ip(vec[j], vec[k]) for j in K]+[-ip(vec[0], vec[k])] for k in K]); x = [vec[0][i]+sum(pj*vec[j][i] for pj, j in zip(p, K)) for i in range(m+1)]
    n2 = ip(x, x); v = [t/n2 for t in x]
    assert v[0] == 1 and all(sum(d[k-i]*v[i] for i in range(k+1)) == 0 for k in K) and ip(v, v) == 1/n2
    # minimality: v is in span{C_0, C_k}: v = p_0 C_0 + ... by construction
    return v, d
def test(M, a, K=(3,)):
    M, a = Q(M), Q(a); at = [(M*(1+a)/2, 1), (M*(1-a)/2, -1)]; v, d = minimizer(at, K); c = sum(t*t for t in v); I = sum(w*(sum(t*e**i for i, t in enumerate(v)))**2 for w, e in at)/M; X = I-c
    viol = X > 0 and X*X > 4*(c-1); T = float(X)/2/float(c-1)**.5
    print('M = %s, a = %s: |v|^2 = %.6f, int |v|^2 dmubar = %.6f, Psi_1(|v|^2) = %.6f, T = (int-|v|^2)/(Psi_1-|v|^2) = %.5f; (S) violated (exact): %s; cost = %.4f, D(M,1) = %.4f' % (M, a, c, I, float(c)+2*float(c-1)**.5, T, viol, float(c)**.5, float(1+4*M*M)**.5)); return viol
if __name__ == '__main__':
    test(8, Q(5, 16)); test(8, Q(1, 3)); test(50, Q(1, 8)); test(100, Q(1, 11)); test(1000, Q(1, 32)); test(10**4, Q(1, 101)); test(10**6, Q(1, 1001))
