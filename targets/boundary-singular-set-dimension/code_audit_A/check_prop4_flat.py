# Curated by Paata Ivanisvili
# Audit of Proposition 4 in the half-space {y_d>0} (flat case), uniformity in the index.
# For a finite set E in the boundary and all odd harmonic polynomials u of degree <= n let
#     L(n) = max_u  sum_{w in E} H_u(w,2) / sum_{w in E} H_u(w,1).
# Then min_{w in E} N_u(w,1) <= log L(n), while N_u(w,R) -> (2n+d) log 2 as R -> infinity for polynomials of exact degree n.
# q(n) = log L(n) / ((2n+d) log 2) therefore bounds 1-eta from above: if q(n) stays below 1, no u has the same index n at all points of E.
import numpy as np
from mpmath import mp, mpf, matrix, binomial, log, eigsy, cholesky, inverse
mp.dps = 60
def q2(E, n):                                      # d=2: u = Im P, P real polynomial without constant term
    def M(s):
        A = matrix(n, n)
        for w in E:
            B = matrix(n, n)
            for k in range(1, n + 1):
                for j in range(1, k + 1): B[j-1, k-1] = binomial(k, j) * mpf(w)**(k - j)
            for j in range(1, n + 1):
                f = mp.sqrt(mp.pi / 2 * mpf(s)**(2*j + 2) / (2*j + 2))
                for k in range(j, n + 1): B[j-1, k-1] *= f
            A += B.T * B
        return A
    L = cholesky(M(1)); Li = inverse(L); ev = eigsy(Li * M(2) * Li.T, eigvals_only=True)
    return float(log(max(ev)) / ((2*n + 2) * log(2)))
def q3(E, n):                                      # d=3: solid harmonics r^l P_l^m(cos) cos/sin(m phi) with l-m odd
    from scipy.special import lpmv, gammaln
    gr, wr = np.polynomial.legendre.leggauss(n + 3); gr = (gr + 1) / 2; wr = wr / 2
    gc, wc = np.polynomial.legendre.leggauss(n + 3); ph = 2 * np.pi * np.arange(2*n + 4) / (2*n + 4)
    Rr, C, P = np.meshgrid(gr, gc, ph, indexing='ij'); W = (wr[:, None, None] * wc[None, :, None] * np.ones_like(P) * Rr**2).ravel()
    S = np.sqrt(1 - C**2); X0 = np.stack([(Rr*S*np.cos(P)).ravel(), (Rr*S*np.sin(P)).ravel(), (Rr*C).ravel()])
    def basis(X):
        r = np.sqrt((X**2).sum(0)) + 1e-300; c = X[2] / r; f = np.arctan2(X[1], X[0]); out = []
        for l in range(1, n + 1):
            for m in range(l - 1, -1, -2):
                v = (r / 2.0)**l * lpmv(m, l, c) * np.exp(0.5 * (gammaln(l - m + 1) - gammaln(l + m + 1)))
                out.append(v * np.cos(m * f)); 
                if m: out.append(v * np.sin(m * f))
        return np.array(out).T
    def A(s): return np.vstack([np.sqrt(W * s**3)[:, None] * basis(np.array([[w[0]], [w[1]], [0.]]) + s * X0) for w in E])
    R1 = np.linalg.qr(A(1.0), mode='r'); R2 = np.linalg.qr(A(2.0), mode='r')
    return 2 * np.log(np.linalg.norm(np.linalg.solve(R1.T, R2.T), 2)) / ((2*n + 3) * np.log(2))
print('d=2'); 
for name, E in (('E={0}', [0]), ('E={0,1/2,-1/2}', [0, .5, -.5]), ('E={0,1,-1}', [0, 1, -1]), ('E={0,1/8,-1/8}', [0, .125, -.125])):
    print('  %-18s' % name, ' '.join('n=%d: %.3f ' % (n, q2(E, n)) for n in (4, 8, 16, 32)), flush=True)
print('d=3'); tri = [(np.cos(a), np.sin(a)) for a in (0, 2*np.pi/3, 4*np.pi/3)]
for name, E in (('E={0}', [(0, 0)]), ('collinear 0,+-e1', [(0, 0), (1, 0), (-1, 0)]), ('0 and triangle', [(0, 0)] + tri), ('0 and triangle/4', [(0, 0)] + [(x/4, y/4) for x, y in tri]), ('triangle only', tri)):
    print('  %-18s' % name, ' '.join('n=%d: %.3f ' % (n, q3(E, n)) for n in (4, 8, 12, 16)), flush=True)
