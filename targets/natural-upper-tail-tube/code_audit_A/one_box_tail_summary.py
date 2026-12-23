"""Curated by Paata Ivanisvili.  Summary of the runs of one_box_tail.py (seeds 1, 2; arrays kept outside the repository)."""
import numpy as np

A = np.concatenate([np.load("/tmp/audit_tube/onebox_%d.npy" % s) for s in (1, 2)])   # fields x boxes (10 x 10 boxes of side 3.2)
N = A.size
print("boxes: %d, mean %.4f, variance %.4f" % (N, A.mean(), A.var()))
print("k, #{N>=k}, P{N>=k}, -log P/k, -log P/k^1.5")
for k in range(1, A.max() + 1):
    c = int((A >= k).sum())
    p = c / N
    print("%d %9d %.3e %7.3f %7.3f" % (k, c, p, -np.log(p) / k, -np.log(p) / k**1.5))
G = A.reshape(-1, 10, 10)
print("joint tails: P{N1>=k,N2>=k}/P{N>=k}^2 for boxes at centre distance 3.2*j (periodic), j=1,2,3")
for k in (1, 2, 3):
    p = (G >= k).mean()
    print(k, ["%.3f" % (((G >= k) & (np.roll(G, j, 1) >= k)).mean() / p**2) for j in (1, 2, 3)])
print("sums over blocks: variance/mean for one box and for the whole torus:", "%.3f %.3f" % (A.var() / A.mean(), A.sum(1).var() / A.sum(1).mean()))
