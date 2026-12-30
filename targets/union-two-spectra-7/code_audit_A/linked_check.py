# Curated by Paata Ivanisvili
# Example L: special pairs P = residues (x,x,0) [classes j,j+1] and (x,-x,0) [classes j,j-1]; check density d<=2 and the
# number K of representations by points of different classes outside P.
import numpy as np
from linked import runs, build, sets
best = runs(420)
for p in (71, 191, 311):
    m, st = best[p]; C = build(p, m, st); A, B, D = sets(p, C); L = len(C)
    a = np.array(list(A)); ia = np.array(list(A.values())); b = np.array(list(B)); ib = np.array(list(B.values()))
    res = lambda v, j: np.array([(w // 1) for w in v + j * D])          # psi value of the residue representative
    pa, pb = a + ia * D, b + ib * D
    dec = lambda w: np.stack([w % (4 * p), (w // (4 * p)) % (4 * p), w // (16 * p * p)], 1)
    ra, rb = dec(pa), dec(pb)
    Z = (ra[:, None, :] - rb[None, :, :]) % p; dj = ib[None, :] - ia[:, None]
    sp = (Z[..., 2] == 0) & (Z[..., 0] != 0) & (((dj == 1) & (Z[..., 0] == Z[..., 1])) | ((dj == -1) & ((Z[..., 0] + Z[..., 1]) % p == 0)))
    diff = a[:, None] - b[None, :]; mixed = dj != 0
    u, n = np.unique(diff[mixed & ~sp], return_counts=True); us, ns = np.unique(diff[sp], return_counts=True)
    print("p=%d L=%d: special pairs per point of L1 <= %d, per point of L2 <= %d; max M on special differences %d; max multiplicity across classes outside P: %d" % (p, L, sp.sum(1).max(), sp.sum(0).max(), ns.max(), n.max()), flush=True)
