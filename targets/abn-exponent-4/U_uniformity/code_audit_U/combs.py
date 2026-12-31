# Curated by Paata Ivanisvili
# Own exact values E(S,Sigma) = log 1/delta for dual combs: (i) the example after Theorem U10: S = q intervals [i,i+rho], Sigma = N intervals [m,m+1/2]; limit q -> infinity = trigonometric polynomials with N terms on an arc of length rho;
# (ii) U12(a): S = Q pieces of length b with gaps b (tau = 1), Sigma = N intervals: growth of E in N and in b|Sigma|.
import math, numpy as np, mpmath as mp
from flint import arb, acb, acb_mat, ctx
import exact as ex
ctx.prec = 160
def nodes(I, H):
    X = []
    for a, b in I:
        c = (b-a)*H; n = int(1.65*c+14+3*math.sqrt(c)); A, B = arb(a), arb(b)
        for x, w in ex.gl(n): X.append(((A+B)/2+(B-A)/2*x, ((B-A)/2*w).sqrt()))
    return X
ex.nodes = nodes
E = lambda S, Q: -math.log(ex.delta(S, Q))
def Epoly(N, rho):                                  # -log(1-lambda_0), matrix sin(pi rho(m-n))/(pi(m-n))
    mp.mp.dps = 40; A = mp.matrix(N, N)
    for i in range(N):
        for j in range(N): A[i, j] = mp.mpf(rho) if i == j else mp.sin(mp.pi*rho*(i-j))/(mp.pi*(i-j))
    return float(-mp.log(1-max(mp.eigsy(A, eigvals_only=True))))
if __name__ == '__main__':
    print('(i) E(S,Sigma); pi*b*|Sigma| = pi rho N/2; lower bound of the text pi rho (N-1) - O(log N)')
    for rho, N in ((.5, 4), (.5, 7), (.3, 7), (.3, 12)):
        L = Epoly(N, rho); print(f'  rho={rho} N={N}: q = 2, 4, 8, 14: {[round(E([(i, i+rho) for i in range(q)], [(m, m+.5) for m in range(N)]), 3) for q in (2, 4, 8, 14)]}; polynomials (q = infinity) {L:.3f}; pi b|Sigma| = {math.pi*rho*N/2:.3f}, pi rho(N-1) = {math.pi*rho*(N-1):.3f}, pi rho(N-1)-L = {math.pi*rho*(N-1)-L:.3f}, log(2+N) = {math.log(2+N):.2f}', flush=True)
    print('  growth: (pi rho (N-1) - E_poly)/log(2+N) for rho = .1, N = 10, 30, 90:', [round((math.pi*.1*(N-1)-Epoly(N, .1))/math.log(2+N), 3) for N in (10, 30, 90)])
    print('(ii) S = Q pieces of length 1 with gaps 1 (tau = 1), Sigma = N pieces of length s with gaps G:')
    for Q, N, s, G in ((3, 3, .4, .6), (6, 3, .4, .6), (10, 3, .4, .6), (4, 4, .4, .6), (4, 8, .4, .6), (4, 12, .4, .6), (8, 8, .4, .1), (8, 8, .2, .3)):
        e = E([(2.*i, 2.*i+1) for i in range(Q)], [(i*(s+G), i*(s+G)+s) for i in range(N)]); print(f'  Q={Q} N={N} s={s} gap={G}: E = {e:.3f}, T = {Q*N*s:.1f}, b|Sigma| = {N*s:.1f}, E/(b|Sigma|+N log(2+N+b|Sigma|)) = {e/(N*s+N*math.log(2+N+N*s)):.3f}', flush=True)
