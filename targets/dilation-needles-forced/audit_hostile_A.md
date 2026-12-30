Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N105, dilation inequality, needles are forced)

Started Tuesday 29 December 2026, 12:42 PM PT. Audited file: `targets/dilation-needles-forced/constructor_A.md`, md5 8c08cbb1df79e2a5e71480e417b9ae20 (checked with md5sum: it matches).

Status of this report: COMPLETE, Tuesday 29 December 2026, 1:27 PM PT.

Not read: any file whose name begins with `blind_reconstruction`.

## 0. Summary

**Overall: VALID WITH FIXES.** I read every line and rederived every step. All lemmas, both theorems and all four corollaries are correct with the definitions of the file. I found no gap in Lemma 3 (duality), Lemma 4 (random cubes), Lemma 5 (also for p on the boundary) or Theorem 2, and the numerical tests agree (section 12).

What must be changed is what the file says *about* the theorems:

1. The title and the sentence "This file proves the theorem that there is none" are not justified. Theorem 1 says that a sufficient family always *carries a certificate* by needles. It does not say that every *proof* is a decomposition into needles, and it holds in the same way for every proof of the inequality, with or without plans (section 13, E5).
2. "Needles" in Theorem 1 may cross. There is a sufficient plan (uniform measure on a square, κ = 1/2) for which they must cross (E1). So with the meaning of the word in `paper/dilation-transport` the title is false.
3. The "if" parts of Corollary 1 and Theorem 2(a),(b) are true for closed sets A only. For Borel sets, the setting of the paper, there is a counterexample (section 9).
4. "Exactly the needles in the extremal cases" is true only as "at least the needles, in the strictly convex extremal pairs" (E3).

## 1. Setting and definitions (section 1 of the file)

Read line by line. Consistent. Remarks that matter later:

* "Sufficient" is tested on **closed** A only. The file says (correctly) that necessary conditions carry over to Borel A. It does not say that the *sufficient* directions do not carry over for plans and for families that are not closed. This is a real difference, see section 2.
* The word "needle decomposition" is defined as the dual object of a linear program: a superposition of *uniform* measures on segments, multiplied by one common function θ ≤ 1, plus a rest ν₀. The needles may cross, the needle measures are not κ-concave, no needle is asked to give C the mass μ(C), and ν₀ is not decomposed at all. This is not what `paper/dilation-transport` calls needles (Remark `rem:needlesK`: κ-concave probability measures on *pairwise disjoint* segments, almost all of which give C the mass μ(C)). For b = μ(C) the "decomposition" ν₀ = μ⌞G, m = 0 has no needle at all. See section 13.
* The proof "needle by needle" at the end of section 1 of the file is correct, for all Borel A with (1) on the closed family.

## 2. Lemma 1 (closed sets, closure, F_pi): VALID

(a) 1_A is upper semicontinuous for closed A, and the reverse Fatou lemma applies (functions ≤ 1 on [0,1]); the case x = z is empty. (b) follows. (c) H is closed (z = x+τ(y−x) is the limit of z_k = x_k+τ(y_k−x_k)), so π(H) = 1 gives supp π ⊂ H; then (b) gives (1) on the closure F_π. The converse uses only π(supp π) = 1. No gap. (4) is correct with the definition of the file (closed A).

**Closed sets cannot be replaced by Borel sets here (necessary clarification).** For Borel A the information on a family does not pass to its closure.

* *Families.* Let F be a countable dense subset of C×K. By Theorem 2(a) it is "sufficient". But A = C ∪ ⋃_j[x_j,z_j] is a Borel set with (1) on F and μ(A) = μ(C) < b (n ≥ 2).
* *Plans.* See section 9: there is a map T with T_#μ_C = μ and supp π = C×K, so π is "sufficient" by Theorem 2(b), and a Borel set A ⊃ C with (1) for **all** x ∈ C and all z ∈ [x,T(x)], but μ(A) < φ(μ(C)). So in the sense of the paper (implication `eq:implication`, Borel sets A) this T is *not* sufficient.

So the "if" parts of Theorem 2(a), (b) and of Corollary 1 are true for closed A only, and this must be written into the statements.

## 3. Lemma 2 (L beta is in C_0): VALID

β, extended by 0, is continuous on K because G is relatively open in K and supp β is compact in G. Continuity of Lβ: dominated convergence. Decay: if (x_k,z_k) → ∞, a subsequence has |x_k−z_k| → ∞ (then |Lβ| ≤ 2R max|β|/|x_k−z_k|) or |x_k−z_k| bounded and |x_k| → ∞ (then the segments leave B(0,R)). Complete for unbounded K.

## 4. Lemma 3 (duality): VALID

I rederived every step.

* *q and (5).* q(u,v) = max{sup u⁺, δ⁻¹sup v⁺} is a supremum of linear functionals and 0, so it is sublinear and monotone. For q₀ = q(β,Lβ) > 0 the function β/q₀ is admissible for P(F), which gives (5); q₀ = 0 forces β = 0. (Also P ≥ δμ(G) > 0, but this is not needed.)
* *p.* Finite from below: (β,Lβ) = (u+β,v+Lβ)+(−u,−v). Homogeneous (β = λβ′), p(0) = 0 by (5), subadditive because C_c⁺(G) is a convex cone. Hahn–Banach from the zero subspace gives a linear Λ ≤ p. Correct.
* *Riesz.* G = K∩(ℝⁿ∖C) is locally closed, F is closed in ℝ²ⁿ; both are locally compact with a countable base, so the dual of C₀(G)×C₀(F) is the product of the spaces of finite Radon measures, and positivity follows from Λ(u,v) ≤ P·q(u,v) ≤ 0 for u,v ≤ 0. An unbounded K is no problem, because Lβ ∈ C₀(F) by Lemma 2.
* *Mass.* Λ(u,v) ≤ P for 0 ≤ u ≤ 1, 0 ≤ v ≤ δ, and u ↑ 1, v ↑ δ gives γ(G)+δm₁(F) ≤ P. Correct. No mass is lost at infinity, because only this upper bound and (6) are used.
* *(6)* is Λ ≤ p at (−β,−Lβ), tested with the same β. Correct sign.
* *x = z.* Lβ(x,x) = β(x) = 0 for x ∈ C, so these pairs can be dropped.
* *Measurability.* (x,z,t) ↦ 1_E(x+t(z−x)) is Borel, so (x,z) ↦ ∫₀¹1_E(x+t(z−x))dt is Borel (Tonelli), and ∫Lβ dm = ∫β dν.
* *Radon–Nikodym.* μ⌞G ≤ γ+ν (finite measures) gives one density θ with values in [0,1]; the splitting with this common θ is exactly (2), and the value does not increase, since θ ≤ 1 only enters ν₀.

The density of μ is not used in this lemma.

## 5. Lemma 4 (random cubes): VALID

* *Geometry.* A cube that meets S has distance ≥ ρ/2 from C (diameter ≤ ρ/2) and lies in B(0,R). So B∩C = ∅. Cubes that stick out of K do no harm: only μ(B) = μ(B∩K) and mes(B∩[x,z]) with [x,z] ⊂ K are used, and A = K∖B is closed.
* *Expectation.* min over Q∩K is ≥ β−ω(h√n) there; faces are μ-null; |W| ≤ 2nh|B(0,R)| because hⁿ−(h−2h²)ⁿ ≤ 2nh·hⁿ; absolute continuity gives μ(W) → 0 and max μ(Q) → 0. This is the only place where the density of μ is used. It is convenient but not needed, see the remark below.
* *Long segments.* |x−z| ≥ 2R/δ: mes(B∩[x,z]) ≤ 2R ≤ δ|x−z|, deterministic. *Short segments.* If [x,z] meets B, then |x−z| ≥ ρ/2, since x ∈ C.
* *Net.* The pairs (x′,z′) that matter form a deterministic finite set: those with some (x,z) ∈ F, |x−x′|,|z−z′| ≤ h², ρ/2 ≤ |x−z| < R₁, x,z ∈ B(0,R+R₁). At most (c₁/h²)²ⁿ pairs. The points at the same time t differ by at most h² in the Euclidean norm, hence in the maximum norm; a point of the open cube Q′ has dist_∞ > h² from ∂Q, so the second point is in int Q. This also settles segments that run in a face: such a segment does not meet any Q′.
* *(7) and the mean.* p_Q ≤ (1−ε/2)(β(x+t(z−x))+ω₁) whenever x′+t(z′−x′) ∈ int Q (the comparison point x+t(z−x) is in K even if x′,z′ are not). So E Y ≤ (1−ε/2)δ+ω₁. Correct, and it uses Lβ ≤ δ only at the true pair (x,z) ∈ F.
* *Hoeffding.* Στ_Q² ≤ max τ_Q·Στ_Q ≤ 4h√n/ρ for ρ/2−2h² ≥ ρ/4; 2(εδ/4)²·ρ/(4h√n) = ε²δ²ρ/(32√n h). The constant is right. The union bound (c₁/h²)²ⁿe^{−c/h} → 0 is right.
* *End.* (1−ε/2)δ+ω₁+εδ/4 ≤ δ for ω₁ ≤ εδ/4. Right.

*Remark (the density of μ is not needed; a correction to my first draft).* I first wrote that Theorem 1 fails for a point mass. This is wrong. For any Borel probability measure μ shift the grid by a random vector: every point lies in W with probability at most 2nh, so μ(W) ≤ 2nh for some shift (with μ-null faces). If μ has no atoms, max μ(Q) → 0 by compactness. Finitely many atoms in G that carry almost all of the atomic part are added to B by tiny balls, whose length on segments from C is negligible because of the reserve εδ/2. So Lemma 4, and with it Theorem 1, holds for every Borel probability measure (`measure_with_atoms.py`).

## 6. Theorem 1, Corollaries 1 and 2: VALID (Corollary 1 for closed A only)

*The chain* P(F) ≤ P₁ ≤ P₂ ≤ W ≤ P(F): the first inequality is Lemma 4 with A = K∖B; the second is trivial (closed sets are Borel); the third is the computation at the end of section 1 of the file, which is valid for Borel A with (1) on F, for every decomposition; the last one is Lemma 3, which also gives attainment of the minimal *value* (not of the infimum over A; the file does not claim that). (i), (ii), (iii) mean P₁, P₂, W ≤ 1−b. No gap. Convexity of K is only used for [x,z] ⊂ K.

*Sanity checks.* (α) F closed and countable (or empty), n ≥ 2: W = μ(G) and P₁ = μ(G), as it must be. (β) F = C×K: Corollary 2. (γ) For n = 1 and finite F the theorem is finite linear programming plus a rounding of a density to stripes; tested in section 12.

*Corollary 1:* correct with the file's definition (closed A). For Borel A with (I_π) the direction "decomposition along F_π ⟹ bound" is false (section 9), because (1) then holds only for π-almost every pair and not on F_π. *Corollary 2:* correct for Borel and closed A, because C×K is closed.

## 7. Lemma 5 (the three extremal families): VALID

*(E₊).*
* The minimum in r exists (K−p compact), r is convex and 1-homogeneous from p, {r ≤ ϱ} = p+ϱ(K−p) is compact. r(w) = 1 ⟹ w ∈ ∂K, and e ∈ ∂K∖{p} ⟹ r(e) = 1: otherwise e is an inner point of [p,k] and the supporting hyperplane at e contains [p,k]. Both correct. The same argument gives: p ∈ ∂K is extreme, and the open segments (p,e) lie in int K.
* *p ∈ ∂K.* r is really discontinuous at p (points of ∂K near p have r = 1, r(p) = 0). The file claims continuity only on K∖{p}; the proof (closed graph for r(w) ≤ ϱ, and (p,e) ⊂ int K for the converse) is right. The later proofs use r only at inner points of nondegenerate segments, and an extreme point p is never one. So no hidden use of continuity at p.
* (c): p+([x,z]_λ−p)/ϱ = ((1−λ)s/ϱ)u+(λ/ϱ)z, the weights add up to 1 and run through (0,1); r = 1 there gives [u,z] ⊂ ∂K, so u = z. It also excludes z = p. Correct for p inside and on the boundary.
* (d),(8): μ(p+ϱΓ) = ϱ^{1/κ}μ(p+Γ) for both densities (exponent 1/κ−n+n). The image of μ under (e,r) is σ×κ⁻¹ϱ^{1/κ−1}dϱ; g(λ) = κ⁻¹(1−s)(s+λ(1−s))^{1/κ−1}; g is positive at 0 because s > 0 and strictly increasing because 1/κ ≥ n ≥ 2. σ > 0 on relatively open sets: correct, e(·) is continuous on K∖{p}.
* (e): the density to the power κ/(1−nκ) is a multiple of ℓ. Borell's criterion (density α-concave, α = κ/(1−nκ)) is used correctly; μ(C) = s^{1/κ}, μ(A₀) = (δs+1−δ)^{1/κ} = φ(μ(C)).

*(E₀).* dw = dw′dt, ϱ = t+ψ: c e^{−ψ}dw′·e^ϱdϱ; g(λ) = a e^{−a(1−λ)}; μ(C) = e^{−a}, μ(A₀) = e^{−δa}. (c) is strict convexity of ψ. Correct.

*(E₋).* Perspective function: H = tα(w′/t) is concave, with equality only for equal v. dw = t^{n−1}dvdt gives c α^{−1/κ}dv·ϱ^{1/κ−1}dϱ on ϱ ≥ 1, ∫₁^∞ϱ^{1/κ−1}dϱ = |κ|; g(λ) = |κ|⁻¹(S−1)(S−λ(S−1))^{1/κ−1} increases because 1/κ−1 < 0 and ϱ decreases in λ. For κ < 0 the criterion is convexity of the power κ/(1−nκ) ∈ (−1/n,0), which is linear in t. Correct. K, C, A₀ are closed because t ≥ 1/max α > 0 on K.

(9) is r_δ = r₀+(1−δ)(r₁−r₀). Correct.

*Numerical check* (`families_check.py`; n = 2 and 3; (E₊) with p in the centre and on the boundary, (E₀), (E₋); up to 343,000 random pairs each, half of them close to needles): convexity defect of r ≤ 10⁻¹⁵, μ(C) and μ(A₀) agree with the formulas within the sampling error, and near-equality pairs (excess of the density < 10⁻⁴) are all within 0.012 of an extremal needle. (My first run seemed to contradict (E₊) with p ∈ ∂K. The error was mine: I had used |u|²/(2u₁) outside the half space u₁ > 0, where the gauge is infinite.)

## 8. Lemma 6: VALID

f(λ) = r([x,z]_λ) is convex, f(λ) ≤ (1−λ)r₀+λr₁ ≤ r_δ for λ ≤ 1−δ, which is (1). In the equality case {f ≤ r_δ} is an interval that contains [0,1−δ] and has length 1−δ; f is continuous in (0,1), so f(1−δ) = r_δ = δr₀+(1−δ)r₁, and δ ∈ (0,1) forces f(0) = r₀, f(1) = r₁. A convex function that touches its chord at an inner point is affine; Lemma 5(c) applies. The possible jump of f at an end point (p ∈ ∂K) plays no role. No gap.

## 9. Theorem 2 (a), (b), (c): VALID for closed A; the "if" parts fail for Borel A

**(a) "if": VALID.** Lemma 1(b), then the bathtub argument for the increasing g on each needle, then (8), (9).

**(a) "only if": VALID.** A^ε = A₀∖U_ε is closed, contains C for ε < d, and loses mass because A₀ is a convex body or an unbounded closed convex set with interior points, and the density is positive there. (10): the ball takes at most 2ε_k from a segment.
* *Step 1.* (E₀): t(z_k) → −∞ puts z_k, hence the whole segment, into A₀, against (10). t(x_k) → −∞ with t(z_k) bounded: the part outside A₀ has 1−λ < |r_δ|/|r(x_k)|, so its length is bounded (|x_k−z_k| and |r(x_k)| are comparable), while δ|x_k−z_k| → ∞. (E₋): the same with H(x) ≥ c₃t and |w| ≤ c₂t. All cases are covered.
* *Step 2.* w₀ ∈ [x,z], |x−z| ≥ d, pointwise convergence of r at every λ ∈ (0,1) (extreme point p, or r continuous); r = r_δ at most once because f(0) ≤ r₀ < r_δ. So mes(A₀∩[x,z]) ≤ (1−δ)|x−z|, Lemma 6 gives (x,z) ∈ N, and disjointness of the needles outside C gives (x,z) = (x₀,z₀). Correct. x_k → p is harmless: the limit pair would have to be in N.

*Numerical check* (`remove_needle.py`, n = 2, all families, p also on the boundary, δ = 0.4 and 0.7): after the removal of {|x−x₀| < η, |z−z₀| < η} the set A₀∖U_ε satisfies (1) on the rest for ε up to about 0.3–0.5·η² (δ = 0.4) and violates it on C×K. So one needle, removed with a neighbourhood, always costs measure. Example: disc, s = 1/2, δ = 0.4, η = 0.2, ε = 0.0168: μ(A) = b−1.4·10⁻⁴.

**(b): VALID** for closed A. The choice of V, the points y_k = z_k+τ_k(z_k−x_k), and the two cases for τ_k are right; the second case contradicts z₀+τ(z₀−x₀) ∉ K.

**(c): VALID.** The explicit decomposition is right (density (g−g(1−δ))⁺+g(1−δ)min{1,g/g(1−δ)} = g). Uniqueness: all inequalities in the chain are between finite numbers, so ν₀(A₀∖C) = 0, θ = 1 a.e. on [x,z]∖A₀ and (x,z) ∈ N for m-a.e. pair. The identity for σ(M)∫_J g holds because (needle, λ) ↦ point is a homeomorphism onto G; the two one-sided limits at λ = 1−δ give m = g(1−δ)σ. Then ν₀ is determined. Correct.

**The closed-set convention is essential (counterexample for Borel A).** Let K be the unit disc, μ uniform, C = sK, κ = 1/2, 0 < e < arccos s, T₁(x) = R_e(x/s) (R_e = rotation by e), ϱ = |δs+(1−δ)exp(ie)|, A₁ = {|w| ≤ ϱ}. For t ≤ 1−δ we have |x+t(T₁(x)−x)| ≤ |(1−t)s+t·exp(ie)| ≤ ϱ (this function of t increases because cos e > s), so (1) holds for A₁, all x ∈ C and z ∈ [x,T₁(x)], and
 μ(A₁) = ϱ² = φ(μ(C))−η, η = 2δ(1−δ)s(1−cos e) > 0.
Take a sequence (x_j,z_j) that is dense in C×K and radii ε_j → 0. Choose compact D_j ⊂ C∩B(x_j,ε_j) and E_j ⊂ K∩B(z_j,ε_j) with μ_C(D_j) = μ(E_j) > 0 such that all the sets D_j and F_j = T₁⁻¹(E_j) are pairwise disjoint (nowhere dense sets, chosen one after the other). Let T map D_j to E_j and F_j to T₁(D_j) by measure isomorphisms, and T = T₁ elsewhere. Then T_#μ_C = μ and supp π = C×K, so π is "sufficient" by Theorem 2(b). All segments [x,T(x)], x ∈ D_j∪F_j, lie in an open set U with μ(U) ≤ const·Σε_j < η/2. Put A = A₁∪(U∩K). This Borel set satisfies (1) for **every** x ∈ C and every z ∈ [x,T(x)], but μ(A) < φ(μ(C)). So in the sense of the paper (Borel sets A) the plan of T is not sufficient. The same example refutes the "if" part of Corollary 1 for Borel A.

**Fix.** Write "for closed A" into Corollary 1 and Theorem 2(a),(b), and add this remark. For maps with regular families of segments (Monge's map) the paper proves the Borel statement separately.

## 10. Corollaries 3 and 4: VALID

*Corollary 3:* (x₀,z₀) ∈ supp π means positive measure of every neighbourhood; continuity of T at x₀ along points x → x₀ with T(x) → z₀ gives T(x₀) = z₀. *Corollary 4:* the parameters are right (s = u^κ, a = −log u, S = u^κ > 1; a ball has no segments in its boundary; the inner normal at p is positive on (K−p)∖{0}; 2−|v|² is positive and strictly concave on the unit ball). "The only needles that can occur in a proof" means: in a decomposition of value ≤ 1−φ(μ(C)) along C×K, that is, Theorem 2(c). It is not a statement about proofs in general.

## 11. The remarks (section 10 of the file, and the texts "Point of the definition", "Meaning")

1. *Remark 1:* correct for closed A. "The description of all proofs by one plan" should be "of all sufficient plans". The header says that the file "answers" the question "Which segments suffice?" of Problem 12.1(a). It gives a criterion (existence of a dual certificate). It does not say which segments must be added to the segments of the Knothe or the Brenier map, and it does not touch the first question of 12.1(a) (can one prove the inequality by means of these maps with more segments?).
2. *Remark 2:* **correct.** I checked the claim on Monge's map with the uniqueness statement `prop:monge-unique`(b) of the paper. (E₊): u(w) = −|w−p| is 1-Lipschitz, u(x)−u(T(x)) = |x−p|(1/s−1) = |x−T(x)|, T is increasing on the rays from p, and T_#μ_C = μ because μ(p+s(E−p)) = s^{1/κ}μ(E). (E₀): u = −t, T = translation by a. (E₋): u(w) = |w|, C = S·K, μ(SE) = S^{1/κ}μ(E). No moment condition is needed in the paper. The rays: u(x)−u(y) = |x−y| extends to supp π by continuity, so the needles from Theorem 1 lie in transport rays. **But:** x ↦ p+(x−p)/s, x ↦ x+a·e_n and x ↦ x/S are also triangular with increasing components and gradients of convex functions. So in all extremal pairs of Theorem 2 *the Knothe map, the Brenier map and Monge's map are the same map* (section 13, E4). The file does not mention this.
3. *Remark 3:* correct for closed A (Lemma 1(a) on supp π). It is consistent with `rem:monge-ball`(b) of the paper, where whole segments do not suffice: that pair is not one of the extremal pairs.
4. *Remark 4:* correct as "there is also a proof by integration over needles" (even the density of μ is not needed, section 5). It does not follow that the given proof was one.
5. *Remark 5:* fair. It should add that Lemma 4 generalizes a step that is already in the paper (proof of `thm:highdim`: a density β is replaced by thin stripes), and should name the known dualities of the same type (section 13).
6. *"Point of the definition":* "This remains true if the plan was chosen with a view to A, as long as the last step uses only these densities." True, but it excludes by definition the interesting case: a last step that uses *how* the plan was obtained from A.
7. *"Meaning":* "must produce, in the extremal cases, **exactly** the needles" is not what is proved. Theorem 2(a),(b) say "contains"; μ_C⊗μ is sufficient and contains all segments. And "in the extremal cases" must read "in the strictly convex extremal pairs (E₊), (E₀), (E₋)"; without strict convexity it is false (section 13, E3).

## 12. Numerical tests

Programs in `code_audit_A/`, outputs next to them (`*.out`). One core each, low priority.

| program | what is tested | result |
|---|---|---|
| `theorem1_finite_family.py` | Theorem 1 for n = 1, 40 random finite families (1–39 segments), exact partition; closed set A built from the primal solution; θ, ν₀, m built from the dual one | inf μ(A) = 1−W up to 1.1·10⁻¹⁶; (1), θ ≤ 1 and the bound for 200 random sets per instance hold in all cases |
| `disc_lp.py` | disc, s = 0.5, δ = 0.4, chords from ∂C with angle ≤ 60°, 36×10 polar grid | full family: 0.640000 = φ(μ(C)), and the optimal m is entirely on the radial needles; without the chords near one needle: 0.639169 < φ; without three: 0.638784 |
| `remove_needle.py` | Theorem 2(a) "only if": A₀∖U_ε after removal of a neighbourhood of one needle; (E₊) with p in the centre and on the boundary, (E₀), (E₋); δ = 0.4, 0.7 | (1) holds on the rest of the family and fails on C×K; the admissible ε is about 0.2–0.5·η²; μ(A) < b in all 24 cases |
| `families_check.py` | Lemmas 5, 6 for n = 2, 3 | no violation; near equality only near N; masses agree |
| `formula8_check.py` | formula (8) with the σ and g of the file, n = 2, all families, two test sets that are not made of needles or level sets | agreement with direct integration up to 5.6·10⁻⁵ (grid error) |
| `rotation_plan.py` | the plans T_e(x) = R_e(x/s) on the disc (section 13, E2) | linear program = formula |δs+(1−δ)exp(ie)|² up to 2·10⁻⁶ for 12 of 12 angles |
| `cylinder_nonunique.py` | extremal pair without strict convexity (E3) | tilted needles give exactly 1−φ(μ(C)); linear program 0.60613 (u^δ = 0.60653, grid error) and 0.44933 (0.44933) |
| `crossing_needles.py`, `crossing_plan_explicit.py` | sufficient plan with forced crossings (E1) | values (1−c)²+2δc and 1−c+δc confirmed; explicit plan checked |
| `measure_with_atoms.py` | Theorem 1 for n = 1 when μ has atoms (remark in section 5) | P(F) tends to W, gap ≤ 6.1·10⁻⁷ for cells of length 10⁻⁵ around the atoms |
| `random_cubes.py` | the construction of Lemma 4 on the disc, δ = 0.4, ε = 0.5, worst average of β equal to δ | largest density of B found on segments from C: 0.560, 0.447, 0.358, 0.333 for h = 1/50, 1/200, 1/800, 1/3200; μ(B) = 0.2613 at the finest grid, limit (1−ε/2)∫β dμ = 0.2619 |

Lemma 4 is asymptotic (e^{−c/h} must beat h^{−4n}); the simulation only searches for bad segments, the proof was checked by hand.

## 13. Interpretation (point 9 of the order)

### 13.1 Five facts that limit the title

u = μ(C); "sufficient" as in the file (closed A, bound φ(u)).

**E1. A sufficient plan whose needles must cross.** n = 2, K = [−20,20]², μ uniform, κ = 1/2 (the best exponent), δ = 1/2, c = 1/4. Let G₁ = (0,ℓ)², G₂ = (1,2)×(0,1), C = K∖(G₁∪G₂), v_i = μ(G_i), D = diam(G₁∪G₂)/δ. Write μ_C = (1+q)μ on C, q = 1/u−1. The plan π:
* The surplus qμ of three thin strips goes along G: left of G₁ at the heights 0 < y < cℓ, horizontally to the right end of G₁; below G₁ at 0 < x < cℓ, vertically to the upper end; left of G₂, horizontally to its right end. (Affine maps, so that ((0,y),(ℓ,y)), ((x,0),(x,ℓ)), ((1,y),(2,y)) ∈ supp π.)
* The surplus of the other points at distance < D from G₁∪G₂ is moved vertically away (up for y > 0, down for y ≤ 0) by 2D+2; these segments do not meet G₁∪G₂.
* The rest of G₁∪G₂ is filled from points at distance ≥ D. Such a segment gives no information: mes(G∩[x,z]) ≤ diam G ≤ δ|x−z|.
* All other mass stays where it is (reduced where the shifted surplus arrives; q ≤ 1).

So (1) on F_π restricts A only on the needles named above and their initial pieces. Value of the plan: P(F_π) = W = w₁v₁+δv₂, w₁ = (1−c)²+2δc = 13/16. (Dual: both families, and ν₀ = μ on (cℓ,ℓ)². Primal: β = 1 on (cℓ,ℓ)², δ/(1−c) on the two arms, 0 on (0,cℓ)², δ on G₂.) If the needles that carry m lie on pairwise disjoint segments, then no horizontal needle passes x = cℓ or no vertical one passes y = cℓ, since otherwise they cross in (0,cℓ)². In the second case test with β = 1 on (0,ℓ)×(cℓ,ℓ) and β = δ on the rest of G: the value is ≥ w₂v₁+δv₂, w₂ = 1−c+δc = 7/8 > w₁. Choose ℓ (≈ 0.01118) such that W = 1−φ(u). *Then π is sufficient for the sharp inequality, but no decomposition along F_π with value ≤ 1−φ(u) consists of pairwise disjoint needles.* (Any δ ∈ (0,1) works, with c < 1−δ and a square that is large compared with diam G/δ.)

In the language of `paper/dilation-transport` needles are pairwise disjoint. In that language the title of the file is **false** for this pair. The disclaimer (1) under "What is not claimed" is therefore not a matter of caution but necessary.

**E2. Plans without a single extremal needle reach the sharp constant in the limit.** K the unit disc, C = sK, T_e(x) = R_e(x/s), 0 < e < arccos s. The best bound that follows from all initial pieces is exactly
 b(e) = |δs+(1−δ)exp(ie)|² = φ_{1/2}(u)−2δ(1−δ)s(1−cos e).
(Upper bound: the disc A₁ of section 9. Lower bound: the needles from s·exp(iθ) to exp(i(θ+e)); |w|² increases along them with increasing speed g_e, so m = g_e(1−δ)dθ/2π gives 1−b(e).) No pair (x₀,z₀) is in supp π, |T_e(x₀)−z₀| = 2sin(e/2), and b(e) → φ_{1/2}(u). So the sharp inequality for this extremal pair *is* reached by a sequence of plans that avoid all extremal needles. Moreover, the same μ is log-concave, and for κ = 0, s = 1/2, δ = 0.4, e = 0.7 we get b(e) = 0.5836 > u^δ = 0.5743: here a plan whose segments are not transport rays, and which does not move mass along disjoint needles (segments [x,T_e(x)] of random points cross with positive frequency), is sufficient for the sharp log-concave inequality. The needles are forced only for the exact constant in the exact extremal pair.

**E3. Without strict convexity the needles of localization are not forced.** K = [0,1]×(−∞,0], density e^t, C = {t ≤ −a}, κ = 0. Equality holds for A₀ = {t ≤ −δa}, so this is an extremal pair; the needles of localization (and the rays of Monge's map) are the vertical ones. Take V(q) = v₀sin(πq) with 0 < v₀π ≤ (1−e^{−aδ})/δ and v₀π < 1/(1−δ), and the needles from (q−(1−δ)V(q),−a) to (q+δV(q),0), 0 ≤ q ≤ 1. At the level λ = 1−δ+τ their abscissa is q+τV(q), and
 1+τV′ ≤ e^{−aτ} for −(1−δ) ≤ τ ≤ 0, 1+τV′ ≥ e^{−aτ} for 0 ≤ τ ≤ δ
(tangent and chord of a convex function). So m = g(1−δ)dq, θ = 1 above A₀ and ν₀ = 0 below give a needle decomposition with value exactly 1−φ(u), and none of its needles with 0 < q < 1 is vertical. A sufficient *map* that avoids all vertical needles over (0,1): in the coordinates (abscissa, y), y = 1−e^{t+a} on C and y = 1−e^t on K, both μ_C and μ are Lebesgue measure on [0,1)²; put T(X(q),y) = (Y(q), yX′(q)/Y′(q)) for small y, with X = q−(1−δ)V, Y = q+δV (Jacobian 1), and take any measure isomorphism for the rest. So "a method that works for all pairs must produce, in the extremal cases, exactly the needles of the localization method" is false if "extremal" means "equality holds". The strict convexity in the definitions of (E₊), (E₀), (E₋) cannot be dropped from Theorem 2, and the paragraph "Meaning" must mention it.

**E4. The extremal pairs do not distinguish the methods.** In (E₊), (E₀), (E₋) the Knothe map, the Brenier map and Monge's map coincide (section 11, item 2). So the Knothe and the Brenier method also "produce the needles in the extremal cases", although the paper proves that their information is not sufficient in general (`thm:highdim`). Producing the needles in the extremal cases does not make a method a localization.

**E5. Theorem 1 applies to every proof of the inequality.** The product μ_C⊗μ is a transference plan, and (I_π) for it is the full information (for C = supp μ_C). It is sufficient if and only if the sharp inequality holds for (μ,C) (Corollary 2). So in the sense of Theorem 1 *every* proof of the Bobkov–Nazarov inequality, by whatever method, "is a decomposition into needles". A criterion that no conceivable proof can fail says nothing about the way in which a proof works.

### 13.2 What is excluded and what is not

*Excluded.* (X1) A family of segments that start in C whose densities give μ(A) ≥ b for all closed A, but whose closure carries no superposition (2) of value ≤ 1−b. Such a superposition is never trivial for b > u: from ν₀(G)+δm ≤ 1−b and μ(G)−ν₀(G) ≤ m one gets that the needles carry at least the mass (b−u)/(1−δ) of μ on K∖C; for b = φ(u) and u → 1 this is almost all of 1−u. (The file should say this; it is the honest content of "the segments must contain needles".) (X2) For the exact strictly convex extremal pairs and the exact constant: a plan that misses the neighbourhood of a single needle of the localization method.

*Not excluded.* (N1) A proof of sufficiency that never uses the needles, for Monge's map, for μ_C⊗μ or for any other plan; Theorem 1 only says that a second proof by needles exists as well. (N2) Sufficient plans whose needles cross or are not transport rays (E1, E2). (N3) A sequence of plans without extremal needles (E2). (N4) A plan that depends on A, with a last step that uses this dependence. (N5) More information on A than densities ≥ 1−δ on segments from C: other segments, other levels δ′, intermediate sets, iteration in δ. This includes what panel 2 names: the Knothe or the Brenier map with more information (if the additional segments start in C, Theorem 1 gives a condition on the enlarged family, but it excludes no such proof). (N6) Extremal pairs that are not strictly convex (E3).

### 13.3 Is the title justified? Are the theorems "a theorem that there is none"?

The sentence "a proof of the sharp inequality through the segments of a transference plan is always a decomposition into needles" is **not justified as it stands**. It confuses "a certificate exists" with "the proof is the certificate" (Farkas' lemma does not say that every proof of an inequality exhibits its multipliers), and with the paper's meaning of *needle* it is false (E1). Justified is: *if the densities of A on the segments of a plan suffice, then these segments, up to closure, also carry a superposition of (possibly crossing) uniform needles that proves the bound; in the strictly convex extremal pairs this superposition is unique and is the localization.*

The three panels ask for a proof that "does not first decompose μ into one-dimensional pieces, or a theorem that excludes it" (panel 3), "does not pass through a decomposition into needles" (panel 2), "is proved without a decomposition into needles" (panel 1). Problem 12.1 asks the same. These are statements about proofs. **My opinion: the new theorems are not "a theorem that there is none" in this sense.** They are such a theorem only for the narrower formal question "is there, for a strictly convex extremal pair, one plan whose segments suffice and avoid the localization needles?" (answer: no). They explain well why every known sufficient plan shows needles. I would not change the status of N105 for n ≥ 2 on the basis of this file; I would add it to the sheet as a structure theorem.

The short wording in the table of panel 3, "a proof by a plan that is not a decomposition into needles, or a theorem that there is none", can be read in five ways:

| reading of "a proof by a plan that is not a decomposition into needles" | status |
|---|---|
| (a) a sufficient plan whose segments carry no superposition (2) of the right value | none (Theorem 1); but this holds by duality for every true bound and every method (E5) |
| (b) a sufficient plan that avoids the localization needles, strictly convex extremal pair, exact constant | none (Theorem 2) |
| (c) the same for other pairs with equality | exists (E3) |
| (d) a sufficient plan whose segments carry no decomposition into pairwise *disjoint* needles | exists for some pairs (E1) |
| (e) a proof that does not use a decomposition into needles | open, not addressed by the file |

As I read them, the panels and Problem 12.1 mean (e). The file proves (a) and (b).

### 13.4 What a sceptical referee would object

1. The word *needle* is redefined as the dual variable of a linear program; the result is then announced with the old word.
2. Theorem 1 is about information, not about proofs, and it has no content that is specific to transference plans (E5).
3. In the extremal pairs all classical maps agree (E4), so Theorem 2 cannot separate transport from localization. For the other pairs the file gives only the reformulation "not sufficient ⟺ no certificate".
4. Rigidity holds only at exact equality (E2) and needs strict convexity (E3).
5. Sufficiency is defined with closed sets; with Borel sets, as in the paper, the equivalences for plans fail (section 9).
6. Theorem 1 is routine duality; Theorem 2 is the equality case of a one-line convexity argument plus complementary slackness.

I share 1–5. On 6: routine, but correct, short and useful; Theorem 2(a) is a clean statement that I have not seen elsewhere.

### 13.5 Trivial or known?

* *Trivial parts.* (iii) ⟹ (ii) of Theorem 1; the case b ≤ μ(C); Theorem 2(a) "if" (the known computation for the equality case, compare `rem:monge-ball`(a) of the paper).
* *Standard parts.* (i) ⟹ (iii) is the duality between fractional packing (densities β with small averages on segments) and fractional covering (superpositions of segments, cost δ, and points, cost 1). Results of the same type: Kellerer's duality theorems for marginal problems (1984); the equality of fractional plank covering number and measure matching number (Aharoni, Holzman, Krivelevich, Meshulam, *Fractional planks*, Discrete Comput. Geom. 27 (2002)); weighted covering and separation numbers (Artstein-Avidan, Slomka, arXiv:1310.7892). In Klartag's needle decomposition a duality of this kind (Kantorovich's) is also behind the needles, but there it produces *disjoint* rays. The passage from densities to sets by random cubes is a standard rounding.
* *Not found.* In a short search on the web I found neither Theorem 1 for dilations or for localization, nor the forced needles of Theorem 2, nor a proof of the sharp inequality for general sets without needles in dimension n ≥ 2. The later papers on dilation inequalities that I saw (Tsuji, arXiv:2104.04705 and 2305.07268) use needles or treat symmetric convex sets. This was not a systematic search.

### 13.6 Wording that the theorems do support

Title: "Which segments suffice for the sharp dilation inequality? A duality, and forced needles in the strictly convex extremal cases." Status line: "A family of segments (or a plan) is sufficient, for closed sets, if and only if it carries a superposition of needles, possibly crossing, of the right value. In the strictly convex extremal pairs every sufficient plan contains all needles of the localization method. This does not exclude proofs that do not use needles."

## 14. Table of verdicts and overall verdict

| item | verdict |
|---|---|
| Section 1, "needle by needle" estimate | VALID (Borel A, closed family) |
| Lemma 1 (a), (b), (c), and (4) | VALID |
| Lemma 2 | VALID |
| Lemma 3 (duality) | VALID |
| Lemma 4 (random cubes) | VALID |
| Theorem 1, attainment, closed = Borel | VALID; the heading "every proof is a decomposition into needles" must go (F1) |
| Corollary 1 | VALID WITH FIX F3 (true for closed A, as defined; the "if" part is false for Borel A) |
| Corollary 2 | VALID |
| Lemma 5 (a)–(e): (E₊) with p inside and on the boundary, (E₀), (E₋) | VALID |
| Lemma 6 | VALID |
| Theorem 2, first statements | VALID |
| Theorem 2(a) | VALID with the file's definition; WITH FIX F3 ("only if": nothing to change) |
| Theorem 2(b) | VALID with the file's definition; WITH FIX F3 ("only if": nothing to change) |
| Theorem 2(c), existence and uniqueness | VALID |
| Corollary 3 | VALID |
| Corollary 4 | VALID |
| Remarks 1–5 | VALID WITH FIX F6; the statement on Monge's map in Remark 2 is correct |
| "Meaning" | VALID WITH FIX F4 |
| Title and the status sentence "This file proves the theorem that there is none" | INVALID as written, F1 |

**Necessary fixes**

* **F1.** Title, header and heading of Theorem 1: a sufficient family *carries a superposition of needles*; this is not a statement about proofs. Delete "proves the theorem that there is none", or say in which reading (13.3, table: (a) and (b)).
* **F2.** At the definition: this "needle decomposition" is not the one of `paper/dilation-transport`. Needles may cross, and for some pairs they must (E1).
* **F3.** Write "for every closed A" into Corollary 1, Theorem 2(a),(b) and "Meaning", and add that the "if" parts fail for Borel A with (I_π) (section 9), and for families that are not closed (section 2).
* **F4.** "Exactly the needles" → "at least the needles"; "in the extremal cases" → "in the strictly convex extremal pairs (E₊), (E₀), (E₋)" (E3 shows that strict convexity is needed).
* **F5.** Extend "What is not claimed": sequences of plans (E2); the Knothe, Brenier and Monge maps coincide in the extremal pairs (E4); Theorem 1 holds for every proof of every such bound (E5); plans that depend on A.
* **F6.** "It also answers the question 'Which segments suffice?'" → "It gives a criterion". Add the references of 13.5 to Remark 5.

No fix concerns a proof. I found no error in any of the proofs.

**Overall verdict: VALID WITH FIXES.** The mathematics is correct and complete with the definitions of the file. The fixes concern the scope of the statements (closed sets, strict convexity) and the interpretation, which claims more than is proved.
