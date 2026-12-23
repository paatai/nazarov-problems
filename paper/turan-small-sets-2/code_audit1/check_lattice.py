"""Paper audit 1: Proposition 2.6 (lattice inequality with holes).
(a) The proof is executed step by step with mpmath: H, D, R = HD, the coefficients r_k, theta, and the claims
    deg R <= N, R(w_j) = 0, r_j = 0 for j in J, r_0 = theta, sum r_k^2/2 <= 8 n theta, theta >= (n/8) beta^(-4#J).
(b) The exact best constant K(w,J) = sup |f(0)|^2 / sum_{k<=N, k not in J} |g(k/N)|^2 is computed from a Gram matrix
    and compared with 16n/theta (what the proof gives) and with 128 beta^(4#J) (what is stated).
Evidence only; no proof depends on it."""
import random
from mpmath import mp, mpf, mpc, matrix, cosh, cos, pi, lu_solve, qr, e as E1, sqrt, fsum, acosh
mp.dps = 60
beta = 128*E1/pi

def cheb(k, z):                      # T_k(z), complex z
    a, b = mpf(1), z
    if k == 0: return a
    for _ in range(k-1): a, b = b, 2*z*b-a
    return b

def mult(a, b):                      # product in the Chebyshev basis
    c = [mpf(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b):
            c[i+j] += x*y/2; c[abs(i-j)] += x*y/2
    return c

def integral(a): return a[0]

def run(n, N, lam, J, rnd):
    w = [cosh(l/N) for l in lam]
    # orthonormal basis (1, sqrt2 T_1, ...) of degree < 4n; null space of the evaluation conditions
    m = 4*n
    A = matrix(m, m)                 # columns: conjugate evaluation vectors, then random vectors -> QR
    for j in range(n):
        for k in range(m):
            v = cheb(k, w[j])*(sqrt(2) if k else 1)
            A[k, j] = mp.conj(v)
    for j in range(n, m):
        for k in range(m): A[k, j] = mpf(rnd.random())-mpf('0.5')
    Q, _ = qr(A)
    H = [mpf(0)]*(2*m-1)
    for i in range(n, m):            # orthonormal basis of the orthogonal complement = polynomials vanishing at the w_j
        phi = [Q[k, i]*(sqrt(2) if k else 1) for k in range(m)]
        # check: vanishes at w_j
        bar = [mp.conj(x) for x in phi]
        p = mult(phi, bar)
        for k in range(len(p)): H[k] += p[k].real
    d = m-n
    assert abs(integral(H)-d) < mpf(10)**-25
    grid = [cos(pi*t/400) for t in range(401)]
    Hv = [fsum(H[k]*cheb(k, x) for k in range(len(H))) for x in grid]
    assert min(Hv) > -mpf(10)**-20 and max(Hv) <= 8*n
    J = sorted(J); h = len(J)
    if h:
        G = matrix(h, h); b = matrix(h, 1)
        TJ = {j: [mpf(0)]*j+[mpf(1)] for j in J}
        HT = {j: mult(H, TJ[j]) for j in J}
        for a_, i in enumerate(J):
            b[a_] = integral(HT[i])
            for b_, j in enumerate(J): G[a_, b_] = integral(mult(HT[i], TJ[j]))
        q = lu_solve(G, b)
        D = [mpf(1)]+[mpf(0)]*max(J)
        for a_, j in enumerate(J): D[j] -= q[a_]
    else: D = [mpf(1)]
    R = mult(H, D)
    assert len(R)-1 <= N
    th = R[0]
    scale = max(abs(x) for x in R)
    for z in w: assert abs(fsum(R[k]*cheb(k, z) for k in range(len(R)))) < mpf(10)**-20*scale*max(1, abs(cheb(len(R), z)))
    for j in J: assert abs(R[j]) < mpf(10)**-20*scale
    assert fsum(x*x for x in R[1:])/2 <= 8*n*th*(1+mpf(10)**-20)
    assert th >= mpf(n)/8*beta**(-4*h)
    # exact constant
    ks = [k for k in range(1, N+1) if k not in J]
    M = matrix(n, n)
    V = [[cheb(k, z) for z in w] for k in ks]
    for a_ in range(n):
        for b_ in range(n): M[a_, b_] = fsum(mp.conj(v[a_])*v[b_] for v in V)
    one = matrix([mpf(1)]*n)
    K = fsum(x.real for x in lu_solve(M, one))
    assert K <= 16*n/th*(1+mpf(10)**-15), (K, 16*n/th)
    return K, 16*n/th, 128*beta**(4*h), th

rnd = random.Random(7)
stat = {}
cases = 0
for n in (1, 2, 3):
    for extra in (0, 1, 3*n, 8*n):
        N = 8*n+extra
        cap = N-8*n+2
        for kind in ('imag', 'real', 'complex', 'cluster', 'large'):
            for Jk in ('empty', 'first', 'last', 'multiples', 'all', 'random'):
                if kind == 'imag': lam = [mpc(0, rnd.uniform(-3*N, 3*N)) for _ in range(n)]
                elif kind == 'real': lam = [mpc(rnd.uniform(-6, 6), 0) for _ in range(n)]
                elif kind == 'complex': lam = [mpc(rnd.uniform(-6, 6), rnd.uniform(-3*N, 3*N)) for _ in range(n)]
                elif kind == 'cluster':
                    c = rnd.uniform(-3*N, 3*N); lam = [mpc(0, c+rnd.uniform(-1, 1)) for _ in range(n)]
                else: lam = [mpc(0, rnd.uniform(-1e4, 1e4)) for _ in range(n)]
                if Jk == 'empty': J = set()
                elif Jk == 'first': J = set(range(1, min(cap, 1+cap//2)+1))
                elif Jk == 'last': J = {cap}
                elif Jk == 'multiples': J = set(k for k in range(1, cap+1) if k % 2 == 0)
                elif Jk == 'all': J = set(range(1, cap+1))
                else: J = set(k for k in range(1, cap+1) if rnd.random() < 0.4)
                K, P, S, th = run(n, N, lam, J, rnd); cases += 1
                key = len(J)
                a = stat.setdefault(key, [mpf(0), mpf(0), 0])
                a[0] = max(a[0], K); a[1] = max(a[1], P); a[2] += 1
print('cases', cases, '- all assertions of the proof hold')
print(' #J  cases   largest exact constant K    largest 16n/theta      stated 128 beta^(4#J)')
for h in sorted(stat): print(f'{h:3d} {stat[h][2]:5d}   {mp.nstr(stat[h][0],6):>20s}   {mp.nstr(stat[h][1],6):>20s}   {mp.nstr(128*beta**(4*h),4):>20s}')
