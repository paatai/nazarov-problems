# Paper audit 2 — `paper/large-spaces/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; no other paper audit read). Started 2026-12-07 00:48 UTC.
Status: COMPLETE (2026-12-07 ~01:08 UTC). Audited version: `main.tex` (526 lines) / `main.pdf` (13 pp.) as of 2026-12-07 00:46 UTC.

## Summary
The paper does not claim to settle either of Nazarov's questions, and says so in the abstract, §1.3 and §7. Its claims are: the reduction
"Q1.2 (duality conjecture, Banach reading) ⟺ Q1.3 (finite subsystems) ∧ Q1.4 (finite-dimensional form)", with the gluing construction and part (d);
the three finite-dimensional classes (unconditional L = 1/d, ellipsoids L ≤ d^{−2} with Nazarov's example giving L ≥ (2√2/π)d^{−2}, L^p-images);
positive cases of Q1.3 (closed or solid coefficient body; the sections principle with constant (1+ε)(1+5ε)M; bounded coordinate projections);
the incomplete-normed counterexample; and the conditional link to Ball's 2001 cotype-2 question.
I re-derived every one of these independently, including the new (1+ε)M sections proof (adaptive targets a + |c^k|) and the Ball link.
**I found no mathematical error.** Numerical experiments (exact d via the solid hull, L via LP duality, random polytopes, zonotopes and ellipsoids in
m = 2, 3, 4) agree with every stated result. Nazarov's example gives d = (2/m)^{1/2} exactly and L·d² decreasing to 0.9003. All quotations from Nazarov
(fetched archive copy, byte-identical to the repository copy) and from Ball's survey (fetched archive copy) are verbatim, and the cited line numbers
are correct, with one exception: the omitted range in the conjecture quotation starts in the middle of line 86, not at line 86. The paper compiles
cleanly; metadata and author line are as required; company names occur only on the acknowledgment line.

## FINAL VERDICT
**PASS WITH MINOR REVISIONS** — one required change, a one-line correction of a quotation location (Required change 1); the mathematics needs no change.

## Checks
### 1. Mathematics (independent re-derivation)
All re-derived line by line from the definitions (Def. 1.1, Q1.2–1.4), not from the target files.

- **Lemma 2.1 (Nazarov), Cor. 2.2.** Correct. The source (coe.tex l. 58–68) chooses a^{(k)} for k = 1, 2, … but sums from k = 0 and
  claims Σa_j² ≤ 1; the paper's "start at k = 1 so that ‖ã‖₂ ≤ 1" is the right repair, and normalising ã only increases it.
- **Lemma 3.1 (convex combinations).** Correct: solidity of conv Sol(K) and of its closure W (via min(x, w_n)); separation with θ⁺
  (uses solidity of W to kill the negative part); Carathéodory in finite dimensions; compactness of Sol(K) = image of K × [0,1]^m.
- **(3.1)** d ≤ 1, L·d ≥ 1, scaling for 0 < t ≤ 1: correct. **Lemma 3.2**: correct (uses scaling with t = c/d ≤ 1; interval [−c, c] gives φ*(c) ≥ 1/c).
- **Lemma 3.4 (projections).** Correct: b^δ = (1−δ²)^{1/2}b + δe ∈ Sp(I) because b, e have disjoint supports; loss ≤ 2δ.
- **Lemma 3.3 / Thm 1.5(b).** Correct; (D_c) only for c < 1/C (finite J with ‖b1_J‖ ≥ cC). Not improvable to c = 1/C in general without attainment, and the paper does not claim it.
- **Prop. 3.5.** Correct: λ_a(K_J) attained, u ∈ φ*(c)K_J (0 ∈ K_J), and the (t−1)·min_J a_i sup-norm approximation of tu by C·P_J v gives |Cv_j| ≥ a_j.
- **Prop. 3.6 (gluing).** Correct: V = ℓ²-sum of (span K_n, gauge of K_n) is reflexive Banach with ‖·‖₂ ≤ ‖·‖_V; B_V closed in ℓ² (Fatou;
  coordinatewise convergence in each finite-dimensional V_n); (D_c) with blocks β_n w_n; non-largeness via Lemma 2.1 and the δ-padding
  α = (1−δ²)^{1/2}a + δe (needed because a ∈ Sp(I_n) is not in Sp(I)). Lemma 2.4 transfers everything to an orthonormal system in L²[0,1].
- **Thm 1.5(a), (c), (d).** I re-derived the equivalence independently: (⇒) Q1.2 ⇒ Q1.3 by Lemma 3.3; Q1.2 ⇒ Q1.4 by contraposition through (c).
  (⇐) (D_c) ⇒ s_K ≥ c ⇒ finitely C-large for C > φ*(c) (Prop. 3.5) ⇒ large by Q1.3 (I infinite) or directly (I finite). (d): Prop. 5.1(c) +
  gluing space. **Agrees with the paper.** Q1.2 is posed for orthonormal systems and Banach X; the reduction respects this (Remark 2.5 handles Bessel).
- **Prop. 3.7 (normed counterexample).** Correct: span of an infinite orthonormal system with the L² norm satisfies (D_c) for all c < 1
  (not c = 1: the supremum is not attained), is finitely 1-large, and is not large (finitely many nonzero coefficients). Needs I infinite — stated.
- **Remark 3.8.** Correct ((g, G) = 1 − (h, G) ≥ 1 − Δ₀ with ‖G‖₂ = 1 by orthonormality).
- **Thm 1.6(a) (unconditional).** Correct: unconditional ⇒ solid (sign-vector hull), so d·a ∈ K by Lemma 3.1(b); with (3.1), L = 1/d = 1/inradius.
- **Thm 1.6(b) (ellipsoids), Bang's argument.** Correct: maximising signs give ε_i⟨w, φ_i⟩ ≥ a_i‖φ_i‖² ≥ a_i d², and ‖d^{-2}w‖ ≤ d^{-2} since ‖Aᵀ‖ ≤ 1.
  **Example**: Σ_j cos²θ_j = m/2 and Σ cos θ_j sin θ_j = 0 for m ≥ 2, so A is an isometry; d(K) = (2/m)^{1/2} exactly (upper bound at e_1 by continuity,
  lower bound by averaging signs); the grid {θ_j mod π} has spacing π/m, so some |cos(θ_j − α)| ≤ sin(π/2m), giving r ≥ √2 m/π = (2√2/π)d^{-2} ≈ 0.9003 d^{-2}. ✓
  (4.3): m = ⌊2/c²⌋ ≥ 2 for c ≤ 1, d(K) ≥ c, and √2(2c^{-2} − 1)/π ≥ √2c^{-2}/π iff c ≤ 1. ✓
- **Thm 1.6(c) and the following remark.** Correct: s_K(e_j) = ‖ψ_j‖_q by L^p–L^q duality (also for p = ∞, q = 1), so ‖ψ_j‖_q ≥ d(K) and Nazarov's
  theorem applies with β = d(K); weak/weak* compactness gives K compact. The cotype-2 remark ((D) ⟺ inf‖ψ_j‖_q > 0 for X = L^p) is correct.
- **Prop. 5.1, Prop. 5.2 (solid).** Correct (weak compactness of C·cl K; quotient Banach space E = Φ(X), solidity passes to ‖·‖_E, Cauchy argument
  for a^N). The C(T) illustration (truncation; coefficient body of L^∞ is weak*-compact hence closed) is correct.
- **Thm 5.3 (sections principle, constant (1+ε)(1+5ε)M) — independently re-derived and checked.** Each step holds:
  (i) N_k chosen after G_{k−1}, η_k defined after N_k — no circularity; (ii) u^k = ‖t^k‖·(hypothesis vector for t^k/‖t^k‖ ∈ Sp(B_k)), supported in B_k;
  (iii) g_k ∈ B_X approximating u^k/(M‖t^k‖) in ℓ² within η_k/(M‖t^k‖) exists since u^k/(M‖t^k‖) ∈ cl K; (iv) ‖a1_{B_k}‖ ≤ ε^{k−1} and
  ‖c^k‖ ≤ ‖(ΦG_{k−2})1_{(N_{k−1},∞)}‖ + ‖r^{k−1}‖ ≤ ε^{k−1} + η_{k−1} because u^{k−1} vanishes beyond N_{k−1}; (v) Σ‖t^k‖ ≤ (1+ε)(1 + 2ε/(1−ε) + Σ_k η_k)
  ≤ (1+ε)(1+5ε) using η_k ≤ 2^{−k}ε and 2ε/(1−ε) ≤ 4ε for ε < 1/2; (vi) for j ∈ B_k: (ΦF)_j = c^k_j + u^k_j + Σ_{i≥k} r^i_j (coordinate functionals are
  continuous; u^i_j = 0 for i > k), and |(ΦF)_j| ≥ (1+ε)a_j + ε|c^k_j| − Σ_{i≥k}2^{−i}εa_j ≥ a_j since N_i ≥ N_k ≥ j. The adaptive target a + |c^k|
  is what removes the factor 8 of the earlier version. **VALID.** Completeness of X is used (absolute convergence of ΣF_k), as stated.
- **Cor. 5.4.** Correct: P_q − P_{p−1} maps cl K into 2M₁ cl K (convexity + symmetry), and P_N(K) = Φ(S_N B_X) ⊂ M₁K with P_N continuous.
- **§7 φ*(1) = 1.** Correct (attainment by compactness, equality in Cauchy–Schwarz).

No mathematical error found. Minor imprecisions are listed under "Required changes" / "Optional suggestions".

### 2. Numerical experiments (evidence only)
Code: /tmp/aud2/fdq3.py, run.py, run2.py (not saved in the repository; 2 cores). Methods:
- polytopes K = conv(±p_i): d(K) **exactly** from the facets of the solid hull W = conv Sol(K) (convex hull of the 2^m coordinate-zeroed copies of
  each |p_i|; d = min over facets with normal n ≥ 0 of offset/‖n‖ — valid because, by Lemma 3.1, d(K) = max{c : cB⁺ ⊂ W}); λ_a(K) by LP duality,
  λ_a = min over sign patterns σ of max over the vertices n of {n ≥ 0 : |⟨σ∘n, p_i⟩| ≤ 1} of ⟨n, a⟩ (vertex enumeration); L(K) = max over 1500–4000
  sampled a ∈ Sp(m) plus Nelder–Mead refinement (a lower estimate of the true sup);
- ellipsoids K = A(B_2^k), ‖A‖ = 1: λ_a exactly by enumerating active sets of min ‖x‖ s.t. σ_j⟨φ_j, x⟩ ≥ a_j; d(K) by sampling + refinement.

| Experiment | Result | Paper's statement |
|---|---|---|
| Nazarov's example, m = 2, 3, 4 | d = 1, 0.816497, 0.707107 = (2/m)^{1/2} to 6 digits; L = 1, 1.414214, 1.847759; L·d² = 1, 0.9428, 0.9239 | d = (2/m)^{1/2}, L ≥ (2√2/π)d^{−2} ≈ 0.9003 d^{−2}, L ≤ d^{−2} ✓ |
| same, λ_a at a = m^{−1/2}(1,…,1), m = 5, 8, 16, 64, 256 | λ_a·d² = 0.9153, 0.9061, 0.9018, 0.9004, 0.9006 (grid error ~1e-4) | decreases to 2√2/π ≈ 0.9003 ✓ |
| random ellipsoids (k = 2 and k = m), m = 2, 3, 4 (25/25/12) | max L·d² = 0.77, 0.64, 0.54; min L·d = 1.0000 | L ≤ d^{−2}, L·d ≥ 1 ✓ |
| unconditional polytopes (sign-flip hulls), m = 2, 3, 4 (10 each) | L·d = 1.000000 in every case | L = 1/d ✓ |
| random symmetric polytopes + zonotopes, m = 2 (40), m = 3 (25) | L·d ∈ [1, 1.14] resp. [1, 1.11]; max L·d² = 0.79 resp. 0.77 | L·d ≥ 1 ✓; nothing beyond d^{−2} |
| same, m = 4 (12) | L·d ∈ [1, 1.16]; max L·d² = 0.60 | L·d ≥ 1 ✓; nothing beyond d^{−2} |

For m = 3, 4 the computed L of Nazarov's example equals 1/(√2 sin(π/2m)) (the value of λ_a at the flat vector), so L·d² = √2/(m sin(π/2m)),
which decreases to 2√2/π: the constant in Thm 1.6(b) is the asymptotic value of this example. No example threatens any statement of the paper.
(In fixed dimension such numerics cannot bear on Q1.4, which is about uniformity in m; the paper does not claim otherwise.)

### 3. Ball 2001 cotype-2 link
- **Reference.** Fetched the archived copy cited in [Ba2] (web.archive.org, 15 Oct 2008, `handall.pdf`) into /tmp. §3.4 "Related results and
  open problems" contains the quoted passage **verbatim** ("Nazarov's Theorem and Bang's Lemma show, respectively, that if X is either L1 or L2,
  … |φ(xi)| > wi for every i. The obvious question is "For which X is this true?" A natural guess would be "Spaces of cotype 2.""). The paper's
  paraphrase "He suggested that the answer might be the spaces of cotype 2" is faithful. Bibliographic data (Handbook Vol. I, 2001, 161–194) correct.
  §3.2 does contain the remark that the infinite-dimensional plank problem follows from the finite one "in reflexive spaces where there is
  weak-compactness", so "compare Ball's remark … [Ba2, §3.2]" is accurate.
- **Statement and implication (Prop. 6.1).** Re-derived: K_n ⊂ B_2^n by the upper 2-estimate; s_{K_n}(b) = M^{-1}max_ε‖Σε_ib_iz_i‖ by Hahn–Banach;
  cotype 2 with ‖z_i‖ = 1 gives d(K_n) ≥ 1/(C_Z M) = c ∈ (0,1]; L(K_n) ≤ φ*(c) gives φ_n, and a weak* **cluster point** (correctly not a subsequence,
  Z need not be separable) preserves |φ(z_i)| ≥ w_i; strictness ">" and arbitrary square-summable (w_i) handled by 2|w_i| + 2^{−i}. **VALID.**
- **Remark 6.2** (Ball's cotype-2 case is an instance of Q1.2 for L²-closed balls): Θ is weak*-to-weak continuous, B_V = Θ(M^{-1}B_{Z*}) weakly
  compact, V complete (ker Θ weak*-closed), largeness of X_V ⟺ Ball's conclusion for (z_i). **VALID.** The paper correctly claims only
  sufficiency of cotype 2 (conditional on Q1.4), not necessity.
- Novelty: quick searches (Ball's question + "upper 2-estimate" + cotype 2; plank survey [Ve]) found no answer to Ball's question and no prior
  link to Nazarov's conjecture. "As far as we can tell, new" is appropriately hedged.

### 4. Citations, quotations, attributions, novelty
- **Source.** Fetched `coe.tex` from the archived URL in [Na] (snapshot 20230322023104) into /tmp: 989 lines, **byte-identical** to
  `data/pdf/arch_coe.tex`. Part headings found at lines 28, 301, 454, 771, 883, matching the five part names given in §1.2.
- **Quotations checked verbatim:** definition (l. 48–53) ✓; conjecture passage (l. 70–100) ✓ including the source's "Which spaces … not ?" spacing;
  summary of the omitted U(T) passage incl. the source's typo "then" ✓; C(T) passage (l. 622–637; heading "From boundedness to continuity" at l. 621) ✓;
  "Σ_k‖F_k − F_{k+1}‖_X < +∞ which is more than enough for the existence of the limit" (l. 148–150) ✓; Ball's theorem as recalled by Nazarov
  (l. 902–913) ✓. **One imprecision:** the conjecture quotation is said to omit "lines 86–96", but its text includes the first words of line 86
  ("this dual problem exists."); the omitted text starts in the middle of line 86 (see Required change 1).
- **Line references checked:** l. 37–39 ("some other space of functions") ✓; l. 58–68 (uniform-norm argument; the source sums from k = 0 although
  a^{(k)} is chosen for k ≥ 1 — the paper's remark is the right repair) ✓; l. 101–110 and 193–195 (dLKK method and theorem) ✓; l. 110–150
  ("minor corrections") ✓; Part 2 Remark 1, l. 335–370 (two-point example, ‖F‖_p ≥ (1/π)β^{−2}) ✓; Part 3, l. 639–709 (C(T) by hand) and
  l. 645–647 (density of sB_{C(T)} in L²) ✓; "a priori information" at the end of Part 1 (l. 295) supports "From the end of Part 1 on, Nazarov assumes
  only … Bessel" ✓; Part 5 (l. 888–897) for U(T) ✓.
- **Attributions.** Lemma 2.1 credited to Nazarov ✓; Thm 1.6(b),(c) credited as consequences of Nazarov's theorem, example credited to his
  Remark 1 (rescaled; "same coordinates" is accurate, the norms differ by the two-point measure) ✓; unconditional case called folklore ✓;
  Thm 1.7(a) called standard ✓, (b) folklore ✓; Kislyakov's "massive" sets mentioned ✓. No overclaiming: abstract, §1.3 and §7 state that
  no question is settled.
- **Bibliography.** [Ba1], [Ba2], [Bg], [dLKK], [Ki], [Na] data agree with what I know/checked. [Ve]: confirmed Bull. Lond. Math. Soc.,
  DOI 10.1112/blms.70230 (online 9 Nov 2025, issue date Feb 2026, article e70230); I could not confirm the issue number "no. 1" independently
  (optional: add the DOI). The arXiv text of [Ve] §5.3 discusses Nazarov's theorem and its applications and mentions neither question ✓.
- **Novelty.** Consistent with the target record (`AUDIT.md`: reduction, sections principle, Cor. 5.4 "new as far as we can tell"); my quick
  searches found no prior treatment. Claims are hedged appropriately.

### 5. Compilation, metadata, writing rule
- Compiled `main.tex` in /tmp (3 × pdflatex): **13 pages, no warnings, no undefined references, no over/underfull boxes.** Text of my build is
  identical to the committed `main.pdf` (pdftotext diff empty), so the PDF is up to date.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no `\address`/`\email` ✓. PDF metadata: Author "Curated by Paata Ivanisvili",
  Title correct, Creator and Producer empty, no XMP stream ✓ (the pdfTeX banner `/PTEX.Fullbanner` is present in the file — software, not a company; fine).
- Writing rule: the only company/product names in `main.tex` and in the PDF text are on the acknowledgment line (main.tex l. 498, the last line
  before the bibliography) ✓. No other occurrence (grep for company, lab, product and "agent" terms).

## Required changes
1. **Quotation location (§1.2, main.tex l. 64 and l. 75).** The conjecture quotation contains the first words of line 86 of `coe.tex`
   ("this dual problem exists."), so "omitting lines 86--96" is inaccurate. Replace
   `After the definition, Nazarov writes (Part~1, lines 70--100, omitting lines 86--96):`
   by
   `After the definition, Nazarov writes (Part~1, lines 70--100; the omission marked [\dots] runs from the middle of line 86 to line 96):`
   and in l. 75 replace `The omitted lines say that` by `The omitted passage says that`. (Recompile; update STATUS.md accordingly.)

No mathematical change is required.

## Optional suggestions
1. Abstract: "symmetric convex bodies $K$ in the Euclidean unit ball" — Question 1.4 allows lower-dimensional compact convex sets. The two versions
   are qualitatively equivalent (replace K by (K + δB_2^m)/(1+δ) and let δ → 0 for fixed a), so either say "compact convex symmetric sets" or leave as is.
2. [Ve]: add the DOI `10.1112/blms.70230` (I could not independently confirm "no. 1").
3. After (4.3) one may add that, for this example, λ_a at the flat vector a = m^{−1/2}(1,…,1) equals 1/(√2 sin(π/2m)) exactly (from the proof:
   the bound r ≥ m^{−1/2}/((2/m)^{1/2} sin(π/2m)) is attained by choosing α half-way between two grid points), so L·d² ≥ √2/(m sin(π/2m)) ↓ 2√2/π;
   this shows the constant 2√2/π is the exact limit for the flat vector. (My numerics give L = this value for m = 3, 4.)
4. Lemma 2.1 remark: one could say explicitly that the source sums from k = 0 although a^{(k)} is chosen for k ≥ 1, which is why the paper starts at k = 1.
