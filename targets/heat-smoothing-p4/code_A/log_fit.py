# Curated by Paata Ivanisvili
# Find an explicit pair function h with sum_{i<j} h(n_i,n_j,k_ij) = C(k) := sum_{i<j} k_ij l_k l_l, l = log n (complement pair {k,l}).
import itertools, numpy as np
rng = np.random.default_rng(2)
PAIRS = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
comp = {(0,1):(2,3),(0,2):(1,3),(0,3):(1,2),(1,2):(0,3),(1,3):(0,2),(2,3):(0,1)}
names = ["k l1 l2", "k(l1^2+l2^2)", "n1 l1^2 + n2 l2^2", "(n1+n2) l1 l2", "n1 l2^2 + n2 l1^2", "k(l1+l2)", "n1 l1+n2 l2", "n1 l2+n2 l1", "k", "n1+n2",
         "k(l1-l2)^2", "k^2/(n1n2)(..)", "n1n2/(n1+n2)", "k(n1-n2)(l1-l2)/..."]
def feats(n1, n2, k):
    l1, l2 = np.log(n1), np.log(n2)
    return [k*l1*l2, k*(l1*l1+l2*l2), n1*l1*l1+n2*l2*l2, (n1+n2)*l1*l2, n1*l2*l2+n2*l1*l1, k*(l1+l2), n1*l1+n2*l2, n1*l2+n2*l1, k, n1+n2]
A, y = [], []
for _ in range(400):
    k = rng.exponential(1.0, 6)*(rng.random(6) < .95) + 1e-3
    M = np.zeros((4,4))
    for (i,j), v in zip(PAIRS, k): M[i,j] = M[j,i] = v
    n = M.sum(1)
    y.append(sum(M[i,j]*np.log(n[comp[(i,j)][0]])*np.log(n[comp[(i,j)][1]]) for i,j in PAIRS))
    A.append(np.sum([feats(n[i], n[j], M[i,j]) for i,j in PAIRS], axis=0))
A, y = np.array(A), np.array(y)
c, res, rank, sv = np.linalg.lstsq(A, y, rcond=None)
print("rank", rank, "relative residual %.2e" % (np.linalg.norm(A@c - y)/np.linalg.norm(y)))
for nm, v in zip(names, c): print("  %+.6f  %s" % (v, nm))
