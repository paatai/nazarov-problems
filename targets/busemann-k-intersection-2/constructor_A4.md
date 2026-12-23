Curated by Paata Ivanisvili

# N118, part 4: corrections to part 3 and a supplement to its blind brief

`constructor_A3.md` (md5 870a209839660632e9e9d3ac586eab38) is frozen. The corrections below do not change any statement or any estimate used later.

## 1. Corrections to the proof of Theorem H (`constructor_A3.md`, Section 4)

* Step (2). The pointwise remainder bound for T(1+u) = 1 + (q-1)u + r(u) must read |r(u)| <= C(|u|^{1+s} + |u|^{q-1}) (for large |u|, r(u) grows like |u|^{q-1}, which exceeds |u|^{1+s} when q > 3).
  The L^p bound used in the proof is unchanged: ||r(Lambda h)||_p <= C(||Lambda h||_{(1+s)p}^{1+s} + ||Lambda h||_q^{q-1}) <= C ||h||_p^{1+s} for ||h||_p <= 1, because (1+s)p <= q and q-1 >= 1+s
  (recall s = min{1, q-2} and (q-1)p = q).
* Step (5). In T^2(g_j) = c_j pi_{A_j} T^2(1+h_j) the constant c_j has the sign of a_j (not necessarily c_j > 0), since T(ag) = sgn(a)|a|^{q-1} T(g). Then lambda_j = c_j / (a_j ||T^2(g_j)||_p) > 0, as used.

## 2. Supplement to `blind_statements_A3.md` (level 1), if Theorem H is to be checked blindly

Setting and definitions as in `blind_statements_A3.md` and `blind_statements_A2.md`; p = n/(n-k), dist(f) = inf_{E, a real} ||f - a rho_E^{n-k}||_p/||f||_p, T(f) = |Lambda f|^{n/k-2} Lambda f. Theorem C' of part 2 may be used.
**C3.** Let 0 < k < n/2. There is delta_0 > 0 (depending on n and k) such that dist(f) <= delta_0 implies dist(T^j(f)) -> 0 and R(T^j(f)) -> 1 as j -> infty. In particular, if K is an origin-symmetric star body for
which inf_E |K triangle E|/|K| is small and all iterates I_k^jK exist, then inf_E |I_k^jK triangle E|/|I_k^jK| -> 0.
