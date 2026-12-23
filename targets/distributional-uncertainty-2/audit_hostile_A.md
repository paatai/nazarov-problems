Curated by Paata Ivanisvili

# Hostile audit A — distributional-uncertainty-2 (N130, constant in the e^{Cab} form)

Tuesday 22 December 2026, 04:04–04:15 PT. Audited: `constructor_A.md`, md5 57c9ec19964a23bd9e5b9e41e5353d20; statements `blind_statements_A.md`, md5 7d7ff0116990907ebdd95c32e608fcf7. No file of the blind reconstruction was opened before the verdicts were saved (04:15 PT).

Version note. At 04:10 PT the constructor replaced `constructor_A.md` (new md5 a880d71f921c2f89fa46576bc127d8fe). I compared the two versions line by line: Sections 1–4, 7 and 8 are identical; changed are one sentence on an open question in Section 5, the literature section, and a new Section 9 (heuristic remarks on N131, no claim). The verdicts hold for both versions.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| (1) Theorem 1: limsup (1/ab) log 1/(α_f(a)+σ_f(b)) ≤ 4π² for every f ≠ 0 in L²(ℝ), and the same for τ_f(a)+β_f(b) | **VALID** |
| (2) Theorem 2: equality for generic f, also with τ_f(a)+σ_f(b) | **VALID** |
| (3) Corollary 3: with one tail condition the threshold in form (a) is exactly 4π²; in form (a) itself every admissible C is at least 4π² | **VALID** |
| (4) Corollary 4: exceptional sets inside (−Kb_k, 0), constant 4π²K | **VALID** (the hypotheses K ≥ 1 and \|Σ_k\| ≤ b_k are not used) |
| Proposed sheet text | acceptable with the two clarifications of Section 5 |
| Novelty | new as far as we can tell; short, by classical means (Section 4) |

No gap, no wrong constant. **What it is worth:** a sharp result on a modified question and a better lower bound for the constant in question (a). Question (a) for two conditions in distribution, and (b), (c), stay open; N130 stays "partial".

## 2. Line-by-line check

**Reductions (3.1).** ĝ = conj f for g = conj f̂, so α_g = β_f and σ_g = τ_f. Correct. If the limsup exceeds 4π², there are δ > 0 and a_k, b_k → ∞ with α_f(a_k)+σ_f(b_k) ≤ e^{−2M_k}, M_k = (2π²+δ)a_kb_k; the case α_f + σ_f = 0 is included.

**The analytic function (3.2, 3.3).** H_k has frequencies ξ ≥ 0, so it is in H²(ℂ₊) for Im z > 0 with the convention e^{2πizξ}; |H_k| = |h_k| on ℝ. H_k(x+i/b) = e^{2πibx} e^{−2π} (f̂ w_k)^∨(x) with 0 ≤ w_k ≤ e^{2π}, w_k → 1; dominated convergence is used in L² of the frequency side. Correct. In (3.2) the convolution kernel is an approximate identity because y_k = 1/b_k → 0; this needs b_k → ∞, not only a_kb_k → ∞. The passage to a subsequence is harmless in a proof by contradiction, and x_0 is chosen after it.

**Harmonic measure (3.4).** The only property of E_k that enters is |E_k| ≤ a_k. For x_0 < 0 and for x_0 > 0 the part of ℝ₋ at distance ≥ a_k + |x_0| from x_0 lies outside the best E, and ∫_A^∞ P_y = (1/π) arctan(y/A). So ω_k ≥ (1+o(1))/(πa_kb_k) for every measurable E_k; scattered sets make ω_k larger. This is the attack point "exceptional sets that are not intervals": there is no loss and no gap.

**Jensen (3.5).** On G_k: ∫ log|H_k| P ≤ (ω_k/2) log(9ε_k²b_k/(πω_k)). On ℝ∖G_k: ≤ (u_k/2) log(X_k/u_k). The first error term is O(ω_k log(a_kb_k²)), which is o(ω_kM_k) because a_k, b_k → ∞ separately (log a_k = o(a_kb_k), log b_k = o(a_kb_k)). The right side of (3.4) is bounded before anything is known about ω_k; so ω_k → 0, and then it tends to 2π, because the terms log|f(x_0)| cancel. Hence M_k ≤ (2π+o(1))/ω_k ≤ (2π²+o(1))a_kb_k. Correct. The height does not matter: at height s/b the loss is e^{−2πs} and ω ≈ s/(πab), so the bound is the same for every s > 0. This explains why the constant is sharp.

**The multiplier (4.1).** With arg(ζ+b) ∈ [−π,0] in the closed lower half-plane, log|O_1| = (L/π) arg(ζ+b), so |O_1| = 1 on (−b,∞) and e^{−L} on (−∞,−b); O_1 is bounded and analytic in ℂ₋. The phase of O on (−b,∞) is 2πaξ − 2πab log(1+ξ/b) = πaξ²/b + O(aξ³/b²). (iii): f̂ of a function supported in [0,∞) is in H²(ℂ₋); the shift is by −a, to the left. Signs correct; checked with an explicit function by contour integrals (`code_audit_A/multiplier_exact.py`).

**Density and Baire category (4.2, 4.3).** Both conditions hold at the same pair (a′, b), a′ = A + a: τ_f(a′) = 0 and σ_f(b) = e^{−4π²ab}σ_{F_1}(b). The order is: F_1, then R, then a, then b. With a fixed and b → ∞ the distance to F_1 tends to 0, and the exponent C(A+a)b − 4π²ab tends to −∞ for a large. U_{C,N} is a union of open sets, because f ↦ τ_f(a)^{1/2}, σ_f(b)^{1/2} are 1-Lipschitz; L²(ℝ) is complete. The countable intersection over C_j ↑ 4π² and N is a dense G_δ, and f in it satisfies liminf_{a,b→∞} e^{Cab}(τ_f(a)+σ_f(b)) = 0 for every C < 4π². Correct.

**Corollaries.** With the optimal majorant Φ = (f 1_{ℝ₋})*, ∫_a^∞Φ² = α_f(a), so question (a) is the statement liminf e^{Cab}(α_f(a)+β_f(b)) > 0. Since α_f ≤ τ_f and β_f ≤ σ_f, generic f violate it for C < 4π². Corollary 4 is Theorem 1 with (a_k, Kb_k).

**Remarks in Section 5 of the file.** Correct: rate 2π for the Gaussian; no uniform inequality (e^{2πiNx}g); (a) with C gives (b) with K(p) = C/2, so 4π² gives 2π², which is weaker than the constant b_2(p) ≤ π of the earlier theorem; that theorem has a hypothesis at all scales, Theorem 1 only at a sequence of scales. There is no contradiction with the two-sided exponent (at most 10.6 for sets of finite measure): the one-sided statement is asymptotic for a fixed f.

**Not claimed and not proved:** C = 4π² itself. For the example of 4.2 one gets e^{4π²a′b}(τ_f(a′)+σ_f(b)) = e^{4π²Ab}σ_{F_1}(b), which is large, because σ_{F_1}(b) = e^{−o(b)} along no faster sequence (log-integrability). So the borderline case is really undecided.

## 3. The attack points of the task

1. *Normalisation.* The source defines f̂(λ) = ∫f(x)e^{−2πiλx}dx; Morgan's one-sided constant b_2(2) = π there belongs to e^{−πx²}. With this normalisation the value is 4π² (for f̃(ω) = ∫f e^{−iωx}dx and b measured in ω it would be 2π).
2. *Limits.* limsup and liminf are over a → ∞ and b → ∞ jointly and independently, in Theorem 1, in Theorem 2 and in form (a) of the sheet (source: \varliminf_{a,b\to+\infty} in Corollary 2.3 and Theorem 2.4). Consistent.
3. *Baire category.* See Section 2. The two conditions are met at the same place.
4. *Exceptional sets.* See Section 2, (3.4).
5. *Source, word by word* (English draft of the 1993 paper, Section 2.3, and the introduction to its Chapter 2). The source asks "What happens if the condition of fast distribution decrease is one-sided … ? … If the condition of fast decrease is one-sided for both f and f̂, we know much less". Its definition of "majorizes in distribution" is the one used here. Form (a) is the formulation of the sheet, modelled on Corollary 2.3 and Theorem 2.4 of the source. The claims do not answer the question of the source for two conditions in distribution, and the text says so.
6. *N131.* Not concerned: N131 is about the constant in the inequality for all f and two sets of finite measure; Theorem 1 is an asymptotic statement for one fixed f, and Theorem 2 gives nothing for two-sided conditions. **But N134 is concerned**, see Section 6.
7. *Numerics.* For f = (F̂O)^∨ with F(x) = x²e^{−x}1_{x>0} the quantity ω·M of (3.5) is 4.52, 5.25, 5.72, 5.99 for (a,b) = (5,20), (10,40), (20,60), (40,120), against the right side 6.285, 6.283, 6.283, 6.283 (2π = 6.283): the inequality holds and becomes sharp (`code_audit_A/finite_scale_jensen.py`).

## 4. Literature

Searched: seven web searches (one-sided uncertainty principle with L² tails; sequences of scales; generic functions; half-lines; exponential type and half-lines; Havin–Jöricke; recent work of Malman), full texts of the works found.
- B. Malman, *Spectral clumping for functions and distributions decreasing rapidly on a half-line* (arXiv:2310.20188; to appear in Amer. J. Math.) and *A critical majorant for the Khinchin–Ostrowski property* (arXiv:2506.06911): one-sided decay of f gives local log-integrability of f̂. No condition on f̂, all scales.
- V. Havin's survey and the book of Havin and Jöricke; Levinson–Cartwright, Beurling, Volberg, Borichev–Volberg: one-sided decay with a divergent logarithmic integral, all scales.
- A. Kulikov, F. Nazarov, M. Sodin (arXiv:2306.14013): quote only the qualitative one-sided theorem for sets of finite measure.
- Lecture notes on the uncertainty principle, arXiv:2604.24900 (April 2026): one-sided decay of Fourier coefficients (Section 5.4), nothing on two half-lines.
- Hardy- and Morgan-type papers of 2025–2026 (arXiv:2502.02255, 2605.03679, 2611.26041): two-sided or pointwise.
The citation index was not available today (quota); the citations of the source were checked in the openness check of 6 December 2026. No statement of the form of Theorems 1 and 2 was found. The tools (Jensen's inequality in a half-plane, outer functions, Baire category) are classical, and an expert would find Theorem 1 quickly; it should be described as short.

## 5. Text

Accepted wording for the sheet, with two clarifications (normalisation and "independently"; f ≢ 0 in the generic statement):

> Let f̂(ξ) = ∫f(x)e^{−2πixξ}dx, α_f(a) = inf{∫_{ℝ₋∖E}|f|² : E ⊂ ℝ₋, |E| ≤ a}, σ_f(b) = ∫_{−∞}^{−b}|f̂|². For every f ∈ L²(ℝ), f ≢ 0, limsup (1/(ab)) log(1/(α_f(a)+σ_f(b))) ≤ 4π² as a, b → ∞ independently, and equality holds for all f ≢ 0 in a residual subset of L²(ℝ), even with ∫_{−∞}^{−a}|f|² in place of α_f(a). So form (a), with one of the two conditions replaced by a tail condition, holds for every C > 4π² and fails for every C < 4π². In form (a) itself every admissible constant is at least 4π² (before: larger than 2π, from the Gaussian). New as far as we can tell.

Small corrections in `constructor_A.md` (none affects a proof): R denotes the real line, a radius (4.1, 4.2) and the residual set (Theorem 2, 4.3); in Corollary 4 the hypotheses K ≥ 1 and |Σ_k| ≤ b_k can be dropped; Section 6 should list the works above instead of "search incomplete".

Outdated by this result: item (iii) of the sheet N130 ("every admissible constant exceeds 2π"; still true, now weaker) and the same remark in `paper/one-sided-morgan-distribution/main.tex`, line 155 (with Proposition 3.1 (i), also still true).

## 6. Addition of the auditor: the same argument for N134 (semi-one-sided problem). Needs a second check

For f ∈ L²(ℝ) let A_f(a) = inf{∫_{ℝ∖E}|f|² : |E| ≤ a} (exceptional sets on the whole line) and σ_f(b) as before.

**Theorem.** (i) For every f ≠ 0, limsup_{a,b→∞} (1/(ab)) log(1/(A_f(a)+σ_f(b))) ≤ π². (ii) For generic f there is equality.

Consequences. In item (1) of the sheet N134 (Theorem A of `paper/semi-one-sided`, constant 48 log 2 ≈ 33.3, in the paper also 32) the best constant is exactly π² ≈ 9.87. The paper lists this as an open question ("Determine the best constant in Theorem A …; they lie in [π, 32]"). In the problem N134 itself every admissible constant is at least π² (before: larger than π, from the Gaussian).

*Proof of (i).* The proof of Theorem 1 with G_k = ℝ∖E_k. Only the harmonic measure changes: the integral of P_{y_k}(x_0 − t) over ℝ∖E_k is smallest for the interval E of length a_k centred at x_0, so ω_k ≥ (2/π) arctan(2y_k/a_k) = (1+o(1))·4/(πa_kb_k), y_k = 1/b_k. As before ω_kM_k ≤ 2π + o(1), hence 2M_k ≤ (π²+o(1))a_kb_k.

*Proof of (ii).* As in 4.3 it is enough to show for 0 ≤ C < π² that the set of all f with e^{Cab}(A_f(a)+σ_f(b)) < 1/N for some a, b ≥ N is dense; it is open, because f ↦ A_f(a)^{1/2} is 1-Lipschitz. Let F ∈ L²(ℝ), F̂ supported in (−B,B); such F are dense. Let b′ ≥ N with (π²−C)b′ ≥ CB + 1, b = b′ + B, and a → ∞. Put h = a/2, M = π²ab′/2 and
H(z) = exp(−M + (M/(πi)) Log((z−h)/(z+h))), Im z > 0, with 0 < Im Log < π.
H is bounded by 1 and analytic in ℂ₊; |H| = 1 on (−h,h) and |H| = e^{−M} on the rest of ℝ. Let f(x) = F(x)H(x)e^{−2πib′x}. Since F(x)e^{2πiBx} is in H²(ℂ₊), so is F(x)H(x)e^{2πiBx}, and f̂ = 0 on (−∞, −b). So σ_f(b) = 0. Moreover A_f(a) ≤ ∫_{|x|>h}|F|²e^{−2M} ≤ e^{−π²ab′}‖F‖², and e^{Cab}(A_f(a)+σ_f(b)) ≤ e^{−a((π²−C)b′−CB)}‖F‖² ≤ e^{−a}‖F‖² → 0. On (−h,h) the phase of H is (M/π) log((h+x)/(h−x)) = 2πb′x + O(b′|x|³/a²). So H(x)e^{−2πib′x} → 1 uniformly on compact sets as a → ∞ with b′ fixed, |H| ≤ 1, and f → F in L². ∎

Numerical check: `code_audit_A/semi_one_sided_example.py` (F(x) = (sin πx/(πx))²; f̂ vanishes to 10^{−16} on (−∞,−b), ‖f−F‖ is small, the mass outside (−a/2,a/2) is below e^{−π²ab′}).

**Remark (time set an interval, arbitrary exceptional sets in frequency; Theorem F of that paper with q = 1, constant in [π, 512/π²]).** The lower bound is now π², and the same method gives the upper bound 2π²: let ∫_{ℝ∖E_k}|f|² + ∫_{ℝ₋∖Σ_k}|f̂|² ≤ e^{−2M_k} with intervals E_k of length a_k and |Σ_k| ≤ b_k. If the centre of E_k is ≥ 0 (for infinitely many k), multiply the entire function (f1_{E_k})^ by e^{2πil_kξ}, l_k the left end point; this is in H²(ℂ₋), and at height 1/a_k below a point ξ_0 with f̂(ξ_0) ≠ 0 its modulus is at least e^{−π}(|f̂(ξ_0)|+o(1)), because l_k ≥ −a_k/2. The harmonic measure of ℝ₋∖Σ_k is at least (1+o(1))/(πa_kb_k). So M_k ≤ (π²+o(1))a_kb_k. If the centre is < 0, use the right end point and ℂ₊. So this constant lies in [π², 2π²].

## 7. Files

`code_audit_A/`: `multiplier_exact.py`, `finite_scale_jensen.py`, `semi_one_sided_example.py`, `results.log`.

## 8. Comparison with the blind reconstruction (opened at 04:16 PT, after the verdicts were saved)

`blind_reconstruction_A.md` (level 1, md5 005260eec1d61c280cb44bf6cc033940) finds S1–S4 VALID with complete proofs and asks for no correction. It agrees with this audit in the remark that |Σ_k| ≤ b_k and K ≥ 1 are not used.
- Upper bound: the same idea (Jensen in the upper half-plane against the harmonic measure of ℝ₋∖E), but at all heights and with a contour integral at the end, so that no almost-everywhere choice of x_0 is needed.
- Sharpness: a different proof. The Mellin transform diagonalizes the projections onto ℝ₊ in x and in ξ; the component of Mellin frequency λ has the share 1/(1+e^{2πλ}) of its energy on negative frequencies, and a function near the phase point (a,b) has λ ≈ 2πab. This explains the constant 4π² = 2π·2π.
- One statement more, which I checked line by line: the approximants exist for all a, b ≥ B, not only for b large in terms of a. So for prescribed a_k, b_k → ∞ the limsup along (a_k,b_k) is 4π² for generic f. The points that matter: (1−δ)/(1−δ/2) ≤ 1−δ/2; |φ''|/φ'² ≤ C(δ)/(am); ∫(2πb+|λ|/a)^{−2}dλ = a/(πb), which cancels the factor 1/a from |G|² ≤ C/a. **VALID**; it is on the sheet.

Final version: 04:22 PT.
