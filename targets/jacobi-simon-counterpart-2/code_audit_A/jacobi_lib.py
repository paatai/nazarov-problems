"""Independent implementation for the audit of target jacobi-simon-counterpart-2 (N149).

Polynomials are numpy coefficient arrays, lowest degree first.  A Jacobi matrix acts by
J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1}; the array p[n] is the entry between e_{n-1} and e_n.
"""
import numpy as np
from math import comb
from numpy.polynomial import polynomial as P


def catalan(m):
    return comb(2 * m, m) // (m + 1)


def moment(j):
    """(1/pi) int_{-2}^2 t^j sqrt(4-t^2) dt"""
    return 0 if j % 2 else 2 * catalan(j // 2)


def Phi_and_a0(A):
    """Phi (constant term 0) and a0 of the source paper, from the definition of Phi'."""
    A = np.asarray(A, float)
    d = len(A) - 1
    dPhi = np.zeros(d + 2)
    for k, ak in enumerate(A):
        dPhi[k + 1] += ak
        for j in range(k):                       # (t^k - z^k)/(t-z) = sum_j t^j z^(k-1-j)
            dPhi[k - 1 - j] -= ak * moment(j)
    a0 = sum(ak * moment(k) for k, ak in enumerate(A))
    return P.polyint(dPhi), a0


def weight(roots_mult, c=1.0):
    """c * prod (x - r)^m"""
    A = np.array([c], float)
    for r, m in roots_mult:
        for _ in range(m):
            A = P.polymul(A, [-r, 1.0])
    return A


def diag_poly(Phi, p, q, periodic=False):
    """Diagonal of Phi(J).  J has size len(q); entries p[1..n-1] (p[0] is the wrap-around entry if periodic)."""
    n = len(q)
    K = len(Phi) - 1
    if periodic:
        # unfold: use a cyclic matrix of size L*n large enough that no word wraps around
        L = 1
        while L * n <= 2 * K + 2:
            L += 1
        p2, q2 = np.tile(p, L), np.tile(q, L)
        N = L * n
        M = np.diag(q2).astype(float)
        for i in range(N):
            M[i, (i - 1) % N] += p2[i]
            M[(i - 1) % N, i] += p2[i]
        R = np.zeros((N, N))
        I = np.eye(N)
        for c in Phi[::-1]:
            R = R @ M + c * I
        return np.diag(R)[:n].copy()
    # banded Horner: B[k+K][i] = entry (i, i+k)
    B = np.zeros((2 * K + 3, n))
    c0 = K + 1
    up = np.zeros(n)
    up[:-1] = p[1:n]            # entry (i,i+1) = p[i+1]
    lo = np.zeros(n)
    lo[1:] = p[1:n]             # entry (i,i-1) = p[i]
    for c in Phi[::-1]:
        # B <- J B : (JB)(i,i+k) = q_i B(i,i+k) + up_i B(i+1,i+k) + lo_i B(i-1,i+k)
        C = B * q
        # B(i+1,(i+1)+(k-1))
        sh = np.zeros_like(B)
        sh[1:, :-1] = B[:-1, 1:]
        C += sh * up
        sh = np.zeros_like(B)
        sh[:-1, 1:] = B[1:, :-1]
        C += sh * lo
        C[c0] += c
        B = C
    return B[c0]


def H_two_sided(A, p, q):
    """H_A of the two-sided matrix with p_j, q_j (j = 0..n-1) and free coefficients elsewhere."""
    Phi, a0 = Phi_and_a0(A)
    K = len(Phi) + 2
    n = len(q)
    pp = np.concatenate([np.ones(K), p, np.ones(K)])
    qq = np.concatenate([np.zeros(K), q, np.zeros(K)])
    # add another margin so that the ends of the finite section are not seen
    pp = np.concatenate([np.ones(K), pp, np.ones(K)])
    qq = np.concatenate([np.zeros(K), qq, np.zeros(K)])
    d = diag_poly(Phi, pp, qq)
    d0 = diag_poly(Phi, np.ones_like(pp), np.zeros_like(qq))
    return -a0 * np.sum(np.log(p)) + np.sum((d - d0)[K:-K])


def H_density(A, p, q):
    """array of h_n (two-sided), n = 0..len(q)-1 plus margins; used for partial sums"""
    Phi, a0 = Phi_and_a0(A)
    K = len(Phi) + 2
    pp = np.concatenate([np.ones(2 * K), p, np.ones(2 * K)])
    qq = np.concatenate([np.zeros(2 * K), q, np.zeros(2 * K)])
    d = diag_poly(Phi, pp, qq) - diag_poly(Phi, np.ones_like(pp), np.zeros_like(qq))
    lp = np.concatenate([np.log(pp)[1:], [0.0]])
    h = -a0 * lp + d
    return h[K:-K]


def F_period(A, p, q):
    """F_N(Y) from the definition (coefficient side): p = (p_1..p_N), q = (q_1..q_N)"""
    Phi, a0 = Phi_and_a0(A)
    N = len(q)
    d = diag_poly(Phi, np.asarray(p, float), np.asarray(q, float), periodic=True)
    d0 = diag_poly(Phi, np.ones(N), np.zeros(N), periodic=True)
    return -a0 * np.sum(np.log(p)) + np.sum(d - d0)


def discriminant(p, q):
    """Delta_Y as polynomial coefficients (trace of the one-period transfer matrix)."""
    N = len(q)
    # u_{n+1} = ((z-q_n) u_n - p_n u_{n-1})/p_{n+1}
    M = [[np.array([1.0]), np.array([0.0])], [np.array([0.0]), np.array([1.0])]]
    for n in range(N):
        pn, pn1 = p[n], p[(n + 1) % N]
        T = [[np.array([-q[n], 1.0]) / pn1, np.array([-pn / pn1])], [np.array([1.0]), np.array([0.0])]]
        M = [[P.polyadd(P.polymul(T[i][0], M[0][j]), P.polymul(T[i][1], M[1][j])) for j in range(2)] for i in range(2)]
    return P.polyadd(M[0][0], M[1][1])
