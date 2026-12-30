Curated by Paata Ivanisvili

# Hostile audit of N082, targets/bilipschitz-factorization-3/constructor_A.md

Auditor's file. Target md5 c640e3510b34bd661dafa307a6670bd7 (checked). Started: Tue Dec 29 07:26:02 PM PST 2026.
Status: FINISHED (verdicts in Section 0).

## Log
- 19:33 PT: first complete reading of the target (Sections 0-9), sheet read. No fatal error seen in the first reading; the detailed re-derivation starts now.
- 19:38 PT: source read (Section 7.1 and Lemmas 3.3, 3.4) in arXiv v1 (p. 31) and v2 (p. 30). The quotations in the target are correct: v1 has 0 < C^{-1}(eps) <= phi <= C(eps) and 'C^1-smooth', v2 has 'a positive function' and 'C^1-smooth (or Lipschitz)'.
- 19:40 PT: programs check1-check4 in n082_A_audit_code: (1) operator V: tangential, V(0)=0, V_zbar=mu, weighted bound of d_z V (max of |d_zV|(s+|z-x|)/(As) = 0.72 in random tests with supports close to the circle); (2) symbolic: (5.1), (5.2), (5.4), formula for q-hat, 4Re d_z j = div J: true; (3) order of the compositions and formula for log phi in 6.1: true (error 2e-12); (4) elementary constants of Lemmas 1.4, 2.2, 2.3, Sections 3.3, 3.5, (4.0), 6.1: true.
- 19:45 PT: INTERIM: second pass over Sections 1-6 without a gap; all estimates re-derived once by hand. Numerical attack on Theorem 2 (programs lp_linear_theorem.py, lp_families.py): for harmonic F the linear theorem is a linear program (find H harmonic, V with |w0+H-V.grad F| <= C|F|, |DV| <= C, Delta w0 = eF, worst e by ascent). Optimal C for F=1 is 1/8 (grid: 0.10); for x, z^2, z^4, random polynomials up to degree 12, ring polynomials and a hill climb over the coefficients it stays below the value for F=1. No sign of a counterexample.
- 19:48 PT: check5_order_of_constants.py: the conditions of Lemma 3.1(b) hold for R_0 = 6.3e7 (with the exact slit-disc value of the Beurling constant) and then r_0 = exp(-2.5e5); no condition on R_0, r_0 involves l, N_2, theta, tau, K_0 or eps_1. So the order of the constants is consistent.
- 20:00 PT: report complete (Sections 0–5); third pass over the text of the target finished without a new issue. Added: direct proof of (D) for the (A4) family, necessary condition at multiple zeros (check7), list of the constants, Section 7.1 numerically (check6), repeated LP runs.
- 20:04 PT: Sections 3.4–3.5 of the target read once more word by word after the report was written; solvable model for (b) added (check8); references of issue 7 verified. Verdicts unchanged. End of the audit.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1.1 (operator 𝒱), Lemmas 1.2–1.5 | VALID |
| Lemma 3.1 (one-step lemma), with Lemmas 2.1–2.3, 3.2 | VALID |
| Theorem 2 (linear theorem, constants independent of F), Lemma 4.1, Proposition 4.2, Corollary 4.3 | VALID |
| Proposition 5.1 (one step of the path) | VALID |
| Theorem 1 (main theorem) | VALID |
| Section 7.1 (an inequality is false) | VALID |

No fatal error and no gap in the logic was found; Section 2 lists eight cosmetic points with complete text. The verdict concerns the statement with φ a *positive function* (|φ−1| ≤ C_0‖q‖, Hölder), which is the version printed in the source; the version of the sheet with φ a positive *solution* chosen after F is not treated by the text and stays open (Section 5).
What I did not check: `constructor_B.md` (quoted once in the comparison with the sheet, not used in the proof); the values of the absolute constants (not explicit).

## 1. Table step / what I checked / result

| Step | What I checked | Result |
|---|---|---|
| Notation, Theorem 1 "in particular" | (1−x)(1+2x) ≥ 1 for 0 ≤ x ≤ ½ gives the bounds for dh^{-1} and the bi-Lipschitz constant; convexity of the disc | ok |
| 0, formula for 𝒱 | reflection z²·conj(𝒞μ(1/z̄)) = (z³/π)∫conj μ/(1−ζ̄z); tangential; V(0)=0; V_z̄=μ (by hand and check1) | ok |
| Lemma 1.1(b) | all three terms and the differences re-derived; third term ≤ 4NAs ≤ 12NA·s/(s+|z−x|) because s+|z−x| ≤ 3; homogeneous Hölder estimate of the Beurling transform is used for one source only, never for the sum | ok |
| Lemma 1.2 | Newtonian potential, sign ΔP = −QF, scaling of ε | ok |
| Lemma 1.3 | u = F−λ−(M/4)(1−|z|²): Δu = −QF+M ≥ 0, M ≤ 4λ/3 | ok |
| Lemma 1.4 | (a) 0.0792 and 0.2284 against 0.08, 0.23; 0.31+2Cε_1 ≤ 0.46; distance to the boundary; (b), (c). No assumption on zeros of F or ∇F | ok |
| Lemma 1.5 | 5r-covering with radii s/40, s/8; Σs_i² ≤ 1600. The measure of {F=0} is not needed: eF = 0 there | ok |
| 2.1 | invariance of L_F, of s, of sources and strengths under x+sw, also for F(x) < 0 (real factor) | ok |
| Lemma 2.1 | ℋ_G closed (Ḡ compact in G^♯), h ≢ 0 since osc ≥ ¼, G^♯ connected; Hurwitz in both parts; zeros of the limit on ∂G are counted, because G^♭ is a neighbourhood of Ḡ; finitely many G | ok |
| Choice of ϑ, τ | 4τ < ϑ/2, 8τN_2 ≤ ϑ/12, N_2πϑ² < (¾ℓ)² | ok |
| Lemma 2.2 | chains of squares with common sides; free lines; both kinds of admissible points; distances ℓ/10, ℓ/20, 2τ; signs in div 𝐣; Bogovskii only on discs; quotient 𝐣/f Hölder ½ on ℂ | ok |
| (2.1), (2.2), Lemma 2.3 | tested with χ ∈ C_c^∞(ℂ); density |I|^{-1}·Poisson kernel; 2.12 ≤ 3 | ok |
| Lemma 3.2 | error sources: support, sup bound, weight for all w | ok |
| 3.3 tame case | M ≥ 0.196R_0(1−o(1)) ≥ R_0/8; r_0 ≤ c/Λ; new source is a source; (b) for |w| ≤ 2R_0 and > 2R_0 | ok |
| 3.4 barrier, region T | component of an open set, T = interior of its squares, T^♯ ⊂ 𝒟, T∩𝖪 = ∅; list of exits is complete | ok |
| (H1)–(H4) | Beurling (interior and, by inversion, exterior form), elementary log-estimate, Green representation | ok |
| Case 1, Case 2 | signs, mass balance Σp_i = ∫ρ, strengths, K_0 does not enter into (b) | ok |
| (b) for every z | own derivation in 3.1 below | ok |
| (c), (d) | supports, Hölder continuity (α), (β), (γ), decay of ∂_z𝒱μ | ok |
| (4.0) | radial superharmonic functions; values π²/6−1 = 0.645 and ≤ h²/2; |∇_ζG_𝔻| ≤ 1/(π|z−ζ|) | ok |
| Lemma 4.1 | |F(x)| ≤ CMs/d; (1−|z|²)(1−|ζ|²) ≤ 4.25d(d+t); three ranges of t | ok |
| 4.2, initial sources, (4.1), (4.2) | sources of strength 2s_i²; e_S ≤ 3200 (z = x); sums are over nonnegative terms, order irrelevant; (4.1) needs (b) for the same z in all generations, and has it | ok |
| (4.3), (4.4) | old sources: number of generations ≥ log(δ^{-1/2})/log(1/c_8); small initial discs: comparison with ∫_𝔻 over disjoint discs; Hölder: |z−z'| ≤ s(x) holds for s(x) ≥ δ^{1/2} | ok |
| 4.3, field V and equation | dominated convergence for 𝒱μ = Σ𝒱μ_S and for ∂_z; (4.5) in 𝒟'(𝔻); masses on compact sets ≤ C_{K,F}(3/4)^n. Only 𝒟'(𝔻) is used (no statement up to the circle is needed or claimed); F may be unbounded | ok |
| Prop. 4.2 | tree truncated at size δ_* and generation n_*; number of processed sources depends on η only; residual potential ≤ C_*M·A_ℜ | ok |
| Cor. 4.3 | Neumann series, telescoping of e^{(j)}; mollification; M cancels in the choice of h'(η), so B'(η) depends on η only | ok |
| (5.1), (5.2), (5.4) | symbolically (check2) and by hand; the τ-derivative of (Δ+Q')G_τ at τ=0 is exactly ΔN_0 | ok |
| (5.5) | formula τθ = ∫_0^τ[...]dt; D² of G_t−G is O(t^{1/2}); constants depend on B, M, Λ', h | ok |
| (5.6), boundary layer | V holomorphic there, flow conformal, R = E∘g_τ[(1−s−τ)−(1−s)|g_τ'|²]G̃ = O(τ); only |∇G| ≤ CM/(1−|z|) is used at the circle | ok |
| Construction of N, exact solution G' | each term with (4.0); k_z ∈ W^{1,1} uniformly in z; h first, then τ_0; fixed point for M_1 | ok |
| 6.1 | order of compositions and log φ (check3); e_{k+1} ≤ e^{Aτ}e_k+γτ; Gronwall: 2A+2A+3A = 7A, 5A for φ; bounds do not depend on the number of steps; limit γ → 0 in C¹ | ok |
| 6.2 | q_n Lipschitz, |q_n| ≤ λ, correction D_n, discs r_n𝔻: here the unboundedness of F at the circle and q ∈ L^∞ are treated; U_n locally bounded because h_n^{-1}(K) stays in a compact set | ok |
| 7.1 | the example: H = (2/π)Im-type kernel, S_HS_Ψ ≤ Cs²/t near ±i, ±1; integral ≤ Cs·log(1/s) while S_H(0)S_Ψ(0) = const > 0. So the inequality is false, as claimed | ok |
| 7.2–7.4 | remarks, not used; consistent with the proof | ok |

## 2. Issues (fatal / to be fixed / cosmetic) with complete fixes

Fatal: none found. To be fixed (gaps in the logic): none found. Cosmetic / to be added when the text is written up:

1. *Essential supremum.* For q, Q, e, E ∈ L^∞ "sup|q|" is the essential supremum. (All uses are under integrals or in weak equations.)
2. *K_0.* Write K_0 := max{1, (8(2+R_1)/ℓ)², C_b(8(1+R_1)/τ)²} with C_b = τ²sup b_τ in 2.1, after τ and before ε_1, and add: "The sup norm of the incoming ρ (≤ K_0) enters only into the bounds of ψ and μ; the sup norms of the outgoing sources are ≤ m_iℓ^{-2} or ≤ C_bm_iτ^{-2} and do not depend on K_0." Without this sentence a reader suspects a circle.
3. *Regular boundary.* Add in 2.1: "Every boundary point of a grid region G belongs to a closed grid square whose interior does not meet G; so all boundary points are regular for the Dirichlet problem." It is used in (2.1), (H3) and in (β).
4. *Trivial sources.* Sources with m = 0 (for instance if ∫ρ dA = 0 in Case 2) have no children; they can be omitted.
5. *Limit map in 6.1 and 6.2.* Add: "h is onto 𝔻̄ as a uniform limit of surjective maps of a compact set, h(∂𝔻) = ∂𝔻 for the same reason, and h is injective; so h(𝔻) = 𝔻."
6. *Smallness of r_0.* (H2) is applied with t = 2√r_0 and needs 2√r_0 < 1/16; include r_0 < 1/1024 in the list of conditions in 2.1.
7. *Credit.* The weights F dω_0/∫F dω_0 and the finiteness of the total strength are close to the theorem of Cranston and McConnell (Z. Wahrsch. verw. Geb. 65 (1983), 1–11; see also Chung, Ann. Inst. H. Poincaré Probab. Statist. 20 (1984), 349–351) that the lifetime of Brownian motion in a plane domain D conditioned by a positive harmonic function is ≤ C·area(D). A sentence in Section 9 is appropriate; the flow argument is Moser's path method.
8. *Wording of the claim.* "Complete positive answer" must always carry the clause "φ a positive function with two-sided bounds, not a solution". See Section 5.

## 3. The deciding points, own derivation

**Order of the constants (checked for circles).** κ = 1/8. Absolute from classical estimates: C (Lemma 1.2), C_3 (Beurling), c_7. Then R_0(C_3) → R_1 = R_0², Λ = R_0^{10} → r_0(R_0, c_7, c/Λ) → ℓ(r_0) → N_2(R_0, ℓ) by compactness → ϑ, τ(ℓ, N_2) → c(τ)(R_0, ℓ, τ) by compactness → K_0(R_1, ℓ, τ) → ε_1(all previous ones) → C_1, c_8 → c, α, C_2 → ε_2(C_2) → C_0 = 21C_2, ε_0. The contraction (b) uses only R_0, r_0 and, for the error sources, ε_1 (check5: R_0 = 6.3·10^7, r_0 = exp(−2.5·10^5) are possible). Quantities that depend on F: C_K (Lemma 1.4(c)), M, γ, η, δ_*, n_*, J, h', B, h, τ_0, N; none of them enters into the bounds of h, φ, ψ, V.

**3.1 Contraction (b) at every z.** Normalize x = 0, s(0) = 1, F(0) = 1, e = 1. For a new source at x_i with s_i = s(x_i) and any w
 Φ_{x_i}(w)/Φ_0(w) = [ s_i(1+|w|)/(s_i+|w−x_i|) ]^κ. (1)
*Tame case.* One new source, e_1 ≤ 8/R_0, |x_1| ≤ R_0, s_1 ≤ 8(1+R_0). For |w| ≤ 2R_0 use Φ_{x_1} ≤ 1 and Φ_0(w) ≥ (1+2R_0)^{-κ}; for |w| > 2R_0 the bracket in (1) is ≤ 4s_1. Both products are ≤ C R_0^{κ−1}.
*Wild case.* In Case 1 (F ≥ ¼ on T, harmonic measure) e_i = p_i/F(x_i); in Case 2 (weights F dω_0/∫F dω_0) e_i ≤ (3/2)(16/15)ω_0(λ_i). So in both cases e_i ≤ 4ω(λ_i), where ω is a mean of the measures ω_ζ, |ζ| ≤ ¼, of total mass ≤ 1, and for sides with F(x_i) ≥ Λ/3 one has in addition Σe_i ≤ 3/Λ, because the masses |p_i| have the sum ≤ 1. A side of ∂T has F(x_i) ≥ Λ/3, or |x_i| ≥ R_1−2ℓ, or s_i < 4r_0; there is no other exit, since the nearest bad point w' has |w'−x_i| < r_0/700 < s(x_i)/8, so F(w') ≥ ½F(x_i) > 0 and w' ∈ 𝒟.
Let S be the sum of the e_i over the first two types: S ≤ 3R_0^{-10}+4C_3R_0^{-1/2} (barrier 𝖪: it meets D̄(0,2R_0), is connected and unbounded, and T∩𝖪 = ∅, so Beurling's theorem in |w| < R_1−1 applies).
 (α) |w| ≤ 2R_1. Φ_0(w) ≥ cR_1^{-κ} = cR_0^{-1/4}, and S ≤ C R_0^{-1/2}: small quotient for large R_0. This is where κ < ¼ is needed. For the third type Φ_{x_i}(w) ≤ (4r_0/(4r_0+|w−x_i|))^κ: the sides with |x_i−w| ≤ √r_0 have the total measure ≤ log(16R_1)/log(1/(2√r_0)), whatever w is (planar logarithmic capacity estimate; w may be close to ∂T, far from it, or outside of T); for the others Φ_{x_i}(w) ≤ (4√r_0)^κ. Both → 0 as r_0 → 0 with R_0 fixed.
 (β) |w| > 2R_1. The bracket in (1) is ≤ 4s_i: ≤ 16r_0 for the third type, ≤ 32(1+R_1) for the others, so the quotient is ≤ 4(16r_0)^κ+C R_0^{1/4}S ≤ 4(16r_0)^κ+C R_0^{-1/4}.
So the factor ¼ (without the error sources) is reached by R_0 first and r_0 second, and nothing chosen later enters. Error sources: total strength ≤ C_*ε_1, ratio (1) ≤ C_*, so ≤ ¼ for small ε_1. Total ≤ ½ ≤ ¾. The bound holds for every w ∈ ℂ, in particular on {F = 0} and at the points where sources accumulate; this is what (4.1), (4.2) need.
*Test in a solvable model* (check8): F ≡ 1 near the circle (half-plane limit). Here Σe_i = e, no strength is lost, and the contraction must come from Φ alone. The exact exit law gives sup_{w∈ℂ}Y(w)/Φ_0(w) = 1.05·r_0^κ (0.59 for r_0 = 10^{-2}, 0.10 for r_0 = 10^{-8}); the worst point is the exit next to the start. For a small hole of radius ρ in T the value at the hole is ≈ C/log(1/ρ). Both agree with the text.

**3.2 The moves cost C·e, and only C·e.** V-move: let 𝐣 be a bounded Hölder field with support in G at a distance ≥ 2τ from the points ζ_j, and μ = ½(𝐣_1+i𝐣_2)/f. Then L_F(0,μ) = 4Re∂_z(μf) = div 𝐣, with no error term and no condition on the topology of G. The only danger is a small |f| = |∇F|. On G we have |F| ≤ Λ on a neighbourhood of size ℓ and osc F ≥ ½. If |f| were not bounded below off N_2 discs of radius τ, there would be harmonic H_n with these bounds and points with ∂H_n → 0 at a distance ≥ τ from all zeros of ∂H_n; a limit H (same bounds, so not constant, ∂H ≢ 0) contradicts Hurwitz' theorem, also if the limit point lies on ∂G, because zeros are counted in a neighbourhood of Ḡ. There are finitely many G. Case 2 and the tame case have osc_G F ≥ ½ by definition; Case 1 uses no V-move.
P-moves are used only where F_* ≥ ⅛ (disc D(0,½), or T in Case 1 and the discs D(x_i,4ℓ)), so ψ = w/F ≤ C_*. The displacement field V = 𝒱μ of a V-move is not small far away, but its derivative is: |∂_zV| ≤ C e·s/(s+|z−x|) (Lemma 1.1(b)), and s/(s+t) ≤ Φ. This is the only non-local effect, and it is controlled for each source separately; no estimate of the Beurling transform of the sum μ in L^∞ is needed.

**3.3 Summation; where the mass goes.** By (b), A_n(z) = Σ_{𝔖_n}e_SΦ_S(z) ≤ (¾)^nA_0(z) ≤ 3200(¾)^n for every z. Hence Σ(|ψ_S|+|μ_S|+|∂_z𝒱μ_S|) ≤ C pointwise everywhere, and the partial sums converge boundedly. For the equation one needs only that the remaining sources tend to 0 in L¹_loc(𝔻): if x stays in a compact set, then |F(x)| ≤ C_Ks(x) (either s(x) = (1−|x|)/4 ≥ c_K, or ½|F(x)| ≤ s(x)max|∇F|), so the mass e_S|F(x)| ≤ C_Ke_Ss(x)^κ ≤ C'_Ke_SΦ_S(0) has a sum ≤ C'_KA_n(0) → 0. C_K depends on F, but it enters only into this limit, not into a bound. No boundary value of F, and no boundedness of F, is used; the equation is claimed in 𝒟'(𝔻), and this is all that is used later. The total strength Σ_{S∈𝔖_n}e_S itself need not decrease (for F ≡ 1 it does not); only the weighted sums do. I checked that the text never uses Σe_S for n ≥ 1.
*Hölder bound.* For δ = |z−z'| the sources with s ≥ √δ give ≤ C(δ/√δ)^{1/4}; those with s < √δ give ≤ C·(small scales) ≤ Cδ^{c/2} by (4.3), and (4.3) follows from the lower bound s(child) ≥ c_8s(parent): a small source is old, or its initial ancestor is small. Correct.
*Why (A4) of the sheet is not contradicted.* There |ρ| ≤ |∇F| and ψ = 0. The piece of such a ρ in D(z_i,s_i/8) has the strength ≈ s_i²|∇F|/|F(z_i)| ≈ s_i, not s_i²; Σs_iΦ_{z_i}(z) is not bounded. And with ψ = 0 no source can leave a plateau of F (|F−c| small, ∇F almost 0, c ≠ 0). Both restrictions are absent in Theorem 2.

**3.4 The nonlinear step.** Put 𝒫(τ) = (Δ+Q'_τ)G_τ, G_τ = e^{a_τ}G∘g_τ, Q'_τ = (1−s−τ)E∘g_τ. Then 𝒫(0) = 0 and, with w = ψG+V·∇G, 𝒫'(0) = (Δ+Q)w+[−E+(1−s)V·∇E]G = L_G(ψ,μ)−2Re(V_z)QG−EG = ΔN_0. So the first-order term is exactly the residual of the truncated linear problem, ≤ ηM after inversion of Δ. The second-order term has to be o(τ) uniformly in G. The fields are frozen on [0,τ] and have three derivatives ≤ B(γ,M); G is bounded by M and has a Lipschitz potential, so inside {1−|z| ≥ h/2} everything is controlled by B, M, Λ', h (Schauder). Near the circle no derivative bounds for G are available except |∇G| ≤ CM/(1−|z|); there ψ = μ = 0, the flow is conformal, so ΔG_τ = −|g_τ'|²(Q∘g_τ)G_τ is a bounded function and 𝒫(τ) = O(τ) on a layer of width h, which costs O(τh²). The order of choice η (from γ, M), B(η), h, τ_0 is consistent. Selection of (ψ,V) need not depend continuously on G, because each step is estimated separately. The number of steps does not enter into the bounds: total time 1, ‖DV_k‖+[DV_k]_α ≤ A = 3C_2λ.
*F unbounded at the circle.* 6.1 is for bounded F; M_0 = sup|F| determines γ, τ_0, N, but not C_0. 6.2 applies 6.1 to F_n(r_n·), which is bounded, and passes to the limit with the uniform C^{1,α} bounds. Correct.

**3.5 Independent plausibility check by duality: where the logarithm of the original map disappears.** Let Q = 0. Theorem 2 with sup norms (ψ, μ, Re V_z), without the boundary condition for V, is equivalent to the inequality
 ∫|F||χ| ≤ C( ∫|F||Δχ| + ∫|fχ_z−Θ_zz| + ∫|ΔΘ| ) for all real χ, Θ ∈ C_c^∞(𝔻). (D)
Without Θ it is trivial: Δ(Fχ) = FΔχ+2∇F·∇χ and sup_z∫G_𝔻 dA < ∞. With Θ the danger is Ornstein's phenomenon: ΔΘ small in L¹, Θ_zz not small. For k = fχ_z one has ∂_z̄k = ¼fΔχ, and |f| ≤ C|F|/s near a point x with s = s(x), so on D(x,s) k is holomorphic up to s^{-1}|F||Δχ|, and with the best affine function A_x
 ∫_{D(x,s/2)}|k| ≤ C( ∫_{D(x,s)}(|F||Δχ|+|k−Θ_zz|) + s^{-2}∫_{D(x,s)}|Θ−A_x| ).
A unit mass of ΔΘ at ζ contributes C s²/(s+|x−ζ|)² to the last term. Summation over a covering by discs D(x_i,s_i) *without* weights gives ∫dA/(s+|·−ζ|)² ≈ log(1/s): this is the log N of the NPS map. In (D) the local size of |Fχ| on D(x,s) is only s²|∇F·∇χ|, so the weights are s_i², and Σs_i²·s_i²/(s_i+|x_i−ζ|)² ≤ C Σs_i²: no logarithm. The initial strengths 2s_i² in the text are these weights, and Lemma 3.1 is the statement that the terms carried from x to other places by (∇F, F)-transport do not destroy this gain. For right sides |ρ| ≤ |∇F| the weights are s_i, and (A4) says that then the inequality is false. So Theorem 2 lies on the correct side.
In the family that proves (A4) (F, χ, Θ harmonic in a simply connected G, Θ_zz = fχ_z in G, all cut off close to ∂G) the inequality (D) has a direct proof at every fixed point z_0 ∈ G, without logarithm. Let φ: 𝔻 → G be conformal, φ(0) = z_0, b = log φ', F∘φ = Re W, χ∘φ = Re X, Θ∘φ = Re Y. Then (Y'e^{-b})' = c W'X'e^{-b}, that is c W'X' = Y''−b'Y', and (1−|z|)|b'| ≤ 6 because φ is univalent. Let the cut-off be at 1−|z| = d and let B be the maximum over d ≤ u ≤ 2d of ∫_{|z|=1−u}(|∂_rΘ|+|Θ|/d)|dz|. r∂_rΘ is harmonic, so its L¹ norm on circles increases with r; hence ∫_{|z|=1−η}|Θ||dz| ≤ CηB for 2d ≤ η ≤ ½ and |Θ| ≤ CB for |z| ≤ ½. By interior estimates ∫_{|z|=1−η}|Y'| ≤ CB, ∫_{|z|=1−η}|Y''| ≤ CB/η, so ∫_{|z|=1−η}|W'X'| ≤ CB/η. Green's formula gives
 |Fχ|(z_0) ≤ C·d·∫_{|z|=1−2d}(|F||χ|/d)|dz| + 2∫G_𝔻(0,z)|W'X'|dA ≤ (boundary terms) + C∫_{2d}^1 η·Bη^{-1}dη ≤ (boundary terms) + CB.
The weight G_𝔻(0,z) ≈ 1−|z| removes the divergent integral ∫dη/η. For the left side ∫|∇F||χ| of (A4) there is no such identity, and there the inequality is indeed false. So the known mechanism of failure cannot produce a counterexample to Theorem 2.
*Numerical test* (lp_*.py): the primal form of (D) is a linear program. For F = 1 the optimal constant is 1/8 (grids: 0.10–0.12); for all other F tried (random polynomials of degree ≤ 12, ring polynomials with N ≤ 10, hill climbs, lacunary examples with frequencies up to 27 on 3168 nodes, worst e by ascent) it was smaller (a few runs ended with a failure of the solver; repeated with a better basis they gave values ≤ 0.062, see lp_failed_cases.py and logs_lp.txt). This is only weak evidence: the same program does not see the failure in (A4) at such degrees (control lp_control_A4.py), because that failure needs many scales.

**3.6 A necessary condition as a test.** Let F have a zero of order N ≥ 2 at 0, leading term Re(cz^N), and let w = ψF+V·∇F with Δw = eF, DV(0)z = az+bz̄, b = μ(0). The terms of degree N of w must be harmonic; this forces b = 0 for N ≥ 3 and Re(bc) = 0 for N = 2 (check7). So μ *must* vanish at all zeros of order ≥ 3. The construction has this property automatically: a V-move has its support at a distance ≥ 2τs(x) from the points ζ_j, and every critical point of F in the region lies within τs(x) of some ζ_j; so every μ_S, hence μ, vanishes at all critical points of F. A construction that violated this would be wrong; this one passes. The same condition at the points of a cluster of zeros is compatible with μ ∈ C^α with an absolute constant.

## 4. Consistency with (A1), (A3) and Section 7 of the text

- *(A1), (A2)* need a positive **solution** φ from a fixed compact family; the linear form is: ψ = φ_1 fixed (Δφ_1 = −q/‖q‖), only V free, right side −2∇φ_1·∇F, that is |ρ| ≤ C|∇F| and ψ = 0. In Theorem 1 ψ depends on F and is a sum of pieces ψ_S = w/F living on the plateaus of F at all scales; φ is only Hölder continuous. So the hypotheses of (A1), (A2) are not met. A proof of (A1) for all bounded positive φ would contradict Theorem 1; the proof sketched on the sheet uses the flux −2∫∇log φ·∇u, which needs ∇φ bounded, so it does not extend.
- *(A3)*: again φ is a solution (with |φ−1| ≤ C_0|λ|), and the conclusion is that h is not (1+M|λ|)-bi-Lipschitz. For the F of (A3) Theorem 1 gives h with ‖h−id‖_{C^{1,α}} ≤ C_0|λ|. Both are true only if the φ of Theorem 1 is not a solution for these F. The construction gives no reason for φ to be a solution, so there is no contradiction. (A3) shows that the clause "φ not a solution" cannot be dropped from Theorem 1 with a linear bound.
- *(A4)*: see 3.3 and 3.5: right side |ρ| ≤ |∇F| instead of |ρ| ≤ |F|, and ψ = 0.
- *Section 7.1 of the text* (claimed: the inequality S_H(0)S_Ψ(0) ≤ C∫_{|z|=1−s}S_HS_Ψs^{-1}|dz| is false). Verified by hand and numerically (check6): closed forms H = Re[−(2i/π)z/(1+z²)], Ψ = Re[(2/π)z/(1−z²)]; S_H(0)S_Ψ(0) = 4/π² and the integral is 3.4·s·log(1/s)(1+o(1)). The statement is correct. It does not touch Theorem 2: the text says that P-moves and *small* displacements do not suffice, and V-moves have displacements V that are not small compared with the local scale.
- *Section 7.2–7.4*: consistent with the proof.

## 5. Does the theorem answer the question; novelty and credit

(1) *The question.* In the source (v2, p. 30; v1, p. 31) the factorization is recalled with "a positive function φ" (v1: with 0 < C^{-1}(ε) ≤ φ ≤ C(ε)), and it is asked whether h can be chosen C¹ or Lipschitz with ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖). Theorem 1 answers this printed question positively, in a stronger form (h ∈ C^{1,α} up to the circle, ‖dh−I‖ ≤ C_0‖q‖, q ∈ L^∞, φ−1 = O(‖q‖) in C^α), for ‖q‖ ≤ ε_0 as in the source. It is also sufficient for the purpose named there (area estimates without the double logarithm). Not answered, and correctly declared as open in the text: the "Precise restatement" of the sheet, where φ > 0 has to solve the same equation and may depend on F; there only constants 1+M‖q‖ are excluded (A3). For the φ of Lemma 3.4 of the source, fixed before F, the answer is no (A1). The sheet has to keep these three versions apart. Constants are absolute but not explicit (compactness; R_0 ≈ 10^8, r_0 ≈ exp(−10^5) already before the compactness step).
(2) *Novelty and credit* (short search on 29 December 2026: arXiv and web, works on nodal sets, quasiconformal factorization, bi-Lipschitz maps): later papers (Roy-Fortin 2014, Logunov–Malinnikova–Nadirashvili–Nazarov 2025, and others) use only the quasiconformal map of Lemma 3.4; arXiv:2512.07297 treats det A = const; arXiv:2610.36381 classifies germs of nodal sets, without solutions of Schrödinger equations. I found no earlier bi-Lipschitz or C¹ factorization with free φ. Tools are classical and mostly credited; add Cranston–McConnell and Chung (issue 7).
