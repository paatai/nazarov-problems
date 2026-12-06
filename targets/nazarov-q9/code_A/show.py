import numpy as np, sys
from dyadic_lp import solve_lp, weak_ratio

D = int(sys.argv[1]); A = D
tau = np.load(f'best_D{D}.npy')
lp, leaf = solve_lp(D, A, tau)
r, MX, X = weak_ratio(D, A, leaf)
print('LP ratio', 1 / lp, 'true', r, 'mass', leaf.sum())
N = 1 << D
print('tau:', ''.join('%d' % (t % 10) if t >= 0 else '-' for t in tau))
for a in range(A + 1):
    m = leaf[a]
    if m.sum() > 1e-9:
        nz = np.nonzero(m > 1e-9)[0]
        print(f'a={a}: total {m.sum():.4f}; support {len(nz)} leaves:', [(int(p), round(float(m[p]) * N, 3)) for p in nz][:40])
print('MX min', MX.min())
