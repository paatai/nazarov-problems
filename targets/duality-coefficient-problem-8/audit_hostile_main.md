Curated by Paata Ivanisvili

# Hostile audit: duality-coefficient-problem-8, Section 1A (Theorem A, Corollaries A.1, A.2; N141, N142)

STATUS: FINAL, 11:55 PM PT, 29 December 2026. Audited text: `targets/duality-coefficient-problem-8/constructor_A.md`, md5 44068e8b112fd12c7483a00052645b8f, Section 1A only (with the definitions of Section 1). Started 11:50 PM PT, 29 December 2026. I did not open `n141_A8main_blind_*`. Read besides: the sheets of N141 and N142 (definitions, items (i), (v)), the summary of `n142_A8_audit_hostile.md`. Test program: `n141_A8main_audit_code/check_signs.py`.

## 1. Verdicts
| Claim | Verdict |
|---|---|
| Theorem A (compact reduction), real scalars | **VALID** |
| Theorem A, complex scalars | VALID |
| Corollary A.1, real scalars | **VALID** |
| Corollary A.2(a): N141 ⟺ FD-Q3, real scalars | **VALID** (wording: Issues 2, 3) |
| Corollary A.2(b): FD-Q3 ⟹ N142, with C' = C'(C) | **VALID** (wording: Issues 2, 4) |
| Corollaries A.1, A.2 for complex scalars (Remark A.3(a)) | VALID WITH FIXES: φ and FD-Q3 are defined for real bodies only (Issue 1, complete text given) |

No fatal error. I tried to break the proof at every point named in the task and did not succeed.

## 2. Steps
| Step | What I checked | Result |
|---|---|---|
| Order of the choices | c, δ → β, r, σ_k → n_1, W_1, n_2, W_2, … (they depend on a) → b → θ_k, G_k → signs | consistent; W and τ do not depend on b |
| (i) and Στ_j^{−2}a_j² ≤ 1 | block J_{k+1} has the weight r^{2k}, and r^{2k}Σ_{j>n_k}a_j² ≤ (1−|a|²)2^{−k} | correct |
| (ii) | the strict inequality > (1−β)c holds near each unit b ≥ 0; compactness in R^{J_k}, zero coordinates included | correct |
| (iii) | n_k is chosen after W_{k−1}; finitely many G; Bessel | correct |
| E N(F_ε)² | (σ_k/σ_l)² = r^{2(l−k)}; l ≤ k+1: factor ≤ r², all blocks together ≤ 1; l ≥ k+2: (iii) with the index l−1 ≥ k+1 applies to G_k ∈ W_k; r^{2(l−k)−2(l−1)} ≤ 1; sum ≤ β/2 | correct: r²+β/2 = 1+5β/2+β² ≤ 1+3β for β ≤ 1/2 |
| E A(F_ε) | |z_l| = |E ε_lΣε_kz_k| ≤ E|Σε_kz_k|, coordinate by coordinate; all blocks k ≠ l may be large | correct |
| "for all b ≥ 0 at the same time" | not needed and not claimed: signs and F_b depend on b; (A2) is a supremum over W for each b separately | correct |
| Choice of the signs | (1−β)−(1−4β)(1+3β/2) = 3β/2+6β² | correct; N(F_ε) ≥ βc > 0 excludes the zero element |
| 𝒞 totally bounded | tail ≤ (βc)^{−1}(Σ_{k>n}σ_k²)^{1/2}; head bounded in span(W_1∪…∪W_n), finite-dimensional | correct; Σσ_k² < ∞ is the reason for the weights |
| W compact | closed subset of the closed convex hull of the totally bounded set 𝒞 = −𝒞; Mazur; X complete | correct |
| (A1) on all of W | {N ≤ 1} is convex, and closed because N is a supremum of continuous seminorms | correct |
| Norm bound | 1−r^{−2} = β(2+β)/(1+β)² decreases in β; at β = 1/8 it is 1.679β ≥ 3β/2 | correct |
| Cor. A.1: K_n | continuous linear image of W, so compact, convex, symmetric; K_n ⊂ B_2^n is (A1); d(K_n) ≥ c_0: (A2) covers all b ≥ 0 supported in {1,…,n}, zero entries included | correct |
| Cor. A.1: solution in K_n | a' ≥ (a_j/τ_j)_{j≤n}, |a'| = 1 exists since Σa_j²/τ_j² ≤ 1; some v ∈ λK_n solves a' with λ ≤ L(K_n) ≤ φ(c_0) (the minimum over λ is attained by compactness); λK_n ⊂ φ(c_0)K_n since 0 ∈ K_n | correct; no weak limit is used |
| Cor. A.1: limit | norm limit of a subsequence in the compact set φ(c_0)W ⊂ X; |x_j(F)| = lim|x_j(F_n)| ≥ a_j for each fixed j | correct |
| Large ⟹ C-large | a = sup_n2^{−n}a^n is in ℓ²; F solves a ⟹ 2^nF solves a^n | correct |
| C-large ⟹ (D_{1/C}); finitely C-large ⟹ (D_{1/C}) | target b/|b| on supp b | correct |
| (D) of the sheet against (D_c) | the sheet takes b_j > 0 for all j and Σb_j² = 1; approximate b ∈ c_00^+ by such sequences in ℓ²: |Σ(b'_j−b_j)|x_j(f)|| ≤ |b'−b| | (D) with c gives (D_c) with the same c |
| FD-Q3 of the sheet against φ | the sheet asks for some function φ with L(K) ≤ φ(d(K)); see Issue 4 | equivalent |
| "max" in L(K) | see Issue 2 | attained if d(K) > 0 |
| FD-Q3 fails ⟹ N141 fails | ℓ²-sum X of the spaces (span K_n, gauge): Banach, Bessel, (D_c): v_n ∈ |b^n|K_n, ‖(v_n)‖ ≤ |b|, Σ ≥ c|b|²; not large; it embeds into L²[0,1] by an orthonormal system with ‖·‖_2 ≤ ‖·‖_X, so it is a space as in N141 | correct |
| Use of the sheet's equivalence | only item (i)(a) is used, and it is proved again in the text; "N141 ⟸ FD-Q3 and N142" is not used | correct, no circle |
| |a| < 1 against |a| ≤ 1 | Issue 3 | harmless |
| Test for contradictions | incomplete X (span of an orthonormal system) satisfies (D_c) but is not large: Mazur's theorem fails there, in agreement with Remark A.3(b). X = ℓ²: W can be the ellipsoid Σ|F_j|²/τ_j² ≤ 1 | no contradiction |
| Numerical test | 6 blocks of 3 coordinates, spill into the neighbouring blocks larger than the block itself, all 64 signs, 4000 random b: E N² ≤ 1+3β, E A ≥ (1−β)c, and the best quotient A/N ≥ (1−δ)c hold for δ = 0.5, 0.2, 0.05 | agrees |

## 3. Issues (fatal / to be fixed / cosmetic)
**Fatal:** none.

**Issue 1 (to be fixed). Complex scalars.** φ, d, L and FD-Q3 are defined for real bodies K ⊂ B_2^m, but Remark A.3(a) uses bodies in C^n. So for complex X the corollaries have no defined meaning as they stand. The gap closes completely. *Replace Remark A.3(a) by:*
> (a) *Complex scalars.* Theorem A holds with the same proof (W is the closed absolutely convex hull of the F_b, and s_k ∈ C in the definition of 𝒞). Let φ_C be the function φ for compact absolutely convex K ⊂ C^m, |v| ≤ 1 on K. Corollaries A.1 and A.2 hold for complex spaces with φ_C in place of φ. Moreover φ_C(c) ≤ φ(2c/π). Indeed, for such K let K' = {(Re v_j)_j : v ∈ K}, a compact convex symmetric subset of B_2^m. For b ≥ 0 and v ∈ K the mean over θ of Σ_jb_j|Re(e^{iθ}v_j)| is (2/π)Σ_jb_j|v_j|, and e^{iθ}v ∈ K; so d(K') ≥ (2/π)d(K). As |Re v_j| ≤ |v_j|, L(K) ≤ L(K'). Hence a positive answer to FD-Q3 for real bodies gives N141 and N142 for real and for complex spaces. (Whether FD-Q3 for complex bodies implies FD-Q3 for real bodies is not clear.)

**Issue 2 (cosmetic). "max_a" in L(K).** The sheet has sup_a over positive unit vectors, the text max_a over a ≥ 0, and the proof of A.2 uses a vector a^n that attains the maximum. This is correct for d(K) > 0: then some w ∈ K has no zero coordinate, and by adding a small multiple sw (s outside m short intervals) and a factor 1+κ to a solution for a one solves all targets near a; so the best λ is a continuous function of a. The proof can do without it. *Replace in "If FD-Q3 fails": "L(K_n) ≥ 4^n" by "L(K_n) > 4^n"; and the last sentence by:*
> X is not large: let |a^n| = 1 be such that no v ∈ 4^nK_n has |v_j| ≥ a^n_j for all j; a solution (v_n) ∈ X for the target (2^{−n}a^n)_n would have ‖v_n‖ > 2^n for all n.

**Issue 3 (cosmetic). |a| < 1.** "C-large" is defined with |a| ≤ 1. *Add after Corollary A.1:*
> For |a| ≤ 1 and 0 < t < 1 apply this to ta and divide F by t. So X is C'-large for every C' > 8δ^{−3/2}c^{−1}φ(c_0).

**Issue 4 (cosmetic). The range of c_0, and the two forms of FD-Q3.** Corollary A.1 needs c_0 ≥ c/2, Corollary A.2(b) allows every c_0 < 1/C. And the sheet asks for a function of d(K) that need not be monotone. *Add after the definition of φ:*
> φ is nonincreasing; so if φ(c_0) < ∞ for some c_0 < c/2, then also φ(c/2) < ∞. FD-Q3 on the sheet asks for some ϕ: (0,1] → (0,∞) with L(K) ≤ ϕ(d(K)). This is the same question: if d(K) ≥ c, then K_1 = (c/d(K))K has d(K_1) = c and L(K_1) = (d(K)/c)L(K) ≥ L(K), so φ(c) ≤ ϕ(c).

**Issue 5 (cosmetic). Finite systems.** Theorem A assumes an infinite sequence (x_j). *Add to Corollary A.1:*
> For a finite system x_1, …, x_m let K be the closure of {(x_j(f))_j : ‖f‖ ≤ 1}. Then d(K) ≥ c. Choose |a'| = 1 with a'_j > a_j for all j; a solution v ∈ φ(c)K for a' is approximated by (x_j(F))_j with ‖F‖ ≤ φ(c), and |x_j(F)| ≥ a_j.

**Issue 6 (cosmetic). (D) and (D_c).** *Add after the definition of (D_c):*
> The sheet takes all b_j > 0; by Bessel's inequality and approximation in ℓ² (D) with the constant c implies (D_c), and (D_c) implies (D) with every smaller constant.

## 4. The points that decide the validity, own derivations
**4.1 The signs.** Let b have the block norms θ_k, Σθ_k² = 1, and let y_k = (x_j(G_k)/τ_j)_j ∈ ℓ², so that F_ε has the weighted coordinates Σ_kε_kσ_kθ_ky_k. *Size:* orthogonality of the signs gives E|·|² = Σθ_k²σ_k²|y_k|², and σ_k²|y_k|² = Σ_lr^{2(l−k)}|x(G_k)|²_{J_l} ≤ r²+β/2. The weights r^{2(l−k)} amplify only the later blocks; one block later costs r², and (iii) kills the rest. *Dual quantity:* on J_l the vector σ_lθ_ly_l alone gives Σ_{J_l}b_jθ_l|x_j(G_l)| ≥ (1−β)cθ_l². All other blocks are a sum that is independent of ε_l up to the common sign, and |z_l| ≤ ½(|z_l+R|+|−z_l+R|) for every R. So their spill, however large, does not lower the mean. Both estimates concern one fixed b; the only thing that must be uniform in b is the compact set 𝒞 that contains all F_b, and it is, since 1/N(F_ε) ≤ (βc)^{−1}.
**4.2 From W to finite-dimensional bodies and back.** The usual obstruction in N142 is that solutions F_n for the first n coordinates have bounded norm but no norm limit in X. Here F_n is taken from the fixed norm-compact set φ(c_0)W, so there is a limit in X, and the closed conditions |x_j(F)| ≥ a_j survive. The price is that K_n is not the coefficient body of B_X, for which finite largeness is known, but a smaller body with the coordinates divided by τ_j. For it we know only K_n ⊂ B_2^n and d(K_n) ≥ c_0; this is exactly the input of FD-Q3 and nothing else is used. Therefore the argument gives FD-Q3 ⟹ N142, but not N142 itself. The target a_j/τ_j has norm ≤ 1 although τ_j → 0; this is possible for every a ∈ ℓ², |a| < 1, because the blocks are chosen after a.
**4.3 No circle.** Corollary A.2 uses: FD-Q3 ⟹ (D_c) implies large (A.1); large ⟹ (D_c) (gliding hump); FD-Q3 false ⟹ a space with (D_c) that is not large (ℓ²-sum). N142 is a conclusion, never a hypothesis.

## 5. The question of the source, novelty
**What is answered.** N141 (is every Banach space with the dual condition large?) and N142 stay open. The result replaces item (i) of the sheet of N141, "N141 ⟺ (FD-Q3 and N142)", by the stronger "N141 ⟺ FD-Q3, and FD-Q3 ⟹ N142". So N141 is now a question on convex bodies in R^m with constants that do not depend on m, and a counterexample to N142 would automatically give finite-dimensional counterexamples. If FD-Q3 fails, N142 remains undecided. The status "partial" of both sheets does not change; the sentences there that call N142 an independent part of N141 (sheet N141, item (i) and "Open") have to be rewritten. With Issue 1 one more fact can be printed: a positive answer to FD-Q3 for real bodies settles N141 and N142 for real and complex spaces.
**Novelty and credit.** One search (coefficient problem, dual condition, finite-dimensional reduction, random signs) and the closing section of Lust-Piquard, J. Funct. Anal. 149 (1997), as quoted in the search result: she reformulates the dual condition through the envelope E_0(X) and asks when N(g) = inf{‖f‖ : |g| ≤ |f|} is equivalent to a norm; I saw no compactness statement and no reduction to finite dimension there. Random signs are the classical tool of Kahane, Katznelson and de Leeuw and of Bang's method; the use here (they remove the interaction of the blocks from the dual quantity, not from a solution) I have not seen elsewhere. This was one search, not a survey; I did not read the whole of Lust-Piquard's paper.

## 6. Not checked
Sections 2 to 6 of the audited file (audited separately), and the other items of the two sheets. The realization in L²[0,1] was checked only for the ℓ²-sum used in A.2.
