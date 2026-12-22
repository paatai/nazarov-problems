Curated by Paata Ivanisvili

# Hostile audit A: which rectifiable sets carry a positive solution? (N054, fourth target, main part)

**Object:** `constructor_A.md`, md5 ec2ae517065da217c9180bdcc15eb6c6 (Theorems 1, 2, Corollary 3). The supplement (Theorem 4, Corollary 5) has its own report, `audit_hostile_supplement_A.md`. Audit started 22 December 2026, 10:39 PT. **FIRST VERSION, 11:05 PT.** Of the `blind_*` files only `blind_statements_A.md` and `blind_statements_supplement_A.md` were opened. The results of `pv-cauchy-measures-2` and `-3` are used as verified. My programs: `code_audit_A/`.

## 1. Verdicts

| Claim | Validity | Novelty, as far as I can tell |
|---|---|---|
| Theorem 1, completion of a short circular arc | **VALID** | new |
| Theorem 1, no finite union of c-arcs carries a positive solution | **VALID**; also for full circles | new, elementary |
| Theorem 2 (a) length of the closure | **VALID** | new |
| Theorem 2 (b), both directions | **VALID** | new |
| Theorem 2 (c), the map T → K_T is Borel | **VALID**; it is even continuous and injective (Section 6, S1) | – |
| Corollary 3: P is analytic, complete, not Borel; also among sets of finite length on countably many concentric circles | **VALID** | new |
| "So the question *which rectifiable sets carry positive solutions* has no answer by an explicit criterion" | **ACCEPTED** with "explicit" = Borel, and only for *sets*, not for measures (Section 8) | – |

I found no gap and no error in a proof. The required fixes concern the comments in Section 10 of the text and the proposed text for the sheet (Section 7).

## 2. The points named in the task

**1. Existence of the principal value on K_T, also at accumulation points of the arcs and on K_0.** No problem. The measure ν is the limit *in total variation* of the measures ν_n, which are absolutely continuous on the finite unions K_n. So ν is absolutely continuous with respect to length on the union of the K_n, and the points of the closure outside this union have measure 0. On each fixed arc the principal value of *every* finite measure on ℂ exists almost everywhere (Mattila and Melnikov 1994); it does not matter that other arcs accumulate there. The value is 0 because C(ν−ν_n) → 0 in measure on K_j by the weak type inequality, while x·C(ν_n)(x) = n_n(x) is real with ∫_{K_j}|n_n| ≤ η_{n−1} → 0. I checked that this is the only place where a limit is interchanged with a principal value.

**2. Positivity.** On the arcs L_j that appear at the step j the density changes later by the terms χ_k|n_k|/π and η_kg_k. The first ones have the sum at most (|n_j|+Ση_k)/π by the telescoping inequality χ_k|n_k| ≤ |n_k|−|n_{k+1}|+η_k, which is (iii). With |n_j| ≤ (π/8)g_j this gives g_n ≥ (1−1/8−1/(16π)−1/8)g_j > 0.73 g_j. Correct. The hypothesis |n| ≤ (π/2)g of Lemma 6.1 is preserved at every step.

**3. Convergence, and ν ≥ cH¹ on K_0.** ‖ν_{n+1}−ν_n‖ ≤ (2/π)∫|n_n|+η_n(1+ν_n(ℂ)) and ∫_{K_n}|n_n| ≤ η_{n−1}: summable. The lower bound holds with c = 1/(4πb).

**4. No finite union of c-arcs.** Lemma 4.1 is correct. For x on the circle |z| = r the real part of x/(x−y) is 1/2 for all y ≠ x on the same circle, so arcs, several arcs on one circle, end points and full circles are treated in the same way. The function n is real-analytic on the *whole* circle if the other charges stay away from it. It vanishes at uncountably many points, because ν has no atoms, hence everywhere. But its mean over the circle is ν(|y|<r)+½ν(|y|=r) > 0. (I checked the mean for |y| < r, |y| > r and y = 0.) The lemma holds for every positive solution, with no other hypothesis.

**5. Theorem 2(b): T without infinite branch ⇒ no positive solution on K_T.** The proof treats an arbitrary positive solution ν on K_T, not only the constructed ones. It uses one fact about ν: it does not charge sets of length zero (verified in `pv-cauchy-measures-2`; for positive measures Tolsa). So ν lives on the arcs. Let s be a node with ν(K_s) > 0 that has no extension t with ν(K_t) > 0. By the choice of ρ_n and by (8.2) all other charged circles have a distance greater than ρ_n from the charged circle of s: nodes that come earlier in the enumeration by the choice of ρ_n, later ones by (8.2), the other circles of s by the choice of ρ_n. So Lemma 4.1 applies and gives a contradiction. Correct.

**6. The reduction.** Tr is closed in the compact space of all subsets of ℕ^{<ℕ}. The set IF of the ill-founded trees is Σ¹₁-complete (Kechris, Theorem 27.1; statement checked). T ↦ K_T is Borel, and IF = {T: K_T ∈ P}. Correct.

**7. P is analytic.** The set of all pairs (K,ν) ∈ K(ℂ)×M with ν(K) = 1, ν without atoms and C(ν) = 0 ν-almost everywhere is Borel: (K,ν) ↦ ν(K) is upper semicontinuous; ν has no atoms iff (ν×ν)(diagonal) = 0; (ν,x) ↦ C_rν(x) is Borel for every r > 0; r ↦ C_rν(x) is continuous from the right, so that existence and value of the limit are decided by rational r; and ν ↦ ν(B_ν) is Borel for Borel sets B ⊂ M×ℂ (Kechris, Theorem 17.25; statement checked). P is the projection of this set. Correct.

## 3. Sections 3 and 5, line by line
* (3.1), (3.2): recomputed. The sign: a layer of density a on the outer side lowers Re A by πa.
* (5.2): this is the inversion formula for the airfoil equation; constants checked with f = const and with f = 0. The bound by the C¹ norm: write f(y) = f(t)+(f(y)−f(t)) and use p.v.∫(b²−y²)^{1/2}dy/(t−y) = πt.
* Lemma 5.1(1): the substitution gives (½)cot((θ−φ)/2)dφ = (1/(t−y)+y/(1+y²))dy. e = 1−(1+b²)^{−1/2} < 1, so k_0 is determined; the mass determines c_0 because yE is odd. (2): the interaction is compact from X_K to C¹(K), also for two arcs on one circle, because the arcs are disjoint. (3): dU/dθ = −Sg; energy argument. Correct.

## 4. Lemma 6.1, line by line
| Step | What I checked | Result |
|---|---|---|
| 1 | a−b = χn/π, χ|n|/π ≤ a+b ≤ χ|n|/π+ε_1; both functions are smooth, non-negative and vanish near the end points | correct |
| 2 | expansion for |1+δ| > 1 and for |1−δ| < 1; p.v.∫cot((θ−φ)/2)e^{ikφ}dφ = −2πi sgn(k)e^{ikθ}; both limits in (6.2), including k = 0; convergence with all derivatives on the whole circle, so also at the end points of the arcs and on other arcs of the same circle | correct |
| 3 | the limit is n−π(a−b) = (1−χ)n; it is real, so its tangential part is 0; the excluded δ are finitely many; cells and distinct points p_j | correct |
| 4 | Lemma 5.1 for the difference g_2−g_1 with masses 0 | correct |
| 5 | the bootstrap N ≤ C+O(lN): the constants depend on K, δ, p_j, but not on l; the rescaled equation on l_j has the right side O(lN) in C¹[−1,1]; |Re A_{g′}| ≤ F on L uniformly in l | correct |
| 6 | w g′ ≥ q/2−Cε_1−o(1) > 0; (ii), (iii) on K; on L |n_{g′}| ≤ F ≤ η m_j/(2πl) ≤ ηg′ for small l; (iv) | correct |

The order of the choices is right: δ_0 depends on (K,g), η, but not on λ. Two conditions are not written: δ_0 has to be so small that the new arcs stay in {1/2 < |z| < 2}, and l so small that I′ ⊂ I_i. Both are trivial.

*Numerical test* (`general_step.py`): running.

## 5. Section 8, line by line
* (8.1) is (7.1) for the chain of the initial segments of s_n. So every chain is admissible, although the numbers η, δ_n, λ depend on the whole enumeration.
* (8.2) can be satisfied: R_n arises from radii r ∈ R_l with s_l < s_n. If s_m is not an initial segment of s_n, it is none of s_l, and r lies outside the closed intervals around R_m: for l < m by the choice of ρ_m, for l > m by (8.2) for l. So all small δ_n are admissible, except finitely many.
* (a): in the chain u_0 > u_1 > … the numbers in the enumeration decrease. With the first index at which the number is at most p one gets |z_k−y_{i−1}| ≤ Σ_{n>q}2δ_n ≤ κ_q and |z_k−y_i| ≤ 2^{−q}. Either q_k → ∞ along a subsequence, and z lies in one of finitely many closed sets K_s, s ∈ T; or some q > p occurs infinitely often, and z ∈ V_q. The sum of the diameters of the discs that cover V_q, q > p, is at most 2^{−p}. Correct.
* (b), T with an infinite branch: the branch gives an admissible sequence, and the solution lives on the union of its sets, which is contained in K_T.
* Test of the conditions (8.2), (8.3) in exact rational arithmetic for a tree with 31 nodes and 1037 circles (`tree_code.py`): no violation of the separation; the chain estimate holds.

## 6. Additions (auditor; checked by nobody else)

**S1. The map T ↦ K_T is continuous and injective, and T ↦ H¹|_{K_T} is continuous in total variation.** For p ≥ 0 let T^p be the set of the s_n ∈ T with n ≤ p; it is a tree. By the chain in the proof of (a) every point of K_{s_n}, s_n ∈ T, n > p, has a distance of at most Σ_{j>p}2δ_j ≤ 2^{−p−3} from a set K_t, t ∈ T^p. So the Hausdorff distance of K_T and K_{T^p} is at most 2^{−p−3}, and two trees that agree on s_0,…,s_p have sets K_T at a distance of at most 2^{−p−2}. If s ∉ T, then K_s has positive length and is disjoint from all K_t, t ∈ T, so by (a) it is not contained in K_T. By (a) H¹|_{K_T} = Σ_{s∈T}H¹|_{K_s}, and H¹(K_{s_n}) < 2^{−n−3}. ∎
*Consequences.* (1) Tr is homeomorphic to the compact family {K_T}, and P is Σ¹₁-complete in the usual sense, with continuous reductions. (2) The objection at the end of Section 10 of the text is answered completely: also in terms of the length measure of the set there is no Borel criterion.

**S2. The comparison with complex solutions, made exact.** The compact sets that carry a non-zero *complex* solution without atoms form an F_σ set in K(ℂ). By `pv-cauchy-measures-2`, Theorem 5, these are the sets that are not purely unrectifiable. A compact K is not purely unrectifiable if and only if for some N ∈ ℕ and one of the four rotations ϱ by multiples of π/4 it belongs to the set F_{N,ϱ} of all K ⊂ {|z| ≤ N} for which there is a function γ:[−N,N] → [−3N,3N] with Lipschitz constant 1 and |{x: ϱ(x+iγ(x)) ∈ K}| ≥ 1/N (cover a rectifiable curve by C¹ arcs, and these by short graphs). The set of all such pairs (K,γ) is closed, because the measure is upper semicontinuous, and the space of the functions γ is compact. So F_{N,ϱ} is closed. ∎
So the difference between complex and positive solutions is the difference between F_σ and complete analytic.

## 7. Required fixes
(final version)

## 8. Status: what is still open?
(final version)
