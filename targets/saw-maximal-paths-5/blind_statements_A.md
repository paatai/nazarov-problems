Curated by Paata Ivanisvili

# Blind statements A (N210, critical value and a neighbourhood above it, every dimension)

Z^d, d >= 2, nearest neighbour edges; B_n = {|x|_inf <= n}, ∂B_n = {|x|_inf = n}; N(S) = sites outside S with a neighbour in S, N[S] = S u N(S). Sites are open with probability p, independently; p_c = p_c^site(Z^d).

**Rooms.** For neighbours u, v, e = v-u, a unit vector f orthogonal to e and c in {-2,-1,0} let U_{f,c}(u,v) = {u+ae+kf : (a,k) in {0,1}x{1,2} u {c,...,c+3}x{3,...,6}} (20 sites). (There are at least two longest paths from u to v whose other sites, at least one, are in the room; this may be used.)
**Good edges.** Two open neighbours u, v form a good edge if for some f, c the set N[U_{f,c}(u,v)] contains no open sites except u and v.

**Statement 1.** For every d >= 2 there is kappa > 0 such that for every p <= p_c+kappa there is c > 0 with P_p(0 is joined to ∂B_n by an open path without good edges) <= e^{-cn} for all n >= 1.

**Statement 2.** Let d >= 2, let (w_x) be i.i.d. on Z^d with finitely many values, and p_c <= P(w_0 = max) <= p_c+kappa. Let N_n be the number of the self-avoiding paths with n sites from 0 that maximise the sum of w. There are delta > 0, n_0 with P(N_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0. *Allowed for Statement 2:* Claim M of `targets/saw-maximal-paths-2/constructor_A_part5.md` (Sections 1-4 and 6; every d >= 2, p_c <= p < 1: the conclusion holds if the one-box property (Pl) of Section 5.2 there has probability >= 1-pi for boxes of large side M(pi), for every pi > 0).

Known results on site percolation (exponential decay below p_c, Russo's formula) may be quoted. The general theorem on enhancements or diminishments (Aizenman and Grimmett 1991) may not be quoted as a black box, because its combinatorial lemma is not proved in general.
