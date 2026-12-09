# Hostile audit of constructor C (third pass): N138, Nazarov's L¹ inequality at Δ = 1

Audited: `constructor_C.md` (committed as "constructor C (third pass; unaudited)", 2026-12-09 14:57 UTC) and `code_C/`.
Reference: the final paper `paper/mps-inequality/main.tex`, version 2 (revision 1), together with its shipped `main.pdf`.
Also read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md` (all rounds), `blind_statements_C.md`, and Nazarov's English draft (`data/pdf/arch_smith.tex`, git-ignored).
Scratch code and outputs are in `code_hostile_C/` (list at the end). No git writes were made; computations ran on at most 2 cores at nice 10.

Notation follows `constructor_C.md`: I = [−½, ½], ‖x‖ = dist(x, Z), R = rank, W(a) = Σ|a_λ|/R(λ), κ_M = 2 + √2, E_η = 1/(1 − e^{−η}), L = log(1/ε).

## Verdicts

| Item | Verdict |
|---|---|
| 1. Theorem G (slowly twisted sets) | **VALID WITH FIXES** (F1, F2, F3, F9). The proof and every constant are correct; the fixes concern cross-references and the wording of remarks. |
| 2. Theorem H and Corollary I | **VALID WITH FIXES** (F1 only). |
| 3. Lemma M | **VALID**: the statement is exact. The interpretation (§6.3) is correctly labelled heuristic; fixes F4, F5 apply to that commentary. |
| 4. §5, Propositions 5.1–5.3 | **VALID** (optional clarification F6). |
| 5. Numerics (§2, §6.4) | **VALID WITH FIXES** (F7, F8, F10). Reproduced and labelled [numerical] throughout; no counterexample. |
| 6. Novelty | Theorem G, Theorem H and Corollary I: **NEW AS FAR AS WE CAN TELL**. The claim "no earlier result covers this class" is accurate. Lemma M and §5 are elementary (classical ingredients). |

**Fatal issues: none. Serious issues: none.** Minor issues F1–F10 follow.

## Issues, ranked

### Fatal
None found.

### Serious
None found.

### Minor (each fully specified)

**F1 (cross-references; this affects the [proved] tags, which rely on "cited by its number there").** Every number cited from the paper is wrong for the final paper. In version 2 (numbering read from a compilation of `main.tex` and from the shipped `main.pdf`) the lemmas are:
- absorption by Ingham's inequality: Lemma 6.1;
- Bessel bound: Lemma 6.2;
- contour identity ("Lemma R"): Lemma 6.3;
- MPS pieces: Lemma 6.4;
- cutoffs: Lemma 6.5;
- J bound: Lemma 6.6;
- dual of a lattice run: Proposition 6.7;
- refinements: Remark 6.8;
- Hardy-space notation: §6.1;
- dyadic twists: Question 8.2 (uniformity in the number of runs is Question 8.1).

`constructor_C.md` writes Lemma 2.1–2.6, Proposition 2.7, Remark 2.11, "§2.1 of the paper" and Question 7.2. The paper's v2 commit predates `constructor_C.md`, so these numbers were never right. *Fix:* replace globally 2.1→6.1, 2.2→6.2, 2.3→6.3, 2.4→6.4, 2.5→6.5, 2.6→6.6, Proposition 2.7→6.7, Remark 2.11→6.8, "§2.1 of the paper"→"§6.1 of the paper", Question 7.2→8.2. The affected lines are 7, 16, 49, 107, 217, 230, 256, 261–271, 283, 390–400, 416, 545, 563, 567, 568 and 582. The *contents* of the cited statements are exactly what is used: I checked them against `main.tex` lines 381–520 (see §1(f) below), so nothing mathematical changes.

**F2 (false statement about equidistribution; commentary only).** Two passages are false for equidistribution in the usual (natural-density) sense:
- §0 item 3: "Twists that drift slowly, even ones that equidistribute mod 1, are harmless";
- §4 Remark (ii): "twists can equidistribute at logarithmic speed (λ_j = j + κ log j)".

Under (H_κ), every pair i < k in [N/2, N] has ‖λ_k − λ_i‖ ≤ κ log 2. So at least half of the fractional parts {λ_j}, j ≤ N, lie in one arc of length κ log 2. Hence for κ log 2 < ½, which includes every κ for which Theorem G closes (κ < 0.0106), no sequence satisfying (H_κ) is equidistributed mod 1. The example κ log j is only dense and logarithmically equidistributed. No proof uses these sentences. *Fix:*
- §0: "...even ones whose fractional parts are dense and logarithmically equidistributed mod 1 (e.g. κ log j); (H_κ) with κ log 2 < ½ excludes equidistribution in natural density."
- Remark (ii): "Equidistribution of the twists mod 1 is not necessary for a counterexample, and dense, logarithmically equidistributed twists (λ_j = j + κ log j) are harmless by Theorem G."

**F3 (§3 Remark (vi), second bullet).** "The set is not Δ-separated for any Δ > 1" is false for each finite N: λ_j = j + κ log j is (1 + κ log(N/(N−1)))-separated. *Fix:* "it is not Δ-separated for any Δ > 1 independent of N (its minimal gap is 1 + O(κ/N)), so Nazarov's theorem and the bound C(1+δ) ≥ cδ^{15/2} of [JS] give only constants that tend to 0 as N → ∞."

**F4 (§6.3, second bullet; heuristic section).** "...which shifts the minimum of F(γ) + F(τ−γ) to γ = τ/2 and raises it" is false for τ > τ_c ≈ 0.43. F is increasing but not convex: F'' changes sign at x ≈ 0.215. So once τ/2 > 0.215, the point γ = τ/2 is a local *maximum* of γ ↦ F(γ) + F(τ−γ). Examples from `lemmaM_small_facts.txt`:
- τ = 1: the minimum is 3.436 at γ ≈ −0.37, while the value at τ/2 is 3.624;
- τ = π: the minimum is 5.145 at γ ≈ 3.79, while the value at τ/2 is 6.283.

Lemma M(iv) (the bound ≥ 2) is unaffected. For τ < 0 the minimum *is* at γ = τ/2 (numerically at τ = −0.2, −1, −π, −2π). So the forbidden-sign model value F(πκ)/π stands: 0.00719 at κ = −½ and 7.3·10⁻⁵ at κ = −1. *Fix:* "...makes the function symmetric about γ = τ/2 and raises its minimum to at least 2 (Lemma M(iv)); for τ ≲ 0.43 the minimum is at γ = τ/2."

**F5 (§0 item 4, third bullet).** "1-separation is exactly the condition τ ≥ 0" holds only inside the model class λ_j = j + κ log j, where the gaps are 1 + κ log(1 + 1/j). *Fix:* "For the model sets λ_j = j + κ log j, 1-separation is exactly κ ≥ 0, i.e. τ ≥ 0."

**F6 (optional; the sentence after Proposition 5.3).** In "With 1/R ≤ 2/(L(k+1)) for k ≥ 1, ... ρ ≥ 1/(2g‖V⁺‖/(L·C_Z) + 2H_L)", L is the number of nodes per period (Proposition 5.3's L). The example two sentences earlier uses L for the run length (2L nodes per period, g = 2L+1). Both readings give a correct inequality, since the rank of r_i + gk is ≥ kL + 1 ≥ L(k+1)/2. *Fix:* rename the run length in the example, e.g. "alternating runs of length s (g = 2s+1, L = 2s nodes)".

**F7 (§2.4(j), line 228 and §7: the fixed dyadic twist ½).** An independent optimizer finds lower values at m = 8, 9, 10 (`fft_opt.py`, exact FFT evaluation for Λ ⊂ ½Z, 8–9 starts plus continuation from m − 1). The independent ratios are 0.9418, 0.9547, 0.9642 at m = 8, 9, 10, against the claimed 0.9423, 0.9558, 0.9686. At m = 5–7 the two agree: 0.8903, 0.9106, 0.9234 against 0.8903, 0.9106, 0.9235. Every reported value is an upper bound for inf_a ρ, so the claimed values for m ≥ 8 were not fully converged. The monotone increase is confirmed. *Fix:* replace "0.890 → 0.969" and "to 0.969 (m = 10, ...)" by "0.890 → ≤ 0.964", and enter 0.9418, 0.9547, 0.9642 in the table row "β = ½, rerun".

**F8 (§0 item 1).** "The joint optimum ... is the uniform dilation by G, to within 0.05%" contradicts §2.2(a), which says "ratio to the dilation's own optimum 0.999–0.9999", i.e. within 0.1%. Independent check (`free_check.txt`): the uniform dilation by 1.5 gives 0.7028 (N = 64) and 0.6965 (N = 128), against the joint optimum 0.7022 and 0.6960. That is a difference of 0.07–0.09%. *Fix:* "to within 0.1%".

**F9 (§3, constants).** For (κ, η, ε) = (10⁻³, 0.0148, 0.0119) the text says "ρ_0 = 0.5920"; the exact value is 0.591947 (to 4 decimals 0.5919). This is harmless upward rounding. *Fix:* "ρ_0 = 0.59195…". All other stated constants are correct (§1(e)).

**F10 (code, cosmetic).** For κ = −1, `code_C/mellin_C.py` produces NaN starts, because λ_1 = 1 − log 11 < 0 enters log λ (the "nan" entries in `log_mellin.txt`). These starts are discarded, they concern only the forbidden (not 1-separated) sets, and no reported number is affected. *Fix:* skip λ ≤ 0, or shift the index.

---

## 1. Theorem G: line-by-line check

**(a) Hypothesis and sufficient conditions.**
- (H_κ) ⟺ the fractional parts are κ-Lipschitz in log-rank. The telescoping bound ‖λ_k − λ_i‖ ≤ Σ_l‖λ_{l+1} − λ_l‖ ≤ κ Σ_{l=i}^{k−1} log(1 + 1/l) = κ log(k/i) is correct.
- 1/(l+1) ≤ log(1 + 1/l) holds since log(1+x) ≥ x/(1+x).
- 1/l ≤ 2 log(1 + 1/l) holds since log(1+x) ≥ x − x²/2 ≥ x/2 on [0, 1].
- Both examples satisfy (H_κ): for log log(j+2), the derivative 1/((j+2) log(j+2)) ≤ 1/j.

**(b) Construction.**
- f_j = Σ_{Λ_j}(u_λ/R)e_{−λ} is regarded on T ≅ I.
- h_j = |f_j|^♮ satisfies Re h_j = |f_j| ≥ 0 on T. Hence g_j = exp(−ηΣ_{r>j}h_r) ∈ H^∞ with |g_j| ≤ 1 in 𝔻 (Poisson extension of a non-positive real part).
- φ_j = v_{δ_j} ∈ H^∞ with |φ_j| ≤ 1.
- The boundary function of g_jφ_j on I is the function to which Lemma 6.3 is applied.
- Everything is well defined for non-integer frequencies.

**(c) Step 1.**
1. ‖f_j‖_∞ ≤ 2^j·2^{−j} = 1.
2. ‖f_j‖_2² ≤ 2Σ_{Λ_j}R^{−2} ≤ 2·2^j·2^{−2j}. This is the dual form of Lemma 6.2 (∫_I|Σc_k e_{μ_k}|² ≤ 2Σ|c_k|²), applied to the 1-separated set −Λ_j.
3. As in Lemma 6.4(i).
4. Since |e^{−z} − 1| ≤ |z| for Re z ≥ 0 and ‖ψ^♮‖_2 ≤ √2‖ψ‖_2, we get ‖g_j − 1‖_2 ≤ η√2·√2 Σ_{r>j}2^{−r/2} = 2η(√2+1)2^{−j/2} = √2κ_Mη 2^{−j/2}. Exact.
5. ‖v_δ − 1‖_2² = δ/(2+δ) ≤ δ/2, so ‖φ_j − 1‖_2 ≤ (ε/√2)2^{−j/2}, and β = √2κ_Mη + ε/√2.
6. |T| ≤ Σ_j|f_j|e^{−ηS_{j+1}} ≤ E_η, using a ≤ (1 − e^{−ηa})/(1 − e^{−η}) on [0, 1] and telescoping. This uses only ‖f_j‖_∞ ≤ 1, |g_j| = e^{−ηS_{j+1}} on T and |φ_j| ≤ 1.

**(d) Steps 2–4.**
- *Case j ≥ J.* Cauchy–Schwarz gives √2β2^{−j}; summing over j ≥ J gives 2√2β2^{−J} < 4√2β/y, because 2^{−J} < 2/y. And 4√2β = 8κ_Mη + 4ε.
- *Case j < J.* Every μ ∈ Λ_j has rank x < 2^J ≤ y, so μ < λ and λ − μ ≥ y − x ≥ 1. Lemma 6.3 applies with s = λ − μ > 0 and V = g_jφ_j ∈ H^∞. Using |V(−r)| ≤ (1−r)/(1−r+δ_j):
  - ∫_0^1 r^{s−1}(1−r)/(1−r+δ)dr ≤ min{1/s, 1/(δs(s+1))};
  - δ_j = ε²2^{−j} ≥ ε²/x.
- *Step 3.* Every range was re-derived independently:
  - (1) x ∈ [y/2, y): at most ⌊y/2⌋ integers, each term ≤ 4κ/y, total ≤ 2κ.
  - (2) y < x ≤ 2y gives ≤ κ log 2. For x > 2y: log(u/y)/u² decreases for u ≥ √e·y < 2y, and 2∫_2^∞ log v/v² dv = 1 + log 2, giving κ(1 + log 2).
  - (3a) With a = max(1, ⌈ε²y⌉), log(y/a) ≤ 2L in both cases, and the sum is ≤ 2κ(log(y/a)/a + log²(y/a)/2) ≤ κ(4L + 4L²).
  - (3b) n ≤ ε²y and Σ_{x≤n}log(y/x) ≤ n(log(y/n) + 1), which increases in n for n ≤ y. With ε² ≤ e^{−1} the total is ≤ 4κ(2L + 1).
  - The total 7 + 2 log 2 + 12L + 4L² is correct. The ranges cover all μ ≠ λ, and the two cases of K are used consistently (x ≥ 2^J ⟺ the piece j ≥ J).
- *Step 4.* Re∫fT ≥ (1 − ρ_0)W and |∫fT| ≤ E_η∫|f|. Correct.
- Hypotheses used: 1-separation (Bessel, and |λ − μ| ≥ |x − y|), (H_κ) through |sin π(λ−μ)| ≤ π‖λ−μ‖ ≤ πκ|log(y/x)|, η ≤ 1, and ε ≤ e^{−1/2}. No Ingham inequality and no absorption, as claimed.

**(e) Constants (interval arithmetic, mpmath `iv`, `constants_iv.txt`).**

| case | ρ_0 | E_η | 1/c_G | claim |
|---|---|---|---|---|
| κ = 10⁻³, η = 0.0148, ε = 0.0119 | 0.591947 | 68.0688 | 166.8134 | ≤ 166.9 ✓ |
| κ = 5·10⁻³, η = 0.0073, ε = 0.0458 | 0.799686 | 137.4869 | 686.3560 | ≤ 687 ✓ |
| κ = 0, ε → 0, η* = 0.018222 | 8κ_Mη* | – | 110.2556 | 1/110.3 ✓ |

- The proof closes (inf over η, ε of ρ_0 < 1) exactly for κ < 0.010599, matching "κ ≲ 0.0106" (`kappa_max.txt`).
- For κ = 0 the constant is weaker than the paper's integer constant, which is consistent: the twisted proof uses Bessel instead of orthogonality, and that costs a factor √2 in β.

**(f) Reused lemmas and their exact hypotheses** (numbering of the final paper; see F1).

| Lemma | Hypotheses in the paper | Use in G/H | Satisfied |
|---|---|---|---|
| 6.1 absorption | Γ ⊂ Λ, T ∈ L^∞, w > 0, 0 ≤ ρ_0 < 1, L ≥ 0 | H only | ✓ |
| 6.2 Bessel | μ_k real with gaps ≥ 1, F ∈ L²(I) | ‖f_j‖_2; downward leakage of D | ✓ (−Λ_j and Σ are 1-separated) |
| 6.3 contour identity | V ∈ H^∞, s > 0 | lower pieces; upward leakage | ✓ (s = λ − μ ≥ 1) |
| 6.4 MPS pieces | its proofs of (i)–(iii) use only the stated facts | g_j, |T| ≤ E_η | ✓ (does not need Γ ⊂ Z) |
| 6.5 cutoffs | δ > 0 | φ_j | ✓ |
| 6.6 J bound | K ≥ 0, δ > 0 | upward leakage | ✓ |
| 6.7(c),(d) | Γ ⊂ Z in the statement | H(c),(d), proofs re-run | ✓: the proofs use only the gaps μ − γ_i ≥ m − i + 1 and γ_i − σ_k ≥ i + k − 1, which hold for consecutive elements of a 1-separated Λ |

**(g) Independent test of the construction (`dual_indep.py` → `dual_indep.txt`, `dual_indep_summary.txt`).**

Setup: independently written code, N = 256, 2^19 grid points on I, analytic completions by FFT.

Sets:
- j − 1 + κ log j;
- n_j + κ log j with random integer gaps 1–3;
- 2(j−1) − κ log j (a decreasing but admissible twist).

Phases: random, alternating, all ones, and adversarial (signs aligned with the off-diagonal kernel at rank 181). κ ∈ {10⁻³, 10⁻², 5·10⁻²}; 57 cases. The error y(∫e_λT) − u_λ was split into:
- A, the Cauchy–Schwarz part (bound 4√2β);
- B, the exact off-diagonal s(λ−μ) part;
- C, the lower pieces (by quadrature).

Results, as maximum ratio to the proved bound:

| quantity | max ratio |
|---|---|
| ‖f_j‖_2 | 0.707 |
| ‖g_j − 1‖_2 | 0.363 |
| ‖φ_j − 1‖_2 | 1.000 (an identity) |
| ‖g_jφ_j − 1‖_2 | 0.651 |
| \|A\| | 0.098 |
| \|B\| + \|C\| (against κ(7 + 2log2 + 12L + 4L²)) | 0.175 |
| total error (against ρ_0) | 0.111 |

- The decomposition residual is ≤ 5·10⁻⁹.
- At the actual Theorem G parameters (10⁻³, 0.0148, 0.0119) the largest total relative error is 0.031, against ρ_0 = 0.592.
- The contour identity, checked separately for one lower-piece pairing (s = 251.04), gives −6.98997·10⁻⁵ by quadrature and −6.99013·10⁻⁵ by the identity.
- The values agree with the constructor's own check (`dualG_check.txt`): for example, the maximum relative error at κ = 0.05 with alternating phases is 0.4527 here against their 0.453.

**(h) Remarks (i)–(vi).**
- (i) Correct.
- (ii) Correct. Without the cutoffs, range (3) gives Σ_{x<y/2}2κ log(y/x)/x ≍ κ log² y.
- (iii)–(v) are labelled heuristic or numerical and are consistent with (g).
- (vi): see F3. The other bullets of (vi) are correct: the paper's three easy cases (Remark 1.3) do not apply.

**(i) Comparison with Nazarov's argument (method question).** Nazarov's proof (draft lines 100–276) controls the lower dyadic pieces through Σ_l|φ̂(λ_j − λ_{j0} − l/Δ)|. That requires a smooth window supported strictly inside the interval, i.e. Δ > 1. With the window 1_I, his diagonal-dominance sum on twisted sets is itself of order κ log² y, by the same computation as range (3) without cutoffs. So Theorem G is not obtainable by rerunning Nazarov's scheme at Δ = 1. Its route is the paper's (contour identity plus endpoint cutoffs), applied to one global dual. The new observation is that the lower-piece pairings, which vanish on lattice sets, carry the small factor sin π(λ−μ) = O(κ log(y/x)).

## 2. Theorem H and Corollary I

- (a) is as in Step 1.
- (b) Steps 2–3 restricted to μ ∈ Γ. All Step 3 sums are sums of non-negative terms over sets of distinct ranks, so restricting to a subset only decreases them, and (H_κ) is used only for pairs in Γ. Correct.
- (c) Re-run of the proof of Proposition 6.7(c) with γ_i in place of n_i:
  - the numbers μ − γ_i are 1-separated and ≥ γ_m − γ_i + 1 ≥ m − i + 1;
  - δ_{j(i)} ≥ ε²/(ℓ+i);
  - Lemma 6.6, the split i ≤ (m+1)/2, and "replace x by i".
  
  Nothing uses integrality, so L_up is unchanged. The refinement by |sin πθ| is (correctly) not claimed.
- (d) The T_0 bound (1/π)(1 + π²/6) = 0.841909 < 0.8420 uses only γ_i − σ_k ≥ i + k − 1. For D: ‖D‖_2 ≤ κ_Mβ2^{−j_0/2} with the twisted β, and (2ℓ)^{1/2}κ_Mβ2^{−j_0/2} < 2κ_Mβ because ℓ < 2^{j_0+1}. Correct.
- Absorption (Lemma 6.1) gives C_H = (E_η + 2L_up + 2L′_down)/(1 − ρ_0).

Constants (interval arithmetic):

| κ, η, ε | ρ_0 | E_η | L_up | L′_down | C_H | claim |
|---|---|---|---|---|---|---|
| 10⁻³, 0.0079, 0.0845 | 0.616240 | 127.0829 | 46.93897 | 1.510470 | 583.6509 | ≤ 583.7 ✓ |
| 5·10⁻³, 0.0051, 0.0782 | 0.776836 | 196.5789 | 54.46055 | 1.387733 | 1381.3857 | ≤ 1381.4 ✓ |

The inherited inequalities also check: 0.56 + 2(log 1.5 + ½ log 3) = 2.469543 ≤ 2.47, and E_1(½) = 0.559774 ≤ 0.56.

Corollary I:
- The b κ-fast gaps cut Λ into b + 1 segments.
- Inside a segment, the telescoping sum gives the hypothesis of Theorem H.
- Summing gives W ≤ (b+1)C_H∫|f|, hence b + 1 ≥ 1/(C_Hρ), i.e. at least 1/(583.7ρ) − 1 fast gaps for κ = 10⁻³. For b = 0, Theorem G applies.
- Since a κ-fast gap is non-integer, Corollary I implies Corollary E up to the constant.

Numerical test (`dual_indep.txt`, segment ℓ = 64, m = 192, Λ_− ⊂ ½ + Z, κ ∈ {10⁻³, 10⁻²}, η and ε as in the table and (0.03, 0.25)):
- the relative error is ≤ 0.075;
- the upward leakage onto ½ + Z (4096 points) plus 300 random points above is ≤ 1.40 + 0.285, against L_up = 46.94 (or 6.76);
- the downward leakage is ≤ 0.464, against L′_down = 1.51 (or 3.04), with a T_0 part ≤ 0.423 < 0.842;
- for a bottom segment (ℓ = 0, sparse twisted frequencies, alternating phases) the relative error is 0.128 against ρ_0 = 1.85, and the upward leakage is 0.155.

## 3. Lemma M

- (i) is proved via (1 − e^{−x} − xe^{−x}) ≥ 0.
- (ii) and (iii) are exact identities; numerically the errors are ≤ 10⁻²⁸.
- (iv) follows from (i) and (iii); (v) is direct.
- The transform ∫_0^∞λ^{iγ}e(−λ(w − i0))dλ = Γ(1+iγ)(2πi(w − i0))^{−1−iγ} is verified, with |·| = F(±γ)/(2π|w|), since F(γ)² = πγe^{πγ}/sinh(πγ) and |Γ(1+iγ)|² = πγ/sinh πγ. The relative error is 3·10⁻²³.
- The discrete germs Σn^{iγ}e(−n(w − iσ)) differ from the model by O(1) (0.40–0.50), consistent with the "+ O(1)" in the model mass.
- The statement is exact as written. It concerns a continuum model, and the passage to actual sets is labelled heuristic in the §0 heading, the §6 heading and §6.3. Two sentences of the interpretation are wrong or overstated (F4, F5); neither is used in a proof.

## 4. §5 small facts

- **Proposition 5.1.**
  - Abel summation is correct: |1 − e(θt)| ≤ 2π|t|θ and |D_j(t)| ≤ 1/|sin πt| ≤ 1/(2|t|) on I.
  - Numerical margin: min[∫|f| − (‖D_N‖_1 − πV)] = 0.734 ≥ 0 over the tests.
- **Proposition 5.2.** f has period q, and qλ are increasing integers with the same ranks. The identity Σ_kρ(a^{(k)}) = q∫_T|f(q·)|/W is exact: 3.45619 = 3.45619 for q = 2.
- **Proposition 5.3.**
  - Steps 1–4 are verified.
  - The 1-separation assumption is the one stated.
  - The values g‖V⁺‖_{1→1} = 3.00, 5.26, 9.63, 18.30, 35.58 are reproduced, and the inequality Σ_i‖P_i‖_1 ≤ g‖V⁺‖∫_I|f| holds in random tests.
  - The Ingham refinement is correct (F6 is notation only).

## 5. Numerics (evidence only; all labelled [numerical])

| check | constructor | this audit |
|---|---|---|
| integer optima C_{Z,N}, N = 31, 63, 64, 127, 128, 255, 256, 511, 512, 1023 | 0.52189 … 0.41469 | identical to 5 digits (independent FFT optimizer, gradient error 10⁻⁹) |
| free optima ρ, N = 192, 256, 384, 512 (re-evaluated with 8 and 16 Gauss–Legendre panels per unit) | 0.25280, 0.24666, 0.23928, 0.23480 | 0.252800, 0.246664, 0.239276, 0.234798 |
| ratio to C_{Z,N} | 0.5612, 0.5569, 0.5521, 0.5494 | 0.5612, 0.5569, 0.5521, 0.5494 (independent C_{Z,192} = 0.45046, C_{Z,384} = 0.43340) |
| min gap and median gap of the free optimum at N = 512 | ≥ 1.2, median 1.9855 | min 1.2133, median 1.9855 (min 1.2131 at N = 384) |
| dilation by 1.5 (coefficients optimized) | joint optimum 0.7022, 0.6960 | 0.7028, 0.6965 (F8) |
| fixed dyadic twist ½, m = 5…10 | 0.8903, 0.9106, 0.9235, 0.9423, 0.9558, 0.9686 | 0.8903, 0.9106, 0.9234, 0.9418, 0.9547, 0.9642 (F7) |
| junction Gram block at β = ½, M = 2048 | 0.761·\|sin πβ\| | 0.7614 (the factor depends on β: 0.7757 at β = ¼) |
| Mellin probe at κ = −½ (N = 64, 256, 1024); κ = −1 at N = 256 | 0.43, 0.26, 0.17; 0.068 | match `code_C/log_mellin.txt` (0.4326, 0.2624, 0.1656; 0.0684); not re-optimized |

- The N = 128 value 0.5680 (constructor A's optimum) was not re-evaluated, because no stored set is in `code_C/`.
- No counterexample is found or suggested. The ratio decrease 0.568 → 0.549 for the free optimum (a tapered dilation) and the dyadic-twist increase are confirmed.
- The extrapolations "C(1) ≈ C_Z/2" and "C(Δ) constant on [1, 2)" are labelled heuristic. Five data points with N ≤ 512 do not determine the limit, and the text says so ("≈ 0.4–0.5, depending on the model").

## 6. Novelty assessment

**Searches done** (outputs in `code_hostile_C/lit_*.txt`):
- OpenAlex citing lists (`filter=cites:`) of: McGehee–Pigno–Smith 1981 (195 works), Jaming–Kellay–Saba (Math. Ann.; 9), Jaming–Kellay–Saba–Wang (JFAA 2025; 3), the Jaming–Saba survey (12) and Hudson–Leckband 1992 (12). Also the 2026 works citing these (inverse Littlewood, curved Ingham, trigonometric inequalities). Nazarov's 1995 paper has only a zbMATH record with an empty citation graph in OpenAlex. Abstracts of all plausible hits were read.
- arXiv API phrase and keyword searches: McGehee–Pigno; Littlewood plus non-harmonic or real frequencies; Nazarov plus Ingham; Konyagin plus Littlewood; inverse Littlewood; Hardy inequality with non-integer frequencies; separated frequencies with L¹.
- The Jaming–Saba survey source (downloaded to /tmp only): its open-problems section lists "Is the condition T > 1 necessary in Nazarov's Theorem?" as open. Its "multi-step arithmetic sequences" are Hanson's integer sets.

**Findings.**
- Results at the critical length Δ = 1 with real frequencies are only:
  - Ingham's ∫_I|f| ≥ ½max|a|;
  - the paper's own Theorems A and D and Corollary E (lattice runs; the constant degrades like 1/(number of runs)).
- Jaming–Kellay–Saba and Jaming–Saba need Δ > 1 (large Δ, or C(1+δ) ≥ cδ^{15/2}). Jaming–Kellay–Saba–Wang needs gaps → ∞. Hudson–Leckband concerns the Besicovitch mean.
- The other 2026 works found are about integer frequencies or other questions. None covers slowly twisted sets at Δ = 1:
  - Bloom–Green (inverse Littlewood);
  - an unrefereed December 2026 preprint on the inverse and strong Littlewood conjectures (arXiv:2612.03970);
  - weighted L¹ for unimodular-type coefficients (arXiv:2612.11148);
  - multiplicative coefficients (arXiv:2611.24117);
  - an L² curved Ingham inequality (arXiv:2603.15193);
  - Erdélyi (arXiv:2607.21877);
  - Ohrysko (arXiv:2610.14981), which applies the Jaming–Kellay–Saba inequality;
  - Burgin–Mao and Arefev–Semenov;
  - Sababheh's inequalities on R;
  - the theses of Saba (2024) and Wang (2025).
- The paper's three easy cases (Remark 1.3) do not apply to λ_j = n_j + κ log j uniformly in N (F3), and Corollary E gives only 1/(260.1N) there.

**Assessment.**
- **Theorem G: NEW AS FAR AS WE CAN TELL.** The claim "no earlier result covers this class" is accurate.
  - The method is a direct adaptation of the paper's machinery: a global MPS dual, the contour identity, cutoffs, Bessel. The one new observation is that the lower-piece pairings carry the factor sin π(λ−μ) = O(κ log(y/x)).
  - It is not a rerun of Nazarov's scheme (§1(i)).
  - Strength caveat: the class is narrow. The proof closes only for κ < 0.0106, and at κ = 10⁻³ the twist reaches ½ only at ranks ≈ e^{500}. The result is nevertheless uniform in N and allows every gap to be non-integer, which no earlier result does.
- **Theorem H and Corollary I: NEW AS FAR AS WE CAN TELL.** They are a direct extension of the paper's Theorem D and Corollary E. The structural consequence (counterexamples need ≳ 1/ρ fast twist changes, not merely non-integer gaps) is a genuine sharpening.
- **Lemma M:** an elementary computation from classical identities (the Laplace transform and |Γ(1+iγ)|²). The endpoint-Mellin reading is new as an interpretation but is not a theorem.
- **§5:** elementary. Proposition 5.2 is the standard rotation-averaging trick; Proposition 5.3 (Vandermonde for periodic patterns) was not found in the sources searched and may be folklore, as the constructor says.
- **§2 numerics:** new computations, evidence only.

## Files (`code_hostile_C/`, scripts and text outputs only)

- `constants_iv.py` → `constants_iv.txt`: interval recomputation of the constants of Theorems G and H and the inherited constants.
- `kappa_max.py` → `kappa_max.txt`: the largest κ for which ρ_0 < 1 is possible (0.010599), and the rounding of ρ_0.
- `dual_indep.py` → `dual_indep.txt`, `dual_indep_summary.txt`: an independent implementation of the duals of Theorems G and H, with the A/B/C decomposition, the contour-identity check and leakage tests.
- `lemmaM_small_facts.py` → `lemmaM_small_facts.txt`: Lemma M (i)–(v), the location of the minimum, the Gamma model, discrete germs, and Propositions 5.1–5.3.
- `fft_opt.py` → `fft_opt_check.txt`, `fft_opt_int.txt`, `fft_opt_int2.txt`, `fft_opt_dyad.txt`, `fft_int.json`, `fft_int2.json`: an independent FFT optimizer for Λ ⊂ q⁻¹Z (integer references, dyadic twist ½).
- `free_check.py` → `free_check.txt`: re-evaluation of the stored free optima and the dilation-by-1.5 check.
- `gram_check.py` → `gram_check.txt`: junction Gram-block norms.
- `lit_openalex.py`, `lit_openalex2.py`, `lit_openalex3.py`, `lit_arxiv.py`, `lit_arxiv2.py` → `lit_openalex*.txt`, `lit_arxiv*.txt`: the literature searches.
