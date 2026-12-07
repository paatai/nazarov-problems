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

## Re-review (round 1)
Date: 2026-12-07 ~01:25 UTC. Rules as before: no git write command; only this file written; scratch in /tmp/aud2r.

**Version checked.** `main.tex` md5 `67e6abac90b8fd202e293fe22c77e603` (528 lines); `main.pdf` md5 `25ac8d82ae54a2fde278283d85cef768` (13 pp.).
My saved copy of the originally audited source has md5 `60c02603593dda7b045a162d1db03c42`, the "audited" md5 given in `REVISIONS.md`. A full `diff` of the
two versions shows exactly the changes listed in `REVISIONS.md`, and nothing else: the abstract (l. 40), l. 63, 75, 116, 169, 197, 232, the new
paragraph at l. 373, Prop. 5.1(b) (l. 396), §7 (l. 497) and [Ve] (l. 523). No statement of a theorem, proposition, lemma, corollary or question changed.

**1. My required change 1 (quotation locator, §1.2): APPLIED CORRECTLY.** I fetched a fresh copy of `coe.tex` from the archived URL in [Na]
(snapshot 20230322023104): 989 lines, md5 `c3402904982be7cf9e50b36405998875`, byte-identical to `data/pdf/arch_coe.tex` and to my round-0 copy.
Line 86 reads "this dual problem exists. An interesting exception is the space". The quotation keeps "this dual problem exists." and the omitted
text begins with "An interesting exception". Line 96 ("then to solve the coefficient problem itself.") ends the omission, line 97 is blank, and the
quotation resumes at line 98 and ends with line 100. The new locator, "(Part~1, lines 70--100; the omission marked [\dots] runs from the middle of
line 86 to the end of line 96)", is exact. "The omitted passage says that …" (l. 75) is correct, and its quoted fragment lies in lines 95–96, inside the omission.

**2. Paper audit 1's required changes.**
- **R1 (Prop. 5.1(b), second statement): APPLIED; MATHEMATICS VERIFIED.** If J = I, the hypothesis gives u directly. Otherwise e ∈ Sp(I∖J) exists
  (I∖J is nonempty and countable). Since a and e have disjoint supports, (1−δ²)^{1/2}a + δe has norm 1 and positive entries, so it lies in Sp(I),
  and C-largeness of cl K gives u^δ ∈ C·cl K with |u^δ_j| ≥ (1−δ²)^{1/2}a_j on J. The set C·cl K is closed, convex and bounded in the Hilbert space
  ℓ²(I), so it is weakly sequentially compact: a subsequence of (u^{δ_n}) converges weakly, and the limit u stays in C·cl K because closed convex
  sets are weakly closed. Coordinate functionals are weakly continuous, so |u_j| = lim|u^{δ_n}_j| ≥ lim(1−δ_n²)^{1/2}a_j = a_j on J. The rest of the
  proof was unchanged and I re-checked it: u/C ∈ cl K gives v ∈ K with ‖C′v − tu‖₂ ≤ (t−1)min_J a_i, hence |C′v_j| ≥ ta_j − (t−1)a_j = a_j. The gap
  is closed. The paragraph after Prop. 5.1 ("finitely C-large for some C ⟺ cl K large") is now fully supported.
- **R3 (L(K)d(K) ≥ 1 when d(K) > 0): APPLIED CORRECTLY** (l. 116 and (3.1)). The restriction avoids the undefined product 0·∞: the proof shows
  d(K) ≥ 1/L(K), so d(K) = 0 forces L(K) = ∞. When d(K) > 0 the inequality holds, also if L(K) = ∞. The inequality is used only in the proof of
  Thm 1.6(a), where d > 0 is a standing assumption; Lemma 3.2 uses only the scaling relations of (3.1). The reduced spacing in (3.1) causes no overfull box.

**3. My optional suggestions 1–4.**
- **1 (abstract):** applied. "compact convex symmetric sets K in the Euclidean unit ball of ℝ^m" is exactly the class of Question 1.4. ✓
- **2 ([Ve] DOI):** applied. The Crossref record (api.crossref.org/works/10.1112/blms.70230) gives W. Verreault, "Plank theorems and their
  applications: A survey", Bull. London Math. Soc., **vol. 58, issue 1, article number e70230**, online 9 Nov 2025, print Jan 2026. So "58 (2026), no. 1,
  Paper No. e70230, doi:10.1112/blms.70230" is correct, and the link points to https://doi.org/10.1112/blms.70230. ✓
- **3 (exact flat-vector value; new paragraph l. 373): PROOF CORRECT, line by line.**
  - Lower bound. In the last display of the proof of Thm 1.6(b), the step before sin x ≤ x gives m^{−1/2} ≤ r(2/m)^{1/2}sin(π/2m), that is,
    r ≥ (√2 sin(π/2m))^{−1}. The underlying covering claim is valid: {θ_j mod π} = {0, π/m, …, (m−1)π/m}, so every real number lies within π/(2m)
    of a grid point.
  - Attainment. Take α = π/(2m) − π/2. Then θ_j − α = (2j−1)π/(2m) + π/2, so |cos(θ_j − α)| = |sin((2j−1)π/(2m))| = sin((2j−1)π/(2m)), because
    (2j−1)π/(2m) ∈ (0, π). This is ≥ sin(π/2m), since the points (2j−1)π/(2m) lie in [π/(2m), π − π/(2m)], where sin is at least its endpoint value
    (concavity and symmetry). Hence, with r = (√2 sin(π/2m))^{−1}, |(Ax)_j| = r(2/m)^{1/2}|cos(θ_j − α)| ≥ (2/m)^{1/2}/√2 = m^{−1/2} = a_j, with equality
    at j = 1 and j = m.
  - Value. Since v ∈ λK means v = Ax with ‖x‖₂ ≤ λ, we get λ_a(K) = (√2 sin(π/2m))^{−1}. With d(K)² = 2/m, λ_a d² = √2/(m sin(π/2m)) ✓.
  - Monotonicity and limit. m sin(π/2m) = (π/2)(sin t)/t with t = π/(2m) ∈ (0, π/4], and sin t/t is strictly decreasing on (0, π/2], because
    tan t > t there. So λ_a d² strictly decreases to (π/2)^{−1}√2 = 2√2/π, it stays strictly above 2√2/π, and its infimum over m ≥ 2 is 2√2/π.
    Hence "2√2/π is the largest constant κ with λ_a(K) ≥ κ d(K)^{−2} for all m ≥ 2" is correct (κ = 2√2/π itself works, with strict inequality).
    "We have not determined L(K)" is honest, and Thm 1.6(b) and (4.3) are unchanged.
  - Numerics (evidence; /tmp/aud2r/flat.py). For m = 2–8, 16, 50 and 1000, maximising min_j|cos(θ_j − α)| over α (a grid of 2·10⁵ points plus bounded
    refinement) reproduces the formula for λ_a to a relative error of at most 2·10⁻¹³. At the paper's α, the 30-digit (mpmath) slack
    min_j(|(Ax)_j| − a_j) is 0 up to 10⁻²⁹. In 50-digit arithmetic, λ_a d² is strictly decreasing for m = 2..2999 and at sampled large m (up to 10⁶,
    where it exceeds 2√2/π by 3.7·10⁻¹³); in double precision two consecutive values first coincide at m ≈ 1.3·10⁵. Values: 1, 0.942809, 0.923880,
    0.915298, 0.910684, 0.907917, 0.906127 for m = 2,…,8, matching my round-0 table.
- **4 (Lemma 2.1 remark, l. 197):** applied. Source l. 61 has "for every $k=1,2,\dots$" and l. 65 has $\sum_{k=0}^\infty2^{-k}a_j^{(k)}$, in the
  fresh copy. ✓

**4. Other changes in REVISIONS.md; compilation; metadata; writing rule.**
- **O3 (notation ⟨u,v⟩, l. 169):** correct. Every later ⟨·,·⟩ is an inner product on ℓ²(I), on ℝ^m or on ℝ^k (Lemma 3.1, the remark after
  Thm 1.6(a), the proof of 1.6(b)). ✓
- **O5 (§7 sentence, l. 497):** correct as a heuristic remark. s_K(a) ≥ 1−δ is attained by compactness, and
  ‖|v| − a‖₂² = ‖v‖₂² + 1 − 2Σa_j|v_j| ≤ 2δ. This gives only |v_j| ≥ a_j − (2δ)^{1/2}, which says nothing when a_j ≤ (2δ)^{1/2}. The sentence makes
  no further claim. (Nit, optional: "adding to v elements of K" could read "combining v with elements of K", since v + w need not lie in K. Not required.)
- **O2 (not applied):** the reasons given are acceptable; I see no ambiguity in context.
- **Compilation:** in /tmp/aud2r/build, 3 × pdflatex give no warnings, no undefined references or citations and no overfull or underfull boxes;
  13 pages. The text of my build is **identical** to that of the committed `main.pdf` (pdftotext diff empty), so the PDF is current; there is no "??"
  in the PDF text.
- **Metadata:** Title unchanged; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; no XMP stream. `\author{\NoCaseChange{Curated by
  Paata Ivanisvili}}`, with no `\address` or `\email`. ✓
- **Writing rule:** company or product names occur only in the acknowledgment line (main.tex l. 500, the last line before the bibliography at
  l. 502), both in the source and in the PDF text. ✓

**Re-review verdict: PASS.** All required changes of both audits are applied correctly, the new proof (exact flat-vector value and the limit
2√2/π) is correct, and no change introduces an error. No remaining required change. (The O5 wording nit above is optional.)
