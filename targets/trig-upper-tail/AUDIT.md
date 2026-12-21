Curated by Paata Ivanisvili

# Audit record — target `trig-upper-tail` (N095(b): upper tail for the trigonometric ensembles on 𝕋^m)

## Constructor A (bc-d873605b; eighth pass, rank 3; final 2026-12-21 06:20 PT)
`constructor_A.md` (md5 9e7f096c…, 409 lines) and `code_A/` (checks.py, checks_output.txt). STATUS: PROVED.

**Claims** (every m ≥ 2, cube and ball cutoffs):
- Theorem A: P{N(f_L) > (ν_Λ + ε)V_L} ≤ Ce^{−cL}.
- Theorem B: P{N^{≥δ}(f_L) > (ν_Λ + ε)V_L} ≤ Ce^{−cL^{m/(m−1)}}, using outer probability. This is speed L² = L^m for m = 2.
- Lemma NS: ν_Λ > 0, and E N(f_L) = (ν_Λ + o(1))V_L.

**New tools:**
- Lemma S: a smooth spectral split F = a_L Per_L(q)*W + an independent shell.
- Lemma Q: ∫|H|² over a complex tube is a Gaussian quadratic form, diagonal in the Fourier coefficients. It gives a Chernoff
  bound and joint sup tails with no covariance decay.
- Lemma D: joint densities at separated points, uniformly in L.

**Transplanted:** Propositions E_T and J_T, the flat-face recursion (Lemma 11.1), and Lemmas B, R and M.

**Other claims:**
- Lemma G: the planner's DFT-grid facts are true but unused.
- Remark 6.2 [failed]: the planner's per-cell bound N(F;Q) ≤ C(1+log(M_Q/|F(x_Q)|))^m is false (explicit counterexample).
- Claim B⁺: speed L^m for N^{≥δ}, m ≥ 3, conditional on Lemma U_T^{(k)}, the smallest missing lemma.

**Literature, by the constructor:** NEW AS FAR AS WE CAN TELL.

**Checks launched 06:30 PT:**
- hostile audit A (bc-2aa6367e), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-dbff938c), level 1, from `blind_statements_A.md` (claims Z1–Z4).

**Note:** this and `trig-lower-tail` both propose N095 item (11). Item (11) is now the higher-dimensional lower tail, so these
will be renumbered when recorded.

## Hostile audit A (bc-2aa6367e; finished 07:02 PT)
`audit_hostile_A.md` (md5 17113b8d…, 325 lines) and `code_audit_A/` (audit_checks.py, audit_output.txt; evidence only). It audited
`constructor_A.md` md5 9e7f096c… (unchanged) and opened no blind file.

**Verdict: VALID WITH FIXES (all minor).**
- VALID: NS, S, Q (with Q4 and Q5), P_T and D, B/R/M, G, E_T, T_k and J_T, Lemma 11.1 with the boundary family, and Theorem A
  (m = 2 and m ≥ 3, speed L).
- The Remark 6.2 counterexample is VALID, re-derived and re-checked numerically.
- Theorem B (speed L² for m = 2, L^{m/(m−1)} for m ≥ 3): VALID WITH FIX F1.
- B⁺: valid as a conditional statement (it needs U_T^(k) for 2 ≤ k ≤ m − 1); U_T^(k) is correctly stated as open.

**Priority findings:**
- The split is exact in law for every L, for both cutoffs.
- Lemma Q uses no independence: every joint event reduces to one quadratic form, diagonal in the Fourier coordinates, with
  spectrum in [0, β]. The tube identity checks numerically to 1e−15.
- Lemma D is uniform in L and in the number of points; D_* must be large, which the lemma allows.
- The means come from packing, for both cutoffs.

**Required fixes:**
- F1: Theorem B passes to f_L for an outer probability without justification. Fix: N^{≥δ} is upper semicontinuous on the open,
  full-measure set of polynomials with 0 a regular value, hence measurable.
- W1: the sheet text needs "with C independent of L".
- W2: the sheet's header paragraph still says both trigonometric tails are open. To be merged with item (13), now recorded.

**Cosmetic:** C1–C4.

**Literature:** NEW AS FAR AS WE CAN TELL (nine searches).

F1, C1–C3 and W1 sent to the constructor (bc-d873605b) for a version 2 at 07:11 PT. The verdict waits for blind A (bc-dbff938c).

## Blind reconstruction A (bc-dbff938c; level 1; finished 07:12 PT)
`blind_reconstruction_A.md` (md5 6de231a3…, 597 lines) and `code_blind_A/` (arxiv_search.py and quadform_check.py with outputs;
evidence only). The reading record is §1; no forbidden file was opened.

**Verdicts:**
- Z2: VALID, with its own proof, for every m ≥ 2 and both cutoffs (the cube with L ∈ ℕ, the ball with real L ≥ 1).
- Z3: VALID for outer probability (it does not claim measurability), at speed L² for m = 2 and L^{m/(m−1)} for m ≥ 3.
- Z1: VALID by citation (NS16 Theorem 1 with Appendix C.2, and Theorem 3; its own tameness check for the ball).
- Z4: NEW AS FAR AS WE CAN TELL for Z2 and Z3; Z1 is KNOWN (NS16).

**Its route:** no covariance is ever summed.
- The sharp cut-off is sandwiched between smooth majorants and minorants, with Poisson summation (Lemma 4.1).
- A finite-range decomposition puts the sharp cut-off into a remainder that is controlled by exact Fourier diagonalization
  (Lemma 6.2).
- A deterministic bound from the degree controls the components that meet the grid hyperplanes (Lemma 3.1).
- The rest: flow stability, quasi-components, minimal faces, joint tails of face counts (Proposition 5.1), the summation lemma
  (Kostlan Lemma 7.1(i), reproved) and Hoeffding over colourings.

**Weak points it lists:**
- the NS16 mean bound;
- measurability for cubes in tori, which is extended without proof (the audit's F1 fix settles it);
- Proposition 5.1;
- the parameter order through Lemma 6.1(d);
- non-effective constants.

## Coordinator verdict (2026-12-21 07:14 PT)
**VERIFIED: Theorem A (upper tail at speed L, every m ≥ 2, cube and ball cutoffs) and Theorem B (components of diameter ≥ δ/L at
speed L² for m = 2 and L^{m/(m−1)} for m ≥ 3).**

**Both checks pass:**
- Hostile audit: VALID WITH FIXES (F1, a measurability step in Theorem B; W1 and W2, sheet text; C1–C4, cosmetic).
- Blind (level 1): Z1–Z3 VALID with its own proofs and its own route; Z4 NEW AS FAR AS WE CAN TELL.
- The constructor, the audit (nine searches) and the blind (15 arXiv queries and 3 web searches) agree on novelty.

**Records:**
- N095 sheet item (14), the next free number (the constructor proposed (11)). It is the constructor's §14 text in the notation of
  item (13), with W1 ("with C independent of L"), the sentence "With (13), the count concentrates at speed L in both directions",
  and the optional "(whose hypotheses hold for both cutoffs)".
- Proof in brief: the constructor's text, plus the audit's F1 measurability argument (N^{≥δ} is upper semicontinuous on the open
  full-measure set where 0 is a regular value) and one sentence on the blind's route.
- Credit: the constructor's text, unchanged.
- W2: the header paragraph and the Answer box, merged with item (13).
- "Still open": the upper tail at the natural speed L^m, with its reduction to a torus analogue of Lemma U.
- Audit line, and `problems.yaml`.

**Not recorded:** B⁺ (speed L^m for m ≥ 3, conditional on U_T^{(k)}).

The constructor's version 2 (F1, C1–C3, W1; requested 07:11 PT) will be confirmed by the auditor. The record does not depend on it.

## Constructor A, version 2 (bc-d873605b; 2026-12-21 07:13 PT)
`constructor_A.md` md5 c4e5490c…, 424 lines. Version 1 is commit 9dea9766 (md5 9e7f096c…, 409 lines); the diff is 21 insertions
and 6 deletions, in this file only, with a changelog at the end. By the constructor's account it applies F1, C1, C2, C3 and W1 in
the audit's wording, and nothing else.
- F1: a new paragraph in §10, "Measurability of N^{≥δ}". The set of polynomials with 0 as a regular value is open and of full
  measure. On it, nearby zero sets are normal graphs, so component diameters converge and N^{≥δ} is upper semicontinuous, hence
  measurable. "Outer probability" is dropped from Theorem B (§10 for m = 2, §11 for m ≥ 3).
- C1: NS16 tameness is §1.2.6, the seminorm is §1.2.3, controllability is §1.2.5.
- C2: "= 16^m e^{4m} n" becomes "≤", since |U_e| = (4π)^m.
- C3: "by the proof of [KL] 8.4".
- W1: the proposed sheet text says "with C independent of L" (already on the sheet).
W2 (header text) was applied by the coordinator to the sheet; C4 was not applied. The constructor did not read the blind files.
Confirmation requested from the hostile auditor (bc-2aa6367e) at 07:18 PT, against commit 9dea9766.

**Version 2 CONFIRMED** by the hostile auditor (bc-2aa6367e) at 07:19 PT; the record is "Confirmation of version 2" in
`audit_hostile_A.md`, now md5 bf6a74e1…, 349 lines.
- The auditor compared the files with git diff against 9dea9766 and a word-level diff. The changes are six modified lines and 15
  new lines (the measurability paragraph and the changelog).
- F1 (its option (a)), C1, C2, C3 and W1 are applied as specified, and nothing else mathematical changed. Theorem B (m = 2 and
  m ≥ 3) now uses the ordinary probability; the remaining [CB] (B11) mentions do not concern Theorem B.
- Verdict on version 2: VALID. The changelog is accurate.

Target closed.
