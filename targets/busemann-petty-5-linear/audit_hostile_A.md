Curated by Paata Ivanisvili

# Hostile audit A — `targets/busemann-petty-5-linear/constructor_A.md` (problem N112)

**Audited version:** `constructor_A.md`, md5 `5218f3a54163a9d7b62f642ee195a3f8`; equal to the md5 in `MAIN_READY.txt` (11:46 PT). `CORRECTIONS_A.md` (md5 `70c28b38d072439b79565ab4d3e407da`) was read as well.
**Time:** 22 December 2026, 11:44–11:59 PT (final).
**Not read:** `targets/volume-product-global/constructor_A.md`, any `blind_*` file. So I can say nothing about the independence of the two proofs.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (Problem 5 has a positive answer for all n ≥ n₀) | **VALID.** The fixes in Section 5 concern text only |
| **Proposition 2** (⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) ≥ 0 almost everywhere, every convex body with 0 in the interior, n ≥ 2) | **VALID**; sharp (equality almost everywhere for the regular hexagon) |
| **Proposition 3** (necessary condition for solutions, n ≥ 3) | **VALID**, also without the summability hypothesis, and for n = 2 |
| Lemmas 2.1, 3.1, 4.1, Corollary 4.2, Lemmas 5.1, 6.1 | VALID |

I derived every inequality again and found no gap. The proof has one deep input, (L2), and it is quoted correctly.

## 2. The points that I was asked to attack

**Proposition 2.** h and ‖·‖_K are convex and homogeneous of degree 1, so both are differentiable at almost every v ∈ S. There X = ∇h(v) = hv+∇_S h ∈ K and ξ = ∇‖·‖_K(v) = ρ⁻¹v−ρ⁻²∇_Sρ ∈ K°, and ⟨X,ξ⟩ ≤ 1 gives h/ρ−ρ⁻²⟨∇h,∇ρ⟩ ≤ 1. Homogeneity, null set and sign are right. The second inequality is h ≥ ρ. Symmetry of K is not needed.

**Integration by parts (Lemma 2.1).** ρ is only Lipschitz, but this is enough: Δb ∈ L² gives b ∈ W^{2,2}(S), and g(L) is Lipschitz, because ρ is Lipschitz and bounded below. So E[g(L)Δb] = −E⟨∇b,∇g(L)⟩ without boundary or singular terms. b = 1/h holds pointwise, so ∇b = −h⁻²∇h almost everywhere. The chain rule at the break points of g is correct: on {L = t₀} we have ∇ρ = 0 almost everywhere, and then D = 0 by Proposition 2. Δb ∈ L² needs sup λ_l|ν_l| < ∞, that is n ≥ 6. The proof of Proposition 3 needs only E⟨∇a,∇q⟩ for two Lipschitz functions, so it works for all n ≥ 2.

**The position (Lemma 3.1).**
- *(a)* The equation is used through h_{K₀}(u)|K₀∩u^⊥| = const and (L1): max h ≤ √6 min h in the isotropic position.
- *(b), (c)* The small ball estimate needs only |K₀| ≥ ω_n(n/6)^{n/2} and det T = 1. φ(T) = 𝔼|TZ|⁻¹ is continuous, and it is smaller than φ(I) if the largest eigenvalue is large; so the maximum exists. Its Euler equation is 𝔼|X|⁻³X⊗X = αI, which is exactly p₂ = 0.
- *(d)* t₁ ≤ C uses the lower bound φ(T) ≥ n^{−1/2} only through ℙ(|TZ| ≤ 4√n) ≥ 1/20, and no upper bound for 𝔼|TZ|². There is no circle.
- *(e)* The error (ϖ/n)^{1/2} for Σ is right: Var|X|² ≤ Cϖn, so |X|⁻³ is constant up to Cϖ^{1/2}n^{−2} in L².

**The degree 4 part.** W = E[(p−1)v^{⊗4}] is traceless because p₀ = 1 and p₂ = 0. The gain comes from Lemma 4.1: |𝔼B[X]| ≤ Cϖ√n and not only ≤ Cn for traceless B with ‖B‖ = 1. The mean is correctly estimated by the Stein-kernel argument in (d), where 𝔼f₂² ≤ Cϖ is essential. That bound uses tr B_{kl} = 0 together with ‖Σ−s²I‖_HS ≤ √n·C(ϖ/n)^{1/2}. The power ϖ√n cannot be improved (cube, ℓ₁ ball: Section 4).

**Moment bounds.** (4.1) follows from the Poincaré inequality for |f|^{j/2}, j = 4,8,…,k. The chain f₃, f₂, f₁, F gives k, k², k³, k⁴ with ϖ^{1/2}, ϖ, ϖ^{3/2}, ϖ². (3.3) transfers this to the sphere with an additional error e^{−n} sup H.

**Powers of n.** Checked one by one:
- θ_j = O((j+1)²n²) (exact coefficients: at most 0.70(j+1)²n²).
- Degree 4: n·‖W‖ ≤ Cθ^{1−1/k}(ϖn^{−1/2}+k⁴ϖ²n^{−1}).
- Degrees ≥ 6: n²·(kn^{−1/2})⁶ = k⁶n^{−1}, so k³n^{−1/2} after the square root.
- |t| > 1/2: here p can be as large as Cⁿ. This is compensated near t = ±1 by η^{(n−9)/2} and elsewhere by the tail bound e^{−c√n}, which is uniform in the direction v.
- (5.1): ‖b−1‖₂ ≤ ε/(4n), hence ‖M_h‖₂ ≤ Cε without a power of n.
- Lemma 6.1 (a): levels 1 ≤ M ≤ Cn, sum log n; 6.1 (c): (Eh)^{n−1} ≤ 1+Cε²/n.
- 7.1: with k ≤ 4n^{1/8} the exponents are −1/2, −3/5, −1/5, and the contradiction is θ ≤ Cn^{−1/10}θ.

**The final L² argument.** The signs are right. ν₄ > 0 helps in both terms. The bad degrees are 6, 10, 14, …; they give (n−1)|ν₆| ≤ 15n^{−2} in the first term and β = λ₆|ν₆| ≤ C/n² in the second one. The ratio claim for β holds already for n ≥ 7. The quadratic error is at most 20‖b−1‖₂² ≤ 20ν₄²V. So ½V ≤ Cn^{−2}V and V = 0.

**Order of the quantifiers.** k depends on θ, hence on K. This is allowed, because the constant in Lemma 5.1 does not depend on k in the range 2 ≤ k ≤ 4n^{1/8}. The dilation (1.1) and the scale √n of Section 3 do not conflict, since p, θ, ε and X/|X| do not change under dilations.

**Literature inputs.** Checked in arXiv:2303.14938v2: (1.1) is (L1); Theorem 1.2 with (1.4) and the definition (1.3) gives C_P ≤ C log n for all locally Lipschitz f, which is (L2). (L3) and (L4) are classical. The remark that ϖ ≤ Cn^{1/2−c} would be enough is correct.

## 3. Explicit constants, and what the proof gives for small n

**Explicit constants.** Yes, in principle. All constants in Sections 2–7 are effective, and none comes from a compactness argument with unknown rate (the existence of the maximum in 3.1 is used, but no constant from it). The only constant without a stated value is the one in (L2); I see no ineffective step in its use. The value of n₀ would be astronomically large:
- as written, n^{1/10} ≥ 2(log n)² alone forces n ≥ 10⁴³, even if all other constants were 1;
- with k ≈ log(e/θ) kept as it is, Lemmas 5.1 and 6.1 give log(1/θ) ≥ cn^{1/6}; the bound θ^{1/2} ≤ n^{−2} of 7.2 then needs n ≥ 10¹², again with all constants equal to 1.

I did not try to compute n₀.

**Small n.** Theorem 1 says nothing for any specific n. What remains:
1. Propositions 2 and 3, for all n ≥ 2. The pointwise form is stronger than Proposition 3: for a solution, ⟨∇a,∇q⟩+(n−1)aq(1−ρ/h) ≤ 0 almost everywhere, a = Rq.
2. The position with q₂ = 0 exists for every convex body in every dimension n ≥ 2: φ(T) → 0 if ‖T‖ → ∞ with det T = 1, because 𝔼|TZ|^{−s} is bounded for s < n, uniformly in T.
3. Hence, for every n ≥ 3, a solution that is not an ellipsoid has in this position a nonzero part q_l of some degree l ∈ {6,10,14,…}, and Σ_{l=6,10,…}λ_l|ν_l|‖q_l‖² ≥ Σ_{l=4,8,…}λ_lν_l‖q_l‖²+(n−1)·mean[aq(1−ρ/h)].
4. *(Remark of the auditor, one check only.)* For every fixed n ≥ 6, Section 7.3 is a short proof of the local theorem of [ANRY21]. If p₂ = 0 and η = ‖p−1‖_∞ is small, the same computation gives V(1−15/((n+1)(n+3))−C_nη) ≤ 0, since 15/63 < 1 and sup λ_l|ν_l| < ∞ for n ≥ 6. Bodies close to the ball have such a position close to the ball, because the ball itself has only the trivial one (dual mixed volume inequality).
5. For n = 3, 4, 5, λ_l|ν_l| is unbounded (it grows like l^{(6−n)/2}), so ε can be infinite and Lemma 2.1 in the form (2.1), Lemma 5.1 and Section 7.3 are not available. The main obstacle for moderate n ≥ 6 is Section 5: it needs concentration.

## 4. Numerical checks (evidence only; folder `code_audit_A/`)

- `check_formulas.py`: ν_l; the multipliers of Θ in (5.2) are λ_l²ν_l² (n = 9, 12, 25, 60, l ≤ 12, relative error below 10⁻⁹); the coefficients θ_j; the ratio claim in 7.3; the bound 4/sin s in 7.2.
- `check_bodies.py`: Proposition 2 by finite differences for 1200 points on linear images of ℓ_p balls, partly translated, n ≤ 9: no violation. Lemma 3.1 (iv) for a product of a cube and an ℓ₁ ball. Lemma 4.1: |𝔼F|/√n tends to about 1.2 (cube) and 3 (ℓ₁ ball), ‖F‖₂/√n stays bounded up to n = 160. Lemma 5.1 for two bodies in the position that are not solutions, n = 12 to 80: nε² is between 9 and 16 for the cut cube, and it increases from 10 to 36 (±5) for the cut ℓ₁ ball. The degree 4 part alone predicts limits near 9 and 50, so this is consistent with ε ≤ Cn^{−1/2}, but n ≤ 80 is too small to show boundedness.
- `check_section6.py`: (2.1) for 4 functions g and 5 smooth bodies in dimensions 6 to 1000: it always holds, the left side is about half of the right side; θ/ε lies between 0.07 and 0.75.
- `check_radon.py`: Proposition 3 and its pointwise form on *non-elliptic solutions* in the plane (regular hexagon, ℓ_p/ℓ_q Radon curves). It holds with the right sign, with equality for the hexagon.

**Attempts at a counterexample.** (a) Ellipsoids satisfy every step; p₂ = 0 then forces the ball. (b) Radon curves are excluded only by the smallness of λ_l|ν_l|, which fails for n = 2. (c) The natural candidate for large n is K = {|x|²+‖y‖_C² ≤ 1}, x ∈ ℝ^{n−2}, C a Radon curve: it satisfies the equation up to O(1/n) in typical directions. It is not a solution. In the direction u = (u₁,u₂), A = |u₂|/|u₁|, the product h_K(u)|K∩u^⊥| is a constant times a function F(A,arg u₂) that does not depend on n, and for the hexagon max F/min F = 1.09 (`check_radon.py`, part D). This agrees with the proof: for a solution h is constant up to O(ε/n) in L², which is more precise than 1/n. (d) Balls with small caps cut off: a rough estimate by hand (no computation) gives θ of order α²F and ε of order F^{1/2}, where F is the measure of the caps and α their angle. This is consistent with θ ≤ Cε.

## 5. Fixes (all minor, text only)

1. Proposition 3: delete the hypothesis "If Σλ_l|ν_l|‖q_l‖² < ∞, then" (already in `CORRECTIONS_A.md`, item 1; correct).
2. Lemma 5.1 (a): k is used for an exponent and for a kernel (already in `CORRECTIONS_A.md`, item 2; correct).
3. Lemma 2.1 is stated for Lipschitz g, but g(t) = e^t is used in the proof of Proposition 3 and in 7.3. Add in both places: "on the range of L, extended outside to a nondecreasing Lipschitz function".
4. Lemma 5.1 (d): add "since e^{−n/(6k)} ≤ kn^{−1/2} for k ≤ 4n^{1/8} and n ≥ n₀".
5. Reference: "M. Fradelizi, Arch. Math. 72 (1999)" is wrong. Correct (as in [Kla23]): M. Fradelizi, *Hyperplane sections of convex bodies in isotropic position*, Beiträge Algebra Geom. 40 (1999), no. 1, 163–183.
6. Section 8, item 2: say that λ_l|ν_l| is bounded if and only if n ≥ 6, so for n = 3, 4, 5 the method gives only Propositions 2 and 3.
7. Section 11: the reference to a file in /tmp must not go to the sheet or to a paper.

## 6. Novelty

**New as far as I can tell.** 10 arXiv queries (up to 20 December 2026), 2 web searches and Crossref gave no global result for Problem 5 in any dimension n ≥ 3 without symmetry assumptions. The closest works are the local theorem of [ANRY21] and Milman–Shabelman–Yehudayoff on I²K = cK, who say that their method does not extend to Problem 5. A note of 4 December 2026 (10.5281/zenodo.24842078) still calls the global question open. A second claim of the same theorem is in this repository (`targets/volume-product-global`, not read). Proposition 2 is elementary and may be known; I found no source.

## 7. Wording that I accept for the sheet

> **Theorem.** There is an absolute constant n₀ such that for every n ≥ n₀ the answer is yes: every origin-symmetric convex body K ⊂ ℝⁿ satisfying (1) is an ellipsoid. No smoothness, symmetry or closeness to an ellipsoid is assumed. The number n₀ is not computed, and the theorem says nothing about any specific dimension; for 3 ≤ n < n₀, in particular for n = 3, the problem remains open. The proof uses Klartag's bound C log n for the Poincaré constant of isotropic log-concave measures.
>
> **Proposition.** For every solution of (1), n ≥ 3, with q = ρ_K^{n−1} and a = 𝓡q (normalized to 𝓡1 = 1), ⟨∇a,∇q⟩+(n−1)aq(1−ρ_K/h_K) ≤ 0 almost everywhere on S^{n−1}.

The status line of the sheet should then read "open for 3 ≤ n < n₀", not "solved".
