Curated by Paata Ivanisvili

# N210, Version B: own proof (Part 1) and check of Section 6 of the hostile audit (Part 2)

Tuesday 22 December 2026, started 12:39 PT. Part 1 was written (12:43 PT) before `audit_hostile_A.md` was opened; later I only added the reference for the input (U) and the last remark of Part 1. The task message named three ingredients in one line ("blocks of the infinite cluster, two disjoint connections, several insertions"), so Part 1 is not a blind reconstruction from the statement alone.

## Verdict

| Question | Answer |
|---|---|
| Version B | **TRUE**, with two different proofs: the auditor's (checked here, with Lemma L) and Part 1 (checked by nobody else yet) |
| Section 6 of the audit | **VALID WITH FIX**. The argument is correct; there is no GAP after three corrections: F1, F2 (wording) and **F3: the imported estimate (I2) is false in the uniform form in which it is quoted**; the proof needs only a special case, which is true. A complete proof of this case is in Part 3 |
| Other imported facts, for SITE percolation and all p > p_c^site(Z^d), d >= 3 | confirmed in the sources in the quoted form |
| Laws for which maximal paths contain other sites | covered (their Lemmas 5.1, 5.2; Steps 2, 3 and 5 of Part 1) |
| d = 2 | not contained as written; true after two small changes, and contained in Part 1: **the statement holds for every d >= 2** |

**Version B.** Let d >= 3 and let the w_x be i.i.d. with finitely many values and p_c^site(Z^d) < P(w_0 = max) < 1. Then there is delta > 0 with P( |Pi_max^(n)| <= 2^{delta n} ) <= exp(-delta n^{(d-1)/d}) for all large n.

# Part 1. Own proof (also for d = 2)

*Open* = weight max. p = P(open), C_inf = the infinite open cluster (it exists and is unique). For a finite connected set H, bH is its outer boundary, as in `blind_reconstruction_A.md`; a *-connected set is as there. For a path s let def(s) be the sum of max - w_x over s. Let D_1 > 0 be the difference of the two largest values and D_2 the difference of the largest and the smallest one.

**Input (U).** For z in Z^d and N in N let B_z be the box Nz+[0,N)^d, and B'_z, B''_z the boxes with the same centre and the sides 5N, 7N. U_N(z): any two open connected subsets of B'_z of diameter at least N/4 are connected by an open path in B''_z. *For p > p_c^site(Z^d) we have N^d P(U_N(0) fails) -> 0.* (For d >= 3 this follows from the fact (I1) in Part 2 and from Lemma L in Part 3, with an exponential rate: except with probability (5N)^d e^{-aN/8} all sites of B'_z that are joined to distance N/8 lie in C_inf, and except with probability C(5N)^{2d} e^{-aN} any two of them are joined in B''_z. Diameters are taken in the sup-norm.)

**Step 1: good blocks.** For a site x let w^x be the configuration in which x is made non-open. Call z *good* if (g1) U_N(z) holds for w and for w^x, for every x in B''_z, and (g2) B_z contains an open connected set of diameter at least N/4. Then eps_N = P(z is not good) -> 0 as N -> infinity: since w^x has the law of w given that x is not open, the probability that (g1) fails for some x is at most |B''_z| P(U_N fails)/(1-p); and (g2) holds with probability tending to 1, because C_inf meets the middle of B_z with probability tending to 1. The event depends only on the sites in B''_z. So a given set of u blocks contains at least u/2 bad ones with probability at most 2^u eps_N^{c u}, c = c(d). We fix N such that all sums below converge; N depends on d and p.
If z, z' are neighbours and good, then the sets in (g2) for z and z' are connected in B''_z. So the infinite cluster G of good blocks (it exists and is unique for small eps_N, and all components of its complement are finite) belongs to C_inf: *(1.1) for z in G every open connected set of diameter at least N/4 in B'_z is contained in C_inf.*

**Step 2: few non-open sites.** Let kappa > 0. With probability at least 1-exp(-c kappa n^{(d-1)/d}) every maximal path has at most kappa n^{(d-1)/d} non-open sites. Indeed, by S14' (or directly: the outer boundaries of the sets reached from 0 with at most j non-open sites, j = 1,...,m-1, are disjoint non-open cut sets; van den Berg-Kesten) there is a path with n sites and less than m non-open sites, except with probability (1-theta(p))^{m-1}. For a maximal path pi D_1 #{non-open sites} <= def(pi) <= D_2 m. (Here it is used that there are finitely many values.)

**Step 3: large sets that avoid C_inf.** *There are kappa, c > 0 such that with probability at least 1-exp(-c n^{(d-1)/d}) there is no connected set D containing 0 with |D| = ceil(n/4), D n C_inf empty, and at most kappa n^{(d-1)/d} non-open sites.*
*Proof.* Let DD be the set of the blocks that meet D. It is connected, and |DD| >= n/(4N^d). Let z in DD n G. If D has no non-open site in B'_z, then the component of D n B'_z that contains a site of B_z is open and reaches the boundary of B'_z; by (1.1) it lies in C_inf, a contradiction. So |DD n G| <= 5^d kappa n^{(d-1)/d}. Let H_1,...,H_h be the components of the complement of G that meet DD. For small kappa sum|H_i| >= n/(8N^d). Let beta_i be the set of the blocks in H_i that have a neighbour in bH_i. As H_i is a component of the complement of G, bH_i is contained in G, so the blocks in beta_i are bad. beta_i is *-connected (the inner boundary of a finite connected set towards infinity), and |beta_i| >= |bH_i|/(2d) >= |H_i|^{(d-1)/d}/(2d). Since G is connected and infinite, all neighbours of H_i in G are in bH_i. So if DD passes from H_i to a block in G, this block is adjacent to beta_i. Hence the union V of DD n G and of all beta_i is *-connected. The number of bad blocks in V is at least sum|H_i|^{(d-1)/d}/(2d) >= (sum|H_i|)^{(d-1)/d}/(2d) >= c_N n^{(d-1)/d}, and for small kappa this is more than half of |V|. V contains the block of 0 or surrounds it. So the number of possible V with |V| = u is at most u C^u, and the claim follows by summation over u >= c_N n^{(d-1)/d}. QED

**Step 4: ears.** *With probability at least 1-e^{-cn} the following holds for all y in C_inf with |y|_1 <= n and all integers m in [n/2,n]: there are at least 2^{delta n} open paths with m sites that start at y.*
*Proof.* Let gamma be a shortest path in C_inf from y to a site at distance m-1 in C_inf. It has no shortcuts. Its first half meets at least m/(2N^d) blocks, which form a connected set. By a union bound over y and over connected sets of blocks at least half of them are good, except with probability e^{-cn}. Let z be such a good block, not one of the at most 2*7^d blocks near the two end points of gamma, and let x be a site of gamma in B_z. Let gamma_1, gamma_2 be the parts of gamma before and after x. The pieces of gamma_1 and gamma_2 next to x inside B'_z have diameter at least N. So by (g1) for w^x they are connected by an open path in B''_z that does not contain x. Let b be the first site of this path in gamma_2 and a the last site before b in gamma_1. The part between a and b is an *ear*: its interior does not meet gamma. The interior is not empty, since gamma has no shortcuts. As gamma is a shortest path, the part gamma[a,b] is not longer than the ear, which has at most W = |B''_z| sites.
We select good blocks z_1,...,z_r, r = floor(c n), with disjoint boxes B''_z, such that the indices of the sites x_j in gamma differ by more than 2W, and r W <= m/8. For a subset S of {1,...,r} we replace gamma[a_j,b_j] by the ear for all j in S. We get an open path in C_inf with at least m sites; we keep the first m sites. Different S give different paths: let j be the smallest index in which S and S' differ; the paths agree up to a_j, and the next sites differ, because one of them is in gamma and the other one is not. This happens at a position of at most m/2+W+rW < m. QED

**Step 5: conclusion.** Let none of the exceptional events occur. Let pi be a maximal path, A the set of its non-open sites, O = {open sites} u A, C' the component of 0 in O. *Every path with n sites from 0 in O is maximal* (Theorem R). |A| <= kappa n^{(d-1)/d} by Step 2. If C' did not meet C_inf, the first ceil(n/4) sites of pi would contradict Step 3. So let sigma be a shortest path in C' from 0 to C_inf, y its end point. By Step 3 it has at most ceil(n/4) sites, and y is its only site in C_inf. For every open path tau in C_inf from y with m = n-|sigma|+1 sites the union of sigma and tau is a path with n sites in O, hence maximal. By Step 4 there are at least 2^{delta n} of them. QED

**What is used.** Uniqueness of the infinite cluster; (U) for site percolation; the van den Berg-Kesten inequality; *-connectedness of the inner boundary. The dimension enters only through (U) and the exponent. For d = 2 and p > p_c^site(Z^2) (U) holds as well: if two open connected sets of diameter N/4 in B' are not connected in B'', then there is a *-connected set of non-open sites of diameter at least cN, and p_c^site(Z^2) + p_c^{*site}(Z^2) = 1 with exponential decay below p_c^* . So **the statement holds for every d >= 2.** Where the law has infinitely many values, Step 2 is the only step that does not work as written.
*Remark (added later; not needed for N210).* Step 2 can be adapted to every law that is bounded below. Let v_x = max - w_x. Choose e > 0 so small that with probability close to 1 no site x of B''_z has 0 < v_x < e, and add this to the definition of a good block. The number of sites of a maximal path with v_x >= e is at most def(pi)/e, and Step 3 holds with "sites with v_x >= e" in place of "non-open sites".

# Part 2. Check of Section 6 of `audit_hostile_A.md`

Read: Section 6 (md5 of the file f8ef5d4218ebbba65f8b9d917ebfbdb6). It is a summary; the proof is in `code_audit_A/extension_all_p.md` (md5 1cc7a058fc16299ffef62d905c466ddd), so I checked that note line by line. I did not read `constructor_A.md` or the other sections of the audit.

## 2.1 The imported facts

Sources opened: Grimmett and Marstrand 1990 (text on the first author's page), Section 1 and Section 5; Kesten and Zhang 1990 (abstract, Section 1). [GM, p. 440]: "We shall work throughout this paper with ... site percolation on the d-dimensional hypercubic lattice". The abstract of [KZ] begins: "We consider standard (Bernoulli) site percolation on Z^d". The theorem of [GM] (d >= 3): p_c equals the limit of the critical probabilities of the slabs, and so the one of the half-space.

| Fact | Form in the source | Result |
|---|---|---|
| (I1) 0 joined to distance r, finite cluster: e^{-ar} | [GM, Section 5(b)], for p_c < p < 1 | agrees |
| (I2) x, y in infinite clusters, not joined in the smallest box that contains x+Lambda(K), y+Lambda(K): e^{-aK} | [GM, (5.1)], with exactly this box, "for all M"; the sketch of the proof says "uniformly in u, v, j and x" | the quotation is accurate, but **the statement is false if a does not depend on x-y**, see F3 |
| (I3) n <= size of C(0) < infinity: exp(-a n^{(d-1)/d}) | [GM, Section 5(c)], for p > p_c, from [KZ, Corollary 3] | agrees. (My copy of [KZ] is badly legible at Corollary 3; I compared the abstract, which has the same bound for p above the critical value of the half-space, and [GM]) |
| (I4) none of j consecutive sites on an axis in an infinite cluster: C e^{-aj} | [GM, proof of (5.7)] (disjoint slabs orthogonal to the axis) | agrees |

So nothing is transferred from bond to site percolation, and block theorems of the type of Antal-Pisztora or Pisztora are not used.

## 2.2 Step by step

| Step | Verdict | What I checked |
|---|---|---|
| Statement in Section 6 | VALID WITH FIX | F1 below |
| Definition of good blocks | VALID | the event depends on B''_z only, since a site is far as soon as it is joined to distance exactly r <= K |
| Lemma 3.1, (G2) | VALID WITH FIX (F3) | (I2) is used only for |x-y| <= 3K; with Lemma L (margin K between the cubes B'_z and B''_z) the estimate holds; U for w^v does not depend on the state of v, hence the factor 1/q; union over the M sites v |
| Lemma 3.1, (G1) | VALID | the coupling of p_1 < p gives P_p(I(A) fails) <= p/(p-p_1) P_{p_1}(A fails), also if A itself fails; the event is decreasing in N, so it holds for all N with positive probability; ergodicity |
| Lemma 3.2 | VALID | blocks with distance >= 5 are independent; at most (2de)^v connected sets; the sum over v |
| 4.1 | VALID | n > M forces the geodesic to leave B'_z; the exit site has distance >= K from s_i |
| 4.2 | VALID | Menger with separating sites allowed in g and in gamma; v in g; v = s_i; (K-2)/2 >= ceil(K/4) for K >= 8; far sites are taken in B'_z |
| 4.3 | VALID | Case 1; Case 2 with one common site w (the path that contains w is {w}); no site of gamma outside [i_1,i_2] lies in R_z or in g; the bound by M uses D(s_i) = i-1 |
| 4.4 | VALID | the new pieces lie in disjoint boxes and replace disjoint intervals; the intersection of gamma* with g_z is h_z; gamma* has at least n sites because D(s_n) = n-1; positions |
| 4.5 | VALID | at most one of the d-1 >= 2 vectors e is excluded; the inserted sites have positions <= n; different J give different sets of sites |
| 4.6, Theorem X(b) | VALID | D is unbounded on an infinite cluster; (I3) |
| Lemma 5.1 | VALID | the maximal paths of w' are the maximal paths of w that contain S; sigma is the first one for both; at most (en/k)^k sets S in sigma; weight p^{-|S|} |
| Lemma 5.2 | VALID | the sites next to {T <= j} are closed with T = j+1, so the sets are disjoint; van den Berg-Kesten |
| 5.3 | VALID | the product gives exp(-a m^2/4); so t = A n^{(d-1)/(2d)} suffices and the factor of Lemma 5.1 is e^{o(n^{(d-1)/d})} |
| 5.4 (P(max) >= 1-q_0(d)) | VALID if items 3.3, 3.4 of `constructor_A.md` hold as quoted | the sums are correct; not needed any more, see Theorem R in `blind_reconstruction_A.md` |
| Consequence in Section 1 of the note | VALID | with the verified equivalence of the conjecture and (Sat) |
| "contains Theorem 1(b) and Corollary 2 and replaces them" | VALID WITH FIX | F2 below |

## 2.3 The three corrections

**F1.** The statement in Section 6 has to say that w_0 takes finitely many values, as Corollary Y does; the proof uses that the largest value is isolated (c_T > 0) and that the law is bounded below. (By the remark in Part 1 "bounded below" is enough.)
**F2.** In Theorem X the constants c and n_0 depend on p, and the proof gives no uniformity for p -> 1. Theorem 1(b) has constants that depend on d only. So for the sheet: state Version B for each law, and keep one sentence for P(w_0 = max) >= 1-q_0(d) with constants depending only on d (Theorem R).
**F3.** *(I2) cannot hold with a constant a = a(d,p) for all x, y.* Let y = x+Le_1. The box D is a tube of length L+2K+1 with cross-sections of (2K+1)^{d-1} sites. If one of the L-1 cross-sections between x and y is completely closed, then x and y are not joined in D. For fixed K and L -> infinity this has probability tending to 1, while x and y lie in infinite clusters with probability at least theta(p)^2 (Harris). So the probability in (I2) has a lower limit of at least theta(p)^2 for every K. (In the sketch in [GM] the connection probability inside a shell is not bounded below uniformly if the shell is much longer than wide. Their own application is not affected: there the distance is at most a constant plus twice the margin.) *Correction:* in Section 2 of the note replace (I2) by Lemma L below, or restrict it to |x-y| <= 3K. The note uses it once, in Lemma 3.1, for x, y in B'_z, where |x-y| <= 3K. So no other line changes.

## 2.4 The case d = 2

The note does not contain it: [GM] is for d >= 3, and 4.5 needs a third direction. Both can be changed. (1) For p > p_c^site(Z^2) the facts (I1), (I3), (I4), and (I2) for |x-y| <= 3K, are classical: each of the four events forces a *-connected set of closed sites of diameter at least cr, c n^{1/2}, cj or cK that meets a region of polynomial size, and the closed sites are subcritical for *-connectedness. (2) In 4.5 replace the detour of two sites by the choice between two internally disjoint paths in the square g_z from a to b; they exist because a square grid of side >= 2 is 2-connected. The rest does not change. In Part 1 the dimension is not used at all, apart from (U).

## 2.5 Comparison of the two proofs

They agree in the idea that uniqueness must survive the closing of one site, and differ in the rest. The auditor leads the geodesic through an open cube and uses a small detour there; Part 1 uses an "ear" at the geodesic directly, without cube and without Menger's theorem. The auditor passes from open paths to maximal paths by raising weights, with a sum over the positions of the raised sites; Part 1 avoids this sum by a contour argument for sets that do not meet the infinite cluster. Part 1 uses (I1), Lemma L and percolation of good blocks, but neither (I3) nor (I4).

Novelty was not searched again. The comparison with Jacquet (arXiv:2310.04091: geodesics in first-passage percolation cross any pattern) is about bond models; its abstract agrees with the description in the note.

# Part 3. Local uniqueness in cubes for site percolation (replaces (I2))

Lambda(r) = {|x| <= r}, sup-norm; B(k) = Lambda(k). Imported: [GM, Theorem A] (site percolation, proved there): *if F is an infinite connected subset of Z^d with p_c(F) < 1, then for every e > 0 there is k with p_c(2kF+B(k)) <= p_c+e.*

**Lemma L.** Let d >= 3 and p_c < p < 1. There are C, a > 0, depending on d and p only, such that for all 1 <= rho < r and all x, y in Lambda(rho)
P( x and y are joined to the boundary of Lambda(r) in Lambda(r), but not to each other in Lambda(r) ) <= C e^{-a(r-rho)}.
(The same holds for cubes of even side with a common centre.)

*Proof.* **(1) Wedges.** Let p_c < p' < p. Let F be the set of the points (x_1,x_2,0,...,0) with x_1, x_2 >= 0 and x_1/2-1 <= x_2 <= 2x_1+1. F is connected, and p_c(F) < 1 by a contour argument: a *-connected set of closed sites that cuts F at distance t from 0 has at least ct sites. By Theorem A there is k such that G = 2kF+B(k) contains an infinite open cluster for the parameter p'. So h := P_{p'}(0 is joined to infinity in G) > 0. The same is true for all translates of G and all images under the symmetries of Z^d.

**(2) Diagonal moves.** *There is g_1 > 0 such that for all s >= 1, with t = (floor(s/2),floor(s/2),0,...,0), P_p( 0 and t are joined in Q_s ) >= g_1, Q_s = [-k,s+k]^2 x [-k,k]^{d-2}.* Let first s >= s_0(k). Consider for p' the events that 0 is joined to infinity in G, and that t is joined to infinity in t+G' and in t+G'', where G' and G'' are the images of G for the directions (-1,1) and (1,-1). By Harris' inequality they occur together with probability at least h^3. Stop the paths when they leave the square [-k,s]^2 (first two coordinates). Project them to the first two coordinates. The first path leads from 0 to the upper side at x_1 >= s/2-O(k) or to the right side at x_2 >= s/2-O(k). The other two form together a path through the projection of t; one end is on the left side at x_2 >= 3s/4-O(k) or on the upper side at x_1 <= s/4+O(k), the other end is on the lower side at x_1 >= 3s/4-O(k) or on the right side at x_2 <= s/4+O(k); and on this path x_1+x_2 >= 3s/4-O(k). So it separates 0 from the end of the first path in the square, and the two projections have a common point z. Now let the p-open sites be the union of the p'-open sites and of independent extra sites with the parameter (p-p')/(1-p'). The point z is a function of the p'-configuration. With probability at least c(k) > 0 all sites over z with the other coordinates in [-k,k] are extra sites, and then 0 and t are joined in Q_s. For s < s_0 all sites of Q_s are open with a probability that is bounded below.

**(3) Squares.** Let R = 4k+3. *There is g_2 > 0 such that for all m >= R and every set Q = [-m,m]^2 x J_3 x ... x J_d with intervals J_i of R points (and every image under a permutation of the coordinates), any two sites v, w of Q are joined in Q with probability at least g_2.* We go from v to w by a bounded number of moves through sites that depend on v and w only, and use Harris' inequality. First at most dR straight steps to a site whose last d-2 coordinates are the midpoints of the J_i and whose first two have distance at least k from +-m. Then one diagonal move towards the centre, with s = floor(m/2); it leads to a site with first coordinates in [-3m/4,3m/4]. The same for w. The two sites obtained are joined by a bounded number of diagonal moves with s <= m/20 and of straight steps. For large m all sets Q_s in question are contained in Q; for the other m all sites of Q are open with a probability that is bounded below.

**(4) Shells.** Let S_j = Lambda(R(j+1)) \ Lambda(Rj), j >= 1. *There is g_3 > 0 such that any two sites of S_j are joined in S_j with probability at least g_3, for all j.* On a face of the shell one coordinate runs through R values and the others through [-m,m], m = R(j+1). So any two sites of a face are connected by a bounded number of sets Q from (3) that lie in the face (change two coordinates at a time), and neighbouring faces have a common part. Again Harris' inequality.

**(5) Conclusion.** For rho <= Rj <= r let A_j be the event that x and y are joined to the boundary of Lambda(Rj) in Lambda(Rj), but not to each other in Lambda(Rj). Let A_j occur. Choose sites u, v on the boundary of Lambda(Rj) that are joined to x and y in Lambda(Rj), by a rule that uses only the sites in Lambda(Rj), and let u', v' be neighbours of u, v in S_j. The sites in S_j are independent of Lambda(Rj). With probability at least g_3 u' and v' are joined in S_j, and then A_{j+1} does not occur. So P(A_{j+1}) <= (1-g_3)P(A_j). The event in the lemma is contained in all A_j with rho <= Rj <= r, and there are at least (r-rho)/R-1 of them. QED

*Use.* In Lemma 3.1 of the note: a far site of B'_z lies in an infinite cluster, except with probability e^{-ar} (I1), so it is joined to the boundary of B''_z; Lemma L with the margin K gives P(U fails) <= (3K)^d e^{-ar} + C(3K)^{2d} e^{-aK}, as before. In Part 1: the margin is N.
Lemma L is new text and was checked by nobody else. If one prefers not to use it, the sketch in [GM] is sufficient for |x-y| <= 3K, since then all shells at distance between K/2 and K have bounded proportions.
