Curated by Paata Ivanisvili

# riesz-wolff-separated (N041, N045, N056: Wolff energy bound for Cantor-type measures with large branching) — hostile audit A

**Object:** `constructor_A.md`, md5 98cbbd21ef80bab3c63e7e4924ac9a89 (unchanged at the end of the audit). **Audit:** Monday 21 December 2026, 15:29 PT -- see the last line for the end.
The blind reconstruction and the blind statements were not opened. Notation as in the constructor's report: D(P) = mu(P)/(diam P)^s, delta = diam P, a = c_1 n^{-1/d} delta, Lambda = growth constant.

## 1. Verdict

| Statement | Verdict | Novelty |
|---|---|---|
| Lemmas 1, 2, 3, 4, (4.1), main inequality | VALID | method standard, see Section 6 |
| Lemma G (growth) | VALID | KNOWN (David); correctly labelled |
| Theorem 1 (cells, cubes with 3Q, and (2.3)) | **VALID** | **PARTLY KNOWN:** contained in known theorems for 0 < s <= 1 and d-1 <= s < d; NEW AS FAR AS WE CAN TELL for 1 < s < d-1 (integer or not) |
| Theorem 2 (zero density; mu = 0 if H^s(supp mu) < infinity) | **VALID** | same as Theorem 1 |
| Corollary (homogeneous kernels) | VALID, trivial | only a remark |
| Examples (a)-(c) | **VALID WITH FIXES** (F1: a wrong inequality between diam P and l_k; constants only) | the phenomenon in (b) is known for symmetric corner Cantor sets (Tolsa) |
| Section 6 (literature) and the novelty verdict | **needs fixes** F2-F5 | two wrong attributions, one missing paper, range of novelty too large |
| Proposed sheet text (Section 10) | needs fixes; corrected texts written | |

No gap was found in the proofs. All fixes concern an example, the literature section, the numerical remark and wording. I add three short supplements with proofs (Section 5): **S1** the bound with mu(Q)
instead of mu(3Q), i.e. exactly the inequality of the conjecture; **S2** a direct proof of Lemma 3 without compactness, with explicit constants; **S3** the examples with displaced cubes.

**Frank assessment for the sheets.** N041: *modest partial progress*. N045: *modest partial progress*. N056: *only a remark*; the header should stay "No progress yet". Reasons in Section 7.

## 2. Line-by-line check

**Definition, (B1)-(B3).** By (B2) and c_1 <= 1 diameters at least halve. Two cells are nested or disjoint. Because mu is non-atomic, cells of diameter 0 carry no mass. The structure may have unbounded n(P); then E
is not uniformly disconnected (between the scales n^{-1/d} delta and delta it looks like a net). OK.

**Lemma 1.** Points in different children are a-separated; balls of radius a/2 around at most N of them lie in B(z,3r/2) for r >= a, so N <= (3r/a)^d and the mass is <= (A/n)(3r/a)^d = 3^d A c_1^{-d} r^d. OK.

**Lemma 2.** Shells 2^k a <= |x-y| < 2^{k+1} a, 2^k a <= 1, mass <= C_A (2^{k+1}a)^d (Lemma 1 applies as 2^{k+1} a >= a). First sum: ratio 2^{d-s} > 1, largest term <= 1. Second sum: three cases as stated.
omega(n) = n^{-1/d}, n^{-1/d}(1+log n), n^{-(d-s)/d}: tends to 0 exactly because s < d. The constants blow up as s -> d, which is allowed. Scaling factors D(P), D(P)/delta, D(P)^2 mu(P): checked. OK.

**Mean zero.** {(x,y) in P x P: P(x) != P(y)} is symmetric and |x-y|^{-s} is integrable there by (3.1). OK.

**Lemma 3 (the main attack point).**
- *Atoms, density of the limit.* For a fixed open ball U of radius r and k so large that a_k <= r, mu_k(U) <= C_A r^d; so nu(U) <= liminf mu_k(U) <= C_A r^d for every r > 0. Hence nu has no atoms, is absolutely continuous, and its density is
  bounded. nu is a probability measure since all P^k lie in B(0,1). OK.
- *Convergence of T_{P^k}.* K^eta vanishes for |z| <= eta/2, so the child containing x contributes nothing to int K^eta(x-y) dmu_k(y) once its diameter is <= eta/2. The difference is supported on |x-y| < eta, y outside the child, and
  is <= C eta^{d-s} uniformly in x, k (shell sums up to radius eta, a_k <= eta). For fixed eta the functions K^eta * mu_k are equicontinuous, so weak convergence is uniform. The order of limits (k -> infinity, then eta -> 0) is right. Since
  R nu is continuous, ||T_{P^k}||^2 = int |R nu|^2 dmu_k + o(1) -> int |R nu|^2 dnu. OK.
- *Extremal point.* supp nu has positive Lebesgue measure, so it is in no hyperplane, and the component of R nu(x_0) in the direction e is strictly positive. OK.
- *Uniformity.* The negation is taken over all cells with n(P) >= k and kappa = 1/k, over all positions and all balanced masses. So kappa and n_1 depend only on d, s, A, c_1. OK.
- *Integer s.* Nothing in the lemma uses that s is not an integer. A sequence of cells cannot flatten: the limit has bounded density with respect to d-dimensional Lebesgue measure. The direct proof S2 gives a constant kappa that does not even depend on s.
- Independent confirmation: S2 (Section 5) and numerics (Section 8).

**Lemma 4.** For x, x' in Q, y in P \ P_i: |x-x'| <= diam P_i <= a/2 <= |x-y|/2. diam Q <= 2^{-(j-1)} diam P_i <= 2^{-j} a. The product of (3.1) with this gives oscillation <= C 2^{-j} omega(n(P)) D(P), and int_Q T_Q dmu = 0. The constant depends only
on d, s, A, c_1. It depends on the branching numbers only through omega(n(P)), n(P) >= n_0, and not at all on the branching numbers of the cells between P and Q or of Q. OK.

**(4.1).** L(x) exists because the chain of cells containing x has diameters tending to 0 or ends with {x}. For y outside P_x the points x, y lie in different children of the smallest common cell G, so |x-y| >= c_1 n(G)^{-1/d} diam G >= 2 diam G_1 >= 2 diam P_x > t.
For y in L(x), |x-y| <= t. The rest is <= C D(P_x) by (3.1), as L(x) is a child of P_x. OK.

**Main inequality.** S = sum over the finite set 𝒯 of T_P. Expansion: disjoint pairs give 0. For fixed j the cells Q that lie j generations below P are disjoint, and each Q has exactly one ancestor j generations above; so both halves of the AM-GM bound sum to
at most sum_j 2^{-j} E_t. Hence ||S||^2 >= (kappa - 2 C_1 omega*(n_0)) E_t. *Order of constants:* C_1 (Lemmas 1, 2, 4), then kappa and n_1 (Lemma 3), then n_0 >= n_1 with 2 C_1 omega*(n_0) <= kappa/2. C_1 and kappa do not depend on n_0. No circularity.
The estimate is independent of the depth, and E_t is finite, so absorption is legitimate. The error in (4.1) is bounded by C Lambda (it need not tend to 0), which is why the term Lambda^2 mu(E) appears; correct. t -> 0: monotone convergence. OK.

**Lemma G.** Rechecked with all constants. (i): |z - z_i| >= 9 delta' r_k, normal component >= 7 delta' r_k, |x'-y| <= 4 r_k, and t < 7 delta' r_k gives the full integral over F_2; mu(F_1) mu(F_2) <= C r_k^{2s} ||R_mu||^2, so A_k <= C_2 eta_k^{-1/2} ||R_mu||.
(ii): A_{k+1} >= 8 (1 - eta_k) A_k >= 4 A_k. sum eta_k = 1/2, so prod(1 - eta_k) >= 1/2, and the nested closed sets give an atom. OK.

**(2.1).** First part: nu = chi_P mu is balanced for the structure inside P; ||R_t nu||_{L^2(nu)} <= ||R_mu|| mu(P)^{1/2}. OK. Second part: the location statement P n B(x,r) in P_{k+1} for r < a_k and in P_k for r < 2 delta_k is right; the three integrals are
D(P_{k+1})^2/(2s), C D(P_k)^2/(2(d-s)), D(P)^2/(2s); the ranges cover (0,infinity), also when the chain ends with {x} (then mu({x}) = 0). OK.

**(2.2).** For r >= l: mu(Q)^2 l^{-2s}/(2s) <= C Lambda^2. For r < l: at most one index k has a_k < l < delta_k, because a_{k'} >= 2 delta_k for k' < k; for it D(P_k) <= Lambda. All other cells that occur have diameter <= l and meet Q, so they lie in 3Q; the maximal ones are disjoint. OK.

**Theorem 2.** The inner integral is finite mu-a.e.; the dyadic argument is right. The quoted density theorem (Mattila, Theorem 6.9(1)) is used correctly. It can be avoided: let F' be the set of x in supp mu with mu(B(x,r)) <= eps r^s for all r < rho. Cover F' by sets U_i of diameter
< rho that meet F', with sum (diam U_i)^s <= H^s(supp mu) + 1; then mu(U_i) <= eps (diam U_i)^s, so mu(F') <= eps (H^s(supp mu) + 1); let rho -> 0, then eps -> 0. The same proof shows mu(F) = 0 for every Borel set F of sigma-finite H^s measure. OK.

**Corollary.** x_i/|x|^{s+1} = Omega(x/|x|)|x|^{-s} with Omega(theta) = theta_i. OK, trivial.

**Examples.** (B1), (B2) with c_1 = 1/(2 sqrt d): gap >= l/(2 m_k), child diameter <= l/(16 m_k), diam P >= sqrt(d) l/4. Correct. The inequality l_k <= diam P is wrong (F1). Growth: a ball of radius r < l_k meets at most one generation-k cube, because the gaps between generation-k cubes are >= 8 sqrt(d) l_k. OK.
*(a)* theta_k = 1, Ahlfors regular. OK.
*(b)* theta_k/theta_{k-1} = m_k^{-d} lambda_k^{-s} = 1/j for k = 2j-1 and j for k = 2j, so theta_{2j-1} = 1/j, theta_{2j} = 1; the size conditions are as stated, and m_{2j-1} -> infinity is needed. For x in E the ball B(x,l_{2j-1}) meets no other generation-(2j-1) cube, so mu(B(x,l_{2j-1})) <= l_{2j-1}^s/j:
the lower density is 0 at *every* point of E. mu(B(x, sqrt(d) l_{2j})) >= l_{2j}^s: the upper density is bounded below; it is bounded above by growth. H^s(E) <= d^{s/2} directly from the generation-2j cubes (m_1^d...m_{2j}^d (sqrt(d) l_{2j})^s = d^{s/2}), and H^s(E) >= c mu(E). So 0 < H^s(E) < infinity and mu is comparable to H^s|E. Example (b) is correct in full.
*(c)* theta_k = 1/(k+1), W^mu bounded, and sup W^mu < infinity implies boundedness of R_mu (Eiderman-Nazarov-Volberg, Proc. LMS 2010, Theorem 4.6 of the arXiv version, all 0 < s < d). OK.

## 3. Attacks on the claim "integer s is allowed"

- *Rectifiable s-regular sets* are excluded: by the slab estimate in S2, inside a cell with many children every slab of width w_0 delta has at most a quarter of the mass, so a balanced measure has no approximate tangent planes at points of positive upper density. So for integer s there is
  no conflict with the boundedness of R on uniformly rectifiable sets.
- *d-dimensional Lebesgue measure* on such sets is zero: sum_i (diam P_i)^d <= n (c_1/2)^d n^{-1} delta^d <= 2^{-d} delta^d, so |E| = 0. A set of finite depth ends with points, and a non-atomic measure does not charge them.
- *Consistency with known theorems.* For s = 1 and s = d-1 the bound agrees with, and follows from, the theory for general measures (Section 6). For s = 1, d = 2, theta_k = 1/(k+1) the class contains measures with bounded Cauchy transform, as it must.
- *Counterexample search* with wildly varying n(P), with elongated cells, shells, separated slabs, unequal masses, s = 0.2, 1.2, 1.5, 2, 2.5, 2.9, d = 3, 4: nothing found (Section 8).

## 4. Fixes (exact replacement text)

**F1 (Section 2, Examples).** "l_k <= diam P" is false: for d = 1 always, for d = 2 if m_{k+1} <= 3, for d = 3 if m_{k+1} = 2. Replace
"All generation-k cells are congruent, l_k <= diam P <= sqrt(d) l_k, and theta_k := mu_k/l_k^s satisfies d^{-s/2} theta_k <= D(P) <= theta_k." by
"All generation-k cells are congruent, (sqrt(d)/4) l_k <= diam P <= sqrt(d) l_k, and theta_k := mu_k/l_k^s satisfies d^{-s/2} theta_k <= D(P) <= (4/sqrt(d))^s theta_k." Nothing else changes.

**F2 (Section 6).** arXiv:1012.2877 is not by Eiderman, Nazarov and Volberg. Replace "Eiderman-Nazarov-Volberg, arXiv:1012.2877" by "D. R. Adams and V. Ya. Eiderman, Singular operators with antisymmetric kernels, related capacities, and Wolff potentials, arXiv:1012.2877 (IMRN 2012, no. 24, 5554-5584)". The quotation is right.

**F3 (Section 6).** Reference [8] of Eiderman-Volberg is Garnett-Prat-Tolsa, not Mateu-Tolsa. Replace the sentence "For s = d-1 and decreasing densities, Mateu-Tolsa also treat ... (their Theorem 3.1, as quoted by Eiderman-Volberg; not read by us)." by
"For s = d-1 and non-increasing densities, Garnett-Prat-Tolsa (Lipschitz harmonic capacity and bilipschitz images of Cantor sets, Math. Res. Lett. 13 (2006), 865-884, Theorems 1.2 and 3.1) treat the natural measure on every set with 2^d children per cell, of comparable size and at comparable distances, at otherwise arbitrary
positions. For randomly displaced cubes and all 0 < s < d, Eiderman-Nazarov-Volberg (Proc. LMS 2010, Section 8 of the arXiv version) prove a lower bound of the same type with positive probability."

**F4 (Section 6, Verdict).** Replace "Theorems 1 and 2 are NEW AS FAR AS WE CAN TELL (irregular positions, unequal masses, varying branching, all 0 < s < d including s in (1,d-1))." by
"For s in (0,1) and s in (d-1,d) Theorems 1 and 2 are contained in the theorems of Mateu-Prat-Verdera and Jaye-Nazarov-Reguera-Tolsa, which hold for all measures; for s = 1 and s = d-1 they follow for our class from Menger curvature and from the theorem of Dabrowski-Tolsa. For 1 < s < d-1 (integer or not) they are
NEW AS FAR AS WE CAN TELL (arbitrary positions, unequal masses, varying branching)."

**F5 (Section 6, last sentence; Section 10, "Proof in brief" and "Novelty").** The explanation "because the gaps n^{-1/d} are much larger than the diameters n^{-1/s} of cells" is not what the proof uses: (B2) allows children half as large as the gaps. The reason is that a neighbour carries only a fraction A/n of the mass and that mu has
d-dimensional growth down to the scale of the gaps, with s < d. Moreover, small interaction between generations for every s < d, when the cells are much smaller than the gaps, is Lemma 4.2 of Eiderman-Volberg for their symmetric sets. Replace the last sentence of the verdict by
"The almost orthogonality of generations is due to Mateu-Tolsa; that it holds with a small constant for every s < d when cells are much smaller than gaps is in Eiderman-Volberg (Lemma 4.2, symmetric sets); splitting a cell by a hyperplane and extremal points are used by Garnett-Prat-Tolsa (Lemmas 3.6, 3.7). What we did not find elsewhere is that
a large number of well-spread children makes the interaction between generations negligible for arbitrary positions and masses, and the single-cell bound without any symmetry for s < d-1."

**F6 (Section 1, line N).** The quotient 8.7-10.6 was computed with nominal diameter 1 for the root and n^{-1/s} for the children (`code_A/check_branching.py`), not with the diameters in the definition of D(P). With the true diameters the same 18 examples give 2.98-6.18. Replace "lies between 8.7 and 10.6" by "lies between 2.9 and 6.2 (with the true diameters of the cells)".

**F7 (wording).** Section 2: "a family of compact subsets ("cells") containing E" -> "a family of compact subsets of E ("cells"), one of which is E". Lemma 3: the letter k numbers both the sequence and the shells; write "sums restricted to 2^i a_k <= eta".

## 5. Supplements (proved here, not claimed by the constructor)

A second reader, who saw only the constructor's Sections 2-5 and this section, checked S1-S3 line by line at my request and found no gap (S1, S2 valid; S3 valid with two clarifications of wording, incorporated below).

### S1. The bound without dilation
**Proposition S1.** Under the hypotheses of Theorem 1, W(mu,F) <= C ||R_mu||^2 mu(F) for every Borel set F, in particular for every cube F = Q; C depends only on d, s, A, c_1.

*Proof.* Let K_0 = ||R_mu||^2, so D(P)^2 <= C K_0 (Lemma G), and nu = chi_F mu.
*Refined tree.* Let P be a cell, delta = diam P > 0, a = c_1 n^{-1/d} delta <= delta, and fix a point x_i in each child P_i. For j >= 0 with 2^{-j} delta >= a and every half-open dyadic cube R of side 2^{-j} delta (one dyadic lattice, scaled by delta) let the *group* G = G(P,j,R) be the union of the children P_i with x_i in R; put l(G) = 2^{-j} delta.
Let 𝒢 be the family of all non-empty groups of all cells, indexed by (P,j,R). Groups of P of one level j partition P, and they are nested for different j; so 𝒢 is a tree (two groups are nested or disjoint, and each has finitely many ancestors). A group of level j lies in a ball of radius C 2^{-j} delta, so by Lemma 1 mu(G) <= C 2^{-jd} mu(P) and
D'(G) := mu(G)/l(G)^s <= C 2^{-j(d-s)} D(P).
*Packing.* For every G_0 in 𝒢, sum_{G in 𝒢, G in G_0} D'(G)^2 mu(G) <= K mu(G_0) with K = C K_0. Indeed, let G_0 be a group of P of level j_0. The groups of P inside G_0 contribute at most sum_{j >= j_0} C 2^{-2j(d-s)} D(P)^2 mu(G_0) <= C K_0 mu(G_0). The groups of the cells P' inside a child P_i in G_0 contribute at most
C sum_{P' in P_i} D(P')^2 mu(P') <= C K_0 mu(P_i) by (2.1); sum over i.
*Carleson embedding.* Let q(G) = nu(G)/mu(G) in [0,1] (0 if mu(G) = 0). For 0 < lambda < 1 the groups with q(G) > lambda lie in the maximal ones G_i, which are disjoint, and sum mu(G_i) <= lambda^{-1} sum nu(G_i) <= mu(F)/lambda. So sum_{q(G) > lambda} D'(G)^2 mu(G) <= K mu(F)/lambda, and
sum_G (nu(G)/l(G)^s)^2 nu(G) = sum_G D'(G)^2 mu(G) q(G)^3 = int_0^1 3 lambda^2 sum_{q(G) > lambda} D'(G)^2 mu(G) dlambda <= (3/2) K mu(F).      (S1.1)
*Conclusion.* W(mu,F) = int int_0^infinity (nu(B(x,r))/r^s)^2 dr/r dnu(x). Use the ranges of the second part of (2.1) with P_0 = E. The range r >= delta_0 contributes at most nu(E)^3 delta_0^{-2s}/(2s), and the ranges delta_{k+1} <= r < a_k contribute at most nu(P')^3 (diam P')^{-2s}/(2s) for each cell P'; a cell is the union of at most 2^d of its groups of level 0,
so both are bounded by C times the sum in (S1.1) (convexity of t^3). Let a <= r < delta, x in P = P_k; then nu(B(x,r)) = nu(P n B(x,r)). Choose j with 2^{-j-1} delta < r <= 2^{-j} delta and let G be the level-j group that contains x. If y in P n B(x,r), then the chosen points of the children of x and y have distance at most r + a <= 2 * 2^{-j} delta; so P n B(x,r) is covered
by at most 7^d groups G' ~ G of level j, where ~ is symmetric and G ~ G. Hence the integral of (nu(P n B(x,r))/r^s)^2 dr/r over this range of r and dnu(x) over P is at most C sum_G l(G)^{-2s} (sum_{G' ~ G} nu(G'))^3 <= C sum_G l(G)^{-2s} nu(G)^3, the sums over level-j groups of P. Sum over j and P and use (S1.1). QED

With S1 the theorem gives exactly the inequality of the Mateu-Prat-Verdera conjecture for this class, and with the known sufficiency (all 0 < s < d: Mateu-Prat-Verdera; Jaye-Nazarov-Tolsa, Theorem B): R_mu is bounded on L^2(mu) if and only if W(mu,Q) <= C mu(Q) for all cubes Q. I recommend to use it; it is marked OPTIONAL in the sheet text because it is not among the constructor's claims.

### S2. Lemma 3 without compactness
Normalize delta = mu(P) = 1. *Slabs:* for a unit vector e, tau in R and a <= w <= 1, mu(P n {|<x,e> - tau| <= w}) <= C_2 w with C_2 = C(d) C_A: P lies in a ball of radius 1, the part of the slab in this ball is covered by C(d) w^{1-d} balls of radius 2w, and Lemma 1 applies. Let w_0 = min(1, 1/(4 C_2)) and n >= n_1 := (c_1/w_0)^d, so a <= w_0.
Let tau be a median of <x,e> for mu|P. Then U_+ = P n {<x,e> > tau + w_0} and U_- = P n {<x,e> < tau - w_0} have mass >= 1/2 - 1/4 = 1/4. Let U = P n {<x,e> > tau}. Then

  int_U <T_P,e> dmu = double integral over x in U, y in P, P(x) != P(y), of <x-y,e> |x-y|^{-s-1}.

The part with y in U vanishes by antisymmetry (it converges absolutely by (3.1)). In the remaining part <x-y,e> >= 0. On U_+ x U_- we have <x-y,e> >= 2 w_0, |x-y| <= 1, and P(x) != P(y) because diam P(x) <= a/2 < 2 w_0. So the integral is >= 2 w_0/16 = w_0/8, and by Cauchy-Schwarz ||T_P||^2 >= (w_0/8)^2/mu(U) >= w_0^2/64. QED
So Lemma 3 holds with kappa = w_0^2/64, which depends only on d, A, c_1, and n_0 becomes computable. (This is the argument of Garnett-Prat-Tolsa, Lemma 3.7; compare Mateu-Tolsa, Lemma 3.4.)

### S3. Displaced cubes
In the examples each new cube may be placed anywhere *inside* the concentric half-size cube of its grid cube (the whole new cube must lie there, not only its centre), independently for all cubes of all generations; c_1 = 1/(2 sqrt d) still works. The cells of one generation are then no longer congruent, but the inequalities of F1 for diam P and D(P), which are all that is used, remain true. Indeed gaps are >= l/(2 m_k) >= c_1 m_k^{-1} diam P, diam P >= sqrt(d) l (1 - 3/(2 m_k)) >= sqrt(d) l/4, and child diameters are <= l/(16 m_k). The density computations in (a)-(c) use only the gaps, the sizes and
the equal masses, so they do not change. This gives examples for N045 (zero lower density at every point, 0 < H^s(E) < infinity) without symmetry, which are not covered by the results for symmetric sets. (2000 random grids were tested, no violation.)

## 6. Novelty

Read for this audit (in the parts named): Mateu-Tolsa 2004 (author's version, Sections 1 and 3), Garnett-Prat-Tolsa 2006 (repository version, Sections 1-3), Tolsa 2011 (arXiv v2, Section 1, Theorem 3.1, Section 6), Eiderman-Volberg 2011 (arXiv v1, Sections 1, 2, 4, Theorem 5.1), Reguera-Tolsa 2016 (arXiv v4, Section 1), Eiderman-Nazarov-Volberg 2010 (arXiv v2, statements of Section 4,
Corollary 5.5, construction and conclusion in Section 8), Jaye-Nazarov II (Section 1.3), Jaye-Nazarov-Reguera-Tolsa (first page), Jaye-Nazarov-Tolsa (Section 1.1, Lemma 2.4), Dabrowski-Tolsa (Mem. AMS 2026, arXiv:2402.08615, Section 1 up to Corollary 1.3), Adams-Eiderman (Section 1), Chousionis-Mattila (arXiv:1012.2281, Theorem 2.3 and Remark 2.5).

| Source | Sets and measures | s | Relation to Theorem 1 |
|---|---|---|---|
| Mateu-Prat-Verdera 2005 | all measures | 0 < s < 1 | contains it (with mu(Q)) |
| Jaye-Nazarov-Reguera-Tolsa 2020 (earlier: Eiderman-Nazarov-Volberg 2014, qualitative; Jaye-Nazarov-Volberg 2013, exponential potential) | all measures | d-1 < s < d | contains it (with mu(Q)) |
| Dabrowski-Tolsa 2026 (Theorem 1.2) | all measures, beta-numbers times density | s = d-1 | implies it for this class, see below |
| Menger curvature | all measures | s = 1 | implies it for this class, see below |
| Mateu-Tolsa 2004 (Theorem 1.1) | corner Cantor sets, natural measure, densities non-increasing | 0 < s < d | two-sided L^2 estimate; symmetric sets only |
| Tolsa 2011 (Theorem 3.1) | corner Cantor sets, ratios <= tau_0 < 1/2, natural measure, no monotonicity | 0 < s < d | same; already gives sets with zero lower density and 0 < H^s < infinity for N045 |
| Eiderman-Volberg 2011 (Theorems 2.2, 5.1) | "regularized" symmetric sets, equal masses | 0 < s < d | same; Lemma 4.2: small interaction between generations if cells are much smaller than gaps |
| Eiderman-Nazarov-Volberg 2010 (Section 8) | randomly displaced cubes, equal masses | 0 < s < d | lower bound with positive probability, not for every position |
| Garnett-Prat-Tolsa 2006 (Theorems 1.2, 3.1) | 2^d children of comparable size and separation, arbitrary positions, equal masses, densities non-increasing | s = d-1 | irregular positions; method for one cell |
| Reguera-Tolsa 2016 (Theorem 1.1) | all measures on uniformly disconnected sets | d-1 < s < d | uses a maximum principle |
| Vihtila 1996 | positive lower density | s not an integer | qualitative |
| Jaye-Nazarov 2016; Jaye-Nazarov-Tolsa 2018 | all measures, but larger families of operators bounded | s not an integer; all s | not for the Riesz transform alone |
| Chousionis-Mattila 2014 (Theorem 2.3) | separated self-similar sets | all s | unboundedness from one fixed point; self-similar sets only |

*s = d-1 (d >= 2).* By the slab estimate of S2, for x in P and delta <= r <= 2 delta: beta_{2,mu}(x,r)^2 >= c D(P) and mu(B(x,r)) r^{-s} >= c D(P). The intervals [delta, 2 delta] of nested cells do not overlap, so sum_{P'} D(P')^2 mu(P') is bounded by the double integral in Theorem 1.2 of Dabrowski-Tolsa, applied to chi_P mu.
*s = 1 (d >= 2).* Melnikov's identity gives ||R_t mu||^2 = (1/6) c_t^2(mu) + O(Lambda^2 mu(E)); inside a cell a fixed proportion of the triples has curvature >= c/delta by the slab estimate.

**What is new.** For 1 < s < d-1 (so d >= 3), integer or not: the lower bound of ||R mu||^2 by sum D(P)^2 mu(P), the Wolff energy bound and the qualitative unboundedness for *arbitrary* positions of the children, *arbitrary* balanced masses, branching numbers that vary without bound, and no condition on the densities. Tolsa 2011, Section 6, item 2, asks for Cantor sets with different
ratios in the same generation and says that several non-trivial difficulties arise and that the homogeneity of the set is essential for his proof; Reguera-Tolsa answered this for d-1 < s < d only. The new theorem answers it in the range (1,d-1) only when the branching is large. Jaye-Nazarov II, Section 1.3: "In short, the results that are known for general measures split into two cases: s in (0,1]
and s in [d-1,d)." I found nothing that contradicts this for later years.
**What is not new:** the scheme (Mateu-Tolsa), the reason for the small interaction in the symmetric case (Eiderman-Volberg), the hyperplane and extremal-point arguments (Garnett-Prat-Tolsa), the growth lemma (David), the sufficiency (Mateu-Prat-Verdera, Eiderman-Nazarov-Volberg).

*Searches (21 December 2026):* arXiv listing queries (Riesz transform with: Cantor sets, uniformly disconnected, non-integer, codimension; Wolff energy; reflectionless measures; singular integrals with self-similar; author queries), citing works of Mateu-Tolsa, Garnett-Prat-Tolsa, Tolsa 2011, Eiderman-Volberg, Reguera-Tolsa, Jaye-Nazarov-Reguera-Tolsa and Jaye-Nazarov II in a citation index
(the query for the works citing Vihtila 1996 failed for technical reasons), four web searches. No paper on lower bounds for the Riesz transform with 1 < s < d-1 on non-symmetric Cantor-type sets was found (apart from the random sets above). According to sheet N046 the 2026 unrefereed preprint cited there concerns Ahlfors regular measures and integer s.

## 7. Does it answer what the sheets ask?

* **N041** asks for W(mu,Q) <= C mu(Q) for all non-atomic mu with bounded R_mu, s in (1,d-1) not an integer. The theorem proves this for a special class, with mu(3Q) (with S1: with mu(Q)). *Modest partial progress.* For: it is in the open range, for a class without symmetry, of the kind that Tolsa asked about, and it has the right quantitative form. Against: the class is perturbative. Inside each cell the
  measure is spread in all d directions down to the scale of the gaps; so the generations decouple, and the two real difficulties for s in (1,d-1) (no maximum principle; no classification of reflectionless measures) never appear. n_0 is large. Nothing is said about sets with few children, for which the question of Tolsa is open. The capacity form does not follow, not even for the sets E of the class, because the measures in the definition of gamma_{s,+}(E) need not be balanced;
  the sheet should say this.
* **N045** asks for mu = 0 if mu(B(x,r)) <= Lambda r^s, H^s(supp mu) < infinity and R_mu is bounded, s in (1,d-1) not an integer. Theorem 2 proves this for the class, also when the lower density vanishes everywhere. *Modest partial progress.* The constructor's sentence that this is "the case that Vihtila's theorem leaves open" is right, but such sets were already covered for symmetric corner Cantor sets by Tolsa; the text must say so (it does in the corrected version).
* **N056** asks whether the boundedness of *all* homogeneous kernels helps when the Riesz kernel alone is not known to suffice. For the class of Theorem 1 the Riesz kernel suffices, so the extra hypothesis is not used. *Only a remark.* I recommend to keep "No progress yet" in the header.

## 8. Numerics (`code_audit_A/check_audit.py`, output `check_audit.out.txt`; evidence only)

(1) 18 trees of depth 2 and 3 with up to 8000 points (d = 3, 4; s = 1.2, 1.5, 2, 2.5; branching 8 to 125, varying between generations; regular and irregular positions, unequal masses): cross terms are between 0.8% and 12.4% of the diagonal sum, they decrease when the branching grows (12% for n = 16, 5% for n = 81 in d = 4), and ||S||^2/E_t is between 1.3 and 29.
(2) The oscillation of T_P on a child divided by omega(n) stays bounded up to n = 10648 (d = 3) and n = 10000 (d = 4), also for s = 2.5, where omega decays only like n^{-1/6}.
(3) Single cells (cube, elongated, two slabs, shell, four columns), s from 0.2 to 2.9: ||T_P||^2/(D(P)^2 mu(P)) >= 0.55, always above the lower bound of S2; the antisymmetry identity in S2 holds to rounding errors.
(4) Example (b), d = 3, s = 1.5: theta_k = 1, 1, 1/2, 1, 1/3, 1, ... and all size conditions hold. The table for F1 is in the output.
(5) Inequality (S1.1) on trees with 1600 random cubes: maximal quotient 0.67.

## 9. Sheet texts

`code_audit_A/n041_text.tex` (main), `code_audit_A/n045_text.tex`, `code_audit_A/n056_text.tex` (remark). They use only macros of the sheets and compile in copies of the sheets under /tmp without errors, overfull boxes or undefined references (5, 4 and 2 pages; with the OPTIONAL pieces 6 and 4 pages). OPTIONAL sentences rest on S1-S3. The N041 file also contains the corrected item "Special supports"
for "Previous results" and four new bibliography entries (data checked with the DOI records). Main changes compared with the constructor's proposal: the range of novelty (1 < s < d-1), the credits F2-F5, the capacity form as an open point, and a frank description of how special the class is.

*State of the sheets at 16:03 PT.* The coordinator had already inserted these texts with the OPTIONAL pieces S1-S3, and N041 quotes in addition a second proof of Lemma 3 (test T_P against x - x_P). I read the three sheets as inserted. The extra identity is correct:
int T_P . (x - x_P) dmu = (1/2) double integral of |x-y|^{1-s} over pairs in different children (symmetrization; also checked numerically). For s >= 1 it gives Lemma 3 at once: after normalization the right-hand side is >= (1 - A/n)/2, and |x - x_P| <= 1; for s < 1 one needs in addition that pairs at distance >= w_0 carry a fixed mass, which follows from Lemma 1.
One small correction: in N045 the example uses displaced cubes, which are proved here (S3) and not in `constructor_A.md`; so "Full proofs: constructor_A.md" should become "Full proofs: constructor_A.md and audit_hostile_A.md (Section 5)". Otherwise nothing in the three sheets goes beyond what is proved.

## 10. Not verified

David's book and Mattila's book were not opened (the first is quoted through Jaye-Nazarov-Tolsa, Section 2.7; both results are proved independently above). Published versions were compared only through DOI records. The survey of Volberg and Eiderman (Russian Math. Surveys 2013) was seen only in its abstract.

Audit finished: 16:03 PT, Monday 21 December 2026.
