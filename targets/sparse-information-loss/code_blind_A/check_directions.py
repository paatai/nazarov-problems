# Curated by Paata Ivanisvili
# Blind reconstruction A, target sparse-information-loss: the dyadic paraproduct Pi_b (T1 = b in BMO, T*1 = 0) with b built
# from the chains R_0, ..., R_N, for the pair (sigma_0, w_2) of Example 1, n = 1, in both directions.
# Theorem 3(c): the norm from L^2(sigma) to L^2(w) grows like N if K = 2^N;  Theorem A(a) for the adjoint operator
# (which has T1 = 0 and T*1 = b): the norm from L^2(w) to L^2(sigma) stays bounded.  Evidence only.
from check_haar_full import Tree

print("N K | Pi_b: L2(sigma)->L2(w): on 1_H, norm | Pi_b: L2(w)->L2(sigma): on 1, norm | A_S (check of symmetry)")
for N, K in ((2, 4), (3, 2), (3, 4), (3, 6), (3, 8), (4, 2), (4, 3), (4, 4), (4, 5), (5, 2), (5, 3), (5, 4)):
    t = Tree(N, K)
    it = 12 if t.cnt[K] > 5e5 else 40
    a = t.sparse(it=it, para=True)
    b = t.sparse(it=it, para=True, reverse=True)
    c = t.sparse(it=it)[1], t.sparse(it=it, reverse=True)[1]
    print("%d %d | %.3f %.3f | %.3f %.3f | %.3f %.3f" % (N, K, a[0], a[1], b[0], b[1], c[0], c[1]), flush=True)
