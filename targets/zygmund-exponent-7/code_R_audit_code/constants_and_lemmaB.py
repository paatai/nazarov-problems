# Curated by Paata Ivanisvili
# (A) exact check of all numerical inequalities used in I.1-I.6 of constructor_A.md, for many real n >= 1.
# (B) Lemma B: numerical check of   av D_l = sum over ordered l-tuples prod|c|^2 G   (Cauchy-Binet + Andreief),
#     of the selection inequality  min_T sum |c_l|^2 dist(e_l,T)^2 <= av D_{m+1}/av D_m,
#     and of formula (2) (Parseval in x_0).
import itertools
import math
from fractions import Fraction as Fr
import numpy as np

K2 = 2**15


def partA():
    bad = []
    ns = [Fr(1) + Fr(i, 7) for i in range(0, 60)] + [Fr(10**k) + Fr(1, 3) for k in range(1, 8)] + [Fr(1) + Fr(1, 10**9)]
    for n in ns:
        eps = 1/(K2*n); M = 512*math.ceil(n); m = math.floor(16*n)
        th = Fr(1, 1000)
        M0 = math.ceil(math.log2(float(1/eps)) - 1e-12); q = 320*M0
        checks = {
            'eps < theta': eps < th,
            '2 M eps <= 1/16': 2*M*eps <= Fr(1, 16),
            '4 M eps <= 1/8': 4*M*eps <= Fr(1, 8),
            'not selected: 32 n <= M/16': 32*n <= Fr(M, 16),
            'P >= 1/2': 1 - Fr(1, 8) - Fr(1, 16) - Fr(1, 8) >= Fr(1, 2),
            'dim V <= m, m+1 > 16n': m + 1 > 16*n,
            '15/16*1/2 >= 1/4': Fr(15, 32) >= Fr(1, 4),
            'windows inside 2r': 1 + Fr(2*M0, q) + Fr(3, q) <= 2,
            '5/q <= 1/64': Fr(5, q) <= Fr(1, 64),
            '3 theta < 1/100, 2 theta <= 1/500': 3*th < Fr(1, 100) and 2*th <= Fr(1, 500),
            'eps <= 1/500 (range of rho nonempty)': eps <= Fr(1, 500),
            'case (beta): 1-theta-eps/4 >= 1/2': 1 - th - eps/4 >= Fr(1, 2),
            '2^M0 eps >= 1 (steps of Lemma C)': 2**M0*eps >= 1,
            'terminal case': float(Fr(1, K2)) + math.sqrt(1/K2) <= 0.5,
        }
        for k, v in checks.items():
            if not v: bad.append((float(n), k))
    print('(A) failed inequalities:', bad if bad else 'none', '; values of n tested:', len(ns))


def partB(seed=0):
    rng = np.random.default_rng(seed)
    K, m = 7, 3
    lam = np.sort(rng.choice(np.arange(0, 60), K, replace=False)).astype(float)
    c = rng.normal(size=K)*np.exp(rng.normal(size=K)*1.5) + 1j*rng.normal(size=K)
    s1 = 0.05
    # inner products (1/s1) int_0^{s1} e(lam_i x) conj e(lam_j x) dx
    d = lam[:, None] - lam[None, :]
    H = np.where(d == 0, 1, (np.exp(2j*np.pi*d*s1) - 1)/np.where(d == 0, 1, 2j*np.pi*d*s1))
    w = abs(c)**2

    def G(idx): return np.linalg.det(H[np.ix_(idx, idx)]).real

    def avD(l): return math.factorial(l)*sum(np.prod(w[list(S)])*G(list(S)) for S in itertools.combinations(range(K), l))
    # direct average of the Gram determinants of v_s = f(.+s) in L^2(T) by Gauss-Legendre quadrature
    gl, wg = np.polynomial.legendre.leggauss(8)
    pts = s1*(gl + 1)/2; wg = wg/2

    def direct(l):
        tot = 0
        for ii in itertools.product(range(len(pts)), repeat=l):
            B = c[None, :]*np.exp(2j*np.pi*np.outer(pts[list(ii)], lam))
            tot += np.prod(wg[list(ii)])*np.linalg.det(B @ B.conj().T).real
        return tot
    for l in (1, 2, 3):
        print('(B) av D_%d: formula %.10e  quadrature %.10e' % (l, avD(l), direct(l)))
    ratio = avD(m + 1)/avD(m)
    best = None; mean = 0
    for S in itertools.combinations(range(K), m):
        S = list(S); A = H[np.ix_(S, S)]; b = H[:, S]     # b_{lj} = <e_l, e_{S_j}>, A_{ij} = <e_{S_i}, e_{S_j}>
        a = np.linalg.solve(A.T, b.T).T                   # projection of e_l: sum_j a_{lj} e_{S_j}
        dist2 = 1 - (a*b.conj()).sum(1).real
        val = (w*np.maximum(dist2, 0)).sum()
        weight = np.prod(w[S])*G(S)
        mean += math.factorial(m)*weight*val
        if best is None or val < best[0]: best = (val, S)
    print('(B) selection: min over T = %.6e, weighted mean = %.6e, av D_{m+1}/av D_m = %.6e' % (best[0], mean/avD(m), ratio))
    # formula (2)
    S = best[1]; A = H[np.ix_(S, S)]
    # projection coefficients: Pi e_l = sum_j a_{lj} e_{S_j},  sum_j a_{lj} <e_{S_j}, e_{S_i}> = <e_l, e_{S_i}>
    coef = np.linalg.solve(A.T, H[:, S].T).T
    x = np.linspace(0, s1, 401); x0 = np.arange(512)/512
    err = np.zeros((len(x0), len(x)), complex)
    ex = np.exp(2j*np.pi*np.outer(lam, x))
    resid = ex - coef @ ex[S]
    err = (c[None, :]*np.exp(2j*np.pi*np.outer(x0, lam))) @ resid
    print('(B) formula (2): double mean = %.6e, sum |c|^2 dist^2 = %.6e' % (np.trapezoid((abs(err)**2).mean(0), x)/s1, best[0]))


if __name__ == '__main__':
    partA()
    for s in range(3): partB(s)
