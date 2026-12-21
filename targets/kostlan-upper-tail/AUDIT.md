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

## Hostile audit A (bc-d9ad4f6d; final 2026-12-21 04:41 PT)
`audit_hostile_A.md` (md5 cf5ba8ed…, 388 lines) and `code_audit_A/` (four scripts, all files under 25 KB). Audited version:
`constructor_A.md` md5 16cc21d1…, 681 lines (unchanged at 04:40 PT). The auditor did not read `AUDIT.md`, the blind files or the
analytic target.

**Verdicts:** no gap found.
- Theorem A₊ (m = 2, speed √n): **VALID**. Corollary A₊1 (two-sided at speed √n): **VALID**, given sheet item (8); with Theorem C it
  extends to every m ≥ 2.
- Theorem B′_K (m = 2, components of diameter ≥ δ/√n at speed n): **VALID WITH FIX F1** (a dependency statement; the proof is complete).
- Theorem C (every m ≥ 2, speed √n) and Theorem B″ (m ≥ 3, large components at speed n^{m/(2(m−1))}): **VALID WITH FIX F2** (a
  constant depending only on m).
- §12.10 (full speed n^{m/2} for m ≥ 3, conditional on Lemma U_K^{(k)}): valid as a conditional statement; Lemma U_K^{(k)} is open.
- Items: Lemma K, (5.1)–(5.2), Lemma N; Proposition E_K, Lemma 6.1; Propositions J_K, J_K^mix; §§8–9; §10 assembly, parameter order
  and antipodal symmetry: all VALID. In §12 the change lists 12.7 and 12.8 are complete; (E1_k), (E3) and (iii′) were re-derived. The
  exponent n^{m/(2(m−1))} is correct: the slowest events, (E1_{m−1}) and (iii′), run at speed |J|^{1/(m−1)} with |J| ≍ n^{m/2}.

**Required fixes** (minor):
- F1 (§11, ledger row 12): Theorem B′_K still uses the one-chart mean C₁(√2) of Proposition J_K, through Lemma 9.4 and (s2), and n₀ keeps
  n_J(√2); the sentence "Proposition J_K and Lemma H are not used" is replaced (wording in the audit).
- F2 ((12.4), (E1₁), (s1_m)): admissibility is defined at the arc midpoints but (12.4) counts face centres, which are within 1/(2√n);
  so 𝒢^{(1)} is (3/2)^m A_𝒢-admissible, and θ_E, C_E are evaluated at that constant.
- F3 (§2): arXiv:2501.10226 is by Ancona, Gass, Letendre and Stecconi; the statement that concentration for Kostlan polynomials is not
  known in either direction is Rivera–Vanneuville §1, not Lakshmi Priya; add McAuley arXiv:2601.04002.

**Novelty:** NEW AS FAR AS WE CAN TELL (seven web searches, 25 arXiv queries; the closest papers read in the source). Nothing covers the
upper tail near the mean for Kostlan's ensemble; the rarefaction bounds (Gayet–Welschinger, Diatta–Lerario, Ancona) concern counts of the
order of the maximal count. New are the Kostlan-specific inputs replacing stationarity (Lemma K, Lemma N, the uniform one-cell
estimates, the face recursion with Lemma T_k, Lemma H_a); the mechanism is that of sheet items (5)–(6).

**Numerics (evidence only):** an adversarial test of Lemma K (the first inequality is attained only at δ = 0; the second holds with
margin about e^{−(13/3)ρ²}, matching a small-angle computation); (N3) off-diagonal covariance entries at most 1.4·10⁻¹⁴ times the
Lemma K bound; the mean number of zeros on one arc 0.312 against the Kac–Rice value 0.318.

## Coordinator verdict (2026-12-21 04:43 PT)
**VERIFIED: Theorems A₊, B′_K, C, B″ and Corollary A₊1** (with F1, F2; §12.10 stays conditional and is not recorded as proved). Hostile
audit A: no gap, fixes F1–F3 (a dependency statement, a constant depending only on m, citations). Blind reconstruction A (level 1):
U1–U4 VALID with complete proofs of its own along the same outline, and U5 NEW AS FAR AS WE CAN TELL. Both checks pass.
- Recorded on the N095 sheet as item (10) (the auditor's text, renumbered because item (9) is now the analytic upper tail) and in
  `problems.yaml`. For Kostlan's ensemble on S^m, every m ≥ 2: the upper tail at speed √n, so with item (8) two-sided concentration at
  speed √n; components of diameter ≥ δ/√n at speed n for m = 2 and n^{m/(2(m−1))} for m ≥ 3. The disk stays half: speed n^{m/2} for all
  components is open (for m = 2 it is the Kostlan analogue of Lemma U), and the trigonometric ensemble is open in both directions.
- Credit: the mechanism of the verified Bargmann–Fock items (5)–(6), run on the finite-range decomposition of item (8); Rivera–Vanneuville
  for the earlier openness statement; Gayet–Welschinger, Diatta–Lerario and Ancona for low-degree approximation.
- Fixes F1–F3 sent to the constructor (bc-af724f07) for version 2.

Constructor A version 2 (04:47 PT): `constructor_A.md` md5 677e13fc…, 686 lines (bc-af724f07, stamped 04:45 PT), applying F1–F3 of
hostile audit A in the audit's wording and nothing else, per the constructor (12 insertions, 7 deletions against version 1, commit
aacf8582). In ledger row 12 the fix replaces the quoted phrase and keeps the unflagged clause "3 for the grid arcs". Confirmation
requested from the hostile auditor (bc-d9ad4f6d). The verified record above is unchanged.

Constructor A version 2 CONFIRMED by the hostile auditor (bc-d9ad4f6d) at 04:50 PT (§13 "Confirmation of version 2" in
`audit_hostile_A.md`, now md5 93dede0e…, 410 lines): F1–F3 applied exactly as specified, nothing else changed. Keeping "3 for the grid
arcs" in ledger row 12 is correct (Proposition E_K is applied to the δ-grid arcs in §11(iii)), and the McAuley sentence is the audit's
F3 description word for word. Optional and not applied: the proof of (12.4) could state F2's one-line reason δ(c_e, c_G) ≤ 1/(2√n).
Target closed.
