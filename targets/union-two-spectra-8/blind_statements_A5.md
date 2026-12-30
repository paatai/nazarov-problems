Curated by Paata Ivanisvili

# N132: two sets of characters with common pair sums (statements for a blind reconstruction)

Definitions and statements only. Task: prove or refute. Nothing about the proofs is given.

**Definitions.** G is an abelian group (additive). For a finite or infinite set A in G let R(A) be the supremum over d not 0 of (1/2)#{(a,a') in A x A : a - a' = d} counted as follows: R(A) <= R means that every d not 0 has at most 2R ordered representations d = a - a' with a, a' in A if A = -A, and at most R representations if A meets no -A; for this file it is enough to use: *A is a B_2-set* if a + a' = a'' + a''' (a, ..., a''' in A) implies {a,a'} = {a'',a'''}. If you need R(A) in Statement 1, state which normalization you use and what you get.
For A, B in G: r(d) = #{(a,b) in A x B : a - b = d}, A_d = {a in A : a - d in B}.

**Statement 1.** Let p be an odd prime, nu in F_p a non-square, V = Sym^2(F_p^D) (symmetric D x D matrices over F_p), A = {u u^T : u in F_p^D, u not 0}, B = {nu w w^T : w in F_p^D, w not 0}, n = #A = #B = (p^D-1)/2. Then
 (i) A and B are disjoint;
 (ii) every M not 0 in V has at most a number c(p) of representations M = a - a' with a, a' in A, where c(p) depends only on p, and the same for B; for p = 3 A and B are B_2-sets;
 (iii) r(d) <= (p+1)/2 for all d;
 (iv) if u, v in F_p^D are linearly independent, then u u^T + v v^T has equally many representations as a sum of two elements of A and as a sum of two elements of B.
 (v) Consequence: in the group algebra (orthonormal basis e_a e_b -> e_{a+b}, that is, functions on the dual group) alpha = n^{-1/2} sum_{a in A} e_a and beta = n^{-1/2} sum_{b in B} e_b satisfy ||alpha^2 - beta^2||_2^2 <= C(p)/n -> 0 as D -> infinity, although alpha and beta are orthogonal unit vectors. (Claimed: C(p) = 2p^2.)

**Statement 2.** There are infinite disjoint B_2-sets A, B in Z such that every a + a' (a, a' in A, a not a') is some b + b' (b, b' in B, b not b'), every a - a' is some b - b', and conversely (A and B exchanged).

**Statement 3.** Let A, B be B_2-sets with n elements in a group without elements of order 2, 0 < eta < 1. Consider the unordered pairs {a,a'} in A, a not a', with a + a' = b + b' for some b, b' in B, for which one of the four differences a - b, a' - b', a - b', a' - b is a d with r(d) >= eta n. Their number is at most (1/2 + 2 eta + o(1)) n^2/2 as n -> infinity (eta fixed).

**Statement 4.** Let A, B in Z be B_2-sets with n elements, and suppose that the share of the pairs {a,a'} in A, a not a', with a + a' in B + B is at least 1 - epsilon. Let X be half the diameter of A u B. Then sum_d r(d)(r(d)-1)d^2 <= C(epsilon + 1/n) n^2 X^2 with an absolute constant C.
