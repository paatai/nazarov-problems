# Audit of `paper/flotation-continuum/main.tex` (Auditor #2)

**Paper:** "A continuous family of pairwise affinely non-equivalent planar bodies homothetic to their convex bodies of flotation", by Paata Ivanisvili (12 pp.).
**Source paper:** Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin (ANRSY), Rev. Un. Mat. Argentina 69 (2026), 93–108, checked against `data/pdf/P144.txt` and `P144.pdf`.

## VERDICT: PASS WITH MINOR REVISIONS

I re-derived every lemma, proposition and proof in Sections 2–8, recomputed all constants and numerical values, and independently stress-tested the key new estimate (Lemma 5.1) and the l = 5 construction with my own floating-body solver.

- **Proofs:** I found no mathematical error and no gap in the main argument.
- **Main theorem:** the theorem answers the question ANRSY pose on p. 108, which the paper quotes verbatim.
- **Citations:** all 11 references exist and are cited correctly.
- **Writing rules and compilation:** the writing rules are met, and the paper compiles cleanly.

Two small factual slips in the prose must be corrected. Neither affects any statement or proof.

### Required changes

1. **Line 416 (sentence after Proposition 6.1).** The sentence "estimate (c) is the new information, and it is the only place where Lemma 5.1 is used" is false.
   - Lemma 5.1 is used directly in the proof of Proposition 6.1(a): line 397 reads "Lemma 5.1 gives ‖𝔐‖ ≤ …".
   - Part (a) then feeds part (c), Proposition 7.2(b) (and hence Theorem 1.1(iii)), and Lemma 7.3(c) (and hence Theorem 1.1(iv)).
   - The sentence also contradicts §8.2(1) (line 550), which correctly places the use of Lemma 5.1 in the proof of (a).

   Suggested replacement: "Estimate (e) is the expansion of [ANRSY, p. 107]; estimates (a) and (c) are new, and Lemma 5.1 enters only through the bound for 𝔐 in the proof of (a), which is reused in (c)."

2. **Line 138.** "Then |Π_l f| ≤ (4/π)‖f‖ and ‖P‖ ≤ 3 [ANRSY, p. 104]" attributes the 4/π bound to ANRSY. Page 104 only states ‖P‖ ≤ 3, obtained from the bound 2 for the projection onto the l-th frequency. The 4/π bound is correct and elementary, since ∫_T |cos lθ| dθ = 4, but it is not in ANRSY.

   Suggested replacement: "Then |Π_l f| ≤ (4/π)‖f‖ (as ∫_T|cos lθ|dθ = 4), so ‖P‖ ≤ 1 + 4/π < 3 (cf. [ANRSY, p. 104])."

### Recommended (optional) improvements

- **O1 (notation clash).** In Lemma 5.1, Steps 3–4 (lines 327, 329, 357), α(δ) denotes the inverse of δ(α). Elsewhere α(s) is the bifurcation angle. Renaming the inverse (for example a(δ) or δ⁻¹) would avoid the clash.
- **O2 (overloaded symbols).** Several symbols carry more than one meaning:
  - φ is both an angle (Lemma 5.1, ρ_δ(φ)) and the unknown φ ∈ C_l′, and φ_± are the chord endpoints.
  - M stands for M(θ) in Step 4, the matrix M in Lemma 7.1, the constant M_S, and the sets M_1, M_2 in §8.1; 𝔐 is used as well.

  A sentence warning the reader, or a renaming, would help.
- **O3 (uniqueness is necessarily local).** Consider adding a sentence after Proposition 6.2. For l = 5 the multiplier μ_25 vanishes at α ≈ 1.54122, which is the bifurcation angle α_25 and lies inside (π/2 − π/10, π/2). The same happens for μ_45 (≈ 1.55437), μ_65, and so on. These are further bifurcation points of the disk within the same symmetry class C_5.
  - So J_0 must be a small neighbourhood of α_l (here η_0 < 0.12), and "unique in J_0" cannot be upgraded to uniqueness on (π/2 − π/(2l), π/2).
  - The paper's formulation is already correct; the remark would only pre-empt a natural question.
- **O4 (§8.1, line 537).** The sentence "Proposition 6.1(e) does not use Lemma 5.1" is true, but Proposition 6.1 is stated for s ≤ s_3, and s_3 was chosen using the constants Γ_0, Λ_0 of Lemma 5.1. For the topological route, note that (b), (d), (e) hold on [0, s_2]: their proofs need only Γ ≤ 2s̄ and Γ ≤ s_1 + r_1 < γ_0.
- **O5 (Crandall–Rabinowitz attribution).** [CR73, Theorem 3.2] (stated on p. 171) is the turning-point theorem, with hypothesis F_λ ∉ R(F_x). The scheme actually used is closer to bifurcation from a simple eigenvalue (Crandall–Rabinowitz 1971, Theorem 1.7). The paper inherits the attribution from ANRSY ("[3, Theorem 3.2, p. 171]"), which is legitimate. Writing "as in [ANRSY], following [CR73, Theorem 3.2]" would make the provenance explicit.
- **O6 (G1 heuristic).** The phrase "yields … a bound of order (√s + |α′−α″|^{1/2})|α′−α″|" describes what a direct combination of (2.4) with the dilation identity gives. "Only yields" would read more accurately, since it is not a lower bound.
- **O7.** In Lemma 5.1, ρ: T → R is not assumed positive. Positivity follows from Γ_0 ≤ 1/4; a word saying so would help.

---

## 1. Correctness, line by line

### §1 Introduction
- The definitions of a body, W^±, K^D and K_δ agree with ANRSY pp. 93–94.
- (AK)^D = A(K^D) holds for affine bijections.
- For D < 1/2, B^D = (cos α)B, so every ellipse is homothetic to its bodies of flotation.
- The description of the construction, E = μ_l s + O(s^{3/2}), the intermediate-value-theorem step and the "s/2 to 2s" comparison all match ANRSY pp. 103–108.
- The literature summary (Schütt–Werner 1994, Stancu 2006, Werner–Ye 2011) is accurate; see §3 of this report.
- "Factor larger than 4" is correct: the intervals [s/2, 2s] and [s′/2, 2s′] are disjoint iff s′ > 4s.

### §2 Notation and facts from ANRSY
- **T_α multiplier.** T_α cos kθ = (sin kα/(k sin α)) cos kθ; I checked this analytically and numerically. Also T_α1 = α/sin α, and ‖T_α‖_{C→C} = α/sin α ≤ π/2.
- **(2.2) and (E1)–(E3)** are correct. The norm of P follows from |Π_l f| ≤ (4/π)‖f‖; see required change 2.
- **Fact 2.1** = ANRSY Claim 2.1. The consequences t_− ≤ t_ρ ≤ t_+ and t_−B ⊂ K[ρ]_δ ⊂ t_+B follow from the monotonicity of A_ρ in the body, as the paper says, citing ANRSY pp. 99 and 102.
- **Fact 2.3** = ANRSY Lemma 2.3, including Q_σ.
- **Sup-norm form (2.4).**
  - The bounds Q_σ|f| ≤ 4σ‖f‖ and Γ‖f‖_{L¹} ≤ 2π√Γ‖f‖ (using Γ < 1) give L′ = L(2π + 4L).
  - The sign identity F_α(ρ_1) − F_α(ρ_2) − dF_α(ρ_1−ρ_2) = −[ρ_{1,[α]} − ρ_{2,[α]} − T_α(ρ_1−ρ_2)] holds.
- **Fact 4.1** is a verbatim quote of Claim 4.1.
- **Choice of γ_0.** The condition πγ_0(1+γ_0) < 2 sin a_− cos a_+ implies the hypothesis of Claim 2.1 for every α ∈ J_0.
- **Lemma 2.4 (transversality)** is correct.
  - For l ≡ 1 (mod 4), sin(lα) = cos β with α = π/2 − β/l, so μ_l = ψ(β)/(l cos(β/l)) with ψ′ = cos(2β/l) + sin β > 0.
  - Both closed forms of μ_l′(α_l) agree: I checked them symbolically and numerically for l = 5, 9, 13, 17, 101.
  - For l = 5: β_5 = 0.745652, α_5 = 1.421666 (paper: 1.42167), μ_5′(α_5) = −1.652643 (paper: −1.6526).
  - The sign pattern holds on (π/2 − π/10, π/2), verified on a grid of 2·10⁵ points.
- **§2.4 (G1)/(G2)** describes the two missing steps in ANRSY accurately and fairly. The observation that reflections must be allowed in ANRSY's affine step is correct.

### §3 Fixed points (Lemmas 3.1, 3.2)
- **Lemma 3.1.**
  - Contraction factor: 3M_S L_0 (s_1+r_1)^{1/2} ≤ 1/2.
  - ‖H(0)‖ ≤ L_1 s^{3/2}, using F_α(1) = 0 and P dF_α cos lθ = 0.
  - Both B_1 and the ball of radius 2L_1 s^{3/2} are invariant.
  - The converse in (b) follows from uniqueness of the fixed point.
- **Identification with ANRSY.** ANRSY's balls of radius 2L(α,l)s^{3/2} lie inside B_1 for small s, so the two fixed points coincide.
- **Lemma 3.2 and (3.2)** are correct. They need φ″ ∈ B_1, which holds.

### §4 Lipschitz regularity (Lemmas 4.1, 4.2)
- **Lemma 4.1.**
  - The supporting-line argument works: cos(Δ−ψ) ≥ cos ψ (cos Δ − τ_0|sin Δ|), giving the local bound Rτ_0|Δ| + o(|Δ|) uniformly in φ_1, and subdivision gives the global constant.
  - Equality is attained for the square: ρ′(π/4−) = √2 = R(R²/r² − 1)^{1/2} with r = 1, R = √2.
- **Lemma 4.2.** I rechecked all constants:
  - Γ ≤ s + 2L_1 s^{3/2} ≤ 2s and κΓ ≤ cos a_+/9.
  - (1+y)/(1−y) ≤ 1 + 8y/3 and t_+²/t_−² − 1 ≤ 7y on [0, 1/9]; analytically the left side is at most 496y/81.
  - t_+ ≤ 2, and Lip ρ ≤ (Lip ρ_[α] + l|E|)/cos α.
  - The observation that the fixed-point identity (4.1) holds for every α, not only at zeros of E, is correct. It is what makes Lemma 5.1 applicable along the whole construction, and it is a genuinely nice point.

### §5 Lemma 5.1 (the key new estimate): all six steps verified
- **Step 1 (one chord).**
  - The windows satisfy |φ−θ| ∈ [α_*/2, π/2 − 2c′] because C_wΓ_0 ≤ min(α_*/2, 2c′).
  - On the windows, g_θ′ ≤ Λ_0 − (3/4) sin(α_*/2) = −c_g.
  - Inner bound: by the mean value theorem, cos(α−w) ≥ cos α + w sin(α_*/2) = cos α + 2(1+2κ)Γ. Then (1−Γ)(cos α + 2(1+2κ)Γ) ≥ cos α + (1+4κ)Γ − 2(1+2κ)Γ², and this exceeds cos α + 2κΓ iff Γ < 1/2. The outer bound cos α − (1+4κ)Γ < cos α − 2κΓ is also correct.
  - The chord formula via u = t tan(φ−θ) is correct, ℓ ≥ sin α_*, and continuity of φ_± follows from uniqueness of the zero in each window.
- **Step 2 (C¹ structure).**
  - Cavalieri's principle gives ∂_tA = −ℓ.
  - The polar formula (5.2) holds, the support of h_{θ,t} lies in I_0, and dominated convergence gives ∂_θA = (ρ_+² − ρ_−²)/2.
  - The implicit function theorem applies; |ρ_+² − ρ_−²| ≤ 4Γ(1+Γ) ≤ 5Γ, so C_1 = 3/sin α_* works.
- **Step 3 (expansions at fixed α).**
  - (3a) holds, and (3b) uses |√(a²+X) − a − X/(2a)| ≤ X²/(2a³) for |X| ≤ a²/2, which I checked.
  - (3c): A = ½∫ρ² − tℓ/2, and b_± = −(τ − r_± cos α)/sin α + O(Γ²). The r_± terms cancel exactly, and the τ-coefficient is (1 + sin²α − cos²α)/sin α = 2 sin α, as claimed.
  - (3d): with d/dα T_α f = −cot α T_α f + (f(θ+α)+f(θ−α))/(2 sin α) and dα/dδ = 1/(2 sin²α), all three terms match.
- **Step 4 (two cut-off areas).** The derivative comparison integrates over [δ″, δ′] with |δ′−δ″| ≤ 2|Δα|. The θ-modulus of M follows from (2.2).
- **Step 5 (localisation of minimisers).** Uses 1 − cos d ≥ 2d²/π² on [0, π/2] and t(φ) ≥ ½ cos α^*, so every minimiser lies within C_2Γ.
- **Step 6 (conclusion).** The two-sided sandwich Δ(θ′)/cos ≤ ρ_[α′] − ρ_[α″] ≤ Δ(θ″)/cos is correct, and sec x − 1 ≤ x² on |x| ≤ 1.
- **Numerical cross-check (Appendix A).** The error ratio is stable in ε and grows at most linearly in the frequency k, exactly the Γ(Γ+Λ) behaviour claimed.

### §6 Dependence on the parameters (Propositions 6.1, 6.2)
- **(6.1)** holds; I expanded both sides. Also P(dF_α′ − dF_α″)(s cos lθ) = 0.
- **(a)** follows via (3.2) and Lemma 5.1, with ‖𝔐‖ ≤ C_5·2s(2s + C_Λ√s)|Δα|.
- **(b):** both ρ_a and ρ_b satisfy ‖ρ−1‖ ≤ 2s̄, using ‖φ″‖ ≤ 2L_1 s″^{3/2} ≤ s″. The constant is 6M_S L_0 √(2s̄).
- **(c):** Π_l dF_α′(φ′−φ″) = 0 and Π_l φ″ = 0, and the first term is O(s²|Δα|).
- **(d), (e)** are correct.
- **Proposition 6.2:**
  - (a) gives strict monotonicity on J.
  - (b) holds because C_6 s^{3/2} < c_0 η s and the bound m_* > 0.
  - (c) gives |α(s) − α_l| ≤ (C_6/c_0)√s.
  - The final uniqueness assertion in J_0 × B_1 is correct.

### §7 The family and its affine invariants
- **Lemma 7.1.**
  - (i) uses x^T N x = Re((p − iq)z²), and e^{2iω} ≠ 1 for ω ∉ πZ.
  - (ii) follows from centroid and inertia equivariance, with R − I invertible.
  - (iii): Θ(MK) = |det M| M Θ M^T gives MM^T = cI, and b = g(K_2) = 0.

  So affine maps between R-invariant bodies are linear similarities, reflections included. This closes (G2) rigorously.
- **Proposition 7.2:**
  - (a) splits 0 = E(s′,α′) − E(s″,α″) into two increments; together with |μ_l(α″)| ≤ C√s″ this gives the bound.
  - (b) holds.
  - (c): D_s < 1/2 once (1−2s_0)² > 2δ(a_+)/π.
  - (d): K_s is not an ellipse by Lemma 7.1(i). It is not centrally symmetric because Π_l[ρ(·+π)] = (−1)^l Π_l ρ = −s.
  - (e): d_H ≤ ‖ρ − ρ′‖_∞.
- **Lemma 7.3:**
  - (a): a rotation maps ĉ_k to λe^{−ikω}ĉ_k; a reflection maps it to λe^{−2ikω}·conj(ĉ_k).
  - (b): ĉ_l = s/2 and ĉ_0 = 1 + m_s.
  - (c): I verified the numerator identity.
- **Proof of Theorem 1.1 and Corollary 1.2.** The proof is correct:
  - ANRSY's intermediate-value-theorem zero coincides with α(s).
  - The cardinality argument (at most continuum many classes) holds.
  - The limits are cos α_5 = 0.148578 and δ(α_5)/π = 0.405761 (paper: 0.14858 and 0.40576).
- **Remark 7.4.** Since e^{−ilψ} = s′/(λs″) is real and positive, e^{−ilψ} = 1 and λ = s′/s″. Then (s′−s″)/(2s″) ≤ ‖ρ_{s′} − ρ_{s″}‖ ≤ 2(s′−s″), a contradiction for s″ < 1/4.

### §8 Remarks
- **§8.1** is an honest outline; the abstract says "describe".
  - **Joint continuity** via the dilation identity ρ_{t²δ} = t(t⁻¹ρ)_δ is correct.
  - **The crossing lemma's proof is complete and correct.** Whyburn (9.3) applies with Z compact and A, B the zeros on the left and right sides, which are disjoint and closed. M_1 ∩ M_2 = ∅, and the Poincaré–Miranda sign conventions for (g, −f) are right.
  - **Counting** is correct, using 2s′ ≤ s_* so that |m| ≤ 2L_1 s_*^{3/2}.
  - The boundary-bumping extension is a plausible sketch and is labelled as one.
- **§8.2(2), evenness.** Rotation by π/l preserves C_l and commutes with F_α, T_α, S_α and P; P commutes because Π_l[f(·+π/l)] = −Π_l f. It flips the sign of Π_l. Hence φ_{−s,α} = φ_{s,α}(·+π/l) and E(−s,α) = −E(s,α).
- **§8.2(2), numbers.** I reproduced the values 34.3 s² and 0.45 s² independently (Appendix B).

## 2. Does Theorem 1.1 answer ANRSY's question? Yes.

ANRSY, p. 108, verbatim (I confirmed this against the rendered PDF page, since the text dump mangles the fractions): "It is reasonable to expect that we have actually obtained a continuous in s, continuum-sized family of pairwise affinely non-equivalent bodies here, but showing this rigorously goes well beyond the scope of this short paper, so we leave it to the interested reader."

The theorem covers every requested property, for ANRSY's own construction:
- **Well-defined:** α(s) is unique in J_0 and the fixed point is unique in B_1. Any intermediate-value-theorem choice in ANRSY therefore coincides with the paper's α(s).
- **Continuous in s:** ‖ρ_{s′} − ρ_{s″}‖_∞ ≤ 2|s′ − s″| and d_H(K_{s′}, K_{s″}) ≤ 2|s′ − s″|, including at s = 0 (the disk); α(s) is locally Lipschitz.
- **Pairwise affinely non-equivalent and continuum-sized:** Theorem 1.1(iv) and Corollary 1.2.

**Verbatim quote check.** Every quotation matches the journal text.

| Quote in paper | ANRSY location | Status |
|---|---|---|
| "can be viewed as the set of points … floats in any orientation" | p. 93 | verbatim |
| "The homothety conjecture in R² says … then it is an ellipse" | p. 94 | verbatim |
| Theorem 1.2 (full statement) | p. 94 | verbatim |
| Final paragraph ("It is reasonable to expect …") | p. 108 | verbatim |
| Claim 4.1 ("The linear mapping dF_α = cos α Id − T is invertible …") | p. 104 | verbatim |
| G2 quote ("since K_s has the symmetries …, or both)") | p. 107 (argument ends on p. 108) | verbatim; "Indeed," dropped at the start |
| "the convex body of flotation preserves all symmetries" | p. 104 | verbatim (partial) |
| "centered at the origin and in the isotropic position" | pp. 101, 107 | verbatim |
| "c = c(l) ≠ 0" | p. 104 | verbatim |
| "between s/2 and 2s" | p. 108 | verbatim (checked on the rendered page) |
| "differ by a factor of 10 or more" (paraphrase, line 76) | p. 107: "differing 10 times or more" | accurate paraphrase |

**ANRSY page and statement references** are all correct for the journal version: Claim 2.1 p. 96; Lemma 2.3 p. 97; the minimisation formula and O(√Γ) localisation p. 99; t_±B p. 102; μ_k, α_l, β_l p. 103; Claim 4.1, ‖P‖ ≤ 3, symmetries and c(l) p. 104; H_s and Claim 4.2 p. 105; dilation identity and E p. 106; expansion and intermediate value theorem p. 107. The only exception is the 4/π attribution in required change 2.

## 3. Citations

All 11 bibliography entries exist, have correct bibliographic data, are each cited in the text, and are described accurately.

| Ref | Verified data | Content claim in paper |
|---|---|---|
| ANRSY | Rev. Un. Mat. Argentina 69 (2026) no. 1, 93–108, doi 10.33044/revuma.5089 | see §2 of this report |
| BL88 | Mathematika 35 (1988) no. 2, 274–291 (matches ANRSY ref. [2]) | floating body |
| CR73 | Arch. Rational Mech. Anal. 52 (1973) 161–180; Theorem 3.2 is on p. 171 | scheme "following ANRSY"; see O5 |
| Ku97 | Amer. Math. Monthly 104 (1997) no. 6, 545–550 | Poincaré–Miranda |
| Mi40 | Boll. Un. Mat. Ital. (2) 3 (1940) 5–7 | Poincaré–Miranda |
| Ra71 | J. Funct. Anal. 7 (1971) 487–513; its Lemma 1.1 is Whyburn's lemma | global bifurcation, in spirit |
| SW90 | Math. Scand. 66 (1990) no. 2, 275–290 | convex floating body |
| SW94 | Geom. Dedicata 49 (1994) no. 3, 335–348 | sequence δ_k → 0 with a common centre (confirmed via Werner–Ye's introduction) |
| St06 | Bull. London Math. Soc. 38 (2006) no. 5, 839–846 | C^{≥4} boundary, small δ (abstract) |
| WY11 | Indiana Univ. Math. J. 60 (2011) no. 1, 1–20 | all convex K with δ ≤ δ(K); B_p^n for all δ |
| Wh58 | *Topological Analysis*, Princeton Math. Ser. 23, 1958 | Chapter I, item (9.3) is exactly the separation statement used |

A quick literature search found no prior or competing resolution of ANRSY's question.

## 4. Clarity and completeness

The paper is well organised. The main line of proof runs through Sections 2–7. The gaps in ANRSY are identified precisely and respectfully in §2.4, and each new ingredient has its own section. Constants are tracked explicitly; the s_1 ≥ s_2 ≥ s_3 ≥ s_0 cascade is consistent, and each "decrease s_0" step preserves the earlier conditions. Section 8.2(2) states plainly what is not proved: differentiability in s, an estimate of s_0, and uniformity in l. Suggested improvements are listed as O1–O7 above.

## 5. Writing rules

- **Author:** "Paata Ivanisvili" only, in both `\author` and `pdfauthor`. There is no `\address`, `\email` or `\thanks`.
- **Company names:** a case-insensitive search of `main.tex` and the PDF text for Cursor, Grok, xAI, OpenAI, Anthropic, Claude, GPT, Google, Microsoft and "agent" finds only line 557: "This work was done with Grok Bot and Cursor agents." This is the final line of the acknowledgments, as required. The only other organisation name is "Princeton Univ. Press", which is standard bibliographic data in [Wh].
- **PDF metadata:** Creator and Producer are empty, and the PTEX info is suppressed.

## 6. Compilation

I copied the paper directory to `/tmp/audit2_compile`, removed the shipped artifacts, and rebuilt with `latexmk -pdf -g`.
- The build finished with exit code 0 after 3 pdflatex runs and produced 12 pages (410512 bytes).
- The final log contains no LaTeX or package warnings, no undefined references or citations, and no overfull or underfull boxes.
- The text of the rebuilt PDF is identical to the shipped `main.pdf`, so the shipped PDF is up to date.
- The rendered pages look clean.

---

## Appendix: independent numerical checks

My scratch scripts live in `/tmp/audit2_compile` (`flot2.py`, `test_mixed.py`, `fixed_point2.py`, `run_fp.py`). They are not part of the paper. The solver handles even trigonometric-polynomial radial functions in double precision:
- A(θ,t) is computed exactly as ½∫ρ² − tℓ/2 between Newton-computed chord endpoints φ_±.
- t_ρ(θ,δ) is found by Newton's method with ∂_tA = −ℓ.
- ρ_δ = min_θ t/cos(θ−φ) is found by a global grid search followed by a safeguarded Newton polish.

**Sanity checks.** The disk gives ρ_[α] = cos α to within 1.2·10⁻¹⁶ (α = 0.6, 1.0, 1.42). The linearization at α = 1.3 recovers μ_k(α) to 8 digits for k = 5, 10, 15.

### A. Lemma 5.1 scaling

Test function ρ = 1 + ε cos kθ, so Γ = ε and Λ = kε; angles α″ = 1.40, α′ = 1.42. The table shows R = sup|LHS of (5.1)| / (|Δα| ε²).

| k | ε = 5e-4 | ε = 1e-3 | ε = 2e-3 | R/k at ε = 2e-3 |
|---|---|---|---|---|
| 5 | 24.755 | 24.754 | 24.751 | 4.950 |
| 10 | 20.977 | 20.976 | 20.972 | 2.097 |
| 20 | 8.135 | 8.143 | 8.175 | 0.409 |
| 40 | 29.737 | 29.863 | 30.319 | 0.758 |
| 80 | 79.342 | 82.475 | 88.183 | 1.102 |

R is stable in ε, so the error is quadratic, and R/k stays bounded. This is consistent with C·Γ(Γ+Λ) = C ε²(1+k).

### B. The l = 5 construction

I solved P F_α(1 + s cos 5θ + φ) = 0 with φ spanning frequencies {0, 10, …, 70}, using Newton's method with a finite-difference Jacobian. The residual is ≤ 2.4·10⁻¹⁶ in every run. α(s) was then found as the zero of E(s,·) by the secant method.

**Uniqueness.** For s = 0.01, 0.02 and 0.03, E(s,·) is strictly decreasing on [α_5 − 0.05, α_5 + 0.05] with exactly one sign change. In the same runs, max|E/s − μ_5| = 0.028, 0.047 and 0.061 respectively, consistent with Proposition 6.1(e).

**α(s), m_s and N_5(K_s):**

| s | (α(s) − α_5)/s² | m_s/s² | N_5(K_s) = s/(1+m_s) |
|---|---|---|---|
| 0.0025 | 34.313 | 0.456 | 0.0024999929 |
| 0.005 | 34.328 | 0.469 | 0.0049999414 |
| 0.01 | 34.198 | 0.516 | 0.0099994842 |
| 0.02 | 32.264 | 0.656 | 0.0199947535 |
| 0.03 | 29.066 | 0.801 | 0.0299783898 |

These values confirm the paper's remark "α(s) − α_5 ≈ 34.3 s², m_s ≈ 0.45 s² for small s"; an even-in-s extrapolation gives m_s/s² → 0.45. N_5(K_s) is strictly increasing, as Lemma 7.3(c) predicts.

**Why J_0 must be small.** I scanned all μ_{5m} with m ≠ 1 and 5m ≤ 400 on (π/2 − π/10, π/2).
- None vanishes to the left of α_5.
- To the right, the zeros are α_25 ≈ 1.54122, α_45 ≈ 1.55437, α_65 ≈ 1.55943, and so on, accumulating at π/2.
- So dF_α restricted to C_5′ is invertible exactly for α away from these angles. Fact 4.1 can hold only on a J_0 with η_0 < α_25 − α_5 ≈ 0.1196, which is the reason for O3.
- On my scan window [α_5 − 0.05, α_5 + 0.05], min_{m≠1} |μ_{5m}| ≈ 0.0149, attained by μ_10 at the right end. μ_10 stays positive on the whole interval.

---

## Re-review of revised version

### FINAL VERDICT: PASS

Both of my required changes are correctly addressed, and the new proof of the 4/π bound is correct. I found no new error. The paper compiles cleanly and still meets the writing rules.

**Scope.** I read `REVISIONS.md` and every changed passage of the revised `main.tex`. To see exactly what changed, I compared it with the version I audited using a read-only `git diff` against HEAD. That diff has 29 hunks. Every one of them is listed in `REVISIONS.md`, and nothing else in the file changed. I did not read `AUDIT_paper_1.md` or anything under `targets/`.

### My two required changes

1. **Where Lemma 5.1 is used (line 416): fixed.** The sentence now reads: "Estimate (e) is the expansion of [ANRSY, p. 107]; estimates (a) and (c) are the new information. Lemma 5.1 is used only to bound 𝔐 in the proof of (a), and that bound is reused in (c)."
   - I re-traced every use of Lemma 5.1. It is invoked only at line 397, to bound 𝔐 in the proof of Proposition 6.1(a).
   - Part (c) reuses that bound through the term Π_l𝔐. No other proof uses the lemma.
   - The sentence now agrees with §8.2(1).

2. **The 4/π bound (line 138): fixed, and the new proof is correct.** The passage now reads: "… (cf. [ANRSY, p. 104]). Since ∫_T|cos lθ|dθ = 4, we have |Π_l f| ≤ (4/π)‖f‖, hence ‖P‖ ≤ 1 + 4/π < 3; the bound ‖P‖ ≤ 3 is the one stated in [ANRSY, p. 104]."
   - |cos lθ| has period π/l, and its integral over one period is 2/l. Over [0, 2π] there are 2l periods, so the integral is 4 for every integer l ≥ 1.
   - Hence |Π_l f| ≤ (1/π)·‖f‖·4 = (4/π)‖f‖.
   - Then ‖Pf‖ ≤ ‖f‖ + |Π_l f|·‖cos lθ‖ ≤ (1 + 4/π)‖f‖ ≈ 2.27‖f‖ < 3‖f‖.
   - ANRSY p. 104 defines C_l, C_l′ and P and states only "‖P‖_{C_l→C_l} ≤ 3 regardless of l". Both citations are now accurate.
   - Later uses are unaffected: the 4/π factor in Lemma 4.2 and Proposition 6.1(c),(d), and the 3 in L_1 = 3M_S L_0.

### Other changes, checked for correctness

**My optional suggestions that were adopted:**
- **O1.** The inverse of δ(α) is now α̂, and δ′(α) is now written dδ/dα. I checked dα̂/dδ = 1/(2 sin²α) at δ = δ(α).
- **O3.** A new paragraph after Proposition 6.2 explains why uniqueness is local. Its values α_25 ≈ 1.54122 and α_45 ≈ 1.55437 match my computations, and both angles lie in (π/2 − π/10, π/2).
  - μ_25(α_25) = μ_45(α_45) = 0 by Lemma 2.4, which applies because 25 ≡ 45 ≡ 1 (mod 4).
  - cos 25θ and cos 45θ are even, 2π/5-periodic and orthogonal to cos 5θ, so they lie in C_5′. Hence dF_α has a kernel in C_5′ at these angles.
  - The conclusion η_0 < α_25 − α_5 = 0.11956 is correct.
- **O4.** §8.1 now states that Proposition 6.1(b), (d) and (e) hold on [0, s_2], and the counting argument takes s_* ∈ (0, s_2]. I verified this. The proofs need only ‖φ″‖ ≤ s″, which follows from 2L_1 s_2^{1/2} ≤ 1, and ‖ρ − 1‖ ≤ min{2s̄, s_1 + r_1} < γ_0.
- **O5.** The Crandall–Rabinowitz attribution now goes through ANRSY. ANRSY p. 102 says verbatim: "We use the basic technique from bifurcation theory that we borrowed from [3, Theorem 3.2, p. 171]."
- **O6** ("only yields an upper bound") and **O7** ("Γ_0 ≤ ¼ (so that ρ ≥ ¾)") were adopted and are correct.
- **O2** (overloaded symbols) was not adopted. It was optional, and that is acceptable.

**Changes made in response to the other report:**
- **Lemma 5.1, Step 5** is now restricted to δ = δ(α).
  - Positivity holds: Step 2(b) and κΓ_0 ≤ ⅛ cos α* give t(θ) ≥ cos α* − κΓ ≥ ½ cos α* > 0.
  - The minimum is attained because t is continuous and positive and the quotient tends to ∞ as |θ − φ| → π/2.
  - The localization argument is unchanged.
- **Lemma 5.1, Step 4** now justifies the C¹ property of each of the two functions separately. Both justifications are correct; for the second, α ↦ T_α f(θ) is C¹ for continuous f, and α̂ is smooth.
- **Line 378:** the right-hand side of (5.1) increases with Γ and Λ, and the hypotheses Γ ≤ 2s ≤ Γ_0 and Λ ≤ C_Λ√s ≤ Λ_0 hold for s ≤ s_3.
- **§1.4 and (G1)** now describe uniqueness as monotonicity on J together with a lower bound for |E| on J_0∖J. This matches Proposition 6.2(a),(b).
- **(G2)** now says ANRSY's claim holds as an existence statement. That is correct: composing a reflection-similarity with the axis symmetry of K_s gives a rotation–dilation.
- **Remark 7.4** now proves ‖ρ_{s″}‖ ≥ ½. The chain is s″ ≤ s_0 ≤ s_1 < γ_0 ≤ ¼, from (3.1) and §2.3. Lemma 4.2 then gives ‖ρ_{s″} − 1‖ ≤ 2s″ ≤ ½. The contradiction follows because (s′−s″)/(2s″) > 2(s′−s″) when s″ < ¼.
- **Other edits, all correct:**
  - There is now one sup-norm notation, defined in §1.3 before Theorem 1.1.
  - Line 65 now restricts D to a compact interval, and ANRSY's Theorem 1.1 does begin "For every compact interval I ⊂ (0, ½) …".
  - Line 517 now covers any zero from the intermediate value theorem in a neighborhood inside J_0.
  - The crossing lemma now assumes a < b and c < d, and the counting argument takes 0 < s′ ≤ s_*/2.
  - The §8.2(2) wording is accurate.
  - The citation [Wh, Ch. I, (9.3)] is correct. The bibliography entry no longer names the publisher, but the series and place still identify the book.

**Optional nit (does not block PASS).** Line 539 says the proofs of (b), (d), (e) "use only (2.5) and (3.2)". They also use (E1) and Lemma 3.1(a). "Use (2.5), (3.2), (E1) and Lemma 3.1(a), but not Lemma 5.1" would be exact.

### Compilation and writing rules

- **Build.** I copied the directory to `/tmp/audit2_rev`, deleted the audit files from the copy unread, and deleted the shipped PDF and auxiliary files. Then I ran `latexmk -pdf -g -interaction=nonstopmode -halt-on-error`.
  - It exited 0 after 3 pdflatex runs, producing 12 pages (413745 bytes).
  - The log has no warnings, no overfull or underfull boxes and no undefined references, and the output contains no "??".
- **Shipped PDF.** The text of the rebuilt PDF is identical to the shipped `main.pdf`.
- **Rendering.** Pages 3 and 10, which contain the revised passages, render cleanly.
- **Writing rules.**
  - The only author is "Paata Ivanisvili", in both `\author` and the PDF metadata. Creator and Producer are empty.
  - A search of `main.tex` and the PDF text for company names finds only the final acknowledgment line (line 559): "This work was done with Grok Bot and Cursor agents."
  - "Princeton Univ. Press" no longer appears.

### Erratum to my first report

My first report used two wrong equation numbers; no finding changes.
- Where it wrote "(2.4)" for the sup-norm estimate (§1 and O6), the compiled number is (2.5).
- Where it wrote "(2.2)" for the T_α-difference identity (§2 and Step 4), the compiled number is (2.4).
