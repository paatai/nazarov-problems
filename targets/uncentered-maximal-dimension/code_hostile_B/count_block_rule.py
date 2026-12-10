"""Hostile auditor B: count admissible lattice-corner families with the BLOCK rule of Lemma B3(b) (as stated in
constructor_B.md, re-implemented here) and compare with the counts of the direct geometric test in exact_check.py.
Inside mode only.  Expected (exact_check, inside, V_*): adm_open=65528, adm_t1=130012, adm_t0=64484."""
import sys, json
import numpy as np
sys.path.insert(0, ".")
import exact_check as X

V, W, hdr = X.load(sys.argv[1])
V = np.array(V, bool)
nx, ny = V.shape
cnt = dict(adm_open=0, adm_t1=0, adm_t0=0)


def blocksum(P, i0, j0, k):            # number of V cells in the k x k block with low corner (i0, j0) (array idx)
    return P[i0 + k, j0 + k] - P[i0, j0 + k] - P[i0 + k, j0] + P[i0, j0]


for sx in (1, -1):
    for sy in (1, -1):
        Vo = V[::sx, ::sy]
        pad = 3
        Vp = np.zeros((nx + 2 * pad, ny + 2 * pad), bool); Vp[pad:-pad, pad:-pad] = Vo
        P = np.zeros((Vp.shape[0] + 1, Vp.shape[1] + 1), np.int64)
        P[1:, 1:] = Vp.astype(np.int64).cumsum(0).cumsum(1)
        for m in range(0, max(nx, ny) + 1):
            for p in range(0, nx - m):          # oriented corner = low corner of cell p; block p..p+m inside grid
                for q in range(0, ny - m):
                    ip, jq = p + pad, q + pad
                    inn = blocksum(P, ip, jq, m + 1) == (m + 1) ** 2
                    if not inn:
                        continue
                    ring = blocksum(P, ip - 1, jq - 1, m + 2) < (m + 2) ** 2      # cells p-1 .. p+m
                    ring1 = blocksum(P, ip - 1, jq - 1, m + 3) < (m + 3) ** 2     # cells p-1 .. p+m+1
                    cnt["adm_open"] += int(ring)
                    cnt["adm_t1"] += int(ring1)
                    if m >= 1:      # theta = 0 of family m: m-block in V, cells p-1..p+m meet non-V (ring)
                        cnt["adm_t0"] += int(ring)
print(json.dumps(dict(block_rule_counts=cnt)))
