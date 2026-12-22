Curated by Paata Ivanisvili

# Hostile audit A — a bump condition for arbitrary measures (N019)

**Target:** `targets/bumps-for-measures/constructor_A.md`, md5 e433bb3dd2d47fb44c3326d98239ef6f (checked at the start), and `code_A/check_measures.py`.
**Read besides the target:** the sheet N019; `catalog/recheck/sweep2_A.md`, block N019. Read completely: Rahm–Spencer, Rahm, Lerner 2016 and 2022, Li. Read in part: the source (Sections 1, 2, 5), Liaw–Treil (Sections 1–3 and the statements of 4, 5), Treil–Volberg (Sections 1, 2), Lacey–Sawyer–Uriarte-Tuero 2012 (Section 10) and arXiv:0911.3437 (introduction), Hänninen–Hytönen–Li (introduction). No file `blind_*` was read.
**Time:** Monday 21 December 2026, 21:58 PT, to the time given at the end.
**Reading guide.** Statements marked (A1), (A2), (A3) in Section 4 are the auditor's own. They are not needed for the verdicts on the target. If one of them goes on the sheet as a verified result, it needs a second check.

---

## 1. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1 (D(μ,ν) < ∞ ⇒ all T_μ bounded L²(μ) → L²(ν), arbitrary measures) | **VALID** | every step re-derived (3.2–3.4); a second, shorter proof is in Section 4 (A1) |
| Theorem 2 (stronger than A_2; implied by the Orlicz bumps; examples) | **VALID** | constants and directions correct; but (ii), (iii) are known: K. Li 2017 |
| Theorem 3 (μ = δ_0) | **VALID as stated**, i.e. for ν = v dx regular | the necessity in (ii) fails for singular ν, see (A2); so "sharp for μ = δ_0" without restriction is an overstatement |
| Remarks 5.4, 6.1, the two examples after Theorem 2(iv) | **VALID** | |
| "This answers the precise restatement on the sheet" | **VALID WITH FIXES** | true with "is implied by" in place of "reduces to" (F5) |
| Credit, Sections 10, 11, 13 (sheet text) | **VALID WITH FIXES** | the main prior source for the second entry of Λ is missing; F1–F9 |

**Overall: VALID WITH FIXES.** No proof has to be changed. All fixes concern credit, wording and the list of open points.

**Novelty:** the statement for T_μ with singular measures was not found in the literature. The bumps are known, and the proof is a short combination of known results. **Status recommended for N019:** answered, in the form of the precise restatement, by a short corollary of published results that is written out here; literature status PARTIALLY SOLVED. Not "solved in the literature", not "partial" (Section 7).

---

## 2. Required fixes

**F1 (credit for the second entry of Λ; important).** The functional ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}, the joint bump theorem with it, and its comparison with the Orlicz norm are in K. Li, *Two weight inequalities for bilinear forms*, Collect. Math. 68 (2017), 129–144, arXiv:1511.07250v2: Theorem 5.5 with p_0 = 1, q_0 = ∞, p = 2 is Proposition 4.3 for densities with the second entries only; Remark 5.7 says that "our result improves the bump theorem"; the Hölder inequality after Conjecture 5.2 is the inequality of Theorem 2(ii). A. K. Lerner, Proc. AMS 150 (2022), has both functionals side by side as examples of one abstract property: Proposition 3.1, (3.1) is the Carleson property of Lemma 4.2; Proposition 3.3 is the first entry; Section 5.1 is the second entry; Section 6.1 compares them. So in Section 11 delete "New as far as I can tell: (1) the functional Λ (minimum of the direct comparison bump and the inverse Orlicz bump) and Theorem 2" and write: "New as far as we can tell: (1) that one may take the minimum of the two functionals, which covers measures with both parts; this is one line, since 1/min(a,b) ≤ 1/a+1/b; (2) the statement for T_μ with arbitrary measures; (3) Theorem 3, which is elementary." In the paragraph "Credit" replace "The Orlicz part is the classical argument of C. Pérez with the complementary function" by "The Orlicz part (functional, theorem for densities, comparison) is due to K. Li; boundedness of M_A is due to C. Pérez." Remark 5.4 is Lerner's Proposition 3.1 in joint form; say so.

**F2 (credit for Lemma 5.1).** The average over the modulations e^{iξ·(x−y)/δ} is the "trivial idea" of C. Liaw and S. Treil, *Regularizations of general singular integral operators*, Rev. Mat. Iberoam. 29 (2013), 53–74, arXiv:1010.6184, Lemma 2.1, Corollary 2.11, Proposition 2.12. The source cites exactly this paper ([14] there) in the subsection of the question (5.2), one paragraph before it. Add the citation. With their theorem Section 5 can be shortened to a few lines, see (A1).

**F3 (sharpness).** In the header and in the claim line replace "for μ = δ_0 it is equivalent to boundedness when ν is regular" / "sharp for μ = δ_0" by "for μ = δ_0 and absolutely continuous, regular ν (hypotheses of Theorem 3(ii)), boundedness of all T_μ is equivalent to D(μ,ν) < ∞ for some admissible pairs, which depend on ν". Add the counterexample for singular ν (A2)(a).

**F4 (Section 10, "What stays open").** Two items are not open. (i) "A bump that is invariant under (μ,ν) → (tμ,t^{−1}ν) and finite for interesting singular pairs": Λ_Q = ψ_0(ℓ(Q)) with Σ_k1/ψ_0(2^k) < ∞ is one, trivially (3.7). (ii) "Separated versions": for the first entry they follow from Rahm–Spencer and Lerner by (A1), and for singular pairs they are better than Theorem 1, see (A2)(c). Replace both by: "whether there is a bump that is natural for singular pairs; the condition D < ∞ is not necessary there even for μ = δ_0".

**F5 ("reduces to").** For densities the condition D < ∞ is implied by the Orlicz condition; it does not reduce to it. Say "is implied by". (If the literal wording of the restatement is wanted: put β̂_Q(σ) = ‖s‖_{Φ,Q} if σ_sing(Q) = 0 and β̂_Q(σ) = ⟨σ⟩_Qψ(⟨σ⟩_Q) otherwise. Then β_Q ≤ 4β̂_Q by Theorem 2(ii), so sup_Qβ̂_Q(μ)β̂_Q(ν) < ∞ is sufficient too, and for densities it is literally the condition of the source. This is gluing, not more.)

**F6 (Rahm 2023).** Add that his theorems are for fractional sparse operators and p < q only; for p = q he refers to Rahm–Spencer and Lerner.

**F7 (Section 9).** The numbers belong to one run (seed 11). With seed 5 the same program gives 0.92 instead of 0.64, 2.54 instead of 2.2, and 0.47, 0.22, 0.19, 0.16 in part (2). In part (2) D is taken over the intervals with end points at atoms. In the code, "Prop. 4.4" should be "Prop. 4.3".

**F8 (Lemma 5.2, title).** The error is not positive; say "is dominated by one-scale averages".

**F9 (Section 13, sheet text).** (i) Λ is defined there with one pair (ψ,A), but the comparison uses A_1, A_2: write "for A = A_1+A_2". (One pair is no loss: replace (ψ_i,A_i) by ψ = min(ψ_1,ψ_2), A = A_1+A_2; both are admissible and D does not increase.) (ii) "regular ν" is undefined, and "for some ψ" hides that ψ depends on ν. (iii) Cubes are half-open. (iv) Credits as in F1, F2. (v) On the sheet, the sentence "No paper proposes an Orlicz- or entropy-type bump for singular measures" is wrong and has to go. The text in Section 8 below contains all of this.

---

## 3. The attack points

### 3.1 Match with the question; what the restatement asks
The source fixes no notion of bump. It asks "how one can bump general measures?" and says that function spaces work "only for absolutely continuous measures". The sheet asks for a condition that is (R1) defined for arbitrary measures, (R2) stronger than A_2, (R3) sufficient for every T_μ (uniform bounds for smooth truncations, as in the source), (R4) an Orlicz bump condition for densities. Theorem 1 gives R3, the definition R1, Theorem 2(i) R2, Theorem 2(iii) R4 in the sense of F5. The definition of boundedness is that of the source. So the restatement is answered.

*But the restatement is not demanding.* Let ψ_0 ≥ 1 with Σ_k1/ψ_0(2^k) < ∞. For every σ and every R, Σ_{Q⊂R}σ(Q)/ψ_0(ℓ(Q)) ≤ (Σ_k1/ψ_0(2^k))σ(R) over all dyadic Q, so Λ_Q(σ) = min{ψ_0(ℓ(Q)), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}} also satisfies R1–R4. Its singular part is the triangle inequality over scales: |K_δ| ≤ C Σ_k2^{−kn}1_{|x−y| ≤ 2^k}, and Lemma 4.4 for each k. A condition with all four properties is therefore easy to write down; the value of an answer lies in the naturalness of the bump, which the restatement cannot measure. This is a reason to write "answered for the precise restatement" and not simply "solved".

### 3.2 Section 5: use of the black box, uniformity in δ, hidden absolute continuity, common atoms
- *Black box.* Lerner, New York J. Math. 22 (2016), Theorem 3.1 (read): "Let T be an ω-Calderón–Zygmund operator with ω satisfying the Dini condition. Then, for every compactly supported f ∈ L¹(R^n), there exists a sparse family S such that for a.e. x ∈ R^n, |Tf(x)| ≤ c_n(‖T‖_{L²→L²}+C_K+‖ω‖_Dini)A_S|f|(x)." Same definitions as in the target; half-open cubes; S is 1/(2·3^n)-sparse. It is applied to T_δ and the bounded function F = P(f dμ), and integrated against G dx, G = P(g dν). Both are functions; the exceptional null set does no harm.
- *Uniformity.* The constants of T_δ do not depend on δ (Lemma 5.1); the mesh is r = δ/(4√n); the constants in Lemma 5.2 and Proposition 5.3 depend only on n, C_T, χ, ψ_i, A_i. Nothing is absorbed. Correct.
- *Lemma 5.2.* |x−x′|, |y−y′| ≤ δ/4. For ρ = |x−y| > 2δ: |x′−y| ≥ 7ρ/8 > 2|y−y′|, both smoothness estimates are admissible, (δ/4)/(7ρ/8) = 2δ/(7ρ) ≤ δ/ρ, total ≤ (1+2^n)ω_1(δ/ρ)ρ^{−n}. For ρ ≤ 2δ both kernels are ≤ C_Kδ^{−n}. The dyadic sum has factor 2^{2n+1}. Correct.
- *Hidden absolute continuity.* The measures enter through (5.2) (Fubini for finite measures and a bounded continuous kernel), Lemma 4.4, the cubes 3I and 3Q, and Proposition 4.3; there through σ(Q), the Carleson embedding theorem for σ (proof (C) correct for every σ), and the density s only in the second entry, where Σ|Q|‖s^{1/2}‖²_{A,Q} ≤ C∫_Rs ≤ Cσ(R). None of this needs a density of μ or ν.
- *Common atoms.* Λ_Q ≥ c, so a common atom gives D = ∞. Correct.
- *End of the proof.* T_{μ,δ}f is bounded and continuous, ν(B) < ∞, so the choice g = 1_B·conj(T_{μ,δ}f) is legitimate and the quantity divided by is finite. Correct.

### 3.3 Lemma 5.1, identity (5.1)
Kernel bounds: re-derived, with the constant 2^{n+3}‖χ′‖_∞C_K. For the identity: far pairs of ε-cubes have distance ≥ ε, K is bounded there, Fubini gives the kernel K·h((x−y)/δ) of U_δ, and 1−h = χ(|·|). Near pairs: |x−y| ≤ 2√nε < δ, so K_δ = 0; the left side is (2π)^{−n}∫ĥ(ξ)[⟨TF_I,G_{I′}⟩−⟨T(e_ξF_I),e_ξG_{I′}⟩]dξ because (2π)^{−n}∫ĥ = h(0) = 1; the unimodular constant e_ξ(c) cancels; the bracket is ≤ 2m_ε(ξ)‖T‖‖F_I‖‖G_{I′}‖; there are 3^n neighbours. So T−U_δ is exactly the integral operator with kernel K_δ, and a multiplication operator contained in T drops out. Correct. Checked numerically with T = H+b(x), b(x) = 2+sin x: −0.04700 against −0.04702 (δ = 0.2) and −0.01460 against −0.01461 (δ = 0.5), while ⟨bF,G⟩ = 0.107.

### 3.4 Small cubes, Lemma 4.2 at the borders, Lemma 3.1
- *Small cubes.* A half-open Q with ℓ(Q) < r meets at most two consecutive intervals of the grid in each coordinate; so Q ⊂ 3I. The packing gives Σ_{I(Q)=I}|Q| ≤ η^{−1}3^nr^n, and the sum is ≤ 27^nη^{−1}[μ,ν]^{1/2}‖f‖‖g‖. *Large cubes:* I∩Q ≠ ∅ and r ≤ ℓ(Q) imply I ⊂ 3Q; for one P = Q* there are at most 18^n/η cubes Q; one set E_Q per P shows that S*_t is η18^{−n}-sparse. Correct.
- *Lemma 4.2.* For k ≥ 0: ⟨σ⟩_Q > 2^k ≥ 1, so ψ(⟨σ⟩_Q) ≥ ψ(2^k). For k ≤ −1: ⟨σ⟩_Q ≤ 2^{k+1} ≤ 1, so ψ(⟨σ⟩_Q) ≥ ψ(2^{k+1}). The term k = 0 of the series is used twice; the factor 4 covers it. A jump of ψ at 1 does no harm. Correct.
- *Lemma 3.1.* Re-derived; only convexity, Φ(0) = 0 and ∫^∞dt/Φ < ∞ are used; t(s) < ∞ because Φ(t²)/t → ∞; Tonelli gives ∫_0^∞min(1,τ/Φ(τ²))dτ. No doubling. Tested with a Young function whose slope is constant on doubly exponential intervals.
- *Lemma 3.2.* (a) ∫_t^{2t}τ^{−3}dτ = 3/(8t²); (b) Jensen; (c) the maximal cubes exist because only Q ⊂ R are used. Correct. *(L)* correct (60 000 random cubes, no failure, ratio < 6). *(C)* correct.

### 3.5 Theorem 2
(i) Correct, also strictly: Theorem 3(iii) gives pairs with A_2 and D = ∞ for all admissible data. (ii) ‖s^{1/2}‖_{Φ^♯,Q} = ‖s‖_{Φ,Q}^{1/2}, (H) for Φ^♯ and A gives ⟨s⟩_Q² ≤ 4‖s‖_{Φ,Q}‖s^{1/2}‖²_{A,Q}; since β_Q is a minimum, β_Q ≤ ⟨s⟩_Q²/‖s^{1/2}‖²_{A,Q} ≤ 4‖s‖_{Φ,Q}. Direction and constant correct (largest ratio found: 3.7). (iii) The hypothesis is (1.4), (1.5) of the source; for densities Theorem 1 therefore contains the theorem of the source, and D < ∞ is weaker: dν = dx/(x(1−log x)²), dμ = x²dx on (0,1) (Rahm, p. 3) satisfies D < ∞ although ν ∉ L log L. (iv) Correct: cubes that see both measures have ℓ > ½ and averages in [2^{−n},3^n]. For n = 1 the norm of 1/(x−y) is π, while the norm of 1/|x−y| on N points grows like 2 log N. The second example (δ_0 and atoms 4^{−kn}k^{−4}) is correct.

### 3.6 Theorem 3
(i) Correct. (7.1) correct: Σ_{k≥j}4^{−kn} ∈ [1,4/3]·4^{−jn}. (ii), first part: correct; the powers 2^{−(k+1)n} are different, so their series is part of the full one. (ii), second part: J_k is a partition with |Q|^{−1} ∈ J_k for 2^{k−1} ≤ ℓ(Q) < 2^k; ψ_1 is nonincreasing on (0,1], nondecreasing on [1,∞), the value at 1 fits both; n powers of 2 per J_k; a_k ≤ a*_k ≤ θ_k when θ_k < 1. Correct; the hypotheses C_v and "a_j ≤ C_0a_k" are really used. (iii) Correct, and A_1 may be any Young function because δ_0 has no density. Numerically D ≤ 0.71 (n = 1, A_2(t) = t) on lengths from e^{−50} to e^{50}, while the integral diverges like log log. For the limits of the theorem see (A2).

### 3.7 Trivial or vacuous for singular pairs? Invariance
*Not vacuous.* Besides the lattices: let 0 < a < 1, μ = Π_{j≥0}(1+a cos 2π4^jx)dx, ν = Π_{j≥0}(1−a cos 2π4^jx)dx on R. Both are singular, without atoms, with full support. For intervals with |Q| ≈ 4^{−k}, k ≥ 0, ⟨μ⟩_Q⟨ν⟩_Q ≤ CΠ_{j<k}(1−a²cos²2π4^jx) ≤ Ce^{−ck}, since cos²2πθ and cos²2π4θ do not vanish together, and |log⟨μ⟩_Q|, |log⟨ν⟩_Q| ≤ C(1+k); for |Q| ≥ 1 both averages are ≈ 1. So D < ∞ for ψ(t) = (1+|log t|)^{1+ε}.

*Not trivial.* In both examples the sum over scales Σ_ksup_{ℓ(Q)=2^k}(⟨μ⟩_Q⟨ν⟩_Q)^{1/2} diverges at the large scales, so the triangle inequality over scales does not give the theorem.

*But the reach for singular pairs is limited.*
1. D < ∞ forces ⟨μ⟩_Q⟨ν⟩_Q → 0 along the dyadic cubes shrinking to μ_sing-almost every (and ν_sing-almost every) point: there ⟨μ⟩_Q → ∞ and ⟨s⟩_Q/⟨μ⟩_Q → 0, so Λ_Q(μ) → ∞, while Λ_Q(ν) ≥ c. Hence D = ∞ for all critical pairs, for example for the Cantor measure ω and σ = Σ(2/9)^kδ_{z_j^k} of Lacey–Sawyer–Uriarte-Tuero (J. Funct. Anal. 263 (2012), Section 10), for which the Hilbert transform is bounded. This is unavoidable for a condition that sees the averages only up to constant factors: moving the atoms inside the gaps (their measure σ̈) keeps the averages comparable and makes H unbounded.
2. Let μ, ν be singular, and let every cube of side 2^{−k} with μ(Q)ν(Q) > 0 lie in a cube Q′ of comparable side with |log⟨μ⟩_{Q′}|, |log⟨ν⟩_{Q′}| ≥ c|k|−C. Then D < ∞ implies that the sum over scales converges, since (ψ_1ψ_2)^{−1/2} ≤ 1/ψ_1+1/ψ_2, and Theorem 1 says no more than the triangle inequality. This covers δ_0 with atoms at 2^{−k}e_1 and the Cantor measure with atoms in the gaps. The theorem has content where averages stagnate over many scales.
3. It is not necessary for δ_0 and singular ν, and Lerner's separated conditions do better there: (A2).

*Invariance.* D is not invariant under (μ,ν) → (tμ,t^{−1}ν), but only the constant suffers: the property "D < ∞ for some admissible pairs" is invariant, (A3). Since ‖T_{μ,δ}‖ is invariant, Theorem 1 holds with inf_{t>0}D(tμ,t^{−1}ν). The loss of invariance under dilations is forced by the Carleson property: if Λ_{[0,2^m)^n}(δ_0) = L for all m, then L = +∞, because these cubes form a sparse chain. Invariance under σ → tσ alone is no obstacle (ψ_0(ℓ(Q)), see 3.1). Both together are impossible for a local functional that is finite on self-similar singular measures: for the natural measure κ of the Cantor set with first intervals [0,¼), [¾,1), all construction intervals I are dyadic, form a ½-sparse family and have the same Λ_I(κ) = L, so Σκ(I)/L = ∞. (This settles the last question of lead L7 of the sweep.)

### 3.8 The proposed sheet text
See F9. No false statement; two overstatements (credit; "regular", "for some ψ") and one inconsistency (A versus A_1, A_2).

---

## 4. Three propositions of the auditor

**(A1) Transference: from sparse forms to T_μ, arbitrary measures, 1 < p < ∞.** *Let μ, ν be locally finite and let N be the supremum, over the 2^n lattices 𝔇^t and all η_n18^{−n}-sparse S ⊂ 𝔇^t, of the norm of (f,g) ↦ Σ_{Q∈S}|Q|^{−1}∫_Qf dμ∫_Qg dν on L^p(μ)×L^{p′}(ν). Then sup_{δ>0}‖T_{μ,δ}‖_{L^p(μ)→L^p(ν)} ≤ C(n,C_T,χ)N for every Calderón–Zygmund operator T.*
*Proof.* Let N < ∞. The family {P} is sparse; f = g = 1_P gives μ(P)^{1/p′}ν(P)^{1/p} ≤ N|P|, and by (L) the same with 6^nN for all cubes. So μ and ν have no common atom. Let f, g be bounded Borel functions with compact supports at distance d > 0; let φ_κ be a smooth mollifier supported in the ball of radius κ ≤ d/(4√n), F_κ = φ_κ*(f dμ), G_κ = φ_κ*(g dν). Their supports have distance ≥ d/2, so ∫(TF_κ)G_κ dx = ∬K(x,y)F_κ(y)G_κ(x)dydx → ∬K(x,y)f(y)g(x)dμ(y)dν(x) as κ → 0, K being continuous off the diagonal. By Lerner's Theorem 3.1, |∫(TF_κ)G_κ| ≤ CΣ_{Q∈S_κ}|Q|^{−1}∫_Q|F_κ|∫_Q|G_κ|. A term can be ≠ 0 only if √nℓ(Q) ≥ d/2, and then κ ≤ ℓ(Q), so ∫_Q|F_κ|dx ≤ ∫_{3Q}|f|dμ and ∫_Q|G_κ|dx ≤ ∫_{3Q}|g|dν: there are no small cubes. The argument for large cubes in Proposition 5.3 gives |∬Kfg dμdν| ≤ CN‖f‖_{L^p(μ)}‖g‖_{L^{p′}(ν)}. This is "restricted boundedness", and by Liaw–Treil, Proposition 2.12(iii) and Theorem 3.4 (Radon measures without common atoms), the operators with kernels K(x,y)χ(|x−y|/δ) are then bounded uniformly in δ. ∎
With Proposition 4.3 (N ≤ CD^{1/2}) this is a second, independent proof of Theorem 1. It also shows how near the statement is to the source, which says that uniform boundedness of the smooth truncations "is equivalent to the boundedness of the bilinear form on functions with separated compact supports, i.e. to the weakest possible notion of boundedness, see [14]". (Section 5 of the target proves (A1) too, for p = 2 and with Hölder's inequality for all p.)

**(A2) Singular pairs.** *Let μ = δ_0, ν = Σ_{k≥1}4^{−kn}η_kδ_{2^{−k}e_1}, 0 < η_k ≤ 1 nonincreasing, η_{k+1} ≥ η_k/4.*
*(a) All T_μ are bounded iff Ση_k < ∞. If D(μ,ν) < ∞ for some admissible pairs, then Ση_k^{1/2} < ∞. So for η_k = k^{−2} all T_μ are bounded and D(μ,ν) = ∞ for all admissible pairs.*
*(b) For η_k = k^{−3/2} the two separated conditions of Lerner's Theorem 4.1, sup_Q⟨ν⟩_Q⟨μ⟩_Qν_2(⟨μ⟩_Q) < ∞ and sup_Q⟨μ⟩_Q⟨ν⟩_Qν_2(⟨ν⟩_Q) < ∞, hold with ψ(t) = (1+|log t|)^{5/4}, φ(u) = (1+log u)², ν_2 = ψ on [1,∞), ν_2 = ψ·φ(ψ) on (0,1); again D(μ,ν) = ∞ for all admissible pairs.*
*(c) Conversely, if μ, ν are arbitrary and sup_Q⟨μ⟩_Q⟨ν⟩_Qψ_1(⟨μ⟩_Q)ψ_2(⟨ν⟩_Q) < ∞ (first entries only; this is D < ∞ if μ, ν are singular), then Lerner's two conditions hold for some ψ and φ.*
*Proof.* (a) As in Theorem 3(i), boundedness of all T_μ means ∫|x|^{−2n}dν = Ση_k < ∞. Let Q_k = [−2^{−k},2^{−k})^n; ⟨μ⟩_{Q_k} = 2^{(k−1)n}, u_k = ⟨ν⟩_{Q_k} ≈ 2^{−kn}η_k. Both measures are singular, so η_kψ_1(2^{(k−1)n})ψ_2(u_k) ≤ CD and η_k^{1/2} ≤ (CD)^{1/2}(1/ψ_1(2^{(k−1)n})+1/ψ_2(u_k)). The first terms are summable. u_{k+m} ≤ u_k/2 for m ≥ m_0(n), so each interval (2^{−i−1},2^{−i}] contains at most m_0 of the u_k, and there ψ_2 ≥ ψ_2(2^{−i}); the second terms are summable. (b) Let 0 ∈ Q, 2^{−k} < ℓ(Q) ≤ 2^{−k+1}, k ≥ 1, and let j ≥ k be the least index with 2^{−j}e_1 ∈ Q. Then ⟨μ⟩_Q⟨ν⟩_Q ≤ C4^{(k−j)n}j^{−3/2}, ν_2(⟨μ⟩_Q) ≤ Ck^{5/4}, ν_2(⟨ν⟩_Q) ≤ Cj^{5/4}(1+log j)²; both products are bounded. For ℓ(Q) > 1 there is the factor |Q|^{−2} against powers of log|Q|. D = ∞ by (a). (c) Put ψ = min(ψ_1,ψ_2,(1+|log t|)²), which is admissible, φ(u) = (1+log u)², a = ⟨μ⟩_Q, b = ⟨ν⟩_Q; abψ(a)ψ(b) ≤ D. If a ≥ 1, then abψ(a) ≤ D. Let a < 1, L = log(1/a). Monotone summability of 1/ψ(2^j) gives ψ(b) ≥ c(1+log b) for b ≥ 1. If b ≥ a^{−1/2}, then φ(ψ(a)) ≤ (1+2log(1+L))² ≤ Cψ(b), so abψ(a)φ(ψ(a)) ≤ CD. If b < a^{−1/2}, then abψ(a)φ(ψ(a)) ≤ a^{1/2}(1+L)²(1+2log(1+L))² ≤ C. The other condition by symmetry. ∎
*Consequence.* Lerner's theorem is stated for weights. For p = 2 I checked that its proof uses only the numbers σ(Q), w(Q), packing of sparse families, and the testing theorem for positive dyadic operators, which holds for arbitrary locally finite measures (Hänninen–Hytönen–Li, Potential Anal. 45 (2016), 579–608, Theorems 1.2, 1.5). By (A1) his two conditions are then sufficient for T_μ and arbitrary measures. For singular pairs this is strictly better than Theorem 1. So for the case that the question is about, the better answer is a published condition plus transference.

**(A3) Scaling.** *Let D(μ,ν) < ∞ for admissible (ψ_i,A_i), and let t > 0. Then there are admissible (ψ_i′,A_i) with D′(tμ,t^{−1}ν) ≤ D(μ,ν).* *Proof.* The second entry does not change under σ → tσ. With s = 1/t let ψ_1′(v) = inf_{w≥v}ψ_1(sw) for v > 1, inf_{w≤v}ψ_1(sw) for v < 1, and inf_{w>0}ψ_1(sw) for v = 1. Then 1 ≤ ψ_1′(v) ≤ ψ_1(sv), ψ_1′ is monotone on both sides of 1, and ψ_1′(v) = ψ_1(sv) unless v lies between 1 and 1/s; so Σ_k1/ψ_1′(2^k) < ∞. The same for ψ_2 with s = t. ∎ Dilations act like σ → λ^nσ, so the property is dilation invariant too.

---

## 5. What the cited papers prove (all read)

| | arbitrary measures | operators, exponents | contains the Orlicz bumps for densities |
|---|---|---|---|
| Rahm–Spencer 2018, Theorem 1.2 | written for weights; only averages enter | sparse operators, L^p(σ) → L^p(w), 1 < p < ∞, two separated conditions | no (not comparable) |
| K. Li 2017, Theorem 5.5 | no (densities) | sparse forms, hence CZOs; joint condition | **yes** |
| Lerner 2022, Theorem 4.1 | written for "a couple of weights"; only averages enter | all CZOs, 1 < p < ∞, two separated conditions | no |
| Rahm 2023, Theorem 1.3 | **yes** ("two locally finite measures") | fractional sparse operators, L^p → L^q, 1 < p < q < ∞ only | no |
| Theorems 1, 2 of the target | **yes** | all T_μ, p = 2, joint condition | **yes** |

- **Rahm–Spencer** (Israel J. Math. 223 (2018), 197–204; arXiv:1609.08214v1). Setting: "⟨f⟩_Q := |Q|^{−1}∫_Qf(x)dx", integrals "w(x)dx", "σ(x)dx". Theorem 1.2 with [[w,σ]]_{p,α_p} = sup_Q⟨w⟩_Q⟨σ⟩_Q^{p−1}α_p(⟨σ⟩_Q), α_p "decreasing on (0,1) and increasing on (1,∞)", Σ_rα_p(2^{−r})^{−1/p} < ∞: "‖T_Sσ·: L^p(σ) → L^p(w)‖ ≲ [[w,σ]]_{p,α_p}^{1/p}+[[σ,w]]_{p′,α_{p′}}^{1/p′}". CZOs only by the remark that pointwise domination by sparse operators "will imply the same theorems for other operators of interest". General measures are not mentioned. For p = 2 and ψ(t) = (1+|log t|)^γ, γ > 1, their two conditions with α = ψ² are equivalent to our joint condition with first entries (one direction is the target's remark; the other: if |log b| ≥ ½|log a| then ψ(b) ≥ 2^{−γ}ψ(a); otherwise use ab ≤ D).
- **Rahm** (Analysis Math. 49 (2023), 253–259; arXiv:2101.02123v2). "One innovation that needs to be mentioned is that all of the results apply to general measures, rather than to measures that are absolutely continuous and have a density. Throughout, μ and ν are two locally finite measures." Theorems 1.1–1.3 are for T_{α,S} and 1 < p < q < ∞. No statement on CZOs. Page 3: "The Orlicz, entropy, and direct comparison bumps are not strictly comparable. The Orlicz bumps are the most established but require the most in terms of local integrability (and they apply only to measures with densities)."
- **Lerner** (Proc. AMS 150 (2022), 1197–1208, DOI 10.1090/proc/15712; arXiv:2008.05866v2). "Let T be a Calderón–Zygmund operator … separated bump conditions on a couple of weights (w,σ) for which ‖T(fσ)‖_{L^p(w)} ≲ ‖f‖_{L^p(σ)}." The step from T to sparse operators is Lebesgue-a.e. domination, so for singular w it is not covered. Section 6.1: "there is no universally better condition".
- **Li:** see F1. Remark 5.7: "our result improves the bump theorem".
- **Passing to measures** is regarded as routine for dyadic operators: Lacey–Sawyer–Uriarte-Tuero, arXiv:0911.3437, p. 2: "by a limiting procedure, one can pass to more general measures"; Hänninen–Hytönen–Li state the testing theorem "for arbitrary locally finite measures" (abstract). Treil–Volberg, Adv. Math. 301 (2016), p. 2, allow "Radon measures without common atoms" in the formulation of the problem, but their entropy bump is infinite on every cube with σ_sing(Q) > 0: the maximal dyadic cubes with ⟨σ⟩ > λ cover σ_sing-almost all of Q, so |{x ∈ Q: M(1_Qσ) > λ}| ≥ 2^{−n}λ^{−1}σ_sing(Q) for large λ, and ∫_QM(1_Qσ)dx = ∞.
- None of these papers mentions the question of the source.

**The second sweep** (`sweep2_A.md`, "SOLVED BY COROLLARY"). Right in substance. Its derivation has the same Λ, and its step 3 (rerun Lerner's recursion for T_δ; it stops at cubes of side ≈ δ; the estimate then holds everywhere with closed cubes) is correct as a sketch. It has the same omission in the credits (K. Li). Section 5 of the target, or (A1), is the complete proof of that step.

---

## 6. Novelty verdict

- **Known:** the bump ψ(⟨σ⟩_Q) (Rahm–Spencer; weaker separated form: Lerner), also for general measures and sparse operators, p < q (Rahm); the bump ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}, its joint theorem for densities and all CZOs, and Theorem 2(ii), (iii) (K. Li); the abstract Carleson property (Lerner, Proposition 3.1); the regularization argument in Lemma 5.1 (Liaw–Treil).
- **New as far as we can tell:** the boundedness statement for T_μ with singular μ or ν; the minimum of the two bumps; Theorem 3.
- **Weight:** modest. For densities and one type of entry at a time Theorem 1 is contained in Li's and Lerner's theorems. For singular pairs it is Rahm–Spencer's condition (for ψ a power of 1+|log t|) plus transference, and transference is ten lines with the theorem of Liaw and Treil that the source itself cites. Specialists would call this a corollary. It is worth recording because nobody has stated it and because it answers the sheet.

---

## 7. Status recommendation for N019

**(b), in the wording of a corollary.** Literature status: UNCLEAR → **PARTIALLY SOLVED**. Own status: verified (after the blind check) — **answered, in the form of the precise restatement, by a short combination of published results**; `progress: full`, `result: solved` only together with this wording and the credits of Section 8.

- *Not (a), "solved in the literature".* The rule is that a paper must prove the stated claim. No paper has a bound for T_μ with singular μ or ν: Rahm–Spencer, Li and Lerner are written for weights, and sparse domination holds only Lebesgue-almost everywhere; Rahm treats measures, but only sparse operators and p < q. No published condition covers all measures and contains the Orlicz bumps. And nobody connects these papers with the question.
- *Not (b) without qualification, "solved here, new theorem".* The answer to "how" — bump the average by a function of the average — is Rahm and Spencer's, and Rahm says explicitly that it applies to general measures. The source fixes no notion of bump; the restatement is ours and is not demanding (3.1); for singular pairs the condition is not the best known one (A2).
- *Not (c), "partial".* Nothing in the restatement is left open. What remains is a matter of taste (which bump is natural), not a precise question.
- The second sweep's proposal and this recommendation differ only in the label. If the coordinator prefers not to count routine corollaries as own solutions, "SOLVED BY COROLLARY (derivation written and checked by this project)" is the only other acceptable label, with the same text and the same credits.

---

## 8. Accepted wording

Text for the field `our_status` (after the blind check): *verified (passed hostile audit and blind reconstruction) — answered in the form of the precise restatement, by a short combination of published results; the source fixes no notion of bump. For a locally finite measure σ with density s of its absolutely continuous part let Λ_Q(σ) = min{ψ(⟨σ⟩_Q), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}}, where ψ ≥ 1 is monotone on both sides of 1, Σ1/ψ(2^k) < ∞ and ∫_1^∞A(t)t^{−3}dt < ∞. If sup_Q⟨μ⟩_Q⟨ν⟩_QΛ_Q(μ)Λ_Q(ν) < ∞, then T_μ: L²(μ) → L²(ν) is bounded for every Calderón–Zygmund operator. The condition implies A_2 and is implied by the Orlicz bumps of the source. The bumps are due to Rahm–Spencer and K. Li (see also Lerner, Rahm); new as far as we can tell is the statement for T_μ with singular measures. The condition is not necessary for singular pairs, even if μ is a point mass.*

One line for lists: *How can one bump general measures? By a function of the averages (Rahm–Spencer): with ψ(σ(Q)/|Q|), Σ1/ψ(2^k) < ∞, the bumped A_2 condition implies T_μ: L²(μ) → L²(ν) for all Calderón–Zygmund operators and arbitrary measures; one functional also contains the Orlicz bumps. A short corollary of known results; the source fixes no notion of bump.*

LaTeX for the sheet (compiles with its preamble plus `\newtheorem*{theorem*}{Theorem}`).

```latex
% ---- Previous results: replace the sentence "No paper proposes an Orlicz- or entropy-type bump for singular measures." by these items
\item \emph{Bumps without densities.} Rahm and Spencer \cite[Theorem~1.2]{RS}: let $\alpha$ be decreasing on $(0,1)$ and increasing on $(1,\infty)$ with $\sum_{r\in\Z}\alpha(2^r)^{-1/2}<\infty$; if $\sup_Q\langle w\rangle_Q\langle\sigma\rangle_Q\alpha(\langle\sigma\rangle_Q)<\infty$ and the same holds with $w$ and $\sigma$ exchanged, then all sparse operators are bounded from $L^2(\sigma)$ to $L^2(w)$ (they treat all $1<p<\infty$). Lerner \cite[Theorem~4.1]{Le22} relaxed the condition on $\alpha$ and stated the result for all Calder\'on--Zygmund operators. Both papers are written for weights, but only the averages of $w$ and $\sigma$ enter. Rahm \cite{Ra} calls these conditions ``direct comparison bumps'' and says that his results ``apply to general measures, rather than to measures that are absolutely continuous and have a density''; they concern sparse operators from $L^p$ to $L^q$ with $p<q$. These conditions and the Orlicz bumps are not comparable. None of the papers treats $T_\mu$ for a singular $\mu$ or $\nu$, and none mentions the question of the source.
\item \emph{A condition between the averages and the Orlicz norms.} K.~Li \cite[Theorem~5.5, Remark~5.7]{Li}: for densities, the condition $\sup_Q\frac{\langle w\rangle_Q^2}{\|w^{1/2}\|^2_{L^A(Q)}}\frac{\langle v\rangle_Q^2}{\|v^{1/2}\|^2_{L^B(Q)}}<\infty$ with $\int_1^\infty(A(t)+B(t))t^{-3}dt<\infty$ is sufficient for all Calder\'on--Zygmund operators, and the Orlicz condition of \cite{NRTV13} implies it.
\item \emph{Entropy bumps} \cite{TV} do not help for singular measures: $\int_QM(\mathbf 1_Q\sigma)\,dx=\infty$ whenever $\sigma$ has a singular part in $Q$.

% ---- Our progress
\textbf{Answer to the precise restatement.} The source fixes no notion of bump. The condition below has the properties asked for in the restatement; the bumps in it are known (see the credits).

Cubes are half-open, $\langle\sigma\rangle_Q=\sigma(Q)/|Q|$, and $\sigma=s\,dx+\sigma_{\rm sing}$ is the Lebesgue decomposition of a locally finite measure $\sigma\ge0$. Let $\psi\colon(0,\infty)\to[1,\infty)$ be nonincreasing on $(0,1]$ and nondecreasing on $[1,\infty)$ with $\sum_{k\in\Z}1/\psi(2^k)<\infty$, for example $\psi(t)=(1+|\log t|)^{1+\varepsilon}$, let $A$ be a Young function with $\int_1^\infty A(t)t^{-3}\,dt<\infty$, and put
\[
\Lambda_Q(\sigma)=\min\Bigl\{\psi(\langle\sigma\rangle_Q),\ \langle\sigma\rangle_Q\big/\|s^{1/2}\|^2_{L^A(Q)}\Bigr\}.
\]
The second number is $+\infty$ if $s=0$ a.e.\ on $Q$; so $\Lambda_Q(\sigma)=\psi(\langle\sigma\rangle_Q)$ if $\sigma$ is singular.

\begin{theorem*}
\emph{(a)} If
\begin{equation}\label{eq:bump}
\sup_Q\,\langle\mu\rangle_Q\langle\nu\rangle_Q\,\Lambda_Q(\mu)\Lambda_Q(\nu)<\infty ,
\end{equation}
then for every Calder\'on--Zygmund operator $T$ whose kernel has a Dini modulus of continuity, the smooth truncations of $T_\mu$ are uniformly bounded from $L^2(\mu)$ to $L^2(\nu)$.

\emph{(b)} Condition \eqref{eq:bump} implies the $A_2$ condition. Let $\mu=w\,dx$, $\nu=v\,dx$, and let $\Phi_1$, $\Phi_2$ be Young functions with $\int^\infty dt/\Phi_i(t)<\infty$. If $\sup_Q\|v\|_{L^{\Phi_1}(Q)}\|w\|_{L^{\Phi_2}(Q)}<\infty$, then \eqref{eq:bump} holds for every $\psi$ and for $A=A_1+A_2$, where $A_i$ is the complementary function of $t\mapsto\Phi_i(t^2)$.

\emph{(c)} Let $\mu=\delta_0$ and $\nu=v\,dx$ with $v\in A_\infty$, and suppose that $a_k=4^{-kn}\nu([-2^k,2^k)^n)$ is, up to a constant factor, nonincreasing for $k\ge0$ and nondecreasing for $k\le0$. Then the following are equivalent: $T_\mu$ is bounded for every Calder\'on--Zygmund operator $T$; $\int|x|^{-2n}d\nu<\infty$; condition \eqref{eq:bump} holds for some $\psi$ and $A$ \textup{(}$\psi$ depends on $\nu$\textup{)}. The summability of $1/\psi(2^k)$ cannot be dropped: for $\psi(t)=1+|\log t|$ statement \emph{(a)} is false.
\end{theorem*}

\emph{Idea.} For a sparse family $S$ of dyadic cubes, $\sum_{Q\in S,\,Q\subset R}\sigma(Q)/\Lambda_Q(\sigma)\le C\sigma(R)$ for all $R$; so the forms $\sum_{Q\in S}|Q|^{-1}\int_Qf\,d\mu\int_Qg\,d\nu$ are bounded on $L^2(\mu)\times L^2(\nu)$ by the Carleson embedding theorem. The truncated operator is compared, at the scale $\delta$ of the truncation, with the same operator acting on the averages of $f\,d\mu$ and $g\,d\nu$ over cubes of side $c\delta$. These are functions, so the pointwise sparse domination theorem applies to them; the error is a sum of averages over one scale, which the $A_2$ condition controls.

\emph{Credits.} The bump $\psi(\langle\sigma\rangle_Q)$ is due to Rahm and Spencer \cite{RS} (see also \cite{Le22,Ra}). The second number in $\Lambda_Q$, the theorem for densities that uses it, and its comparison with the Orlicz norm are due to K.~Li \cite{Li}. The packing property used here is, for each of the two numbers, in \cite[\S\S3, 5]{Le22}. The averaging argument for the truncated kernels is that of Liaw and Treil \cite{LT}, to which the source refers; with their theorem the step from sparse forms to $T_\mu$ is short. Sparse domination: \cite{Le16}. We did not find the theorem for measures with a singular part in the literature.

\emph{What remains open.} The source asks for a notion, and \eqref{eq:bump} is not claimed to be the best one. It is not necessary when both measures are singular, even if one of them is a point mass: for $\mu=\delta_0$, $\nu=\sum_{k\ge1}4^{-kn}k^{-2}\delta_{2^{-k}e_1}$ all $T_\mu$ are bounded, but \eqref{eq:bump} fails for all $\psi$. It also fails for pairs for which $\langle\mu\rangle_Q\langle\nu\rangle_Q$ does not tend to $0$ at the points of the singular parts, such as the Cantor measure and point masses in the gaps in \cite[\S10]{LSU}. Conditions that are necessary and sufficient are testing conditions (see N017).

% ---- Bibliography
\bibitem{RS} R.~Rahm and S.~Spencer, \emph{Entropy bumps and another sufficient condition for the two-weight boundedness of sparse operators}, Israel J. Math.\ \textbf{223} (2018), 197--204; DOI 10.1007/s11856-017-1613-9; arXiv:1609.08214.
\bibitem{Li} K.~Li, \emph{Two weight inequalities for bilinear forms}, Collect.\ Math.\ \textbf{68} (2017), 129--144; DOI 10.1007/s13348-016-0182-2; arXiv:1511.07250.
\bibitem{Le22} A.~K. Lerner, \emph{On separated bump conditions for Calder\'on--Zygmund operators}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{150} (2022), 1197--1208; DOI 10.1090/proc/15712; arXiv:2008.05866.
\bibitem{Ra} R.~Rahm, \emph{Off-diagonal two weight bumps for fractional sparse operators}, Anal.\ Math.\ \textbf{49} (2023), 253--259; DOI 10.1007/s10476-023-0204-8; arXiv:2101.02123.
\bibitem{Le16} A.~K. Lerner, \emph{On pointwise estimates involving sparse operators}, New York J. Math.\ \textbf{22} (2016), 341--349; arXiv:1512.07247.
\bibitem{LT} C.~Liaw and S.~Treil, \emph{Regularizations of general singular integral operators}, Rev.\ Mat.\ Iberoam.\ \textbf{29} (2013), 53--74; DOI 10.4171/RMI/712; arXiv:1010.6184.
\bibitem{LSU} M.~T. Lacey, E.~T. Sawyer and I.~Uriarte-Tuero, \emph{A two weight inequality for the Hilbert transform assuming an energy hypothesis}, J. Funct.\ Anal.\ \textbf{263} (2012), 305--363; DOI 10.1016/j.jfa.2012.04.019; arXiv:1001.4043.
```

The example k^{−2} in "What remains open" is (A2)(a), with a short proof above; if it is not checked a second time, replace the sentence by "Necessity is not claimed." *Optional, after a second check:* "By the same comparison every bound for sparse operators and arbitrary measures passes to T_μ; so the separated conditions of \cite{RS} and \cite{Le22} are sufficient for arbitrary measures too, and for singular pairs they are weaker than \eqref{eq:bump}" (A1), (A2)(c).

---

## 9. Numerical checks (evidence only)

`code_audit_A/audit_checks.py`, output in `code_audit_A/audit_checks_output.txt` (one process, two minutes): (L); Lemma 3.1 and the constant 4 of Theorem 2(ii), for a log bump and for an irregular Young function; Lemma 4.2; identity (5.1) with a multiplication operator; Theorem 3(ii), (iii); lattices; Riesz products; Cantor measure with atoms in the gaps; (A2). Stress test of Theorem 1 for the Hilbert transform and atomic measures: the largest ‖H‖/D^{1/2} found is 1.5–1.7, starting from the lattice pair, with 24, 48, 96, 192 atoms: no growth. (The random search of the target stays below 0.5; the lattice is the better test.) No check contradicts the target.

## 10. Searches (21 December 2026)

Citing works through an open citation index: Rahm–Spencer (7), Lerner 2022 (6), Rahm 2023 (0), Li 2017 (21): titles read, none on T_μ with singular measures. arXiv: "direct comparison bumps" (1: Rahm), bump AND "general measures" (1, unrelated), "two-weight" AND "singular measures" (0), "sparse domination" AND "two weight" AND measures (1, unrelated). Web: "direct comparison bumps … singular measures", "how one can bump general measures", bumps for Radon measures, sparse domination and restricted boundedness (5 results each). A citation database with a daily quota was not usable. DOIs, volumes and pages above were checked in Crossref or on the arXiv pages.
