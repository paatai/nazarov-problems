# Curated by Paata Ivanisvili
# Hostile audit of N138, constructor A: compatibility of the explicit examples with inequalities that are proved with explicit constants,
# real form of the coefficients on (-1/2,1/2), and the mass of |f| just outside of the interval (Nazarov's theorem for Delta > 1).
import numpy as np, math
from fractions import Fraction as Fr
from construction_test import build, gk, e, X, Wt
pi = math.pi

def F(T, info, sg):
    return sum(s*e(float(R)*T)*gk(T, L, n, float(a), float(P))/n for s, (L, n, a, P, R) in zip(sg, info))

def integral(info, sg, a, b, span):
    npan = max(4, int(8*span*(b-a))+4); ed = np.linspace(a, b, npan+1); tot = 0.0
    for s0 in range(0, npan, 4000):
        p = ed[s0:s0+4001]; m = (p[1:]+p[:-1])/2; r = (p[1:]-p[:-1])/2
        tot += float(np.abs(F((m[:, None]+r[:, None]*X).ravel(), info, sg)) @ (r[:, None]*Wt).ravel())
    return tot

for alpha, K in ((Fr(1, 2), 6), (Fr(1, 4), 5)):
    lam, coef, blk, ph, info = build(alpha, K); N = len(lam)
    sg = [1 if k % 2 else -1 for k in range(K)]
    W = float(sum(coef[j]/(j+1) for j in range(N))); span = float(lam[-1])
    A = integral(info, sg, 0, 1, span); cf = np.array([float(c) for c in coef]); rk = np.arange(1, N+1)
    print(f'alpha={alpha} K={K} N={N}: int_0^1|f| = {A:.4f}, W = {W:.4f}, quotient {A/W:.4f}, Ingham/H_N bound 1/(2H_N) = {1/(2*np.sum(1/rk)):.4f}')
    # Ingham: max|a| <= 2 int|f|
    print('   max|a|/(2 int|f|) =', round(cf.max()/(2*A), 4))
    # maximal lattice runs: consecutive elements with integer gaps
    runs = [[0]]
    for j in range(1, N):
        if (lam[j]-lam[j-1]).denominator == 1: runs[-1].append(j)
        else: runs.append([j])
    prot = max(sum(cf[j]/(j+1) for j in r) for r in runs)
    print(f'   lattice runs {len(runs)}; max over runs of sum |a|/rank / (260.1 int|f|) = {prot/(260.1*A):.6f};  W/(260.1 * runs * int|f|) = {W/(260.1*len(runs)*A):.6f}')
    # real coefficients on (-1/2,1/2): a_lambda e(lambda/2) / e(R_k/2) = +- c_i/n_k with sign (-1)^{i(L+1)+l}
    dev = 0.0; j = 0
    for k, (L, n, a, P, R) in enumerate(info, 1):
        for i in range(4*n-3):
            for l in range(L):
                z = (ph[j]+(lam[j]-R)/2) % 1; want = Fr((i*(L+1)+l) % 2, 2); assert z == want; j += 1
    print('   exact: coefficient on (-1/2,1/2) = e(R_k/2) * (-1)^{i(L_k+1)+l} * c_i/n_k for all', N, 'frequencies; gaps <= 2:', max(lam[j+1]-lam[j] for j in range(N-1)) <= 2)
    # mass outside
    row = []
    for D in (Fr(1, 2**(K+1)), Fr(1, 100), Fr(1, 20), Fr(1, 5), Fr(1, 2), Fr(1)):
        x = float(D)/2; o = integral(info, sg, -x, 0, span)+integral(info, sg, 1, 1+x, span); row.append(f'Delta=1+{D}: {(A+o)/W:.3f}')
        if D == Fr(1, 2**(K+1)): assert o <= 1
    print('   int over the interval of length Delta (same centre) / W: ', ';  '.join(row))
