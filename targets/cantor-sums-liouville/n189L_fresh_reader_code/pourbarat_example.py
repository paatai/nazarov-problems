# Curated by Paata Ivanisvili
# Pourbarat's example: a = phi^-3, b = phi^-2, K = C_a + lam C_b, lam = -2/phi. r = phi^-6 (2 digits of C_a, 3 of C_b). Exact count in Z[phi].
import numpy as np
from itertools import product
from mpmath import mp, mpf, sqrt, log
mp.dps = 40; phi = (1+sqrt(mpf(5)))/2
M = np.array([[0, 1], [1, 1]], dtype=object)                      # multiplication by phi in the basis 1, phi  (phi*1 = phi, phi*phi = 1+phi)
def T(m):
    v = np.array([1, 0], dtype=object); A = M if m >= 0 else np.array([[-1, 1], [1, 0]], dtype=object)
    for _ in range(abs(m)): v = A.dot(v)
    return v
val = lambda v: v[0]+v[1]*phi
assert all(abs(val(T(m))-phi**m) < mpf(10)**-25 for m in range(-9, 12))
# phi^6 tau = sum e_i (phi^{6-3i}-phi^{6-3(i+1)}), i<2,  and  -2/phi * sum f_j (phi^{6-2j}-phi^{6-2(j+1)}), j<3
A = [T(6-3*i)-T(3-3*i) for i in range(2)]; B = [-2*(T(5-2*j)-T(3-2*j)) for j in range(3)]
D = np.array(sorted({tuple(int(c) for c in sum((b*g for b, g in zip(bits, A+B)), np.array([0, 0], dtype=object))) for bits in product((0, 1), repeat=5)}), dtype=np.int64)
M6 = np.eye(2, dtype=object)
for _ in range(6): M6 = M.dot(M6)
M6 = np.array(M6, dtype=np.int64); S = np.zeros((1, 2), dtype=np.int64)
print('d_a+d_b =', float(log(2)/(3*log(phi))+log(2)/(2*log(phi))), ' digits', len(D), 'of 32, phi^6 = %.3f' % float(phi**6))
for n in range(1, 5):
    S = np.unique(((S @ M6.T)[:, None]+D[None]).reshape(-1, 2), axis=0); q = phi**(6*n)
    print('n', n, 'N_n', len(S), 'phi^{6n} %.2f' % float(q), 'N_n < phi^{6n}:', bool(len(S) < q), 'log N/log %.5f' % float(log(len(S))/log(q)))
