"""Numerical cross-check of the main theorem by the sum rule itself (evidence only; the proof uses Theorem 6 of the sheet).
A = (x - sqrt 2)^6.  Partial sums over dyadic blocks of the local densities h_n of H_A (Nazarov-Peherstorfer-Volberg-
Yuditskii, formula (10)) for the Szego images of
  alpha_n  = 2 c0 r_n cos(pi n/4)                      (Lukic's conditions hold)
  alpha'_n = alpha_n - c0^3 r_n^3 cos(3 pi n/4)        (three-wave correction)
with r_n = (n+1)^(-s).  Expected for s = 0.14: block sums grow by 2^(1-6s) = 1.117 for alpha, shrink by 2^(1-8s) = 0.920
for alpha'."""
import sys
import numpy as np
sys.path.insert(0, '../../jacobi-simon-counterpart-2/code_audit_A')
from jacobi_lib import weight, H_density

A = weight([(2 ** 0.5, 6)])


def geronimus(al):
    """half-line: alpha_{-1} = -1; returns p[1..M-1], q[0..M-1] (site n: b_{n+1}, bond (n-1,n): a_n)"""
    a = np.concatenate([[0.0], [-1.0], al])          # a[k+2-... ] : alpha_k = a[k+1]
    M = (len(al) - 1) // 2
    n = np.arange(M)
    q = (1 - a[2 * n]) * a[2 * n + 1] - (1 + a[2 * n]) * a[2 * n - 1]      # b_{n+1}: alpha_{2n-1}, alpha_{2n}, alpha_{2n-2}
    q[0] = (1 - a[0]) * a[1] if False else (1 - (-1.0)) * al[0] - 0.0      # alpha_{-1} = -1: b_1 = 2 alpha_0
    p = np.ones(M)
    k = np.arange(1, M)
    p[1:] = np.sqrt((1 - a[2 * k - 2]) * (1 - a[2 * k - 1] ** 2) * (1 + a[2 * k]))      # a_k: alpha_{2k-3}, alpha_{2k-2}, alpha_{2k-1}
    return p, q


def check_moments():
    """Szego map: int x^k d gamma = int (2 cos t)^k d mu; compare <e0,J^k e0> with <d0,(C+C*)^k d0> for a random alpha"""
    rng = np.random.default_rng(1)
    L = 40
    al = 0.5 * rng.uniform(-1, 1, L)
    al[-6:] = 0
    p, q = geronimus(al)
    M = len(q)
    J = np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1)
    r = np.sqrt(1 - al ** 2)
    n = L
    L_, M_ = np.zeros((n, n)), np.zeros((n, n))
    for j in range(0, n - 1, 2):
        L_[j:j + 2, j:j + 2] = [[al[j], r[j]], [r[j], -al[j]]]
    M_[0, 0] = 1.0
    for j in range(1, n - 1, 2):
        M_[j:j + 2, j:j + 2] = [[al[j], r[j]], [r[j], -al[j]]]
    if n % 2:
        L_[n - 1, n - 1] = 1
    else:
        M_[n - 1, n - 1] = 1
    C = L_ @ M_
    X = C + C.T
    v, w = np.zeros(M), np.zeros(n)
    v[0], w[0] = 1, 1
    err = 0
    a, b = v.copy(), w.copy()
    for k in range(1, 12):
        a, b = J @ a, X @ b
        err = max(err, abs(a[0] - b[0]))
    return err


if __name__ == '__main__':
    print('Szego map check, moments 1..11 of a random real alpha: max error %.1e' % check_moments())
    s, c0 = 0.14, 0.35
    n = np.arange(2 ** 20 + 1)
    r = (n + 1.0) ** (-s)
    al = 2 * c0 * r * np.cos(np.pi * n / 4)
    alc = al - c0 ** 3 * r ** 3 * np.cos(3 * np.pi * n / 4)
    out = {}
    for name, x in (('alpha', al), ("alpha'", alc)):
        p, q = geronimus(x)
        h = H_density(A, p, q)
        cs = np.cumsum(h)
        ks = [2 ** j for j in range(8, 20)]
        blocks = [cs[2 * k] - cs[k] for k in ks]
        out[name] = blocks
        print(name, 'block sums:', ' '.join('%.5f' % b for b in blocks))
        print(name, 'ratios   :', ' '.join('%.4f' % (blocks[i + 1] / blocks[i]) for i in range(len(blocks) - 1)))
    print('predicted ratios: alpha %.4f, alpha\' %.4f' % (2 ** (1 - 6 * s), 2 ** (1 - 8 * s)))
