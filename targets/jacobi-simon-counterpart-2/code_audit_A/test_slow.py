"""(c) Lemma 4: closed and open paths, differences small in l^2; one-sided against symmetrized sum.
   (c') Theorem 1 for a slowly rotating sequence that is not of bounded variation."""
import numpy as np
from jacobi_lib import *

W = {'(2-x)^2': weight([(2, 2)]), '(4-x^2)^2': weight([(2, 2), (-2, 2)]), 'x^4': weight([(0, 4)]),
     '(2-x)^4(2+x)^2': weight([(2, 4), (-2, 2)]), '(4-x^2)^4': weight([(2, 4), (-2, 4)]),
     '(x-1)^4': weight([(1, 4)]), 'x^4(4-x^2)^2': weight([(0, 4), (2, 2), (-2, 2)])}


def F1_all(A, p, q):
    """F_1(p,q) = -a0 log p + <Phi(p J_0 + q) e_0, e_0> - <Phi(J_0) e_0, e_0>, binomial formula"""
    from math import comb
    Phi, a0 = Phi_and_a0(A)
    p, q = np.asarray(p, float), np.asarray(q, float)
    val = -a0 * np.log(p)
    for k, c in enumerate(Phi):
        for j in range(0, k + 1, 2):
            val = val + c * comb(k, j) * comb(j, j // 2) * (q ** (k - j) * p ** j - (1.0 if k == j else 0.0))
    return val


t = np.random.default_rng(1)
a, b = 1 + 0.2 * t.uniform(-1, 1, 5), 0.4 * t.uniform(-1, 1, 5)
A = W['(2-x)^4(2+x)^2']
print('check of the binomial formula:', np.max(np.abs(F1_all(A, a, b) - np.array([F_period(A, [u], [v]) for u, v in zip(a, b)]))))
print('(c) A, M, E, (H - sym)/E, (H - onesided)/E')
for name, A in W.items():
    for M in (20, 40, 80, 160):
        n = np.arange(-8 * M, 8 * M + 1)
        p = 1 + 0.15 * np.exp(-(n / M) ** 2)
        q = 0.3 * np.exp(-((n - 0.8 * M) / M) ** 2)
        H = H_two_sided(A, p, q)
        pp = np.concatenate([[1.0], p, [1.0]]); qq = np.concatenate([[0.0], q, [0.0]])
        E = np.sum(np.diff(pp) ** 2) + np.sum(np.diff(qq) ** 2)
        one = np.sum(F1_all(A, pp, qq))
        shifted = np.sum(F1_all(A, pp[1:], qq[:-1]))
        sym = 0.5 * (one + shifted)
        print(f'{name:16s} {M:4d} {E:.3e} {(H - sym) / E:12.4f} {(H - one) / E:12.4f}')

print()
print("(c') p_n - 1 = c n^-s cos(n^b), q_n = 2c n^-s' sin(n^b), b < 1/2 + s: differences in l^2, infinite variation")
print('partial sums of H (two-sided truncations) minus the symmetrized sum of F_1 stay bounded')
for name in ('(4-x^2)^2', '(2-x)^4(2+x)^2', 'x^4', '(x-1)^4'):
    A = W[name]
    s, b = 0.15, 0.6
    L = 20000
    n = np.arange(1, L + 1)
    p = 1 + 0.12 * n ** (-s) * np.cos(n ** b)
    q = 0.24 * n ** (-s) * np.sin(n ** b + 0.7)
    Phi, a0 = Phi_and_a0(A)
    F1 = F1_all(A, p, q); F1s = F1_all(A, p[1:], q[:-1])
    out = []
    for m in (500, 2000, 6000, 20000):
        H = H_two_sided(A, p[:m], q[:m])
        out.append((m, H, H - 0.5 * (F1[:m].sum() + F1s[:m - 1].sum()), H - F1[:m].sum()))
    print(name, ' '.join(f'[n={m}: H={H:.3f}, H-sym={d:.4f}, H-one={e:.4f}]' for m, H, d, e in out))
