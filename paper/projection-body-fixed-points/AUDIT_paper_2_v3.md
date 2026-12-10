# AUDIT (paper audit 2, version 3) — Paper 94, `paper/projection-body-fixed-points/`

Curated by Paata Ivanisvili.

- **Audited:** version 3 `main.tex`, md5 `f804f3f2cd465364d351f963f1387b32` (1385 lines; identical to the file in commit
  `19ca333b`), and the working-tree `main.pdf`, md5 `93b62e6568aa1ff029f02ced93a3c454` (36 pages; not committed — the committed
  `main.pdf` is the version-2 PDF, md5 `95bab6a5698412a8788ecbd8e75bf81e`; neither was overwritten or deleted). Both md5s checked
  at the start of the audit (2026-12-10, 09:45 UTC) and again at the end (10:31 UTC): unchanged. Two coordinator commits appeared
  during the audit: `207f8e90` (10:04 UTC, recording an unaudited sixth pass) and `3145a17e` (10:19 UTC, committing the parallel
  paper audit; I saw only its commit subject and file list). Neither touches `main.tex`, `main.pdf` or `code/`.
- **Read:** `main.tex` (version 3, in full); `STATUS.md` (Version 3 section; md5 `e7ce7a8687c1a45cd0432a1149f15d9b`, identical to
  the committed file); version 2 `main.tex` (`git show 6d9b5e8b:…`, md5 `bc6f42de47097d7a4aa83b31e541c8c9`), with a full diff
  against version 3; the required fixes of the four earlier paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`,
  `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`); the verified record `targets/projection-body-fixed-points/AUDIT.md` (through
  "Coordinator's verdict, fifth pass") and its supporting files `constructor_C.md`, `constructor_D.md`, `constructor_E.md`,
  `audit_hostile_CD.md`, `blind_reconstruction_CD.md`, `audit_hostile_E.md`, `blind_reconstruction_E.md` (and their code folders,
  read only). `constructor_F.md`, `code_F/` and the sixth-pass audit files were not used.
- **Not read:** the parallel auditor's report and code folder for version 3. (A file listing showed that `AUDIT_paper_1_v3.md` and
  `code_audit1_v3/` exist; neither was opened, and all later searches excluded them.)
- **Scratch folder:** `code_audit2_v3/` (all scripts and outputs of this audit; exact integer/rational arithmetic; no imports from
  `code/`, `code_D/`, `code_E/` or any other project folder; file list and md5s at the end).
- **No git writes.** `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` were not edited; the paper's verifiers and the
  build were run from copies in `/tmp`.

## Verdict

**PASS WITH FIXES.**

I found no mathematical error. Every result added in version 3 holds as stated: Lemma 4.17, Proposition 4.18 with the
κ-forms (4.19), the twelve conditions (4.23), Theorem 4.25 with Corollary 4.27, Theorems 4.28, 4.31 and 4.33, Lemmas 4.30 and 4.35,
Proposition 4.36, Theorem A(iii) with n ≥ 5, and Theorem A′. I re-derived the structure of ΠK and every equation independently.
My own exact verifier rebuilds the residuals from the **typeset** equations (Proposition 4.18 and (4.23)) and confirms all eight
certificate files of §§4.8–4.10, including every numerical property the paper states about Q. The item marked ‡ (Remark 4.29(e))
is correct. The paper's verifiers reproduce their stored outputs, the build is clean, and the formalities are correct.

There are **5 required fixes, all minor** (wording, scope and attribution; no statement or proof changes):
- **F1 (Remark 4.29(d), line 773).** The near-cube conclusion lacks "to leading order". The paper (line 208) and `STATUS.md` say this
  fix of the hostile audit CD was applied, but the remark does not contain it.
- **F2 (scope paragraph after Theorem A′, line 136).** "which covers the configurations with one atom" reads, for (P2) alone, as
  excluding every one-atom zonoid. Theorem B covers only μ_ℓ carried by at most one great circle.
- **F3 (credits, line 208).** The third write-up's near-cube exclusion required comparable support values (record: "with comparable
  widths"). The credits state it without that restriction.
- **F4 (Lemma 4.35, line 832).** The lemma was checked by one pass only (the hostile audit E). By the paper's own rule (line 212)
  it needs †, and `STATUS.md` says it carries one, but it does not.
- **F5 (lines 208, 789).** "The second hostile audit" and "the second blind reconstruction" are used for the passes on the fifth
  write-up, but line 204 uses the same phrases for the version-2 passes. Use "of the fifth write-up", as §§7.6 and 9 already do.

I applied all the New texts to a copy in `/tmp` and rebuilt it: four passes, no errors or warnings, still 36 pages.

## 1. Mathematics

### 1.1 Type (𝒫_n), normalization and the structure of ΠK (Definition 4.14, (4.15)–(4.16), Lemma 4.17)

- **Definition 4.14** (lines 604–606) agrees with type (𝒫_n) of Theorem 4.4(iii). For n = 2 the configuration would be (𝒞₂), with
  both atoms on m₁ and L₀ through q₁, so n ≥ 3 is right. The sentence on rich circles (line 608) is correct: any other great circle
  contains at most one atom, meets each charged circle in one antipodal pair (which the non-atomic μ_ℓ does not charge), and is not
  charged by μ_d.
- **Normalization (line 610).** c becomes |det S|c, because Π(λAK) = λ²|det A|A^{−T}ΠK gives Π²(SK) = |det S| SΠ²K in ℝ³.
  diag(α,α,t) preserves the normalization and sends the masses to |α|s_l and |t|s₀. Correct.
- **(H)** (line 616) and its discussion (line 618) are correct: an atom of C₀ at ±u, u ≠ ±p_l, is a further atom of μ, and its
  product with μ_d charges u^⊥. This is the hypothesis under which the blind reconstruction E proved the structure of ΠK and which it
  asked to be stated.
- **The data (lines 620–630).**
  - Positivity holds, since d₀ ≥ |Z|E₃| > 0 and d_l ≥ |Z|p_l^⊥| > 0 (mixed areas are nonnegative, and |D_m|p_l^⊥| = θ_lm a_m).
  - The identifications ζ₀ = |N₀|, ζ_l = |N_l|, η_l = h_{N_l}(e₃), ξ_l = h_{N_l}(Jp_l), H₀ = h_K(e₃) and H_l = h_K(Jp_l) are
    correct.
  - The faces F(K,e₃) and F(K,Jp_l) are translates of C₀ + Σs_l[−p_l,p_l] and D_l + s₀[−e₃,e₃] + s_l[−p_l,p_l]. The other summands
    contribute points, since Z and the planar summands are strictly convex and ⟨Jp_l,p_m⟩ ≠ 0 for m ≠ l. Their areas are A₀ and A_l
    by (4.16).
- **The area rule (4.16)** is correct; it follows by induction from the two-summand case.
- **Lemma 4.17.** I expanded μ∧μ over the 2 + 2N components myself:
  - Two atoms give 4θ_lm s_l s_m at ±e₃ and 4s₀s_l at ±Jp_l.
  - The squares of the line measures give a₀ at ±e₃ and a_l at ±Jp_l.
  - Atom–line products whose circle passes through the atom give 4s_l x_l, 4s_l v_l and 4s₀w_l. The others give the planar parts
    G₀ = 4s₀JN₀ and G_l = 4s_lR_lN_l, which are non-atomic by Lemma 2.6(b) and (H).
  - Everything else is diffuse.
  - The support values h_{G₀}(p_l) = 4s₀(x_l+y_l), h_{G_l}(e₃) = 4s_lξ_l and h_{G_l}(Jp_l) = 4s_lη_l are correct, and so are
    |G₀| = 16s₀²ζ₀ and |G_l| = 16s_l²ζ_l.
  - ΠK is again of type (𝒫_n) and of the form (4.15) with (H), with p_l ↦ Jp_l and the same θ (|Jp_l × Jp_m| = |p_l × p_m|).

### 1.2 The system (Proposition 4.18), the κ-forms (4.19), Remarks 4.21–4.22

- **Atoms of Π²K and the matching (line 682).** Lemma 4.17 applied to ΠK gives the atoms A₀′ and A_l′ and the line parts
  4A₀J((W+G₀)|E₃) and 4A_lR_{Jp_l}((W+Σ_{m≠l}G_m)|m_l). Uniqueness of the decomposition then gives (4.20) with σ = c/(4A), using
  J⁻¹ = −J and the symmetry of C₀ and D_l.
- **(At₀) and (At_l).** I re-derived both from (4.16) with the support values of Lemma 4.17. For example
  A_l′ = |G_l| + 4A₀h_{G_l}(Jp_l) + 4A_lh_{G_l}(e₃) + 4A₀A_l, which is (At_l). Both are identical to the typeset equations.
- **(L⁰_l).** This is the first identity in (4.20) read at p_l, with S_l = |K|p_l^⊥| = h_{ΠK}(p_l),
  K|p_l^⊥ = N_l + α_l[−e₃,e₃] + β_l[−Jp_l,Jp_l] and h_{G_m}(p_l) = θ_lm·4s_mη_m. Identical.
- **(L^p_l) and (L^e_l).** These are the second identity read at e₃ (giving σ_l w_l) and at p_l (giving σ_l v_l). For the left side I
  checked h_W(e₃) = |K|E₃| − A₀ − Σ_m 4s_mξ_m = h₃ by expanding: the mixed s–w terms cancel exactly. Identical.
- **(D₀) and (D_l).** These follow from h_{W′}(u) = |M|u^⊥| − |G₀||⟨u,e₃⟩| − Σ|G_m||⟨u,p_m⟩| with M|E₃ and M|m_l as stated.
  Identical; this uses (4.20) as identities of planar bodies (see §1.3, Remark 4.29(e)).
- **Counts.** 2 + 5N = 5n − 3 equations in 4 + 6N = 6n − 2 unknowns. The κ-form (line 689) has 2 + 6N = 6n − 4 equations in
  4 + 7N = 7n − 3 unknowns plus n masses. The equivalence of the two forms with c = 4A₀σ₀ is correct; positivity of κ comes from
  (4.19).
- **κ-forms (4.19).** Checked by computer algebra for symbolic θ with N = 2, 3, 4 (`symbolic_checks.py` (1)). The check includes the
  positivity rewritings η_l − v_m = z₃ + Σ_{m′≠l,m}v_{m′} and ξ_m − θ_lm w_l = y_m + Σ_{m′≠m,l}θ_{mm′}w_{m′}.
- **Reduction to n = 3.** At N = 2 (masses 1, p₁ = e₁, p₂ = e₂, C₀ = C₃, D₁ = C₂, D₂ = C₁), Proposition 4.18 in c-form is
  **identical** to the twelve conditions (4.23), by a bijection of the equations (`symbolic_checks.py` (2), (2′)).
- **Remark 4.21.** Correct, and consistent with the reconciliation in the record (hostile audit E, F1). For n = 3 all reading
  directions are coordinate directions, since Jp₁ = e₂ and Jp₂ = −e₁.
- **Remark 4.22 (prisms).** For N = 2, 3, 4 the prisms solve all residuals of the κ-form with κ₀ = 0 and c = 16s₀A₀
  (`symbolic_checks.py` (4)). There κ₁s₁ = a₀ + 4Σ_{m≠1}s_mx_m + 4Σ_{m<m′; m,m′≠1}θ_{mm′}s_ms_{m′} (and likewise for each l),
  which is positive.
- **Remark 4.29(a) and Theorem 4.31.** Q vanishes on the prisms, for n = 3 and n = 4 (§2).

### 1.3 Type (𝒫₃): (4.23), residuals, (4.24), Theorem 4.25, Corollary 4.27, Theorem 4.28, Remark 4.29

- **Setup and (4.23).** The normalization (line 702) and the notation are correct. "(A_i) states that the face of ΠK with normal e_i
  has area c" is right (s_i = 1).
- **Residuals.** The four families (lines 720–722) are exactly the κ-form of (4.23) (`p3_check.py`, first 12 lines):
  - 𝒦_i = rhs(A_i) − c and 𝒟_i = rhs(D_i) − c z_i, with c = 4A_iσ_i;
  - ℒ_ij = κ_iw^i_j − rhs(L_ij);
  - 𝒞_ij = A_iσ_i − A_jσ_j.
- **The vanishing sentence (line 724).** I checked the cancellation of 16σ_iz_i(w^i_j + w^i_k) and the use of σ_i − κ_i = 4H_i by
  hand.
- **(4.24) and Theorem 4.25.** Exact, from the typeset formulas (§2.1).
- **Corollary 4.27.** Correct: (L_ij) gives κ_iw^i_j ≥ 4w^j_iw^k_j > 0, all residuals vanish, and Q ≥ 1024 w¹₂w²₃ > 0. Theorem 4.28
  follows, since (H) holds for type (𝒫₃).
- **Remark 4.29(b) and (c).** The numbers agree with the blind reconstruction CD: the degree-1 infeasibility and the omitted-family
  infeasibility [numerical], the 1.2·10⁻¹⁶ for the subsystem (A_i), (D_i), and the 619- and 663-monomial certificates. The paper's
  `verify_independent.py` verifies 2Q (677 monomials, coefficients 4..3072) and the 619-monomial certificate.
- **Remark 4.29(d) (†).** The cube is a boundary solution: σ_i = 4, c = 64 and all residuals vanish. With the stated weights:
  - the weight-0 and weight-1 parts vanish;
  - the lowest-weight part of 𝒦_i = 0 is κ_i = a_j + a_k + 4w^j_k + 4w^k_j;
  - the weight-2 part of Σ𝒟_i − 8Σℒ_ij, after substitution, is exactly the displayed 21-term polynomial, with d and z cancelling
    (`symbolic_checks.py` (5));
  - at the cube λ_𝒟 = 16 and λ_ℒ = −128.

  But the sentence "So there are no positive solutions near the cube" (line 773) does not follow from a lowest-weight computation.
  The displayed polynomial vanishes in some directions, for example a = 0 with only w¹₂ nonzero (`symbolic_checks.py` (5′)), where
  higher-order terms decide. The statement itself is true by Corollary 4.27, but as a consequence of this computation it holds only
  to leading order. The hostile audit CD required exactly this qualifier (its fix 6: add "to leading order near the cube").
  `STATUS.md` (line 85) and the credits (line 208: "the near-cube mechanism holds to leading order (Remark 4.29(d))") say it was
  applied, but the remark copies the blind reconstruction's unqualified sentence. **Required fix F1.**
- **Remark 4.29(e) (‡; checked completely).** I re-derived by hand that 𝒟_i = rhs(D_i) − cz_i exactly, with c = 4A_iσ_i. Since
  λ_{𝒟_i} = 4A_i > 0, a point at which 𝒞, 𝒦 and ℒ vanish and 𝒟_i ≤ 0 for all i would give Q = Σ4A_i𝒟_i ≤ 0, contradicting Q > 0.
  The positivity of κ_i still comes from (L_ij). So the algebraic statement is correct.

  The geometric reading "that is, h_{W′}(e_i) ≤ cz_i" is also correct, because rhs(D_i) = h_{W′}(e_i). That identity is derived
  from (4.20) as identities of planar bodies, which hold when the atoms and line parts of Π²K and cK agree. In other words, the
  weakened statement keeps the other matching conditions, as the context implies. Optional suggestion S1 makes this explicit.

### 1.4 Type (𝒫₄): Lemma 4.30, the bigrading, Theorem 4.31, Theorem 4.33, Remark 4.34

- **Lemma 4.30.**
  - The scaling factors in the proof are correct: ρ_l for (At_l); 1/ρ_l for (L⁰_l), (L^e_l), (D_l); 1 otherwise.
  - I checked the lemma symbolically for N = 2, 3 and at random rational θ, ρ for N = 4 (3 trials) and N = 5 (2 trials)
    (`symbolic_checks.py` (3)). The proof does not use N ∈ {3,4}, so the lemma holds for every N (optional suggestion S3).
  - The choice ρ₁² = θ₂₃/(θ₁₂θ₁₃) gives Θ ≡ 1 (`symbolic_checks.py` (3′)).
  - The geometric reading (line 792) is correct.
  - The record confirms that the hostile audit E checked the rescaling symbolically.
- **Line 792 (normal form θ ≡ 1).** The counts are right (20 equations, 29 variables, 25 unknowns plus 4 masses). The S₃
  invariance is evident from the formulas with θ ≡ 1. The bidegrees of all 20 residuals are as stated: At₀ and D₀ (2,2); At_l and
  D_l (3,1); C_l (2,1); L⁰_l and L^e_l (1,1); L^p_l (2,0) (`pn_check.py`).
- **Theorem 4.31.** Every number and property is confirmed from the typeset system (§2.1).
- **Theorem 4.33.** The proof is complete. Proposition 4.18 gives a positive solution of the κ-form; Lemma 4.30 with the explicit ρ
  preserves positivity; Q > 0 at positive points.
- **Remark 4.34(a).** Correct: Q ≥ 288a_l²κ_l² and Q ≥ 480a₀²κ₀² at nonnegative points.
- **Remark 4.34(b).**
  - The body degrees are as stated (≤ 2, and ≤ 1 for D₀, D_l).
  - The method description agrees with the fifth write-up: dual simplex on the symmetry-reduced program, then exact recomputation
    of the optimal basis.
  - The slice certificate is as stated (1731 terms, 2829 monomials).
  - The infeasible bidegrees (2,2), (3,1), (3,2), (3,3), (4,1) are as recorded and are labelled [numerical] (hostile audit E, F3).
  - The sentence on the interior-point solution of the fourth write-up uses the wording the hostile audit E required (F7) and is
    labelled [failed].
- **Remark 4.34(c) (†).** In all seven certificates every multiplier of D₀ and D_l has only nonpositive coefficients (`pn_check.py`).
  With P_D = c h_Z − h_{W′}, the weakened statement follows as in §1.3. It is the hostile audit E's observation (its F5), as line 208
  says.

### 1.5 Type (𝒫_n), n ≥ 5: Lemma 4.35, Proposition 4.36, status paragraph

- **Lemma 4.35.** The proof is correct:
  - θ_lm = |sin(φ_l − φ_m)| is half a chord of the points e^{2iφ}, and Ptolemy gives θ₁₃θ₂₄ = θ₁₂θ₃₄ + θ₁₄θ₂₃.
  - A/B = 1 − 2/(u² + 2u + 2) is increasing from 0 to 1 and (A/B)² + (C/B)² = 1, so u is unique.
  - The 6×4 system for log ρ has rank 4 (the graph K₄ is not bipartite), so ρ is unique.
  - The Klein four-group preserves the three pairs, and a cyclic shift sends x ↦ 1 − x and A ↔ C. A ≤ C if and only if u ≤ √2, and
    all five slices satisfy u ≤ 4/3 < √2.
  - The cross-ratios 441/48841, 81/1681, 25/169, 9/25 and 400/841 and the integer matrices q²Θ(u) = (21,221,220), (9,41,40),
    (5,13,12), (3,5,4), (40,58,42) are correct; I recomputed them by hand and matched them with the `theta` entries of the files.
  - The clause "the common factor is absorbed by ρ ↦ tρ" is redundant, since the six equations fix the scale of ρ (optional
    suggestion S4).
  - The lemma is verified by the hostile audit E only (record: "Lemmas 5.0–5.1"). The blind reconstruction E verified the slice
    u = 1 but wrote that it "could not match the data file's parameter 'u'" to its notation. So by the rule of line 212 the lemma
    needs †, as `STATUS.md` (line 167) itself says. **Required fix F4.**
- **Proposition 4.36 (†).** Correct.
  - 26 equations in 32 unknowns (the κ-form for n = 5).
  - A constant ρ (Θ ↦ q²Θ) multiplies all S_l by one factor, and diag(α,α,t) then makes all five masses 1.
  - The five certificates verify against the typeset system with the files' θ = q²Θ(u), with Q of 914, 976, 3608, 4350 and 3197
    monomials, all positive integers.
  - "Five points of a parameter space of dimension four" is right: the cross-ratio plus three mass ratios, consistent with the blind
    reconstruction E.
- **Status paragraph (line 843).** It agrees with the fifth write-up:
  - the n = 4 experience (slice certificate followed by a free-mass certificate of the same bidegree), labelled [numerical];
  - the free-mass program at fixed u gave no answer within the time box, labelled [failed];
  - the slice u = 1/4 with masses (1;1,2,1,2) is feasible in floating point [numerical], but its exact recomputation has negative
    coefficients (the fifth write-up reports 1807 negative orbit rows), labelled [failed].

  It correctly presents the slices as evidence, not as an exclusion of (𝒫₅).

### 1.6 Theorem A(iii), Theorem A′, the scope paragraph, Remark 4.5, line 600, §4.11, Lemma M

- **Theorem A(iii)** (line 123) now has n ≥ 5. The proof in §4.11 excludes n = 1 and (𝒞_n) by Corollary 4.11, and (𝒫₃), (𝒫₄) by
  Theorems 4.28 and 4.33 via Proposition 3.1. Correct; the three alternatives remain mutually exclusive.
- **Theorem A′** (lines 130–134).
  - Part (i) is Theorems 4.28 and 4.33.
  - Part (ii) follows because case (iii) needs at least five atoms.
  - Both are within the record. The fifth-pass verdict says: "every fixed point ΠK = TK in ℝ³ whose generating measure has at most
    four atoms is strictly convex or a linear image of a prism C × [−1,1]".
- **Scope paragraph** (line 136).
  - The classification (ii) is stated for (FP), and only exclusions are claimed for (P2), as the hostile audit CD's moderate fix
    requires. The description of the finite system, the certificates and their literature is accurate.
  - One clause overstates, for (P2) alone, what Theorem B covers. Theorem B (lines 140–142) treats K = Z + C + I and Z + I, with
    μ_d ≠ 0, C planar and strictly convex, and I a segment: one atom at most, with μ_ℓ on at most one great circle.
  - Under (P2) alone, a zonoid with one atom and line mass on two or more great circles is not covered. The reduction to one rich
    circle in Theorem 4.4 uses (FP), as §8 "The converse" itself says.
  - At line 136 the reader has not yet met "the configurations with one atom" of Theorem 4.4 (they appear at line 138), so the
    clause reads as "all one-atom zonoids". **Required fix F2.**
- **Remark 4.5** (line 449) and the superseding sentence after Proposition 4.13 (line 600) are correct.
- **Lemma M** (line 1269) is now stated for n ≥ 5. The discussion (line 1272) is accurate: the system for a given n, the 26/32 counts
  for n = 5 with the parameter u, the five slices, and what a proof would need [open]. The added sentence in "The converse"
  (line 1276) is correct.
- **§9, line 1281.** The new sentence "No numerical computation enters a proof; the exact expansions … do" is correct. All files in
  `code/` are still smaller than 1 MB (the largest is 295 KB).

### 1.7 Version-2 material

- The diff from version 2 to version 3 touches only the places in the change table of `STATUS.md`:
  - abstract, MSC (14P10) and keywords;
  - the [Zha26] sentence (line 106; text only added);
  - Theorem A(iii), Theorem A′ and the scope paragraph (the version-2 clause on Proposition 4.13 moved into it);
  - §1.5 — lines 200 (Theorem A′ and [Zha26] added to the novelty sentence), 204 and 206 (headings relabelled, "Theorem A with
    n ≥ 3 in case (iii)") and the new paragraphs on lines 208 and 210 (the marker legend, line 212, is unchanged from version 2);
  - the organization sentence; Remark 4.5;
  - the new §§4.7–4.10; the proof in §4.11;
  - §7.6; Lemma M and §8; §9; four bibliography entries.
- **Fixes of the four earlier paper audits.** I extracted all 59 "New" texts of the four earlier paper audits and searched for each
  in version 2 and in version 3.
  - 33 are verbatim in version 2, and 32 of these are verbatim in version 3. The exception is the list of searched works on line
    200, which version 3 deliberately extended by [Zha26].
  - The other 26 were applied in version 2 in different words, or superseded by later audits. For each I located the closest
    version-2 line. 23 of these lines are unchanged in version 3. On the other three (version-2 lines 106, 198 and 1017), a word diff
    shows that version 3 only added text or relabelled a heading.

## 2. Certificates

### 2.1 My exact verifier, built from the typeset equations

The verifier is `code_audit2_v3/spoly.py`, my own sparse polynomial arithmetic with integer and rational coefficients. On top of it:
- `p3_check.py` transcribes (4.23), the residuals of lines 720–722 and the multipliers (4.24) from the typeset text.
- `pn_check.py` transcribes Proposition 4.18 with the κ-form rules of line 689 and the sign conventions of Theorem 4.31.

From the certificate files only the multipliers (and, for `cert_F3.json`, the stored Q) are read. Results (all **PASS**):

| certificate | check against the typeset equations | stated properties confirmed |
|---|---|---|
| `cert_F3.json` | the typeset residuals times the typeset multipliers (4.24) give exactly the stored Q (677 = 677 monomials); the 15 stored multipliers equal (4.24) | 677 monomials; positive integers 2..1536; 45/266/366 monomials of degrees 2/3/4; S₃-invariant; Q₂ equals the typeset formula (45 monomials); monomial 1024w¹₂w²₃; vanishes on the prism families; λ_𝒟 = 4A_i positive; constant terms 16 and −128 at the cube; multiplier degrees ≤ 2 (≤ 1 for 𝒟) |
| `cert_P4.json` | Σλ_rP_r with my P_r has only positive integer coefficients | 2463 multiplier terms, max abs coefficient 46656; Q 2229 monomials, 64..420864, degrees 3–6, single bidegree (4,2); S₃-invariant; vanishes on the prisms; Q₃ as typeset (9 monomials); only pure monomials 288a_l²κ_l², 480a₀²κ₀²; body degree ≤ 2 (≤ 1 for D) |
| `cert_P4_slice.json` | same, masses 1 | 1731 terms, Q 2829 monomials, all positive |
| `cert_P5_slice_u*.json` (5 files) | the file's θ equals q²Θ(u) of Lemma 4.35; Σλ_rP_r has only positive integer coefficients | Q with 914, 976, 3608, 4350, 3197 monomials (u = 1/10, 1/4, 1/2, 1, 4/3) |
| all 7 certificates of §§4.9–4.10 | every multiplier of D₀, D_l has only nonpositive coefficients | Remark 4.34(c) |

Sign conventions:
- For n = 3, 𝒦_i and 𝒟_i are "right side minus left side" and ℒ_ij is "left minus right", as typeset in lines 720–722.
- For n = 4, 5 all residuals are "left side minus right side" with P_{C_l} = A₀σ₀ − A_lσ_l, as stated in Theorem 4.31.

The paper states these conventions correctly, and the certificates depend on them (§2.2).

### 2.2 Sensitivity

`mutation_test.py` perturbs the typeset (𝒫₄) system in five ways. Each perturbation makes the `cert_P4.json` identity fail (a
negative coefficient appears), while the unmutated system passes:
- D residuals written as right minus left;
- an extra 4s₀x₁ in L^e₁;
- 15 instead of 16 in At₂;
- one θ-term dropped in L⁰₃;
- C₂ written with the opposite sign.

So the check really tests the typeset equations and their sign conventions.

### 2.3 Reruns of the paper's verifiers (fresh copy of `code/` in `/tmp`, one thread, 15-minute limit)

- **Results.** Every run exits with code 0 and reports success: `verify_F3.py` 1.8 s, `verify_all.py` 1.0 s,
  `verify_cert.py cert_P4.json` 0.1 s, `cert_verify_hostile.py` 0.4 s, `hv_cert.py` on each of the seven certificates 0.4–0.9 s,
  `verify_independent.py` 0.2 s, and `writer_checks_v3.py` 185 s ("ALL CHECKS PASSED").
- **Stored outputs.** All seven stored outputs are reproduced line for line apart from timing and path lines, including the
  combined `hv_cert_output.txt`. The timings match §9.
- **Sources.** The certificate files are byte-identical to their sources: `cert_F3.json` in `code_D/`, the seven `cert_P*.json` in
  `code_E/`, and `cert_red_sym.txt`, `cert_kappa_2.txt` in `code_blind_CD/`. The verifiers are identical to their sources
  (`code_D/`, `code_E/`, `code_hostile_E/`, `code_blind_CD/`), except the two one-line changes that §9 describes: the
  `cert_P*.json` pattern in `verify_all.py`, and the `cert_F3.json` path in `cert_verify_hostile.py` (from `code_hostile_CD/`).
  I confirmed both by diff.

## 3. Claims versus the record

| paper | record | status |
|---|---|---|
| Theorem A′(i), Theorems 4.28, 4.33: no (𝒫₃), (𝒫₄) zonoid with Π²K = cK | third/fourth and fifth-pass verdicts | ✓ |
| Theorem A′(ii), abstract: ΠK = TK with ≤ 4 atoms ⟹ strictly convex or linear image of a prism | fifth-pass verdict | ✓ |
| (P2) alone: exclusions only (line 136) | hostile CD moderate fix; fifth-pass verdict | ✓ after F2 |
| (𝒫₅) slices are evidence only (abstract, line 136, Proposition 4.36, line 843, Lemma M) | fifth-pass verdict | ✓ |
| (H) stated (line 616) | fifth-pass verdict ("state (H)") | ✓ |
| hostile CD fixes 1–10 and hostile E fixes F1–F8 as listed on line 208 | the two hostile reports | ✓ except hostile CD fix 6 (F1) |
| what each pass verified (line 208): discrete models, enumeration of all products, own verifiers, u = 1 by the blind E, Lemma 4.35 by the hostile E | the four pass reports | ✓ |
| "it also excluded solutions near the cube" (line 208) | "Prop. 2.3 (no (𝒫_3) fixed point near the cube with comparable widths)" | overstated → F3 |
| markers †/‡ (lines 773, 774, 821, 840) | one-pass items | ✓; Lemma 4.35 missing → F4 |
| "the second hostile audit", "the second blind reconstruction" (lines 208, 789) | hostile audit E, blind reconstruction E | ambiguous with line 204 → F5 |
| novelty (lines 200, 210): new as far as we can tell; method classical | hostile CD and E novelty sections | ✓ |
| §7.6 numbers: 6·10⁻¹⁶ (record: 3.9 and 5.9·10⁻¹⁶), 4.2·10⁻¹⁵, 2·10⁻⁹, 64–157 identities, 6–96 generators, e^{±9}, c ≈ 1.07·10¹³, 3.2·10⁻⁵, 1.29·10⁸/2.14·10⁸, about 20 s, −3.6·10⁻¹¹, 15 min, [0.01, 10³], 2.0·10⁻² vs 1.2·10⁻², "runs to the boundary" | blind CD, hostile CD fixes 4 and 7, constructor C, hostile and blind E, record | ✓ |

The paper contains nothing from the sixth pass, which the record lists as unaudited. That is correct for version 3.

## 4. Literature

- **[CFLXX26] DOI.** I queried the DOI record today.
  - `10.5281/zenodo.21828435` is the version DOI and `10.5281/zenodo.21828434` the concept DOI. Both resolve to the same record,
    which has a single version: "Petty's Conjectured Projection Inequality in Dimension Three" by Chen, Feng, Li, Xi and Xu.
  - The record is dated 6 August 2026. The preprint itself is dated 7 August 2026, as the bibliography says (checked in my
    version-2 audit).
  - The bibliography (line 1323, unchanged from version 2) cites the version DOI, which is correct. The hostile audit E quoted the
    concept DOI, which is also valid. **No change needed.** This agrees with both version-2 audits.
- **[Zha26]** (line 1381): Y. Zhang, "A solution to Petty's polar projection problem", arXiv:2611.17926v1, 13 November 2026, math.MG.
  - The abstract asks "whether a convex body in ℝⁿ, n ≥ 3, must be an ellipsoid if its projection body is a dilate of its polar"
    and says "we give an affirmative answer".
  - The paper's sentence (line 106) is accurate. It marks the equation as different from (FP) and (P2), and it is followed by
    "These are 2026 preprints which, as far as we know, have not been refereed; no result of this paper depends on them".
  - "Answers affirmatively" matches the tone used for [MS26] and [CFLXX26] ("gives a proof") and the preprint's own words, so the
    treatment is neutral. The organization behind the d ≥ 4 preprint is still not named.
- **[Ste74], [Han88], [Pól28].**
  - Stengle: Math. Ann. 207 (1974) 87–97, matching its DOI metadata.
  - Handelman: Pacific J. Math. 132 (1988) 35–62, matching its DOI metadata.
  - Pólya: Vierteljschr. Naturforsch. Ges. Zürich 73 (1928) 141–145 — the standard citation (no DOI).

  The sentence "Certificates of this kind go back to Pólya's theorem on positive forms [Pól28] and its extensions [Ste74, Han88]"
  is slightly loose: Stengle's Positivstellensatz is not an extension of Pólya's theorem. Optional suggestion S5.
- **Novelty.** The searched list now includes [Zha26] (line 200). Line 210 claims novelty in line with the hostile audits' novelty
  sections, and it says the certificate method is classical.

## 5. Build and formalities

- **Fresh build** in `/tmp` from `main.tex` alone, four typesetting passes, each with exit code 0: 36 pages.
  - The final log has no errors, no warnings (in particular no undefined or multiply defined references) and no overfull boxes.
  - It reports three underfull `\vbox` at page breaks: page 5 (in the §1.5 novelty paragraph of version 2), page 16 (the statement
    of Proposition 4.18, split across pages 16–17) and page 34 (the §9 file list). These are cosmetic and new in version 3 (version 2
    built without any); no action needed.
  - The text of the PDF I built is identical to that of the working-tree `main.pdf`. The md5s differ only because of build metadata.
- **Author line** (line 64): `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. pdfauthor (line 6) is exactly "Curated by Paata
  Ivanisvili", and the PDF metadata shows this author. Creator and producer are empty. All 18 even pages carry the running head
  "Curated by Paata Ivanisvili".
- **Acknowledgment** (line 1313): exactly the required sentence, character for character, once.
- **No other names.** Apart from the required acknowledgment sentence, no company, product or tool name, e-mail address, URL or
  affiliation occurs in `main.tex` or in the text of the PDF. The only "@" signs are `@{}` in two table specifications (lines 1202
  and 1225).

## Required fixes

Each Old string occurs exactly once in `main.tex` (checked by count). I applied all New texts to a copy and rebuilt it: four
passes, no errors or warnings, 36 pages, the same three cosmetic underfull boxes.

### F1 (minor). Remark 4.29(d), line 773: leading-order qualifier (hostile audit CD, fix 6)

Old:

```tex
So there are no positive solutions near the cube, and \eqref{eq:F3id} is a global version of this computation
```

New:

```tex
So, to leading order near the cube, there are no positive solutions, and \eqref{eq:F3id} is a global version of this computation
```

Reason: a lowest-weight computation does not exclude solutions near the cube by itself; the displayed polynomial vanishes in some
directions. The record requires the qualifier, and line 208 and `STATUS.md` say it is present.

### F2 (minor). Scope paragraph after Theorem A′, line 136: what Theorem B covers under (P2)

Old:

```tex
and neither does any body as in Theorem~\ref{thmB} below, which covers the configurations with one atom.
```

New:

```tex
and neither does any body as in Theorem~\ref{thmB} below, which covers the zonoids with $\mu_d\ne0$, one atom and $\mu_\ell$ carried by at most one great circle.
```

Reason: under (P2) alone, one-atom zonoids whose μ_ℓ charges two or more great circles are not excluded. Only (FP), through
Theorem 4.4, reduces the one-atom case to a single rich circle.

### F3 (minor). Credits, line 208: the third write-up's near-cube result

Old:

```tex
it also excluded solutions near the cube and solutions with symmetric data, special cases
```

New:

```tex
it also excluded solutions near the cube in which the support values of the planar summands are comparable, and solutions with symmetric data, special cases
```

Reason: the record says "Prop. 2.3 (no (𝒫_3) fixed point near the cube with comparable widths)"; constructor C assumes
w^i_j ∈ [ε/M, ε].

### F4 (minor). Lemma 4.35, line 832: missing one-pass marker

Old:

```tex
A cyclic shift exchanges the roles of $A$ and $C$, and $A\le C$ if and only if $u\le\sqrt2$.
```

New:

```tex
A cyclic shift exchanges the roles of $A$ and $C$, and $A\le C$ if and only if $u\le\sqrt2$. \onepass
```

Reason: the lemma was checked by the hostile audit E only (line 208 says so), and line 212 requires † for such items. `STATUS.md`
(line 167) already lists it as †.

### F5 (minor). Lines 208 and 789: unambiguous names for the passes on the fifth write-up

Line 204 calls the version-2 passes "a second hostile audit and a second blind reconstruction". Lines 208 and 789 use the same
phrases for the hostile audit E and the blind reconstruction E. §7.6 (line 1245) and §9 already say "of the fifth write-up".

Old (line 208):

```tex
as the second blind reconstruction required
```

New:

```tex
as the blind reconstruction of the fifth write-up required
```

Old (line 208):

```tex
Remark~\ref{rem:P4}(c) is an observation of the second hostile audit.
```

New:

```tex
Remark~\ref{rem:P4}(c) is an observation of the hostile audit of the fifth write-up.
```

Old (line 789):

```tex
symbolically for $N=4$ by the second hostile audit
```

New:

```tex
symbolically for $N=4$ by the hostile audit of the fifth write-up
```

## Optional suggestions

- **S1 (Remarks 4.29(e), 4.34(c)).** The geometric reading h_{W′} ≤ c h_Z uses (4.20) as identities of planar bodies, that is, it
  keeps the matching of atoms and line parts. One could say so, for example in Remark 4.29(e): "that is, when the atoms and line parts
  of Π²K and cK agree, h_{W′}(e_i) ≤ cz_i …".
- **S2 (Proposition 4.18, line 671).** With σ = c/(4A) the equations are polynomial after multiplication by powers of A₀ and A_l.
  The κ-form is polynomial as it stands.
- **S3 (Lemma 4.30).** The proof and my checks (N = 2, 3 symbolically; N = 4, 5 at random rational data) give the lemma for every
  N ≥ 2. Only N = 3, 4 are used, so "N ∈ {3,4}" is not wrong.
- **S4 (proof of Lemma 4.35).** "and the common factor is absorbed by ρ ↦ tρ" can be deleted: once the ratio condition holds, the six
  equations determine ρ, including its scale.
- **S5 (line 136).** "Pólya's theorem on positive forms [Pól28] and its extensions [Ste74, Han88]" could read "Pólya's theorem on
  positive forms [Pól28], Handelman's theorem [Han88] and the Positivstellensatz [Ste74]".

## For the coordinator

1. **DOI of [CFLXX26].** No decision needed. `…435` is the version DOI and `…434` the concept DOI of the same record. The
   bibliography's `…435` is correct, and the hostile audit E's `…434` is not an error.
2. **F2 and the record's wording.** The fifth-pass verdict and the hostile audit CD say that for Π²K = cK the exclusions of "(𝒫₃),
   (𝒫₄), (𝒞_n) and the one-atom case" hold. "The one-atom case" there means the configuration of Theorem 4.4(iii) with n = 1, that
   is, Theorem B and Corollary 4.11. F2 states this precisely in the paper; the record may want the same reading.
3. **STATUS.md.** It says hostile CD fix 6 is in Remark 4.29(d) (line 85) and that Lemma 4.35 carries † (line 167). Both become true
   once F1 and F4 are applied.
4. **The sixth pass.** It was committed during this audit (`207f8e90`, unaudited) and claims an exclusion of (𝒫_n) for every n.
   Version 3 correctly contains nothing from it. If it is verified, Theorem A(iii), Theorem A′, Lemma M, the abstract and §§4.10, 8
   will need a further version.

## Files in `code_audit2_v3/`

| file | purpose | md5 |
|---|---|---|
| `spoly.py` | own sparse polynomials over ℤ/ℚ with a small expression parser | `9322d238d5808130b3a1cccfbaab4807` |
| `p3_check.py` | (4.23), residuals, multipliers (4.24) from the typeset text; identity (4.26) against `cert_F3.json`; all stated properties | `923d3407d96bf004d56f83f82ac7e6c1` |
| `p3_check_output.txt` | its output (ALL PASS) | `2325a8d75f891dab20b98048946d9e5b` |
| `pn_check.py` | Proposition 4.18 (κ-form) from the typeset text; the seven certificates of §§4.9–4.10; all stated properties | `7a84ff7a558555b0eae2bfc8230af7fc` |
| `pn_check_output.txt` | its output (ALL PASS, about 1 s) | `976a97cc0b4f9cd6efd0c5f3cf635be5` |
| `mutation_test.py` | five perturbations of the typeset (𝒫₄) system | `496d88d555e65ced334db432b8d50a27` |
| `mutation_test_output.txt` | its output (all detected) | `0a44daec2998b295d6bc850a4fe02802` |
| `symbolic_checks.py` | κ-forms, reduction to (4.23), Lemma 4.30, Remark 4.22, Remark 4.29(d) (computer algebra) | `981fe9ca72516efef3b10b0c08e82978` |
| `symbolic_checks_output.txt` | its output (ALL PASS, about 20 s) | `792c242897c0aabadb38f18329eee0b0` |

Run each script from `code_audit2_v3/`. The first three need only the standard library and read the certificate files from
`../code/`. After a final edit of two docstrings, all four were rerun, and their outputs equal the stored ones apart from timing.

Final check (2026-12-10, 10:31 UTC): `main.tex` `f804f3f2cd465364d351f963f1387b32`, working-tree `main.pdf`
`93b62e6568aa1ff029f02ced93a3c454`, committed `main.pdf` `95bab6a5698412a8788ecbd8e75bf81e`, `STATUS.md`
`e7ce7a8687c1a45cd0432a1149f15d9b` — all unchanged; no tracked file was modified by this audit.

## Confirmation of revision 1

**PASS** (2026-12-10, 10:40 UTC).

- **Files checked.** Revised `main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a` (1385 lines), identical to the file in commit
  `86a4355e`. Working-tree `main.pdf` md5 `4c2dce5598d5d70d3ea793fcdf4c75f0` (36 pages). The audited file
  `f804f3f2cd465364d351f963f1387b32` (commit `19ca333b`) was taken from git.
- **(a) My required fixes are in place.**
  - F1 is present in the merged wording "So, to leading order, there are no positive solutions near the cube, and". This has the
    same content as mine.
  - F2, F3, F4 and the three F5 replacements are character for character as I specified.
- **(c) Nothing else changed.** The diff touches lines 136, 208, 671, 773, 789, 820, 832 and 1283. I applied the 11 replacements as
  exact string substitutions to the audited file; each Old string occurred there exactly once. The result equals the revised
  `main.tex` byte for byte (same md5).
- **(b) The other replacements are correct.**
  - §9 (line 1283): "For version 2, every script added in that version was rerun" removes the clash with the version-3 rerun
    paragraph. The rest of that paragraph, including "described below", stays accurate.
  - Proposition 4.18 (line 671): with σ = c/(4A), the line equations and (D₀), (D_l) become polynomial after multiplying by A₀, A_l
    or their squares. The atom equations are already polynomial.
  - Remark 4.34(b) (line 820): the slice certificate has 1731 multiplier terms against 2463, but a larger Q (2829 against 2229
    monomials). So "fewer multiplier terms" is the right description.
  - Line 136: Pólya [Pól28], Handelman [Han88] and Stengle's Positivstellensatz [Ste74] are each attributed correctly.
  - No new error: theorem numbering is unchanged (for example Proposition 4.18, Remark 4.29, Theorem 4.33, Remark 4.34,
    Lemma 4.35). The marker renders as (†) before the end-of-proof box.
- **(d) Fresh build** in `/tmp`, four passes, all with exit code 0:
  - 36 pages; no errors, no warnings, no overfull boxes, no undefined or multiply defined references, no "??" in the text.
  - The only log line containing "warning" is a package's own description line, which the audited build also had.
  - Two cosmetic underfull `\vbox` remain, on pages 5 and 6 (before: three).
  - The extracted text equals that of the working-tree `main.pdf`. PDF Author is "Curated by Paata Ivanisvili"; creator and
    producer are empty.
- **For the coordinator.** `STATUS.md` (revision-1 section, line 14) calls the changed remark "Remark 4.33(b)". In the paper it is
  Remark 4.34(b); Theorem 4.33 is the type-(𝒫₄) theorem. This is a record typo only, and the paper is correct.
- No git writes; only this section was added to this report.
