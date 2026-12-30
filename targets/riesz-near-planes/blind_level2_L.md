Curated by Paata Ivanisvili

# Level 2 for the blind reconstruction of Theorems K and L (statements of key lemmas, no proofs)

n is one of m = floor(s), k = m+1; Z = the closed set of all limits of normalized states of nice reflectionless measures (state S = (lambda, sigma), sigma = mass at infinity). m_r(z) = int (1+|y-z|/r)^{-s-1} dnu(y).
F_n = compact set of the states (c_n H^n|_{W'}, 0), W' a linear subspace of dimension n; fl_n(S) = distance from S to F_n in a fixed metric. (NM): Z contains no state (c H^m|_{W'}, 0), dim W' = m. r_0 = 2^{-N_1} is a fixed small scale factor.

**Corollary A.** Let S = (lambda, sigma) in Z, lambda != 0, supp lambda in an n-dimensional affine subspace, and n = m, or n = k and (NM). Then liminf_{r->0} log lambda(B(z,r))/log r >= n for lambda-almost every z.

**Lemma B (most scales are flat, uniformly).** Let n = m, or n = k and (NM). For all d_1 > 0, e_1 > 0 there is N_* such that for all N >= N_* and all S = (lambda, sigma) in Z with supp lambda in an n-dimensional affine subspace
  int_{|z|<=2} #{0 <= i < N : fl_n(S^{z, r_0^i}) >= d_1} dlambda(z) <= e_1 N.
(No statement is made that the DENSITY stays almost constant: only the number of the bad scales is small.)

For a cube Q with centre c_Q and side l let m(Q) = m_l(c_Q) and h(Q)^2 = inf_W m(Q)^{-1} int (dist(y,W)/l)^2 (1+|y-c_Q|/l)^{-s-3} dnu(y), W over all n-dimensional affine subspaces.

**Lemma C (decay of the heights at flat scales).** One can fix r_0, depending only on s and d, such that for every e_2 > 0 there are d_1, w_1 > 0 with: if h(Q) <= w_1 and fl_n(nu^{x,l}) <= d_1 for some x in Q, then nu({z in Q : h(Q'(z)) > h(Q)/2}) <= e_2 m(Q), Q'(z) = the subcube of side r_0 l that contains z.

**Lemma D (blocks).** Let n = m, or n = k and (NM). For d_1, e_1 > 0 and N >= N_*(d_1,e_1) there is w_3 > 0 such that h(Q) <= w_3 implies int_Q #{0 <= i < N : fl_n(nu^{z, r_0^i l}) >= d_1} dnu(z) <= C e_1 N m(Q), C = C(s,d).

**Proposition E (planes persist, in a weak sense).** Let n = m, or n = k and (NM). For every e_3 > 0 there is w > 0, depending only on s, d, e_3, such that: if nu is w-close to an n-plane at (z_0,q), then there is a Borel set G in B(z_0, C q), C = C(d), with nu(G) > 0 and limsup_{r->0} |log m_r(z)/log r - n| <= e_3 for z in G.
(So one does not need to stay close to F_n at all scales; the exponent of m_r is enough for Theorem K (b).)
