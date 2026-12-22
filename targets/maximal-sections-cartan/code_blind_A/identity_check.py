# Curated by Paata Ivanisvili
# Check of the identity l_m(B) = 0 for B(u) = mean over C_u of G(F(v)) (d_u F(v))^2, d_u F(v) = 3 sqrt6 tr(v^2 u), for m = 1, 2
# and G(s) = 1, s^2, s^4.  Means of homogeneous polynomials over spheres are computed by Gauss-Hermite quadrature (exact up to rounding).
# B is an even polynomial in s = F(u); it is recovered from its values, and l_m is applied to it.
import itertools, math, sys
import numpy as np


def basis(m):
    """orthonormal basis of traceless Hermitian 3x3 matrices, m = 1 (real) or 2 (complex); the first two are diagonal"""
    B = [np.diag([1, -1, 0]) / math.sqrt(2) + 0j, np.diag([1, 1, -2]) / math.sqrt(6) + 0j]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for z in ([1] if m == 1 else [1, 1j]):
            M = np.zeros((3, 3), complex)
            M[i, j], M[j, i] = z, np.conj(z)
            B.append(M / math.sqrt(2))
    return np.array(B)


def means(m, psi, powers):
    """s = F(u) and the means over C_u of F(v)^a (d_u F)^2, u = diagonal unit vector at angle psi"""
    B = basis(m)
    u = math.cos(psi) * B[0] + math.sin(psi) * B[1]
    w = -math.sin(psi) * B[0] + math.cos(psi) * B[1]
    N = 3 * m + 1
    E = np.concatenate([[w], B[2:]])                       # orthonormal basis of u^perp
    s = math.sqrt(6) * np.trace(u @ u @ u).real
    T3 = np.einsum('aij,bjk,cki->abc', E, E, E).real * math.sqrt(6)
    Q = np.einsum('aij,bjk,ki->ab', E, E, u).real * 3 * math.sqrt(6)
    kmax = max(powers)
    x, wt = np.polynomial.hermite_e.hermegauss((3 * kmax + 4) // 2 + 1)
    wt = wt / wt.sum()
    res = np.zeros(len(powers))
    rest = N - 3
    g3 = np.array(list(itertools.product(range(len(x)), repeat=3)))
    for idx in itertools.product(range(len(x)), repeat=rest):
        X = np.concatenate([x[g3], np.tile(x[list(idx)], (len(g3), 1))], axis=1)
        W = wt[g3].prod(1) * wt[list(idx)].prod()
        F = np.einsum('abc,pa,pb,pc->p', T3, X, X, X, optimize=True)
        D = np.einsum('ab,pa,pb->p', Q, X, X, optimize=True)
        for i, a in enumerate(powers):
            res[i] += (W * F ** a * D ** 2).sum()
    out = []
    for i, a in enumerate(powers):
        deg = 3 * a + 4                                    # E |g|^deg for a Gaussian vector in R^N
        mom = 1.0
        for q in range(0, deg, 2):
            mom *= N + q
        out.append(res[i] / mom)
    return s, out


def ell(m, c):
    """l_m of the even polynomial sum c_k s^(2k)"""
    c = list(c) + [0] * 5
    if m == 1:
        return c[0] - sum(ck / (2 * k - 1) for k, ck in enumerate(c) if k)
    return c[0] - 2 * c[1]


if __name__ == '__main__':
    powers = [0, 2, 4] if len(sys.argv) > 1 else [0, 2]
    for m in (1, 2):
        pw = powers if m == 1 else [0, 2]
        deg = 4                                            # number of coefficients in s^2
        pts = [means(m, p, pw) for p in np.linspace(0.05, 0.5, deg + 2)]
        S = np.array([p[0] for p in pts])
        A = np.array([[s ** (2 * k) for k in range(deg)] for s in S])
        for i, a in enumerate(pw):
            y = np.array([p[1][i] for p in pts])
            c, r, _, _ = np.linalg.lstsq(A, y, rcond=None)
            print('m = %d, G = s^%d: B(s) = %s  fit error %.1e   l_m(B) = %.2e   (size %.2e)'
                  % (m, a, ' + '.join('%.6f s^%d' % (ck, 2 * k) for k, ck in enumerate(c)), abs(A @ c - y).max(), ell(m, c), abs(c).max()))
