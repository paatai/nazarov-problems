# Statement D: best constant for given (a, G), compared with (C_0(n+1))^(2N-1), C_0 = 64e/pi.
# For fixed a, G the best constant is 1/lambda_min of the Schur complement of the quadratic form
#   Q(u) = sum_W |g_l|^2 + (n+1) sum_dG |u_l|^2     on the variables u_l, l in G and dG.
import random
from mpmath import mp, mpf, mpc, matrix, log, sqrt, e, pi, exp, lu_solve, eighe
mp.dps = 50
C0 = 64*e/pi
random.seed(1)


def best(a, G):
    n = len(a)-1
    dG = sorted({l for j in G for l in range(j-n, j+n+1)}-set(G))
    W = sorted({l for j in G for l in range(j-n, j+1)})
    var = list(G)+dG
    pos = {l: i for i, l in enumerate(var)}
    m, N = len(var), len(G)
    B = matrix(len(W), m)
    for r, l in enumerate(W):
        for k in range(n+1):
            B[r, pos[l+k]] += a[k]
    Q = B.H*B
    for i in range(N, m):
        Q[i, i] += n+1
    A11 = Q[0:N, 0:N]
    A12 = Q[0:N, N:m]
    A22 = Q[N:m, N:m]
    S = matrix(N, N)
    X = matrix(m-N, N)
    for c in range(N):
        col = lu_solve(A22, A12.H[:, c])
        for i in range(m-N):
            X[i, c] = col[i]
    S = A11-A12*X
    S = (S+S.H)/2
    return 1/min(eighe(S, eigvals_only=True))


def unit(a):
    s = sqrt(sum(abs(x)**2 for x in a))
    return [x/s for x in a]


def from_roots(z):
    p = [mpc(1)]
    for r in z:
        q = [mpc(0)]*(len(p)+1)
        for i, c in enumerate(p):
            q[i+1] += c
            q[i] -= r*c
        p = q
    return unit(p)


worst = {}
viol = trials = 0
for n in range(1, 6):
    for N in range(1, 6):
        for rep in range(8):
            kind = rep % 4
            if kind == 0:
                a = unit([mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n+1)])
            elif kind == 1:      # all roots at one point of the circle
                a = from_roots([exp(2j*pi*mpf(random.random()))]*n)
            elif kind == 2:      # roots close to each other on the circle
                c = random.random()
                a = from_roots([exp(2j*pi*(c+mpf(random.gauss(0, 0.02)))) for _ in range(n)])
            else:                # roots of unity (sparse polynomials)
                a = from_roots([exp(2j*pi*mpf(k)/n) for k in range(n)])
            if rep < 4:
                G = list(range(N))
            else:
                G = sorted(random.sample(range(0, n*N+1), N))
            K = best(a, G)
            bound = (C0*(n+1))**(2*N-1)
            trials += 1
            viol += K > bound
            r = float(log(K)/log(bound))
            worst[(n, N)] = max(worst.get((n, N), -9), r)
print("Statement D: %d cases, violations: %d" % (trials, viol))
print("max of log(best constant)/log(bound):")
for n in range(1, 6):
    print("  n=%d: " % n+"  ".join("N=%d %.3f" % (N, worst[(n, N)]) for N in range(1, 6)))
