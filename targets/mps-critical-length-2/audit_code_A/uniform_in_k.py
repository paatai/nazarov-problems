# Curated by Paata Ivanisvili
# Hostile audit of N138, constructor A: is the end estimate (3) uniform in k for L = 2^k, a = alpha/k, n = ceil(k/alpha^2)?
# Direct quadrature of the integral of |g_k| over (0, delta); the bound of Lemma 2(3) in the last columns.
# Second table: the same with a_k = alpha fixed (no decay); then the integral must grow like log L, which shows why a_k -> 0 is needed.
import math, numpy as np
from lemma_tests import absD, absE, integ
def row(L, n, a, ds):
    P = L+1-a; eta = a/2; h = 1/(1.5*n*P); g = lambda t: absD(n, P*t+eta)*absE(L, t)
    v = []; s = 0; last = 0
    for d in ds: s += integ(g, last, d, h); last = d; v.append(s)
    return v
ds = (0.02, 0.1, 0.5)
bd = lambda d, L, n, a: 8*(d+1/L+(a+1/n)*math.log(L+1)+(n*a)**-3)
for alpha in (0.5, 0.25, 0.1):
    print(f'alpha = {alpha}: k, int_0^delta|g_k| for delta = {ds}, bounds of (3)')
    for k in ((2, 4, 6, 8, 10, 12, 14) if alpha > 0.2 else (2, 4, 6, 8, 10)):
        L, n, a = 2**k, math.ceil(k/alpha**2-1e-9), alpha/k
        v = row(L, n, a, ds); print(f'  {k:3d}  '+'  '.join(f'{x:.4f}' for x in v)+'   | '+'  '.join(f'{bd(d, L, n, a):.3f}' for d in ds), flush=True)
print('a = 0.5 and n = 16 fixed, L = 2^k (jumps that do not tend to 0): int_0^delta|g|')
for k in (2, 4, 6, 8, 10, 12): print(f'  {k:3d}  '+'  '.join(f'{x:.4f}' for x in row(2**k, 16, 0.5, ds)), flush=True)
