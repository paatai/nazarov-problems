# AUDIT — kostlan-upper-tail (N095(b), the upper tail for Kostlan's ensemble on 𝕊^m)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 03:36 PT)
`constructor_A.md` (md5 16cc21d1…, 681 lines, final save 03:36 PT) and `code_A/`, by bc-af724f07 (seventh pass, rank 2).
STATUS: PARTIAL.

**Claims** (ν = ν_BF, V_n = vol(𝕊^m) n^{m/2}, N^{≥δ} = components of geodesic diameter ≥ δ/√n):
- Theorem A₊ (m = 2): P{N(f_n) > (ν+ε)4πn} ≤ Ce^{−c√n}; with sheet item (8), two-sided concentration at speed √n.
- Theorem B′_K (m = 2, full speed): P{N^{≥δ}(f_n) > (ν+ε)4πn} ≤ Ce^{−cn}.
- Theorem C (every m ≥ 2): P{N(f_n) > (ν+ε)V_n} ≤ Ce^{−c√n} (written as changes to the m = 2 proof).
- Theorem B″ (m ≥ 3, reduced speed): P{N^{≥δ}(f_n) > (ν+ε)V_n} ≤ C exp(−c n^{m/(2(m−1))}) (written as changes).
- Conditional, not claimed: large components at full speed n^{m/2} for m ≥ 3, on Lemma U_K^{(k)} (exponential joint tails of
  component counts of the k-dimensional Kostlan ensemble in separated O(n^{−1/2})-boxes); for m = 3 this is the same lemma that
  would give speed n for all components when m = 2, the Kostlan analogue of the open Lemma U.

**Route:** the mechanism of the verified Bargmann–Fock Theorems B and B′ (`targets/nodal-concentration-bf/constructor_B.md`),
with the cells, charts and finite-range cut-off of the verified Kostlan lower tail (`targets/kostlan-lower-tail/`). New
Kostlan-specific inputs replace stationarity: Lemma K (complexified kernel in centred gnomonic charts, uniform in n), Lemma N
(uniform complex suprema, joint densities), Propositions E_K, J_K, J_K^mix and Lemma 9.7; the means come from the global NS16
mean plus a frame bound. For m ≥ 3: Lemma T_k (Jordan–Brouwer plus refined Bézout), a face recursion and Lemma H_a.

**Novelty:** new as far as the constructor can tell (about ten searches); the rarefaction results of Gayet–Welschinger,
Diatta–Lerario and Ancona concern counts of the order of the maximal count, and Aguirre–Nguyen–Wang treat m = 1.

**Numerics (evidence only):** Lemma K's ratio ≤ 0.319 over 2·10⁵ trials; (N3) with a factor ≥ 8 to spare; the covariance formula
matches the coefficient law to 3·10⁻¹⁴; mean number of arc zeros 0.3177 against the exact 1/π.

**Checks launched (2026-12-21 about 03:41 PT):**
- hostile audit A (bc-d9ad4f6d), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-7c0f4b39), level 1, from `blind_statements_A.md` (claims U1–U5), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

## Blind reconstruction A (bc-7c0f4b39; level 1; final 2026-12-21 04:37 PT)
`blind_reconstruction_A.md` (md5 a15eb4ae…, 577 lines) and `code_blind_A/` (literature-search scripts and a lemma check, evidence
only). Reading record: the brief, ROLES.md, the N095 sheet, the verified `targets/nodal-concentration-bf/constructor_B.md` and
`targets/kostlan-lower-tail/constructor_A.md` (cited as BF-B and KLT) with their `AUDIT.md`; no forbidden file opened (a read-only
`git status` at the end showed the names of the auditor's new files, none opened). Two save stamps that had been written as later
times were corrected to the actual save times, and the correction is recorded in the file.

**Verdicts:** U1, U2, U3, U4 **VALID** (own complete proofs, §§3–10, modulo the cited KLT, NS16 and standard statements listed in its
§2.2; U2 and U4 hold for the outer probability unless N^{≥δ} is measurable, as in BF-B (B11)). U5 **NEW AS FAR AS WE CAN TELL**.

**Route:** KLT cells, with comparison of f_n against the finite-range truncation F_r in face charts (KLT 9.1) and Hoeffding's
inequality over colour classes. The level ν comes only from the global NS16 mean (superadditivity and antipodal symmetry) plus a
collar term O(s^{m−1}) per cell; no Kac–Rice, no local limit. Cell counts have joint tails exp(−ck^{1/m}), from the refined Bézout
count (d−2)^m for Taylor polynomials in complexified centred charts, a Borell–TIS event and a near-critical grid event with a
Gershgorin density bound; truncation at a fixed level then gives speed |J|^{1/m} ≍ √n, the bottleneck for U1 and U3. Components that
meet cell boundaries, and those of diameter ≥ δ/√n, are injected into faces of dimensions 1, …, m−1 of box complexes (a minimal-face
lemma); a d-face has tails exp(−cl^{1/d}) and arcs have exponential tails by Jensen's formula, which gives speed n^{m/(2(m−1))}, that
is n for m = 2. Stationarity is replaced by the exact kernel (z·w)^n in centred charts, Gershgorin bounds for normalised values and
gradients, and a new decorrelation lemma for n^{−1/2}∇G_r (Lemma 3.4).

**Novelty (U5):** two arXiv API passes (38 queries), the full text of McAuley (arXiv:2601.04002) and all 164 works citing NS16 in an
open citation index. Nearest results: two-sided exponential concentration for Laplace eigenfunctions (Nazarov–Sodin 2009,
Rozenshein, Priya); lower-tail or super-polynomial bounds for stationary Euclidean fields (Rivera–Vanneuville, Beliaev–Muirhead–Rivera,
McAuley's Corollary 2.5); Kostlan rarefaction far above the mean (Gayet–Welschinger, Ancona, Diatta–Lerario, Bayraktar–Karaca). None
gives a Kostlan upper tail at (ν + ε)V_n.

**Weakest points (blind's own list):** Lemma 3.4 is a new kernel computation for the gradient of G_r (numerics check only its last
step); KLT 8.1–8.2 and 10.1–10.2 are used on enlarged cubes, justified by inspecting their proofs; the planar tall/short lemma is
transplanted to dimension k ≥ 3 (Jordan–Brouwer, flow box, refined Bézout); the level ν rests on NS16 Theorem 3; measurability of
N^{≥δ} is not proved.

**Comparison with constructor A (coordinator):** the two routes agree in outline. Both run the verified Bargmann–Fock mechanism on
the cells and finite-range cut-off of the verified Kostlan lower tail, use complexified centred charts with refined Bézout counts in
place of stationarity, take the mean from the global NS16 mean, and handle m ≥ 3 by a face recursion. The blind's uniform estimates
(Lemmas 3.1–3.4, including the decorrelation lemma for the gradient) and its bookkeeping are its own. Coordinator verdict after
hostile audit A (bc-d9ad4f6d, running).
