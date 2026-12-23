# Curated by Paata Ivanisvili
# Hostile audit A, target semi-one-sided-2 (N134): exhaustive check of the combinatorial part of Theorem R.
# F runs over ALL unions of cells [i/M,(i+1)/M) with |F|>=1/2, for four heads with (G); all quantities are exact on the grid Z/M.
# Checked: at most one bad index, and for every good index a shift t in (1/D_j)Z with |e(-k_j t)-1|^2>=phi and |F n (F-t)|>=phi^2/4.
import numpy as np
from math import gcd
from functools import reduce
def run(ks, M):
    D = [reduce(gcd, ks[j:]) for j in range(len(ks))]; assert all(M % d == 0 for d in D)
    idx = np.arange(1 << M, dtype=np.int64); bits = ((idx[:, None] >> np.arange(M)) & 1).astype(np.int8)
    bits = bits[bits.sum(1)*2 >= M]; phi = bits.mean(1)
    A = np.stack([(bits*np.roll(bits, -s, axis=1)).mean(1) for s in range(M)], 1)
    u = np.stack([A[:, (M//d)*np.arange(d)].mean(1) for d in D], 1)          # u_j = average of A over (1/D_j)Z/Z
    bad = np.zeros(len(bits), int); ok = True
    for j in range(1, len(ks)):
        d, k = D[j], ks[j-1]; s = (M//d)*np.arange(d); w = np.abs(np.exp(-2j*np.pi*k*s/M)-1)**2
        avg = (A[:, s]*w).mean(1); assert (avg >= 2*u[:, j]-2*(u[:, j-1]-u[:, j])-1e-12).all()
        b = u[:, j-1]-u[:, j] > phi**2/2+1e-12; bad += b
        good = ((w[None, :] >= phi[:, None]-1e-12) & (A[:, s] >= phi[:, None]**2/4-1e-12)).any(1)
        ok &= bool((good | b).all())
    return len(bits), np.bincount(bad), ok
for ks, M in (([1, 2, 4, 8], 16), ([2, 6, 12], 12), ([1, 3, 6, 12], 12), ([3, 9, 18], 18)):
    n, c, ok = run(ks, M); print('K =', ks, ' grid', M, ': sets', n, ', number of bad indices -> count', c.tolist(), ', good shifts exist:', ok)
