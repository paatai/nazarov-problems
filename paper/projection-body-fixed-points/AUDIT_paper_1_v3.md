# Paper audit 1, version 3 — `paper/projection-body-fixed-points/` (Paper 94, problem N108)

Curated by Paata Ivanisvili

**Status: COMPLETE** (2026-12-10). Revision 1 confirmed: **PASS** (section "Confirmation of revision 1" at the end).

## Header

- **Date:** 2026-12-10.
- **Role:** Paper Auditor 1 for version 3. I worked independently and adversarially.
- **Audited objects (md5 checked at the start and again at the end; unchanged):**

| object | md5 | remark |
|---|---|---|
| `main.tex` (v3, 1385 lines) | `f804f3f2cd465364d351f963f1387b32` | identical to `main.tex` at commit `19ca333b` |
| `main.pdf` (working tree, 36 pp.) | `93b62e6568aa1ff029f02ced93a3c454` | not committed; the committed PDF (`95bab6a5698412a8788ecbd8e75bf81e`, version 2) is still the one in `HEAD` and was left untouched |
| `STATUS.md` (760 lines, Version 3 section) | `e7ce7a8687c1a45cd0432a1149f15d9b` | |
| v2 `main.tex` (`git show 6d9b5e8b:…/main.tex`, 1108 lines) | `bc6f42de47097d7a4aa83b31e541c8c9` | compared word by word with v3 |
| the 24 files added to `code/` | as in the code table of `STATUS.md` | all 24 md5s and sizes agree (§2.1) |

- **What I read:** `main.tex` v3 in full; `STATUS.md` in full; v2 `main.tex` (word-level diff against v3,
  `code_audit1_v3/worddiff.py`); `AUDIT_paper_1.md`, `AUDIT_paper_2.md` (v1) and `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md` (v2),
  for the preservation of their fixes; in `targets/projection-body-fixed-points/`: `AUDIT.md` (verdicts of the third/fourth and fifth
  passes), `constructor_C.md`, `constructor_D.md`, `audit_hostile_CD.md`, `blind_reconstruction_CD.md`, `constructor_E.md`,
  `audit_hostile_E.md`, `blind_reconstruction_E.md`; the copied code in `code/` (run only from copies in `/tmp`).
  I did not read `constructor_F.md`. A commit made during the audit (`207f8e90`) appended 18 lines to `targets/…/AUDIT.md` after
  its line 208; the first 208 lines are byte-identical to the version the writer used (md5 `ac849f2c1e0c6c296fef8e70cdd1e103`), and I
  used only those.
- **Scratch folder:** `code_audit1_v3/` (my own scripts and their outputs). All builds and verifier reruns were done in `/tmp`.
- **No git writes** were run. I edited only this file and `code_audit1_v3/`; `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/`
  were not modified.
- **Independence:** I did not open `AUDIT_paper_2_v3.md` or `code_audit2_v3/` (they appeared during the audit).

## Verdict

**PASS WITH FIXES.** I found no mathematical error. No theorem, lemma or proposition needs to change, and the certificates prove
what the paper says they prove. I reran every verifier and wrote my own check of the typeset systems against the certificate files;
both succeed. There are two required fixes, both minor wording corrections:

- **F1** (line 773): Remark 4.29(d) concludes "So there are no positive solutions near the cube" from a lowest-weight computation.
  That computation gives this only to leading order. The hostile audit's fix 6 requires the qualifier, and §1.5 (line 208) and
  `STATUS.md` both say it is in the remark, but the remark does not contain it.
- **F2** (line 1283): the version-2 rerun paragraph still begins "For this version". In version 3 this contradicts the paragraph that
  follows it: §9 claims the longest run took about two minutes, but `writer_checks_v3.py` takes about three.

## 1. Mathematics (line by line)

### 1.1 Front matter, Theorems A and A′, scope, §4.11, §8

- **Abstract (line 70):** it now states Theorem A(iii) with n ≥ 5, the at-most-four-atoms corollary, the exclusion of the near-pencils
  with three and four atoms for Π²K = cK, the counts 5n − 3 / 6n − 2, and the slices for five atoms. All agree with the theorems.
- **Theorem A (118–128):** the only change is case (iii), from n ≥ 3 to n ≥ 5. The proof in §4.11 (845–848) is correct.
  Theorem 4.4 leaves case (iii) with n = 1, the types (𝒞_n), and the types (𝒫_n). For n = 1 the exclusion is Corollary 4.11 or
  Theorem B, for (𝒞_n) Corollary 4.11, and for (𝒫₃), (𝒫₄) Theorems 4.28 and 4.33, since (FP) implies (P2) (Proposition 3.1).
  So the remaining types are (𝒫_n) with n ≥ 5. The three cases are mutually exclusive, as before.
- **Theorem A′ (130–134):** (i) is Theorems 4.28 and 4.33. Definition 4.14 is cited, so hypothesis (H) is part of the statement.
  For (ii), K = T⁻¹ΠK is a zonoid, so its generating measure is defined, and with at most four atoms case (iii) of Theorem A cannot
  occur. Both proofs (§4.11) are correct.
- **Scope paragraph (136):** the classification is claimed only for (FP); for (P2) only exclusions are claimed, namely (𝒫₃), (𝒫₄),
  (𝒞_n) and Theorem B. This matches hostile CD fix 1 and the coordinator's verdict.
- **§8, Lemma M (1268–1276):** it is now stated for (𝒫_n), n ≥ 5. The discussion is consistent: Remark 4.5 shows that counting cannot
  prove it, Proposition 4.13 gives only necessary conditions, and Proposition 4.18 reduces it to a finite system. The "converse"
  paragraph correctly says that a (P2) classification would need a (P2) structure theorem.
- **Remark 4.5 (449)** and **the sentence after Proposition 4.13 (600):** correct. Proposition 4.13 is superseded for n = 3, 4 and
  remains a necessary condition for n ≥ 5.

### 1.2 §4.7, the system for (𝒫_n) (lines 602–699)

- **Definition 4.14, (H) and its justification, the normal form (4.15), and (4.16):** checked.
- **Lemma 4.17 (structure of ΠK):** I re-derived it from rules (a)–(c) and Lemma 4.2, expanding μ∧μ bilinearly. The atoms are at
  ±e₃ with mass A₀ and at ±Jp_l with mass A_l. The line parts lie on E₃ and on the great circles through e₃ and Jp_l, and the
  diffuse part W charges no great circle. The planar summands are G₀ and G_l. Under (H), every product of components is accounted
  for.
- **Proposition 4.18 and its proof (655–687):** I re-derived every family by hand: (At₀), (At_l) from the area rule with the support
  values of Lemma 4.17; (L⁰_l), (Lᵖ_l), (Lᵉ_l), read at p_l, e₃ and p_l; (D₀), (D_l), from h_{W′} with M = W + G₀ + Σ G_m.
  - The counts are right: (At₀), (D₀), and N each of (At_l), (L⁰_l), (Lᵖ_l), (Lᵉ_l), (D_l) give 2 + 5N = 5n − 3 equations in
    4 + 6N = 6n − 2 unknowns. The κ-form adds N equations (C_l) and trades c for κ₀, κ₁, …, κ_N, which gives 6n − 4 equations in
    7n − 3 unknowns besides the masses.
  - The positivity rewrites (4.19) are correct. My script checks them with symbolic θ for N = 3, 4 (§2.3).
- **Remark 4.21 (non-coordinate quantities as unknowns)** and **Remark 4.22 (prisms solve the system):** correct. My script checks
  the prisms for N = 3 with free masses at ten random rational points.

### 1.3 §4.8, type (𝒫₃) (lines 701–775)

- **(4.23):** line 710 claims that Proposition 4.18 becomes the twelve conditions under p₁ = e₁, p₂ = e₂, C₀ = C₃, D₁ = C₂,
  D₂ = C₁. This holds exactly for the equations with c. In κ-form, (At₁) and (At₂) differ from −𝒦₁ and −𝒦₂ by ∓4𝒞₁₂, because
  line 689 replaces c by 4A_lσ_l in the general labels, whereas 𝒦_i uses 4A_iσ_i in the labels of §4.8 (`STATUS.md` item 2). All
  other residuals agree exactly. The paper makes no claim about the κ-form residuals, so this is consistent.
- **The 15 residuals (720–722):** they vanish on solutions of (4.23) with the stated signs (𝒦_i = RHS − c, 𝒟_i = RHS − cz_i), and
  𝒞₁₂ − 𝒞₁₃ + 𝒞₂₃ = 0.
- **Closed multipliers (4.24), Theorem 4.25, Corollary 4.27, Theorem 4.28:** the multipliers equal those of `cert_F3.json` and are half
  the blind reconstruction's. The identity holds. Q has 677 monomials with coefficients 2 to 1536 (45, 266 and 366 of degrees 2, 3
  and 4), it is S₃-invariant, and it matches the printed Q₂. It contains 1024 w¹₂w²₃. The proof of Corollary 4.27 (line 754) is
  correct. It allows a, z, d ≥ 0: (L_ij) gives κ_iw^i_j ≥ 4w^j_iw^k_j > 0, so all residuals vanish, while the monomial 1024 w¹₂w²₃
  makes Q > 0. Theorem 4.28 follows.
- **Remark 4.29:**
  - (a) Correct: the prism families solve the κ-form and are zeros of Q.
  - (b) The numbers agree with the blind reconstruction: infeasibility at degree 1 and with one family omitted, and residuals
    ≤ 1.2·10⁻¹⁶ for (A_i), (D_i) alone.
  - (c) Correct: "exactly twice", and Q with 619 and 663 monomials.
  - (d) The computation is correct; I reproduced it exactly. The weight-1 part of 𝒦_i is 16(a_j + a_k + 4w^j_k + 4w^k_j − κ_i), and
    the lowest-weight part of Σ𝒟_i − 8Σℒ_ij after this substitution is the displayed form. d and z cancel, and λ_𝒟 = 16,
    λ_ℒ = −128 at the cube. **But the conclusion "So there are no positive solutions near the cube" does not follow from it.**
    - The displayed form vanishes identically along the prism directions, where only a_m and w^m_j are nonzero.
    - Along these directions the prism families are boundary solutions arbitrarily close to the cube.
    - So the weight-2 form does not dominate the higher-weight terms in a neighbourhood of the cube. The computation shows the
      non-existence only to leading order.
    - The hostile audit of the third/fourth write-ups says this explicitly: its table row 5 says the remark "holds only to leading
      order near the cube", and its fix 6 says 'add "to leading order near the cube"'.
    - §1.5 (line 208, "the near-cube mechanism holds to leading order (Remark 4.29(d))") and the fixes table of `STATUS.md` both say
      the qualifier is in the remark. It is not.
    - The statement itself is true, by Theorem 4.28; the issue is the word "So". → **F1**.
  - (e) (‡) Correct. 𝒟_i ≤ 0 means h_{W′}(e_i) ≤ cz_i, since 𝒟_i = h_{W′}(e_i) − cz_i. With λ_𝒟 = 4A_i > 0 and the other residuals
    zero, the identity gives Q = Σ 4A_i𝒟_i ≤ 0, while Q > 0 at positive points.

### 1.4 §4.9, type (𝒫₄) (lines 776–822)

- **Lemma 4.30:** the hand proof (line 789), which says how each derived quantity scales, is correct and gives the stated factors: ρ_l
  for (At_l); 1/ρ_l for (L⁰_l), (Lᵉ_l), (D_l); 1 otherwise. For N = 3 the second statement gives ρ₁² = θ₂₃/(θ₁₂θ₁₃) and its cyclic
  versions. My script checks the substitution exactly at random rational θ, ρ for N = 3, 4, 5. The lemma is stated only for
  N ∈ {3, 4}, which is conservative.
- **Normal form θ ≡ 1, and the bigrading diag(α, α, t):** correct. Every residual is bihomogeneous with the bidegree used.
- **Theorem 4.31:** 2463 multiplier terms with |coefficient| ≤ 46656. Q has 2229 monomials with coefficients 64 to 420864 in degrees
  3 to 6. It is S₃-invariant, of bidegree (4, 2), matches the printed Q₃, and its only monomials in {a_l, κ_l} or {a₀, κ₀} alone are
  288 a_l²κ_l² and 480 a₀²κ₀². All checked exactly against the typeset system (§2.3).
- **Theorem 4.33:** the proof is correct. The masses are variables of the certificate, so no assumption on them is needed.
- **Remark 4.34:**
  - (a) Correct.
  - (b) The slice certificate has 1731 terms and Q with 2829 monomials. The LP outcomes are labelled `\numerical` or `\failed` as
    hostile E F3 and F7 require.
  - (c) (†) Correct: in all seven certificates of the fifth write-up, every coefficient of the D-multipliers is ≤ 0, with
    P_D = c h_Z − h_{W′}. The sign convention agrees with (e), whose multiplier of P_D = −𝒟_i is −4A_i < 0.

### 1.5 §4.10, n ≥ 5 (lines 824–844)

- **Lemma 4.35:** the proof is correct.
  - ρ exists if and only if (A : B : C) equals the ratio of the square roots of the three products, and Ptolemy's relation
    θ₁₃θ₂₄ = θ₁₂θ₃₄ + θ₁₄θ₂₃ makes this ratio a point of the circle.
  - A/B increases from 0 to 1, so u is unique; ρ is unique, by the log-linear system.
  - The Klein four-group preserves Θ(u). A cyclic shift exchanges A and C, which sends x to 1 − x, and A ≤ C if and only if u ≤ √2.
  - My script checks Ptolemy's relation at 2000 random configurations.
- **Proposition 4.36 (†):**
  - The cross-ratios 441/48841, 81/1681, 25/169, 9/25 and 400/841 are (A/B)² at u = 1/10, 1/4, 1/2, 1, 4/3.
  - The files use q²Θ(u) (stated in line 840). This is equivalent to Θ(u) by Lemma 4.30 with all ρ_l = q, and the condition on
    s_l/ρ_l is invariant under it.
  - diag(α, α, t) does not change θ and makes all five masses 1. Q has 914, 976, 3608, 4350 and 3197 monomials, as stated.
- **The status paragraph:** "dimension four (u and three ratios of the masses)" is right. The labels `\numerical` and `\failed` are
  appropriate, and the paper does not claim an exclusion of (𝒫₅).

### 1.6 Version-2 material

- **v2 → v3 word diff:** 22 hunks (`code_audit1_v3/worddiff.py`). Every one is at a place listed in the change table of `STATUS.md`:
  front matter; abstract; lines 106 and 123; 130–138; 200, 204, 206–210 and 215; 449; 600–848; 1244–1248; 1269, 1272 and 1276;
  1281, 1284–1285 and 1288–1290; four bibliography entries. Nothing else changed.
- **Fixes of the v1 and v2 audits** (`code_audit1_v3/check_v2_fixes_preserved.py`): the 21 v2 fixes stored verbatim are all still
  present, and none of them lost or reverted. There are 16 variant or merged edits (alternatives the coordinator did not choose, or
  merged texts). For each, the counts of Old and New are identical in v2-final and v3, so v3 keeps the v2-final state. The v1 fixes
  are present.
- **§7.6 (1244–1248):** every number agrees with the record: 3.2·10⁻⁵, 1.29·10⁸ and 2.14·10⁸, c ≈ 1.07·10¹³, e^{±9}, 4.2·10⁻¹⁵,
  2·10⁻⁹, 64 to 157 identities, 6 to 96 generators, the box [0.01, 10³] with 2.0·10⁻² and 1.2·10⁻², and the interior-point run of
  20 s with min −3.6·10⁻¹¹ against an unfinished 15-minute default run. "To 6·10⁻¹⁶" bounds the recorded 3.9·10⁻¹⁶ and
  5.9·10⁻¹⁶.

## 2. Certificates, code and my independent check

### 2.1 The files added to `code/`

- All 24 files (17 scripts and data, 7 outputs) have the md5 and size given in the code table of `STATUS.md`.
- 14 of them are byte-identical to their originals in `targets/…/code_D/`, `code_E/`, `code_hostile_CD/`, `code_hostile_E/` and
  `code_blind_CD/`.
- The two declared one-line changes are exactly as stated (diff):
  - `verify_all.py`, line 9: `cert_*.json` → `cert_P*.json`.
  - `cert_verify_hostile.py`, line 23: the path of `cert_F3.json` → the same directory.
- `writer_checks_v3.py` and the outputs are new. Every file is under 1 MB.

### 2.2 Reruns (from a fresh copy `/tmp/a1v3/code_v3`, one thread, `timeout 900`; `code_audit1_v3/rerun_v3.sh`)

| script | time | result | output vs stored |
|---|---|---|---|
| `verify_F3.py` | 1.8 s | VERIFIED | identical |
| `verify_all.py` (seven certificates) | 1.0 s | ALL VERIFIED | identical |
| `verify_cert.py cert_P4.json` | 0.1 s | VERIFIED | identical |
| `cert_verify_hostile.py` | 0.4 s | CERTIFICATE VERIFIED | identical |
| `hv_cert.py` × 7 certificates | 0.4–0.9 s each | all CERTIFICATE VERIFIED | identical (concatenated in the stored order) |
| `verify_independent.py` | 0.2 s | INDEPENDENT EXACT VERIFICATION: PASSED | identical |
| `writer_checks_v3.py` | 187 s | ALL CHECKS PASSED | identical |

All return codes are 0. "Identical" means identical apart from timing lines (`code_audit1_v3/compare_rerun.sh`, `compare_rerun.out`).
The times agree with §9 and with the rerun table of `STATUS.md`, where 187 s is "about three minutes" and "3 min 9 s".

### 2.3 My independent check of the typeset systems against the certificates (`code_audit1_v3/indep_typeset_check.py`)

The script transcribes the formulas from the typeset text of `main.tex` v3 only and imports nothing from `code/`. It uses exact
rational polynomial arithmetic and reads the certificate files as data. **Result: 41 of 41 checks pass ("ALL CHECKS PASSED", 1.5 s;
output `indep_typeset_check.out`).**

- **Part A, (𝒫₃).** Built from the residuals of lines 720–722 and the closed multipliers (4.24):
  - The residuals vanish on the solutions of (4.23), and 𝒞₁₂ − 𝒞₁₃ + 𝒞₂₃ = 0.
  - Σλ_rP_r = Q with 677 monomials, positive integer coefficients in [2, 1536], and 45, 266 and 366 monomials of degrees 2, 3 and 4.
  - Q is S₃-invariant, matches the printed Q₂, and contains 1024 w¹₂w²₃. The prism families are zeros of Q.
  - The 15 multipliers of (4.24) equal those of `cert_F3.json`, and Q equals its stored list.
  - Remark 4.29(d): the weight-1 part of 𝒦_i, the displayed weight-2 form (with no d or z), and λ_𝒟 = 16, λ_ℒ = −128 at the cube.
- **Part B, Proposition 4.18 for general N (lines 656–689).** Rebuilt from the typeset formulas (σ's, γ_l, δ_l, ξ_l, η_l, ζ's, S_l,
  h₃, and the right-hand sides of all families), with general θ and masses:
  - (4.19) holds with symbolic θ for N = 3, 4, and the counts 6n − 4 / 7n − 3 hold for n = 4, 5.
  - Lemma 4.30 holds exactly at random rational θ, ρ for N = 3, 4, 5, with the factors ρ_l, 1/ρ_l and 1.
  - The n = 3 specialization gives the residuals of §4.8, as in §1.3. (At₁) and (At₂) differ from −𝒦₁ and −𝒦₂ by ∓4𝒞₁₂, and all
    twelve equations are identical in c-form.
- **Part C, Theorem 4.31.** `cert_P4.json` checked against Part B with θ ≡ 1 and free masses:
  - The identity holds, with 2463 terms, |coefficient| ≤ 46656, and Q with 2229 monomials in [64, 420864] of degrees 3 to 6.
  - Q is S₃-invariant and bihomogeneous of bidegree (4, 2), and every residual is bihomogeneous. Q₃ is as printed, and the "alone"
    monomials are 288 a_l²κ_l² and 480 a₀²κ₀².
  - The prisms of Remark 4.22 solve all 20 equations and are zeros of Q. Every D-multiplier coefficient is ≤ 0, and the body degree
    of the multipliers is ≤ 2 (≤ 1 for the D's).
- **Part D, slices.** `cert_P4_slice.json` and the five `cert_P5_slice_u*.json` checked against Part B with each file's Θ and all
  masses 1. For N = 4 this is **general θ**, five different matrices Θ(u), which goes beyond `STATUS.md` item 1, where the writer
  checked the typeset system only for θ ≡ 1 and Θ(1).
  - Every identity holds with Q > 0, of sizes 2829, 914, 976, 3608, 4350 and 3197, and the D-multipliers are ≤ 0.
  - Each file's Θ is q²(A, B, C)(u), with the stated cross-ratio and A ≤ C.

So the polynomials P_r of the paper's own typeset systems admit the stored identities with positive Q. The proofs of Theorems 4.28
and 4.33 and of Proposition 4.36 therefore rest on what is printed, not only on the builders' internal systems.

## 3. Claims against the record; markers; scope

- **Credits, §1.5 (line 208):** I checked them statement by statement against the verdicts in `AUDIT.md` (third/fourth and fifth
  passes) and the four audit reports.
  - Who derived what: third, fourth and fifth write-ups.
  - What both passes verified: Lemma 4.17 (with the hostile audits' exact discrete models), the twelve conditions, the 5n − 3 / 6n − 2
    closure, the identity and Theorem 4.28, and, for n = 4, Proposition 4.18 with positivity, Lemma 4.30, the identity of Theorem
    4.31, and Theorems 4.33 and A′(ii).
  - What one pass verified: Lemma 4.35 and the five slices (hostile E), and the slice u = 1 against its own system (blind E).
  - The list of required changes, and Remark 4.34(c) as an observation of hostile E (F5).
  - All of this agrees with the record. The one exception is the clause "the near-cube mechanism holds to leading order (Remark
    4.29(d))", which is true of the remark only after **F1**.
- **Novelty (line 210):** the results are "new as far as we can tell", the method is called classical (Pólya, Stengle, Handelman), and
  the prisms are "known in substance" (hostile CD fix 10). This is appropriate.
- **Markers (line 212):** Remarks 4.29(d) and 4.34(c), Lemma 4.35 and Proposition 4.36 are each from one pass, so † is right. Remark
  4.29(e) is written for this paper, so ‡ is right. I verified (e) by hand (§1.3).
- **Scope:** the classification is claimed only for ΠK = TK, in Theorem A′(ii), the abstract and line 136. For Π²K = cK only
  exclusions are claimed. The same holds in §8.
- **Fixes table of `STATUS.md`:** every listed fix is in the text, except hostile CD 6: "to leading order" is not in Remark 4.29(d)
  (→ F1).
- **Items flagged by the writer (`STATUS.md`, Version 3, items 1–10):**
  1. The typeset system for general θ is now checked independently against five Θ(u) (§2.3, Part D).
  2. Confirmed: the residuals differ by ∓4𝒞₁₂ in κ-form and agree in c-form. The paper's claim (line 710) is the c-form one. No fix
     needed.
  3. The hand proof of Lemma 4.30 is correct.
  4. The markers are right.
  5. "Theorem A′" is a fine name.
  6. The sentence in §9 is accurate.
  7. See §4.
  8. Acceptable.
  9. The credits match the record, except for F1.
  10. Not used, and I did not read it.

## 4. Literature

- **New entries:**
  - [Pól28] (Vierteljschr. Naturforsch. Ges. Zürich 73 (1928), 141–145), [Ste74] (Math. Ann. 207 (1974), 87–97) and [Han88]
    (Pacific J. Math. 132 (1988), 35–62): the bibliographic data are correct.
  - [Zha26] (Y. Zhang, *A solution to Petty's polar projection problem*, arXiv:2611.17926): I checked the record page. The title,
    the author, the number and the subject (Petty's question whether ΠK = λK* forces an origin-centred ellipsoid; the preprint
    proves it for n ≥ 3) are as cited. The arXiv number agrees with the hostile audit of the fifth write-up (its line 308).
- **Neutral treatment (line 106):** the sentence on [Zha26] says the equation differs from (FP) and (P2). The next sentence states that
  all four 2026 preprints are unrefereed as far as the authors know and that no result of the paper depends on them. This is the
  treatment that version 2's audits accepted for [MS26] and [CFLXX26].
- **[CFLXX26] DOI (`STATUS.md` item 7):** the record page of doi:10.5281/zenodo.21828435 is "Version v1" of the preprint by the five
  cited authors, published 6 August 2026. Its PDF is dated 7 August 2026, matching "preprint dated 7 August 2026". …434 is the
  all-versions (concept) DOI shown on the same page. So the bibliography's …435 is the correct DOI of the cited version, and the
  hostile audit's …434 is also valid. **No change required** (see the coordinator section).
- **Unchanged:** [MS26] (arXiv:2609.13517) is still cited as in version 2. The bibliography went from 29 to 33 entries, and all
  citations resolve.

## 5. Build and formalities

- **Fresh build** in `/tmp/a1v3/build_100918`: only `main.tex` copied, four LaTeX passes, non-stop mode, halt on error. Every pass
  ended with return code 0.
  - **36 pages.** 0 errors, 0 warnings, 0 undefined references or citations, 0 multiply defined labels, 0 overfull boxes, and no
    "??" in the extracted text.
  - There are 3 underfull `\vbox` messages while `\output` is active, on the pages shipped as **5, 16 and 34**. `STATUS.md` says
    "5, 16, 33"; the log shows that the third one belongs to page 34, which is a trivial slip in `STATUS.md`. I looked at the three
    pages and nothing is visible.
  - All fonts are embedded.
  - The extracted text of my build is **identical** to that of the working-tree `main.pdf`. The md5 differs only through the
    build-time metadata.
- **Metadata:** Author is exactly "Curated by Paata Ivanisvili", Creator and Producer are empty, and the Title is unchanged.
- **Author line:** line 64 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and line 6 is `pdfauthor={Curated by Paata
  Ivanisvili}`.
- **Acknowledgment:** line 1313 is exactly the required sentence and occurs once.
- **Names:** a case-insensitive search of `main.tex`, the PDF text and all 24 added `code/` files for company, AI-product and tool
  names, e-mail addresses (`@…`) and affiliation words finds only the acknowledgment. One hit, "mathematical", is a false positive.
- **With both required fixes applied** to a copy in `/tmp` (`code_audit1_v3/fixes_v3.py apply`), four passes give 36 pages, 0 errors,
  0 warnings and 0 overfull boxes. Only the two edited sentences change.

## Required fixes

Line numbers refer to `main.tex` md5 `f804f3f2cd465364d351f963f1387b32`. Each Old string occurs exactly once in the file (checked
by `code_audit1_v3/fixes_v3.py check`, output `fixes_v3.out`).

**F1 (Remark 4.29(d), line 773; minor).** The displayed weight-2 form vanishes along the prism directions, where boundary solutions
approach the cube, so the computation excludes positive solutions near the cube only to leading order. The hostile audit's fix 6
requires the qualifier, and line 208 and `STATUS.md` already say the remark states it.

- Old: `So there are no positive solutions near the cube, and`
- New: `So, to leading order, there are no positive solutions near the cube, and`

**F2 (§9, line 1283; minor).** This version-2 paragraph is unchanged from version 2. In version 3, "this version" and "every script
added below" also cover the version-3 items, which were run on one thread, and `writer_checks_v3.py` takes about three minutes. That
contradicts the paragraph's "at most two threads" and "the longest run … took about two minutes".

- Old: `For this version, every script added below was rerun`
- New: `For version~2, every script added in that version was rerun`

## Optional suggestions

- **S1 (line 671):** "These are 5n − 3 polynomial equations". In the c-form, (L⁰_l), (Lᵖ_l), (Lᵉ_l), (D₀) and (D_l) contain
  σ₀ = c/(4A₀) and σ_l = c/(4A_l), so they are polynomial only after multiplying by powers of the positive A₀ and A_l. The κ-form is
  polynomial as written. A possible wording: "These are $5n-3$ equations, polynomial after multiplication by powers of $A_0$ and
  $A_l$, in the $6n-2$ positive unknowns …".
- **S2 (line 820):** "there is a smaller certificate (… $1731$ multiplier terms, $Q$ with $2829$ monomials)". It has fewer multiplier
  terms (1731 against 2463) but a larger Q (2829 against 2229 monomials). Consider "a certificate with fewer multiplier terms".
- **S3 (`STATUS.md` only, not the paper):** the third underfull `\vbox` is on page 34, not 33.

## For the coordinator

1. **F1 and F2** are wording fixes. F2 could also be done by merging the version-2 rerun paragraph into a sentence that names
   version 2; the proposed New is the minimal edit.
2. **The [CFLXX26] DOI:** …435 (the version DOI, which the paper uses) and …434 (the concept DOI, which the hostile audit uses)
   resolve to the same record. I recommend keeping …435, since the citation names the version dated 7 August 2026. Switching to
   …434 would also be correct, but is a matter of preference.
3. Nothing else needs a decision. Theorem A′ and the other flagged items are fine as written (§3).

## Files in `code_audit1_v3/`

| file | purpose |
|---|---|
| `worddiff.py` | word-level diff of v2-final and v3 `main.tex` (output in `/tmp`; summarized in §1.6) |
| `check_v2_fixes_preserved.py`, `.out` | the fixes of the v2 audits (and their revision) against v2-final and v3 |
| `rerun_v3.sh` | copies `code/` to `/tmp` and reruns the seven verifiers (one thread, `timeout 900`) |
| `compare_rerun.sh`, `compare_rerun.out` | rerun outputs against the stored outputs (apart from timing) |
| `indep_typeset_check.py`, `.out` | my independent check of the typeset systems against the certificates (§2.3), 41/41 PASS |
| `fixes_v3.py`, `fixes_v3.out` | F1 and F2 as (name, line, Old, New): uniqueness check and apply-to-copy (36 pp. after both fixes) |

Reproduce: `bash rerun_v3.sh /tmp/a1v3/code_v3 && bash compare_rerun.sh /tmp/a1v3/code_v3 ../code`;
`python3 -B indep_typeset_check.py ../code`; `python3 -B fixes_v3.py check ../main.tex`.

## Confirmation of revision 1

**Result: PASS** (2026-12-10).

**Objects checked.** `main.tex` md5 `28b91cb2a5aebe3754bcf66411d88e6a` (identical to commit `86a4355e`, 1385 lines) and the
working-tree `main.pdf` md5 `4c2dce5598d5d70d3ea793fcdf4c75f0` (36 pp.), compared with the audited `f804f3f2…` (commit `19ca333b`).
The PDF in `HEAD` is still version 2 (`95bab6a5…`). I judged the other auditor's fixes from the diff and the record only; I did not
open `AUDIT_paper_2_v3.md` or `code_audit2_v3/`. No git writes were run.

**(a) My required fixes.** F1 (line 773) and F2 (line 1283) are in place, with exactly the New text I specified.

**(c) Nothing else changed.** `code_audit1_v3/confirm_rev1.py` (output `confirm_rev1.out`) compares the two files. The diff has 8
changed lines and consists exactly of the 11 announced replacements. Each Old occurred once in the audited file, each New occurs once
in revision 1, and applying the 11 replacements to the audited file reproduces revision 1 byte for byte.

**(b) The other nine replacements** are correct and introduce no new error.

- **Item 3, the scope sentence for Theorem B (line 136).** Theorem B (line 140) excludes K = Z + C + I, and K = Z + I with a > 0. Here
  Z is a zonoid generated by a nonzero measure charging no great circle, that is, by μ_d ≠ 0, and C is a strictly convex planar body.
  A zonoid with μ_d ≠ 0, one atom and μ_ℓ carried by at most one great circle is Z(μ_d) + I or Z(μ_d) + Z(μ_ℓ) + I. Z(μ_ℓ) is a strictly
  convex planar body, because μ_ℓ is nonzero and non-atomic. So the new sentence is exactly right. (Theorem B also covers Z + C, which
  has no atom.) The old wording, "the configurations with one atom", overstated it for (P2), which has no structure theorem.
- **Item 4, the credits (line 208).** The new wording matches constructor C's Proposition 2.3: "no (𝒫₃) fixed point near the cube
  with comparable widths (w^i_j ∈ [ε/M, ε], z ≤ ε)". The hostile audit marked it VALID (row 3a). The w^i_j are the support values of
  the planar summands.
- **Item 5, the marker after the proof of Lemma 4.35 (line 832).** Correct. Correction to my §3: the audited file had no marker at
  Lemma 4.35. `STATUS.md` listed it as †, and §3 repeated that. Only the hostile audit of the fifth write-up verified the lemma (line
  208), so † belongs there. It is placed at the end of the proof, as for Proposition 4.36.
- **Items 6–8 (line 208 twice, line 789).** Correct, and consistent with the naming in lines 1245 and 1288–1289. Hypothesis (H) was
  required by the blind reconstruction of the fifth write-up. Remark 4.34(c) is the observation of that write-up's hostile audit (its
  F5), and the same audit's Lemma 5.0 is the symbolic N = 4 rescaling check. The only remaining "second hostile audit / second blind
  reconstruction" (line 204) refers, correctly, to the second write-up.
- **Items 9 and 10 (lines 671 and 820).** These are my suggestions S1 and S2, applied as worded.
- **Item 11, the certificate sentence (line 136).** Accurate. Pólya's theorem [Pol28], Handelman's theorem [Han88] (positive
  combinations of products of the linear constraints of a polytope) and Stengle's Positivstellensatz [Ste74] (algebraic certificates
  of infeasibility) are the standard sources of such identities. The three entries match the bibliography.

**(d) Fresh build.** In `/tmp/a1v3/build_rev1_103845` I copied only `main.tex` and ran four passes, each ending with return code 0.

- 36 pages; 0 errors, 0 warnings, 0 undefined references or citations, 0 multiply defined labels, 0 overfull boxes; no "??".
- The extracted text is **identical** to that of the working-tree `main.pdf`.
- All fonts are embedded. Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer are empty. The acknowledgment
  occurs once.
- There are now 2 underfull `\vbox` messages while `\output` is active, on pages 5 and 6. The audited version had 3, on pages 5, 16
  and 34. Nothing is visible on either page.
