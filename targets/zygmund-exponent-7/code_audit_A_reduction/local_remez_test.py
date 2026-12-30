# Curated by Paata Ivanisvili
# Evidence for the hypothesis of Theorem R (Theorem L1, checked by other auditors): adversarial search for large values of
#   Q = (1/2) log( int_W |p|^2 / int_{5W minus H} |p|^2 ),  W = [-1/2,1/2], 5W = [-5/2,5/2], |H| = rho*5, p a sum with n frequencies.
# Alternating method: H -> p = top eigenvector of the pair (G_W, G_{5W minus H}) -> H = superlevel set of |p| of measure 5 rho.
# Q increases in every step.  Claim (up to logarithms): Q <= C (n rho + 1).  A power > 1 of n rho, or a term n rho^{1/2}, would be visible.
import sys
import numpy as np
from scipy.linalg import eigh, qr

NG = 6000
x = (np.arange(NG) + 0.5)/NG*5 - 2.5
IW = np.abs(x) <= 0.5


def basis(clusters):
    """clusters: list of (frequency, size); size k means e(lam x)*polynomials of degree < k (limit of k close frequencies)"""
    cols = []
    for lam, k in clusters:
        P = np.polynomial.legendre.legvander(x/2.5, k - 1)
        cols.append(np.exp(2j*np.pi*lam*x)[:, None]*P)
    A = np.concatenate(cols, axis=1)
    Q, R, piv = qr(A, mode='economic', pivoting=True)
    r = abs(np.diag(R)); keep = r > 1e-11*r[0]
    return Q[:, keep]


def top(Q, H):
    Qc = Q[~H]; Qw = Q[IW]
    A = Qw.conj().T @ Qw; B = Qc.conj().T @ Qc + 1e-15*np.eye(Q.shape[1])
    n = A.shape[0]
    ev, V = eigh(A, B, subset_by_index=[n - 1, n - 1])
    return ev[0], abs(Q @ V[:, 0])**2


def search(Q, rho, rng, starts):
    k = max(1, int(round(rho*NG))); best = (-9, None)
    for st in range(starts):
        H = np.zeros(NG, bool)
        if st == 0: H[NG//2 - k//2: NG//2 - k//2 + k] = True
        elif st == 1: H[rng.permutation(NG)[:k]] = True
        elif st == 2: H[(np.arange(k)*NG)//k] = True
        else:
            q = rng.integers(2, 40); L = max(1, k//q)
            for a in rng.integers(0, NG, q): H[a:a + L] = True
        old = -9
        for it in range(60):
            v, a2 = top(Q, H)
            val = 0.5*np.log(v)
            if val < old + 1e-4: break
            old = val
            H = np.zeros(NG, bool); H[np.argpartition(-a2, k)[:k]] = True
        if val > best[0]:
            best = (val, int((np.diff(H.astype(int)) == 1).sum()))
    return best


def families(n, rng):
    yield 'polynomials', [(0.0, n)]
    yield 'equal spacing 0.15', [(0.15*j, 1) for j in range(n)]
    yield 'equal spacing 0.6', [(0.6*j, 1) for j in range(n)]
    m = int(round(n**0.5)); yield '%d clusters of %d, far apart' % (m, n//m), [(37.0*j, n//m) for j in range(m)]
    yield 'clusters 1,2,4,.. (gaps growing)', [(4.0*3.0**i, 2**i) for i in range(int(np.log2(n)))]
    J = int(np.log2(n)); yield 'binary tree, ratio 3', [(0.1*sum(((j >> b) & 1)*3.0**b for b in range(J)), 1) for j in range(2**J)]
    yield 'random in [0,n/2]', [(l, 1) for l in np.sort(rng.uniform(0, n/2, n))]


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    for rho in (0.01, 0.03):
        for n in (32, 64, 128, 256):
            out = []
            for name, cl in families(n, rng):
                Q = basis(cl)
                v = search(Q, rho, rng, 6 if n < 200 else 4)
                out.append('%s: %.2f (%.2f; %d)' % (name, v[0], v[0]/(n*rho + 1), v[1]))
            print('rho=%.2f n=%3d n*rho=%.2f | ' % (rho, n, n*rho) + ' | '.join(out), flush=True)
