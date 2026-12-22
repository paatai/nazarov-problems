# Audit check of the exponent n-1 (numerical evidence only), independent of Sections 5-8 of constructor_A.md.
# rho_N(n) = inf { rho : some harmonic polynomial P of degree <= N in R^n has P(0) > 0 and P <= 0 on {x in B: |x_perp| >= rho} }.
# Averaging over rotations about the x_1-axis, P may be taken axisymmetric.  By duality rho <= rho_N iff a probability
# measure off the tube annihilates the axisymmetric solid harmonics phi_1..phi_N.  Primal simplex method in multiprecision
# arithmetic for   min sum_j |sum_x y_x phi_j(x)|,  y >= 0, sum y = 1   (j = 1..N).
# Optimum 0  <=>  a probability measure off the tube annihilates degrees 1..N  <=>  rho <= rho_N.
import sys
import time
import numpy as np
import gmpy2
from gmpy2 import mpfr, sqrt

gmpy2.get_context().precision = 500
ZERO, ONE = mpfr(0), mpfr(1)


def columns(N, n, rho, dens):
    """grid off the tube (tube boundary, unit sphere, a few interior points) and basis values, multiprecision."""
    pts = []
    rho = mpfr(rho)
    L = sqrt(1 - rho * rho)
    m = dens * N + 30
    for i in range(m):
        t = gmpy2.cos(gmpy2.const_pi() * (2 * i + 1) / (2 * m))
        pts.append((L * t, rho))
    th0 = gmpy2.asin(rho)
    for i in range(m):
        th = th0 + (gmpy2.const_pi() - 2 * th0) * (1 - gmpy2.cos(gmpy2.const_pi() * i / (m - 1))) / 2
        pts.append((gmpy2.cos(th), gmpy2.sin(th)))
    nu2 = n - 2
    cols = []
    for (x, y) in pts:
        r2 = x * x + y * y
        # solid harmonics G_j = r^j g_j(cos): (j+n-2) G_{j+1} = (2j+n-2) x G_j - j r^2 G_{j-1}
        G = [ONE, x]
        for j in range(1, N):
            G.append(((2 * j + nu2) * x * G[j] - j * r2 * G[j - 1]) / (j + nu2))
        cols.append(G[1:N + 1] + [ONE])
    A = np.empty((N + 1, len(cols)), dtype=object)
    for k, c in enumerate(cols):
        for j in range(N + 1):
            A[j, k] = c[j]
    return A


def phase1(A, eps=mpfr(10) ** -70, maxit=6000):
    """min l1 norm of the first N rows; the last row is sum y = 1."""
    N = A.shape[0] - 1
    M = A.shape[1]
    # start: column 0 basic with y = 1; artificials s_j e_j with s_j = -sign(A[j,0])
    k0 = M // 4
    sg = [(-1 if A[j, k0] > 0 else 1) for j in range(N)]
    basis = [('a', j, sg[j]) for j in range(N)] + [('x', k0)]
    # B = [diag(sg) , A[:N,k0]; 0, 1];  B^{-1} = [diag(sg), -diag(sg) A[:N,k0]; 0, 1]
    Binv = np.empty((N + 1, N + 1), dtype=object)
    Binv[:, :] = ZERO
    for j in range(N):
        Binv[j, j] = mpfr(sg[j])
        Binv[j, N] = -sg[j] * A[j, k0]
    Binv[N, N] = ONE
    xb = Binv[:, N].copy()
    cb = np.array([ONE] * N + [ZERO], dtype=object)
    for it in range(maxit):
        obj = sum(cb * xb)
        if obj < eps:
            return obj, it
        pi = cb.dot(Binv)
        red = -(pi.dot(A))                       # reduced costs of the columns x (cost 0)
        k = min(range(M), key=lambda i: red[i])
        best = ('x', k)
        val = red[k]
        for j in range(N):                       # artificials +-e_j, cost 1
            for s in (1, -1):
                rc = 1 - s * pi[j]
                if rc < val:
                    val, best = rc, ('a', j, s)
        if val > -eps:
            return obj, it
        if best[0] == 'x':
            d = Binv.dot(A[:, best[1]])
        else:
            d = Binv[:, best[1]] * best[2]
        rr = None
        ir = -1
        for i in range(N + 1):
            if d[i] > eps:
                q = xb[i] / d[i]
                if rr is None or q < rr:
                    rr, ir = q, i
        if ir < 0:
            return None, it
        xb = xb - rr * d
        xb[ir] = rr
        row = Binv[ir] / d[ir]
        for i in range(N + 1):
            if i != ir and d[i] != 0:
                Binv[i] = Binv[i] - d[i] * row
        Binv[ir] = row
        cb[ir] = ZERO if best[0] == 'x' else ONE
        basis[ir] = best
    return obj, maxit


def rhoN(N, n, lo, hi, steps, dens):
    for _ in range(steps):
        mid = (lo + hi) / 2
        obj, it = phase1(columns(N, n, mid, dens))
        if obj is not None and obj < mpfr(10) ** -60:
            lo = mid
        else:
            hi = mid
            last = obj
    return (lo + hi) / 2, last


if __name__ == '__main__':
    n = int(sys.argv[1])
    print('n, N, rho_N, rho_N*log N, 1/rho_N, smallest positive l1 violation met, seconds', flush=True)
    for N in [int(s) for s in sys.argv[2].split(',')]:
        t = time.time()
        q, last = rhoN(N, n, 0.05, 0.95, 9, 3)
        print(n, N, '%.4f' % q, '%.3f' % (q * np.log(N)), '%.3f' % (1 / q), '%.2e' % float(last), '%.0f' % (time.time() - t), flush=True)
