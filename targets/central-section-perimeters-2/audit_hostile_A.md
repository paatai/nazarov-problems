Curated by Paata Ivanisvili

# Hostile audit A — target `central-section-perimeters-2` (problem N115)

Audited file: `constructor_A.md`, md5 5dd7358867eaae64d3d3e33e6ea75544. Tuesday 22 December 2026. All times are Pacific. No `blind_*` file of the target was opened. I had not worked on this target before.

## 0. Verdict

| Claim | Verdict |
|---|---|
| Theorem 1 (b): a body of revolution K₁ and a body K₂ that is not a body of revolution, both origin-symmetric, C^∞, of positive curvature, with equal perimeters of all central sections | **VALID** |
| Theorem 1 (a): K₂ = UK₁ ≠ K₁ with a rotation U | **VALID** |
| Uncountably many pairs, arbitrarily close in C^m | **VALID** |
| N115 (Gardner, Problem 7.6, two bodies; Alfonseca–Nazarov–Ryabogin–Yaskin 2023, §7, Problem 4) is answered: NO | **VALID** |
| Novelty | new as far as I can tell (Section 5) |

Required fixes: none. Section 4 lists short additions (each one or two lines, all specified) and corrections of wording; none of them changes a statement.

*One correction of the task description, not of the file:* in Theorem 1(a) the body K₁ is **not** a body of revolution, and it cannot be one. If K₁ is a body of revolution about ℝe₃, K₂ = UK₁ ≠ K₁ and all perimeters are equal, then the perimeter function is invariant under the rotations about two different axes, so it is constant, and K₁ is a ball by Lemma 4.2 (compare K₁ with a ball) — a contradiction. The file states (a) correctly.

## 1. The problem and what is settled

*Source.* [ANRY, §7, p. 22, Problem 4]: "Let K₁ and K₂ be two origin-symmetric convex bodies in ℝ³ whose central sections have equal perimeters. Does it follow that K₁ = K₂?" I checked the text in the authors' preprint. The same question, with "for every plane H through the origin", is quoted from Gardner's book (Problem 7.6, p. 289) by Yaskin (2010), Ryabogin–Yaskin (2013, Question 1.1) and Ryabogin–Yaskin–Zvavitch (2013, after Question 1). Gardner's update, Version 3.0 (14 September 2026), says on Problem 7.6: "The problem as stated, in all its versions, is still open." So the meaning is: per(K₁∩u^⊥) = per(K₂∩u^⊥) for every u ∈ S². Theorem 1 answers exactly this, negatively, in the smallest reasonable class (C^∞ boundary, positive curvature), hence also for star bodies. By (b) the answer stays negative if K₁ = K₂ is replaced by "K₁ and K₂ are congruent".

*Not settled:* (1) one of the bodies is a ball (constant perimeters; N114, Problem 3 of the survey); (2) two convex bodies that are only Hausdorff-close to the ball (in C² near the ball uniqueness holds, by the earlier theorem of this project); (3) the versions in ℝⁿ, n ≥ 4, for intrinsic volumes V_i of k-dimensional central sections, i < k (Question 1 of Ryabogin–Yaskin–Zvavitch), except n = 3, k = 2, i = 1.

*No conflict with known theorems.* Howard–Nazarov–Ryabogin–Zvavitch (unpublished): C¹ star bodies of revolution; the sources report it differently (Yaskin 2010: one of the bodies is a ball; the survey of 2013 and Gardner's update: the problem in the class of C¹ star bodies of revolution). In both readings K₂ of Theorem 1(b) is outside the class. Lemma 4.2 proves the statement for smooth bodies with a common axis. Rusu: infinitesimal statement at the ball. Yaskin: polytopes; uniqueness for polytopes is not stable under approximation. The local uniqueness in C² near the ball: the bodies here are long (in the proof), or have aspect ratio 3 (in the example). The areas of the sections of K₁ and K₂ differ, as they must (Funk).

## 2. Check of the proof, line by line

I recomputed every formula by hand. After that I had the text read by two further critical readers, who saw only the file itself (one: Sections 1–4, 7.3, 9.1, 10; one: Sections 4–9), with their own numerical tests. Both found no error; their remarks are included in Section 4. Result for each part:

* **Section 1.** (1.1), Lemma 1.1: E_y − (E_p)' = −(Γ+Γ_tt)(Γ²+Γ_t²)^{−3/2}: correct. Γ+Γ_tt = D²Γ(θ)[θ',θ']: correct. Part (ii): correct.
* **Lemma 2.1.** Correct; the extension of ω from {u ⊥ θ} and the expansion in Y_α(u)Y_β(θ) give a convergent series of operators Y_αRY_β.
* **Lemma 2.2.** R = e^{iπΛ/2}q(Λ) on even functions, q(l) = 2√π Γ((l+1)/2)/Γ(l/2+1): correct (e^{iπl/2} is the sign of P_l(0)). Conjugation by e^{iπΛ/2} moves the symbol along the geodesic flow by π/2; the principal symbol of R^{−1}T_ω at (θ,ξ) is ω(θ,η), η ⊥ ξ, positive. So the operator is elliptic of order 0, Fredholm, and of index 0 by the homotopy to ω = 1. The estimate in (ii) is stable under small C^{m₀} perturbations, so it is uniform near a compact set of weights.
* **Blocks.** 𝓜_j is invariant, each block has index 0 along the homotopy, because R|𝓜_j is invertible.
* **Proposition 3.1.** Φ is smooth tame. Its derivative is (3.2): the sign −F is right, and for X = X_n^− the weight ½(ω_{Γ+g}+ω_{Γ−g}) is invariant under R_{π/n}, because the two terms are exchanged. (3.4): for |J| = k, T_ωX^Jg = X^J(f−Σμ_if_i) − Σ T_{X^{J'}ω}X^{J''}g by Lemma 2.3; Lemma 2.2(ii) is applied to X^Jg, which is even but not in X; that is allowed, since (ii) holds on all even functions. The interpolation inequality is used correctly, and the result is tame: loss of ½ derivative in f and of m₀+4 derivatives in g, for all k. Hamilton's Theorem II.3.1.1 (a continuous tame family of inverses is smooth tame) and III.1.1.1 are used with their hypotheses: DΦ(τ,g,μ) is bijective for **all** points of 𝓤, which is arranged by the condition ‖g‖_{k₀} < ε. The degree argument is standard: det S(τ_±) ≠ 0 with opposite signs, a homotopy without zeros on |ε| = r is impossible.
* **Lemma 4.1.** Recomputed: D²Φ(w)[w',w'] = N+rG'', (1+P²)|∇Φ|² = G²+r(N²+G'²), dt = l|w|^{−2}dχ; the factor is 4(1+P²). Correct. (4.2): T₄(√(t/σ)) = (t²−6tr+r²)/σ²: correct.
* **Lemma 4.2.** Correct (Abel operator, Gronwall). It shows also that two bodies of revolution with a common axis and equal perimeters coincide.
* **Lemma 5.1.** M(0,σ) = σ²N/G³. The identities E[t^{−1/2}] = E[t^{1/2}] = 0 and J_M[t^{−1/2}] = 0 for the two linear terms of K: recomputed (1−2+1; 1−6/5+1/5; 1/5−6/5+1). The Euler operator has the exponents 3/2, 5/2; the solution formula for E[b̃] = h is right, and b̃ = O(t^{3/2}). The contraction has the factor Cσ₁. For σ ≥ σ₁ it is a Volterra equation of the second kind with bounded kernel. The kernel is linear in G'', so L¹ convergence of G'' is enough in (ii).
* **Lemma 6.1, 6.2.** κ is completely monotone, κ̂ is a Stieltjes function, 1/(λκ̂) is a Stieltjes function: correct ([SSV12, Thms 7.3 and 6.2]). κ̂(0) = 2. (6.1), (6.2) and Lemma 6.2: correct.
* **Lemma 6.3** (named by the author as weakest). I checked (6.3)–(6.6) term by term. The point is that 𝒜_{τ₀} is applied to a function of σ whose kernel is (1+r)^{−3/2}r^{−1/2} up to an error of relative size ε, with the constants of (H1), (H2) only. The term h₃ contains the unknown b, and enters with the factor M'(σ^{−5/2}L²+σ^{−2}Lτ₀^{−1/2}); after multiplication with σ^{3/2} this is M't₀^{−1}L(t₀)², small for large t₀. The term ∫b e_t is ≤ CεM'σ^{−3/2}. So M ≤ CL(t₀)²+½(M+t₀) for large t₀ and small ε: closed. M is finite, since b is continuous on [t₀,σ₁], σ₁ < σ_*. The order of choices (t₀ from Z, C₀; then ε₀) is right, and nothing depends on σ_*. **Correct.**
* **Lemma 6.4.** (6.7) and W' = 6(κ̂'/κ̂)W: correct, W(0+) = 64C_W ≠ 0. If ∫b₀ = ∫b₁ = 0, then b̂_i = O(λL³), b̂_i' = O(L³), so W → 0: contradiction. So exactly one line of solutions has integral 0. This is the heart of the construction, and it is a complete proof.
* **Section 7.** G_{c,τ} = ν+ϑv for v ≥ Z; tangent sphere; v_c = c(1+O(1/c)). N = 1−c^{−2}∫_0^v sψ > 0, G'' ≥ 0. (H1) uses c^{−2} ≤ C/(1+r) for r ≤ v_c²: correct. (H2) holds with ε = O(1/c), for all r ≥ 0. Smoothing: possible, with both moments restored by bumps inside (0,Z), where ψ_τ is bounded below; the family stays affine in τ. Γ_{c,τ,δ} is the gauge function of a sphere near the axis, so it is smooth at the poles.
* **Lemma 8.1.** v_c ≥ c/R_c > B: correct. The map 𝖡 sends the section circle to {X₁ = x}, x = B/P, and the latitude v to the latitude at distance B/v from the axis. δn = η/Y, κ = 1/(R_cY), the length elements: correct; w_iY^{−2}√(1−x²) = x^{2i}. The relations are ∫cos^{2i}χ cos4χ dχ = 0, i = 0, 1. Correct.
* **Section 9.** (9.2) is a *necessary* condition for a solution of T_ωg+μf_c = 0. That is enough: it gives injectivity of the bordered operator, and index 0 gives bijectivity. The formula μ̂(τ) = c²μ(τ) uses only the necessary conditions too. Correct.
* **Lemma 9.1.** The majorant (1+r)^{−1/2}r^{−1/2} is integrable on {0 < v < v_c < P}. Correct.
* **Lemma 9.2** (named as weak). v ≤ V: (1+P²)k_GT₄r^{−1/2} = (P^{−2}+c^{−2}ψ_τ)(1+O_V(c^{−2})), uniformly for P ≥ v_c: correct. V < v < v_c: the bound (9.3) is uniform in c by Lemma 6.3; the two regions give C/V and Cc^{−1}log c. The order of limits (first c → ∞, then V → ∞) is right. Correct.
* **Proposition 9.3.** det(I₀,I₂;I₂,I₄) = π²/256 ≠ 0; the last component of 𝔐_τ^{−1}(0,0,1) is τ. Correct. So the 4-block changes sign.
* **Section 10** (parity argument, named as weak). The path Γ_{s,τ} = (1−s)|x|+sΓ_τ¹ is used only to exclude that a higher block is singular for all τ: at τ = 0 the blocks j ≥ 8 are invertible for all but finitely many s. Then every block has finitely many singular τ, and Σ_iπ_{i,j} is the parity of the number of sign changes of the block j on (−τ_*,τ_*). For X_n^− with the largest n = 4(2m+1) with odd parity all multiples (2m+1)n, m ≥ 1, have even parity; so for some i the determinant of the whole space X_n^− has a zero of odd order at τ_i. This is correct, for X_n^+ as well (there the block 𝓜₀ is never singular by Lemma 4.2). The determinant of the bordered operator on X is the product over the singular blocks; the other blocks are invertible, also uniformly (Fredholm of index 0 and injective).
* **Step 6.** K₂ is invariant under R_{2π/n}, n ≥ 4; R_{2π/n}e' = ±e' only for e' = ±e₃. So K₂ is not a body of revolution. Correct.

*A shorter way to (a).* (a) follows from (b): if K₁ is a body of revolution about ℝe₃ and K₂ is not, and the perimeters are equal, then per(K₂∩u^⊥) is invariant under the rotations R_β about e₃, so K₂ and R_βK₂ have equal section perimeters for every β, and R_βK₂ ≠ K₂ for some β. So Step 5 and the spaces X_n^− are not needed.

## 3. Own numerical tests (evidence only; code in `code_audit_A/`)

1. **The statement itself** (`own_pair.py`, written from the statement only; output `own_pair_output.txt`). K₁ = {√(ρ²+a²)+√(z²/9+a²) ≤ a+√(1+a²)}. Unknown: the gauge function Γ_a+g of K₂, g with the modes cos4kχ, polynomials in the stretched variable z/3; chord iteration for a bordered system, then a secant step for a. Check on 60 random planes with another quadrature (8192 nodes, derivatives by FFT, no symmetry used). Results for max|Γ₂/Γ₁−1| ≈ 9.7·10^{−4} on these planes, a = 0.1554362029:

| functions per mode | singular parameter a* | max difference of the perimeters |
|---|---|---|
| 16 | 0.1551230 | 4.8·10^{−7} |
| 24 | 0.1554154 | 3.0·10^{−8} |
| 36 | 0.1554205762 | 4.2·10^{−10} |
| 50 | 0.1554205917 | 5.5·10^{−12} |
| 64 | 0.1554205917 | 5.8·10^{−14} |

   The perimeters lie between 6.28 and 12.79. With the mode 4 part of g alone the difference is 3.7·10^{−5}. The curvature of all tested sections of K₂ is positive (≥ 0.023), so K₂ is convex. The convergence is exponential in the resolution, so this is not an artefact of a near-solution. The author's example is reproduced: at distance 3.175·10^{−3} I find a = 0.1555793 (author: 0.1555784 at 3.2·10^{−3}), modes 4, 8, 12, 16, 20 of the same sizes, and perimeters equal up to 3·10^{−11}.
2. **Sections 6–9** (`own_asymptotics.py`, own discretization of the mode-4 equation). m(A_{(1,0)}) = 0.8767, m(A_{(0,1)}) = 0.3524; v³|a| stays bounded (Lemma 6.3); A_* has one sign change at v ≈ 0.81; ∫v²A_* = −0.8105 (−8/π² = −0.8106 follows from (6.7)). Lemma 8.1: for four test functions and two values of v_♯ the relations i = 0, 1 hold up to 10^{−7}–10^{−16} relative to the integral of the absolute value, i = 2 does not hold (0.2–0.5). Lemma 9.2: for three profiles c²D_i converges to the stated limit with an error ~1/c (c = 10, 20, 40, 80); the determinant is positive for two profiles and negative for the third one.
3. **Proposition 9.3, end to end** (`own_capsule.py`, `own_capsule_output.txt`). For long bodies with c = 5 the determinant of the two pole conditions vanishes at the profile parameter w = 0.40085. The full mode-4 operator, discretized on the sphere without any condition at the poles, becomes singular at w = 0.40024, 0.40068, 0.40083, 0.40084 for 24, 40, 60, 90 functions.

## 4. Short additions and corrections (none changes a statement)

*Additions to the proof.*

1. Lemma 2.2: the series for A_ω converges in the pseudodifferential operators of order 0, because Y ↦ e^{−iπΛ/2}Ye^{iπΛ/2} is continuous from C^∞ to Ψ⁰, so every seminorm of the term with Y_α is O((1+l_α)^{N}), and c_{αβ} decreases rapidly.
2. Proposition 3.1, Step 2, continuity of the family of inverses: besides (3.4) one uses the direct estimate ‖(T_ω−T_{ω'})g‖_{k+1/2} ≤ C_kΣ_{i≤k}‖ω−ω'‖_{C^{m₀+k−i}}‖g‖_i, which follows from Lemmas 2.1 and 2.3. (‖f‖_{k+1/2} ≤ ‖f‖_{k+1} for the integer grading.)
3. Section 10, Steps 2 and 3, "finitely many": the weight (1.2) is holomorphic in s in a complex neighbourhood of [0,1], and in τ near [−τ_*,τ_*] (numerator affine, the base of the power 3/2 a quadratic polynomial, positive on the interval). So the analytic Fredholm theorem applies on a connected neighbourhood of the closed interval.
4. Section 10, Step 6: an axis of revolution of K₂ contains the centroid, that is the origin.
5. Lemma 6.3, first line of the proof: if σ_* ≤ t₀, take the supremum over [0,√t₀]∩[0,√σ_*).
6. Section 9: "c large" includes ϑc < 1, v_c > Z, supp χ₀ ⊂ [0,v_c+1) and supp φ ⊂ [0,B/(v_c+1)).
7. Section 7.3: "by at most δ in L¹" should be "by O_c(δ) in L¹".
8. Remark: (a) follows from (b) (end of Section 2 above).

*Wording, numbers, literature.*

9. Section 11.2 says that N114 "is not affected" because the linearization at the ball is injective. Better: "Theorem 1 gives no information on N114" (injectivity at the ball has only local consequences).
10. Section 12: m(A_{(1,0)}) = 0.8767 (not 0.8762), ∫v²A_* = −0.8106 (not −0.814). Not used in the proof.
11. Section 13: report the theorem of Howard, Nazarov, Ryabogin and Zvavitch as in Section 1 above, with "as reported in".
12. Section 13 should mention a preprint with a related method: Z. He, "What maximal section perimeters fail to determine" (7 December 2026, doi:10.5281/zenodo.24913750, unrefereed): largest perimeters over parallel planes, bodies near the ball, a weighted circle transform and a tame right inverse. The question and the bodies are different (those bodies are not symmetric).
13. Sheet text (Section 15), "Remaining": add the versions in ℝⁿ, n ≥ 4, and convex bodies that are only Hausdorff-close to the ball.

## 5. Literature

Searches on 22 December 2026, 04:57–05:03 PT: the survey (text checked), Gardner's update of 14 September 2026 (text checked), arXiv API (perimeters/perimeter with "central sections", "convex bodies", "geometric tomography", "intrinsic volumes": no relevant hit), OpenAlex (works citing the survey and the article of Ryabogin–Yaskin–Zvavitch: none on this question), Zenodo, public preprint repositories on the web, six web searches. Nearest hits: He (see above); a note of 18 December 2026 on the convexity of the "section-perimeter body" (doi:10.5281/zenodo.25369770), which is another question. **Nobody seems to have answered the question.** Verdict: new as far as I can tell.

## 6. Accepted wording for the sheet

> **Answer: no.** There are origin-symmetric convex bodies K₁, K₂ ⊂ ℝ³ with C^∞ boundaries of positive curvature such that K₁ is a body of revolution, K₂ is not a body of revolution, and K₁∩u^⊥, K₂∩u^⊥ have equal perimeters for every u ∈ S². In particular K₁ and K₂ are not congruent. There are also such pairs with K₂ = UK₁ ≠ K₁ for a rotation U (here K₁ is not a body of revolution). There are uncountably many pairs of both kinds, and K₁, K₂ can be chosen arbitrarily close to each other in C^m for every m. New as far as we can tell.
>
> **What remains open.** Whether an origin-symmetric convex body whose central sections all have the same perimeter is a ball (N114); uniqueness for convex bodies that are only Hausdorff-close to the ball; the analogous questions in ℝⁿ, n ≥ 4, for intrinsic volumes V_i of k-dimensional central sections with i < k.
