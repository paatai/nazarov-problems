"""The dyadic model of a tau-Leja sequence on the circle (exploration for the proof).
Binary tree of depth L.  A point sits at a leaf.  The potential of a point at leaf x, seen from leaf y, is
d(x,y) - 1 (d = number of common edges from the root; d(x,x) = L+1), normalised to mean 0 over y.
Rule: choose any leaf whose potential Phi is <= min Phi + s ("tau-Leja with slack s").
Phi(y) = sum_{levels k=1..L-1} n_k(y) + 2 n_L(y) - t, n_k(y) = number of points in the level-k subtree of y.
deficit(T) = m(T) - min_{leaves} (inner score of T)  for every subtree T.
Prints, per height, the largest deficit and the largest sibling imbalance |m0-m1| ever seen."""
import sys
import numpy as np
L = int(sys.argv[1]); steps = int(sys.argv[2]); s = float(sys.argv[3]); rule = sys.argv[4]; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
rng = np.random.default_rng(seed)
n = 1 << L
cnt = [np.zeros(1 << k, int) for k in range(L + 1)]
def scores():
    # inner score of every leaf relative to every level: compute minimal inner score per subtree bottom-up
    low = cnt[L].astype(float) * 2                       # inner score of the leaf node itself (height 0): 2 n_L, relative to parent
    mins = [None] * (L + 1)
    mins[L] = np.zeros(1 << L)                           # height 0: inner score 0
    cur = 2. * cnt[L]
    for k in range(L - 1, -1, -1):                       # node at level k, children at level k+1
        child = cur.reshape(-1, 2)
        mins[k] = child.min(1)
        cur = mins[k] + cnt[k]                           # contribution of level k count when seen from above
    return mins
maxdef = np.zeros(L + 1); maximb = np.zeros(L + 1)
base = np.zeros(n)                                       # Phi for all leaves, updated incrementally
lev = np.arange(n)
for t in range(steps):
    m = base.min()
    adm = np.nonzero(base <= m + s)[0]
    if rule == 'random':
        x = int(rng.choice(adm))
    elif rule == 'last':
        x = int(adm[-1])
    elif rule == 'bad':                                  # among a sample, maximise the depth of the next minimum
        cand = adm if len(adm) <= 24 else rng.choice(adm, 24, replace=False)
        best, x = np.inf, int(cand[0])
        for c in cand:
            u = lev ^ c
            d = np.where(u == 0, L + 1, L - np.floor(np.log2(np.maximum(u, 1))) )  # common edges from the root
            v = (base + d - 1).min()
            if v < best: best, x = v, int(c)
    u = lev ^ x
    d = np.where(u == 0, L + 1, L - np.floor(np.log2(np.maximum(u, 1))))
    # check: d for leaves sharing k edges from the root is k
    base = base + d - 1
    for k in range(L + 1): cnt[k][x >> (L - k)] += 1
    if t % 7 == 0 or t < 200:
        mins = scores()
        for k in range(L + 1):
            h = L - k
            maxdef[h] = max(maxdef[h], (cnt[k] - mins[k]).max() if h > 0 else 0)
            if k > 0:
                c = cnt[k].reshape(-1, 2); maximb[h + 1 if h + 1 <= L else L] = max(maximb[min(h + 1, L)], np.abs(c[:, 0] - c[:, 1]).max())
print(f"L={L} steps={steps} s={s} rule={rule}: final min Phi {base.min():.1f}")
print("  height h      :", " ".join("%5d" % h for h in range(1, L + 1)))
print("  max deficit   :", " ".join("%5.1f" % maxdef[h] for h in range(1, L + 1)))
print("  max |m0-m1|   :", " ".join("%5.1f" % maximb[h] for h in range(1, L + 1)), " (imbalance of the two children of a node of height h)")
