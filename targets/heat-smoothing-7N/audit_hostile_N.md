Curated by Paata Ivanisvili

# Hostile audit of n213_N_audit_version.md (text 1) and n213_N2_audit_version.md (text 2), problem N213

**Verdict: VALID WITH FIXES, both texts.** Theorems N1, N2 and N5 are true and their proofs are correct; one reason is missing in N1. No fatal issue. The sentences on *what is excluded* go further than the theorems and have to be changed, and the implication that gives the theorems their meaning ("such weights would give the full rate") was not proved; Lemma S below proves it in Gauss space. The conjecture for p > 2 is neither proved nor refuted; both texts say this correctly.

Read: text 1 md5 f7928b057ec7ac9102f5ba5f8a0162f4, text 2 md5 8dec9cc9b29f036b0674b61ac2ddc10a, sheet N213 md5 9b6345f588d9bf32ede88709f1408d5d (branch 0bb7173c5). Started 30 December 2026, 06:06 PT, finished 30 December 2026, 06:20 PT. No blind reconstruction was opened.

| Claim | Verdict |
|---|---|
| Text 1, (4.1), (4.2) | VALID (for every r > 1) |
| Text 1, **Theorem N1** ((D) is false for every p > 2) | VALID WITH FIX (one missing reason, issue 1) |
| Text 1, **Theorem N2** (1 < q < 2, all real W of degree ≤ Ck) | VALID |
| Text 2, Lemmas 1, 2, 3, Propositions A, B | VALID |
| Text 2, **Theorem N5** in Gauss space, all 1 < q < ∞ | VALID |
| Text 2, **Theorem N5** on the cube | VALID (issue 11 cosmetic) |
| Text 2, "Meaning": (***) would give k ≥ c′d | GAP (no proof is given); in Gauss space closed by Lemma S below; it is not used in any theorem |
| Statement on the excluded method (titles, Section 7, Section 9) | TO BE FIXED, goes further than the theorems (issues 2, 3, 7, 9, 10) |
| "The conjecture is neither proved nor refuted" | CORRECT in both texts |

N1 and N2 rest on (HI). I read the source (arXiv:2612.36345v1, Theorem 1.1): real d-tail functions on {−1,1}^n with ‖Δf‖_p < εd‖f‖_p for all 1 ≤ p ≤ q < 2 and arbitrarily large d. This is exactly what is used. It is a preprint. N5 uses no external theorem.

## 1. Steps

| Step | What I checked | Result |
|---|---|---|
| (4.1), (4.2) | Cauchy–Schwarz with ∫\|t\|^{r−2}; values of opposite sign; t_+^{q/2} | correct |
| N1 | rs = 2−r, (r/2)(1−s) = r−1; E v² = α+θ^{−s}β; E vR = α−θ^{(1−s)/2}β; c_s; D ≤ n terms; r = 2p/(p+2) ∈ (1,2) | correct |
| N2 | V_1−V_0 = F; telescoping; ‖V_1‖_q ≥ 2^{1−1/q}‖F‖_q; A_q = q²/(2(q−1)); additivity of the energy; m before δ | correct |
| Lemma 1 | mass a²/(2s) = D; maximum principle in ℂ∖[−a,a]; \|w\|−Re w decreases in t², because \|w\|²−(t²+η²−a²)² = 4a²η² ≥ 0; M is attained in [−a,a]; interval of length c D^{−1/2} | correct |
| Lemma 2 | ∫e^{t²/s}dγ < ∞ needs s > 2; √(2D/s) = r√F′; Jensen with 2/s ≤ 1; finitely many directions e | correct |
| Prop. A | Zak transform with the phase e^{−iκ·(θ+2πk)}; frequencies \|l+κ\|² ≤ F; Hölder for sums; Riemann sums of γ; o(1) does not depend on ψ | correct |
| Lemma 3 | [a^−,a^+]e_0 = ½e_0, [a^−,a^+]e_{±1} = −¼e_{∓1}; the commutator error respects the set of excited coordinates, so it is O((C_0+l)/M); φ = Σ(α!)^{−1/2}(A^+)^αχ_α holds exactly, the errors enter only in <φ,Pφ> | correct |
| Prop. B | \|S_κ\| ≤ F/ϑ²; Σ\|l_j\| ≤ Σl_j² ≤ F/(1−ϑ)²; moments determine 𝒲γ; ‖𝒲‖_{q′} ≤ 1 by the central limit theorem and duality; G(D,ε) for \|Ψ\|² of degree ≤ L ≤ D | correct |
| Iteration | J times A, J−1 times B: D_J = ¼λ^J∏r_j²; 2J−1 errors ≤ ε/2J; energy ≤ ∏r_j²; law preserved | correct |
| N5 | k_q(V_1) ≤ A_q∏r_j²; Hölder in one block, Jensen in the others; Σ(ε/2)(3/2)^{i−1} ≤ ε(3/2)^{m_0}; order q, δ, m_0, ε, J, r_1, M_1, r_2, … | correct |
| Cube | [a^−,a^+]1 = 1, [a^−,a^+]ε_j = −ε_j; flip changes x_i by 2N^{−1/2}, so E gΔg → E\|∇g\|² | correct |

## 2. The points that decide the validity

**(a) Where the gain comes from (N5).** A polynomial of degree D that is bounded in L^s(γ) has near the origin only frequencies ≤ √(2D/s). So |ψ|² does not see cos(ry) if 2√(2D/s) < r, that is D < (s/2)r²/4. The energy of cos(ry) is of the order r². In L² (s = 2) the ratio degree/energy stays the same under Gauss → torus → Gauss; for s = 2q′ > 2 each passage to Gauss space multiplies it by q′ > 1. My numerical check for r² = 60: for s = 2 the supremum of E(±cos(ry))|ψ|²/‖ψ‖² is 0.002, 0.20, 0.50 for D = 10, 15, 20; for s = 4 it is 0.002, 0.029, 0.31 for D = 15, 20, 30. So the critical degree moves from 15 to 30 = (s/2)·15.

**(b) Quantifiers.** N5: for all c, C there are n and V such that the inequality holds for *all* ψ of degree ≤ Ck. V is chosen after c and C, and ψ after V. The o(1) in Propositions A and B are uniform in ψ: in A by Lemma 2, in B because a sequence of counterexamples is excluded by compactness. N2: the same, with W of any sign.

**(c) What is excluded.** Excluded is: a weight |ψ|² of degree ≤ Ck, k = k_q(V), with E V|ψ|² ≥ c‖V‖_q‖|ψ|²‖_{q′} for *every* V (N5, all p > 2), and any real W of degree ≤ Ck for 2 < p < 4 (N2). Not excluded: weights of larger degree (with a loss in the rate), and weights for V = |f|² whose construction uses that f is a tail function. N1 excludes criterion (D) of the sheet, item (vii)(a), completely.

## 3. Lemma S: why such weights would be enough (Gauss space)

**Lemma S.** Let p = 2q > 2, s = 2q′. Suppose that there are c > 0, C < ∞ such that for all n, d and every real tail function f ∈ L^p(γ_n) of level d with finite p-energy k = E|∇|f|^{p/2}|²/E|f|^p there is a Hilbert space valued polynomial ψ ≠ 0 of degree ≤ Ck with E f²|ψ|² ≥ c‖f‖_p²‖ψ‖²_{L^s}. Then there is c′ > 0 depending on p, c, C only with ‖e^{−tL}f‖_p ≤ e^{−c′dt}‖f‖_p for all real tail functions f of level d and t ≥ 0. So k ≥ (p²/(4(p−1)))c′d for every polynomial f in the tail space of level d, that is, (G) of the sheet.

*Proof.* (1) For polynomials ψ of degree ≤ m with values in a Hilbert space ‖|∇ψ|‖_s ≤ B√m‖ψ‖_s, B = 2√(2e). For real ψ this is Theorem 1.2 of arXiv:2609.32851 (s ≥ 2), with the constant B√m/m_s, m_s = (E|g|^s)^{1/s}. For ψ = (ψ_i) apply it to Σg_iψ_i with independent Gaussian g_i and take the mean: the right side gives (B√m)^s‖ψ‖_s^s, the left side is ≥ ‖|∇ψ|‖_s^s by Jensen.
(2) Let f_t = e^{−tL}f and u(t) = E f_t²|ψ|². From −2∇f·∇(fψ²) = −2|∇(fψ)|²+2f²|∇ψ|² (sum over the components of ψ) we get the identity u′ = −2E|∇(f_tψ)|²+2E f_t²|∇ψ|². If deg ψ ≤ m < d, then f_tψ is orthogonal in L² to all polynomials of degree < d−m. So u′ ≤ −2(d−m)u+2B²m‖f_t‖_p²‖ψ‖_s².
(3) Let ‖f‖_p = 1, A ≥ 1, T = A/d, and suppose ‖f_{2T}‖_p > ½. Since (d/dt)log E|f_t|^p = −(4(p−1)/p)k(f_t), some t_0 ∈ [T,2T] has k(f_{t_0}) ≤ C_pd/A, C_p = p²log 2/(4(p−1)). Take ψ for f_{t_0}, m = CC_pd/A, and A so large that m ≤ d/2. By (2) on [t_0−T,t_0], with u(t_0−T) ≤ ‖ψ‖_s²,
u(t_0) ≤ (e^{−A}+2B²CC_p/A)‖ψ‖_s², while u(t_0) ≥ c‖f_{t_0}‖_p²‖ψ‖_s² > (c/4)‖ψ‖_s².
For A ≥ A_0(p,c,C) this is impossible.
(4) So ‖e^{−(2A_0/d)L}f‖_p ≤ ½‖f‖_p for all f, and by iteration ‖e^{−tL}f‖_p ≤ 2e^{−c′dt}‖f‖_p, c′ = (log 2)/(2A_0). Apply this to f^{⊗m}, a tail function of level md, take m-th roots and let m → ∞: the factor 2 disappears (this is the argument (C2) ⟹ (C1) of the sheet). The derivative at t = 0 gives the bound for k. ∎

On the cube step (2) holds as an inequality, since (a−b)(aα²−bβ²) = (aα−bβ)²−ab(α−β)²; but I know no Bernstein inequality with √m for the discrete gradient in L^s, s > 2.

## 4. Issues, with the exact places

**Issue 1** (to be fixed (missing reason)). Text 1, Section 5, Conclusion, line 62. θ < 1 alone does not exclude that R is constant (F with two values a and −θ^{−1/r}a); one needs α ≥ β, or shorter the lower bound for j = 0.

Old: `A tail function of level ≥ 1 has mean zero, so F takes both signs or is 0; since θ < 1, R is not constant and E RΔR > 0.`

New: `R is not constant: otherwise R ∈ R^sP_0, against the lower bound for j = 0. So E RΔR > 0.`

**Issue 2** (to be fixed (scope)). Text 1, title, line 3. N2 excludes weights of degree O(k) that exist for every V. It does not exclude larger degrees, nor weights for |f|² that use that f is a tail function.

Old: `and low-degree weights cannot prove the conjecture for 2 < p < 4`

New: `and weights of degree O(k) do not exist for general |f|, 2 < p < 4`

**Issue 3** (to be fixed (scope)). Text 1, Section 7, third point, line 81. The same. For V = |f|² with a tail function f of level d ≥ C'k nothing is shown.

Old: `cannot give the full rate for 2 < p < 4. A proof there has to use that f is a tail function in a way that is not visible in |f|, as the average e^{−TΔ}(e^{−tΔ}f)² in Theorem A does.`

New: `cannot give the full rate for 2 < p < 4 as long as they use only |f| and its p-energy. A proof there has to use that f is a tail function already in the construction of the weight, as the average e^{−TΔ}(e^{−tΔ}f)² in Theorem A does. For |f|², f a tail function of a level much larger than k, N2 says nothing.`

**Issue 4** (cosmetic). Text 1, Section 4, line 44. The proof works for every r > 1, and the remark on p ≥ 4 in Section 7 needs this.

Old: `**(4.1)** For 1 < r < 2 and real a > b:`

New: `**(4.1)** For r > 1 and real a > b:`

**Issue 5** (to be fixed (sheet text)). Text 1, Section 10, last line, line 106. The proposed deletion leaves a sentence without a verb.

Old: `In the paragraph ``Still open'' delete ``For $p>2$ inequality (D) in (vii) would be sufficient, and''.`

New: `In the paragraph ``Still open'' replace ``For $p>2$ inequality (D) in (vii) would be sufficient, and for the analogue (G) in Gauss space with $p=4$ certificates as in (viii)(b) with $\lambda=cd$ for all windows.'' by ``For the analogue (G) in Gauss space with $p=4$ certificates as in (viii)(b) with $\lambda=cd$ for all windows would be sufficient.''`

**Issue 6** (cosmetic (sheet text)). Text 1, Section 10, line 101. The sheet marks these sources as preprints everywhere else; the negative result rests on them.

Old: `By \cite{HI26,HI26b} the quotient`

New: `By \cite{HI26,HI26b} (preprints) the quotient`

**Issue 7** (to be fixed (scope)). Text 2, title, line 3. As issue 2.

Old: `# N213, constructor A, third text: low-degree weights cannot prove heat smoothing for any p > 2`

New: `# N213, constructor A, third text: weights of degree O(k) do not exist for general |f|, for any p > 2`

**Issue 8** (to be fixed (GAP in the motivation, closed here)). Text 2, Section 1, Meaning, line 19. The conclusion is right in Gauss space, but it is not proved, and "fψ is a tail function" alone is not enough: one needs (***) for all tail functions, a bound for ∇ψ in L^{2q'}, an average over time and a tensor power. Proof: Lemma S in Section 3. On the cube the needed Bernstein inequality is not known to me.

Old: `then the product trick (fψ is a tail function of level d−deg ψ in L²) would give k ≥ c'd. This is statement (***) of the working notes of Lines A and P.`

New: `for every tail function f, then in Gauss space k ≥ c'd would follow for all tail functions f of level d (Lemma S: fψ is a tail function of level d−deg ψ in L², ∇ψ is controlled by the Bernstein inequality in L^{2q'}, arXiv:2609.32851, and a tensor power removes the constant). This is statement (***) of the working notes of Lines A and P.`

**Issue 9** (to be fixed (scope)). Text 2, Section 1, Meaning, last line, line 20. As issue 3.

Old: `Theorem N5 says that (***) is false for general V, for every p > 2. A proof on these lines has to use more about f than |f|.`

New: `Theorem N5 says that (***) is false for general V, for every p > 2. It does not decide (***) for V = |f|² with a tail function f of level d much larger than k. So a proof on these lines has to use already for the weight that f is a tail function.`

**Issue 10** (to be fixed (scope)). Text 2, Section 9, first point, line 92. The same.

Old: `is closed. With N1`

New: `is closed for general f and degrees O(k). With N1`

**Issue 11** (cosmetic). Text 2, Section 8, the cube, line 89. Also ‖V_N‖_q occurs in the claim for V_N.

Old: `The energies converge: for smooth g,`

New: `By the central limit theorem ‖V_N‖_q → ‖V‖_{L^q(γ)}, and the energies converge: for smooth g,`

If Lemma S is not taken over into text 2, the new text of issue 8 must say instead: "then a rate for the heat semigroup could be expected (not proved here)".

## 5. Answer to the question, and what is open

The texts do not answer N213 and do not claim it. For the sheet: item (vii)(a) stays correct as an implication, but its hypothesis (D) is false for every p > 2, given the theorem of Heilman and Ivanisvili. The inequality E HΔH+𝔇_{2/p}(|H|) ≥ d E H² and the items (b)–(e) are not affected; item (viii)(b), certificates by contractions of tensors, is not affected either. Open: the conjecture for every p > 2 with the full rate, (G), and (***) restricted to tail functions.

## 6. Novelty and credit

A short search found no earlier text on low-degree weights or on criterion (D). The lifting torus → Gauss space → torus is that of Heilman and Ivanisvili, as text 2 says; new is its use for squares of polynomials in L^s, s > 2. For Lemma S the Bernstein inequality of Chen, Chewi, Lu and Zhang (arXiv:2609.32851, preprint) has to be cited.

**Not checked:** the 359 numerical cases of text 1 and the table of text 2 were not run again (my own program confirms the constant for s = 2 and s = 4, r² = 60; the bound 0.001 at half of D_c holds for +cos, for −cos I find 0.0019). The working notes of Lines A and P were not available to me.

DONE
