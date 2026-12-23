# Curated by Paata Ivanisvili
# Hostile audit A2 of N187. (1) Angle between P_{n-1} and e^{iDx}P_{n-1}, D=Kn, in L^2(3I): cos -> 1 as n grows (so some loss from J to J^eps
# is needed in Theorem 6(b)); the same quotient with I_1 on the left stays bounded.  (2) Negative control: 0 and 2^i with multiplicity 2^i/K,
# cut at EVERY gap (not the recipe): the constant A1 of (b) grows with the number of scales; the recipe keeps it near 1.
import sys, time
from split_check import gram, block, topeig, constants, groups
t0 = time.time()
if sys.argv[1] == 'angle':
    for K in (8.0, 16.0):
        for n in (4, 8, 12, 16, 24):
            Xi = [(0.0, n), (K*n, n)]; bits = 500+40*n; ow = [0]*n+[1]*n
            G3 = gram(Xi, -1.0, 2.0, bits); G1 = gram(Xi, -0.75, 1.75, bits)
            c = topeig(block(G3, ow).solve(G3))[0]-1; q = topeig(G3.solve(block(G1, ow)))[0]
            print('K=%4.1f n=%2d  cos(angle in L2(3I)) = %.4f   sup (|v1|^2+|v2|^2 on I_1)/(|v1+v2|^2 on 3I) = %.4f' % (K, n, c, q), flush=True)
else:
    for K in (2.0, 3.0):
        for M in (3, 4, 5, 6):
            Xi = [(0.0, 1)]+[(float(2**i), int(round(2**i/K))) for i in range(1, M+1) if round(2**i/K) >= 1]; N = sum(m for _, m in Xi)
            A1, A2, e = constants(Xi, [[x] for x, _ in Xi], (0.0, 1.0), 1.0); gr = groups(Xi, 1.0)[0]; B1, B2, e2 = constants(Xi, gr, (0.0, 1.0), 1.0)
            print('0, 2^i (mult 2^i/%g), i<=%d, N=%2d: cut everywhere A1=%.3g A2=%.3g | recipe: %d group(s), A1=%.3f A2=%.3f' % (K, M, N, A1, A2, len(gr), B1, B2), flush=True)
print('time %.0f s' % (time.time()-t0))
