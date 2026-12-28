# Status — paper/five-conditions

- **Target:** five-conditions (P011-Q2, problem N005). Nazarov, Treil and Volberg asked whether their five conditions for the uniform
  two-weight boundedness of the Haar multipliers are independent. The paper quotes the question verbatim from two places, and both
  quotes were checked against the source texts:
  - the arXiv preprint [NTV97] (arXiv:math/9711209, §10 "Concluding remarks", item 2, p. 35);
  - the journal version [NTV99] (J. Amer. Math. Soc. 12 (1999), no. 4, 909–928, DOI 10.1090/S0894-0347-99-00310-0, §5 "Concluding
    remarks", p. 926).

  All theorem, section and equation locators refer to the preprint.
  **Answer for coefficients ±1: no.** (1.1) and (T1) imply (1.2), and (1.1) and (T2) imply (1.3) (Theorem A). For the arbitrary fixed
  coefficients of the journal version the answer depends on the sequence (Section 8).
- **Paper:** `main.tex` (816 lines) / `main.pdf`, **17 pp.**, "The five conditions of Nazarov, Treil and Volberg for two-weight Haar
  multipliers with coefficients ±1 are not independent". The author line is exactly "Curated by Paata Ivanisvili", with no affiliation, address or e-mail.
  `pdfinfo` reports Author "Curated by Paata Ivanisvili" and an empty Creator and Producer.
- **Build:** three pdflatex passes. The log has no warnings, no overfull or underfull boxes and no undefined references. Auxiliary
  files and `__pycache__` were removed. Every file in this folder is < 1 MB (largest: `main.pdf`, 424 KB).
- (History; confirmed later, see the end of this file) **Status:** **revisions applied, awaiting confirmation by both auditors.** Both paper audits returned PASS WITH MINOR REVISIONS. All
  required changes and most optional ones are applied. `REVISIONS.md` records, item by item, what each auditor asked and what was done.

## Contents and status of the results

Sources are files in `targets/five-conditions/`. "Hostile" and "blind" refer to the audits and blind reconstructions recorded there.
"Paper audits" are `AUDIT_paper_1.md` and `AUDIT_paper_2.md` in this folder.

| Paper item | Statement | Status |
|---|---|---|
| §1.1 | problem; NTV Theorems 0.2–0.3 (preprint numbering); verbatim quotes from the preprint and the journal; the journal's list of five conditions; reading of "the 5 conditions" and "independent" | quotes and the journal's list checked against the texts (paper audit R1 of both auditors) |
| Lemma 2.1, Remarks 2.2–2.3 | exact recursions for K, P, M, N; bounds K² ≤ aM, K² ≤ bN (and the strict versions); readings ⊆/⊊; full-operator forms of (T1); symmetry; scaling and affine invariance | verified (constructor_B Lemma 0; hostile B; paper audits). Remark 2.3(iv) was corrected after paper audit 1 R2: integer translations preserve only the dyadic intervals of length ≤ 1 |
| Lemma 3.1 | one-step identity for B(a,b,K) = ab² − bK/2 + K²/(4a), with an explicit remainder ρ ≥ 0 | verified (constructor_B Lemma 1; hostile B; blind B; paper audits) |
| Theorem 3.2, **Theorem A** | P_J/b_J ≤ (16/3)Q_J + 3T_J − 4s_J; hence (1.1) + (T1) ⇒ (1.2) with constant (16/3)Q + 3T; the mirror | verified (hostile B, blind B, paper audits) |
| Corollary 3.3 | strict reading: M/b ≤ (√T^⊊ + 4√Q)²; constant (160/3)Q + 24√(QT^⊊) + 3T^⊊ (fix F1; the symbol T′ was renamed T^⊊ after paper audit 1 R4) | verified (hostile B F1; blind B; paper audits) |
| Remark 3.4 | the constant cannot be multiplied by any κ < 27/34, already for pairs with any fixed n ≥ 2; in αQ + βT, α ≥ 4 | complete proof in the remark (explicit pairs, evaluated at [0, 2^j)). The remark was sharpened after paper audit 1 O1 / audit 2 O2; the family and the value 27/34 come from blind_reconstruction_B.md; exact window check in `check_theorem1.py` |
| **Corollary B** | uniform boundedness ⟺ (1.1) + (T1) + (T2) ⟺ (1.1) + T_0 bounded | verified (hostile B, blind B, paper audits) |
| Def. 4.1, Lemma 4.2, Def. 4.3 | blocks; gluing; realization by block sequences (closed under unions) | verified (round 1: hostile + blind; paper audits). The proof of Lemma 4.2 was corrected after paper audit 1 R2 so that translations are used only for intervals inside unit intervals |
| Example 4.4 | dyadic logarithm v = w = W: fail-set {1.1}; best constants 12, 12, 96 ln 2 − 48, 96 ln 2 − 48 (strict: 8, 8, 48 ln 2 − 24, 48 ln 2 − 24) | verified (round 1: hostile + blind, sharp constants) |
| Example 4.5 | spine blocks S_{L,η}, with exact constants (fix F3) | verified (round 1: hostile + blind) |
| **Theorem C** | 8 fail-sets realized; all eight truth patterns of (1.1), (T1), (T2) occur (fix F4) | verified (round 1: hostile + blind; hostile B; paper audits) |
| Prop. 5.1, Table 1 | 7 excluded, 8 realized by Theorem C, 17 not decided by Theorems A and C; Table 1 also marks the five sets of Prop. 7.2 (fix F2) | verified |
| Problem 5.2, Remark 5.3 | the open problem (N3); facts from [NTV97] Theorems 3.1 and 3.2, whose proof uses A∞ only through the summation condition (3.1); the claim in [NTV97] §1 is marked as stated without proof; block-form caveat | open problem; remarks verified (paper audits; claims checked against the preprint) |
| §6 | numerical checks of §§2–4 | evidence only |
| Example 7.1, Prop. 7.2 | block v = 1, w = (3/4)t^{−1/4} has fail-set {1.1, 1.2}; mirror; three unions; tally 13 / 7 / 12 | verified (hostile B; blind C1, C2; paper audits) |
| (7.1), (7.2), Lemmas 7.3–7.4 | walks; exact reductions τ₁ = τ₂ + E[γ] and the Φ = K²/s identities | verified (constructor_B Lemma 3.1 and Lemma 1(iii); hostile B; part (a) also proved independently in blind D, Lemma 2; paper audits) |
| Prop. 7.5 | (T2) + V < ∞ ⇒ (T1) with constant T′(1 + √(2V) + 4V), ⊆ reading | verified (hostile B; blind D, which even gets T′(1 + V + √(V² + V)); paper audits) |
| Remark 7.6(i) | Prop. 7.5 fails in the ⊊ reading (explicit two-level pair, ratio 1/ε, V < 1); it fails for every ε < 1/(5 + √2), and no bound ψ(V)·(T2 constant) with ψ bounded on [0,1) holds | from blind_reconstruction_D.md §4. Checked exactly by both paper audits and by `check_section7.py`. The range of ε was added after paper audit 2 O1, with a corrected final clause (see `REVISIONS.md`) |
| Remark 7.6(ii) | V is the quadratic variation of v(I)/w(I) along the w-walk | verified (constructor_B; blind D; paper audits) |
| Prop. 7.7 | Cauchy–Schwarz bounds (i)–(iii) for τ₁; wording after it per fix F5 | verified (hostile B; blind C3c and C §4.2; paper audits) |
| Cor. 7.8 | an (N3) witness has sup 𝔐 = sup 𝔎 = sup Γ = ∞ and V = ∞ | verified (constructor_B Cor. 3.4; hostile B; paper audits); immediate from Props. 7.5 and 7.7 |
| Remark 7.9 | the (N3′) reduction, phrased with block sequences | hostile B (§5, stated informally); blind C confirms the "{T1} ⇒ all 12" part; checked by both paper audits |
| Prop. 8.1, Remark 8.2 | arbitrary coefficients: not independent if 0 < inf λ ≤ sup λ < ∞, independent for a suitable bounded sequence | statements verified (hostile E, blind E, the latter with other examples); written after the paper audits; the printed proofs were read line by line by a second reader (last entry of this file) |

### Section 7: change of status during writing

The task placed the E1 block, its mirror and the three unions, the §3 reductions of (N3), and the (N3′) remark in a separate section,
to be listed here as pending. While the paper was being written, `AUDIT.md` recorded blind checks C and D, and the verdict update of
12:36 PT reads "All round-2 statements planned for the paper are now verified". The paper therefore presents §7 as proved results.
It has no "under verification" wording, and the abstract, §1 and Table 1 use the tally 13 realized / 7 excluded / 12 undecided. After
paper audit 2 R2 the code has no such wording either: `check_pending.py` is now `check_section7.py`.

§7 is still a separate section that the rest of the paper does not use. Blind check D found that Prop. 7.5 fails in the ⊊ reading. So
Remark 2.3(i) claims both readings only for Theorems A and C, Corollary B and Props. 5.1 and 7.2, and §7 says that it uses the ⊆
reading.

The two items that earlier had no independent check, Remark 7.6(i) and the block-sequence wording of Remark 7.9, were checked by both
paper audits.

**To restore the pending presentation, or to remove §7:** delete §7 and `code/check_section7.py` / `.txt`. Then revise these
cross-references:
- the abstract: "13 are realized by explicit examples, and 12 remain undecided" (to: "our examples realize 8");
- §1.2: the sentences "Section 7 realizes five more … which leaves 12 undecided" and "Section 7 also gives exact reductions …";
- §1.4: the last sentence of "Organization";
- Remark 2.3(i): the sentence on readings (mentions Prop. 7.2 and Remark 7.6);
- Table 1: the five "realized*" cells (back to "undecided"), the totals of the right column (to "4 realized, 12 undecided"), and the
  caption;
- the paragraph after Table 1 (mentions Prop. 7.2);
- the sentence after Prop. 7.7 on [VV] and [NTV97, Lemma 3.3] goes with §7.

## Open questions (stated in the paper)
- **Problem 5.2 = (N3):** do (1.1), (1.2), (1.3), (T2) imply (T1)? Equivalently (Theorem A): do (1.1), (1.2), (T2) imply (T1)?
- **12 undecided fail-sets:** {T1}, {T2}, {T1,T2}, {1.2,T1,T2}, {1.3,T1,T2}, and {1.1} ∪ F′ for F′ = {T1}, {T2}, {T1,T2},
  {1.2,T2}, {1.3,T1}, {1.2,T1,T2}, {1.3,T1,T2}.
  - A block-sequence realization of {T1} would settle all 12 (Remarks 5.3(iii) and 7.9).
  - The weaker (N3′) would settle the seven with (1.1) failing (Remark 7.9).
  - Remark 5.3(iii) explains why a pair as in Problem 5.2 does not directly give a block sequence.
  - By Remark 5.3(ii), the unproved statement in [NTV97] §1, that (1.1)–(1.3) are not sufficient, is equivalent to one of {T1}, {T2},
    {T1,T2} being a fail-set.

## Fixes F1–F5 of the round-2 hostile audit (`audit_hostile_B.md` §9)
- F1: Corollary 3.3 (strict reading, constant (160/3)Q + 24√(QT^⊊) + 3T^⊊; the symbol was T′ before paper audit 1 R4) and Remark
  2.3(ii) (full-operator forms of (T1)).
- F2: Prop. 5.1, Table 1, Prop. 7.2 (13 / 7 / 12), and the reductions to (N3) and (N3′) (Remarks 5.3(iii), 7.9).
- F3: Example 4.5 states exact constants: C_{1.2} = 8(1−η)²(1 − (1−η/2)^L)/η, with a diagonal lower bound for the strict (T1).
  There are no approximations such as "≈ 8/η".
- F4: Theorem C, "each of the eight combinations of truth values of (1.1), (T1), (T2) occurs".
- F5: the paragraph after Prop. 7.7. Corollary 7.8 says that (1.1) is not used.

## Credit and novelty
- **Method.** The paper credits the Bellman-function method and the variables (averages, potential K_J) to Nazarov, Treil and Volberg
  ([NTV97], [NTV99]). It calls Lemma 2.1 an exact form of the heuristic computations [NTV97] (7.1)–(7.3), and says that the factor
  K_J + m_J appears there as K_J. The paper does not claim that NTV made an error.
- **Prior partial results** on the independence question:
  - [N]: (1.1) implies neither (1.2) nor (1.3);
  - [VV, §0], citing [NV]: (1.1) and (1.2) together are not sufficient. The paper notes that Theorem C also gives this, through the
    fail-sets {1.3, T2} and {1.2, T1}.
- **Other citations:**
  - [CHMPW]: two-weight characterization for t-Haar multipliers; in their one-weight case with t ∉ (0,1) the positive-operator condition
    is redundant;
  - NTV08, Vuorinen, Lacey–Sawyer–Uriarte-Tuero, Treil, Sawyer (S1, S2), FKP, Buckley;
  - Vasyunin–Volberg, for the exact Bellman function of [NTV97] Lemma 3.3 with α = 1.
- **Novelty:** "As far as we can tell, Theorems A and C and Corollary B are new." Paper audit 1 (§5.6) found no prior statement or proof.

## References
- **Count.** Fourteen items: B, CHMPW, FKP, LSU, N, NTV97, NTV99, NTV08, NV, S1, S2, Tr, VV, Vu.
- **Checks.** The data were checked against the DOI metadata, the arXiv records and a review database.
  - [NTV97] uses the preprint's own title (without "The"), and [NTV99] the journal title.
  - Vasyunin–Volberg: St. Petersburg Math. J. 18 (2007), no. 2, 201–222, per the review database (the DOI metadata list 201–223).
- **Omissions.** Treil: the publisher is omitted under the writing rule. [N] follows the NTV reference list.

## code/ (all exact unless stated; outputs regenerated after the revisions)
| Script | Output | Checks |
|---|---|---|
| `fc_lib.py` | — | the recursions of Lemma 2.1 on step weights; brute-force evaluation from the definitions; exact square-root test |
| `check_identities.py` | `check_identities.txt` | sympy: 33 identities for §§2–4 and 13 for §7; 46 of 46 verified |
| `check_theorem1.py` | `check_theorem1.txt` | 4446 random trees (depth 3–9, six families; 3300 compared with brute force); 513102 identities and 3471030 inequalities (Lemma 2.1, Lemma 3.1 with ρ ≥ 0, Theorem 3.2 and mirror, Corollary 3.3 and mirror); no failure; largest ratio 0.74677. Remark 3.4 spine family on [0,1): 0.744485 / 0.781710 / 0.791016 / 0.793342 = (27/34)(1 − 2^{−n}), attained at [0,1); 4(1 − 2^{−n}) for c = 0. Remark 3.4 on windows [0, 2^m), ε = 2^{−30}: exact formula for P/b at all J_k, exact Q and T; for c = 1/9, n = 6 the ratio is 0.781710 / 0.792567 / 0.793924 / 0.794069 (m = 0, 3, 6, 8), and 0.794066 for n = 2, m = 12; all < 27/34 |
| `check_examples.py` | `check_examples.txt` | Example 4.4 (closed forms at every J_n for L = 6, 10, 14; limits), Example 4.5 (eight blocks), Remark 4.6, Lemma 4.2 |
| `check_section7.py` | `check_section7.txt` | Example 7.1 (floating point: 0.49988 at 24 levels, exact value 1/2); Lemma 7.4, Props. 7.5 and 7.7, Cor. 7.8 on 1608 random trees (682800 exact checks); Remark 7.6(i) for four values of ε (with brute force), including an exact test of whether the ratio 1/ε exceeds 1 + √(2V) + 4V (it does for ε = 1/10, 1/1000, 10⁻⁶, and not for ε = 1/2) |
| `check_section8.py` | `check_section8.txt` | Prop. 8.1(b) and Remark 8.2 in floating point (40 digits): formula (8.1), the constants of the conditions that hold, the growth of (T1), the elementary inequalities |

Run each script with `python3 <script>.py > <script>.txt` from `code/`. `check_theorem1.py` takes about 40 s; the others take under 10 s.

## Writing rule
- **Acknowledgment.** The required acknowledgment sentence is the last line of the text, just before the bibliography. No other place in
  the paper mentions companies, AI labs or software agents.
- **Check.** This was checked after the revisions by a case-insensitive search, over all files in this folder and the PDF text, for
  company, product, AI-lab and publisher names and for names of web services.
- **Sources.** No third-party paper sources are stored here. The preprint, the journal PDF and other sources were kept in /tmp.

## Unresolved
- Problem 5.2 (N3) and the 12 undecided fail-sets: open.
- **[NV] not accessible.** There is no preprint, the review is withheld, and no abstract is available. Paper audit 1 R3 asks to
  confirm that [NV] contains no pair satisfying (1.1)–(1.3) with T₀ unbounded, and I could not confirm this. The paper attributes to
  [NV] only what [VV, §0] says about it, namely that (1.1) and (1.2) are not sufficient.
- **Optional items declined** (reasons in `REVISIONS.md`); either could be added later with complete proofs:
  - paper audit 1 O2: the journal's A∞ remark seems to be contradicted by the glued spine pairs;
  - paper audit 1 O3: Theorem C under the journal's full testing conditions.
- Blind check D also reports a sharper constant T′(1 + V + √(V² + V)) for Prop. 7.5. It is not used; the paper keeps the verified
  constant.

## Audits
- 2026-12-06 12:53 PT: paper audit 1 (bc-340dfa7f…) and paper audit 2 (bc-9f9e8f36…) launched. They are asked to verify exactly the remarks with
  fewer independent checks: 'On the constant' (κ ≥ 27/34, α ≥ 4), rem:V (i) (strict-reading counterexample), rem:N3prime, rem:N3.
  The strict-reading constant (160/3)Q + 24√(QT) + 3T of Theorem A was derived independently by the round-2 hostile audit and blind reconstruction.
- 2026-12-06 13:24 PT: paper audit 1: PASS WITH MINOR REVISIONS (mathematics checked by hand and exact code, incl. Remarks 3.4 and 7.6(i)).
  Required: R1 split the NTV entry (arXiv preprint vs journal; pinpoints to the preprint); R2 fix 'integer translations preserve the dyadic
  grid' (they preserve dyadic intervals of length ≤ 1 only); R3 cite the Vasyunin–Volberg / Nazarov–Volberg partial result and mark NTV's
  insufficiency claim unproved; R4 rename T′ in Corollary 3.3. To be applied with audit 2's list.
- 2026-12-06 13:25 PT: paper audit 2: PASS WITH MINOR REVISIONS (R1: NTV locators/quote exist only in the arXiv preprint — split the entry, quote
  the journal wording; R2: stale 'under verification' labels in code/check_identities.py, code/check_pending.py). Writer resumed with both lists.
- 2026-12-06 13:54 PT: revisions applied by the writer; see `REVISIONS.md`.
  - Paper: 15 pp., clean build.
  - Required items: all done (audit 1 R1–R4, audit 2 R1–R2).
  - Optional items done: audit 1 O1 and O4–O8; audit 2 O1–O4 and O6.
  - Optional items declined: audit 1 O2 and O3.
  - No change, as suggested: audit 2 O5 and O7.
  - Corrections to the audits:
    - audit 2 O1: the suggested clause "not bounded by any function of V" was weakened to "functions bounded on [0,1)";
    - audit 1: the journal's concluding remarks are §5, p. 926, and are numbered;
    - audit 2 O2: its value 0.792567 corresponds to the window [0,8), not [0,64).
  - Awaiting confirmation by both auditors.
- 2026-12-06 13:57 PT: revisions applied (REVISIONS.md; NTV split into [NTV97]/[NTV99]; gluing repaired; [VV]/[NV]/[CHMPW] cited; Remark 3.4 sharpened;
  code relabelled and rerun). Confirmations requested from audit 1 (bc-340dfa7f…) and audit 2 (bc-9f9e8f36…), with explicit checks of the
  sharpened Remark 3.4 and the new citations ([NV] full text not accessed by the writer).
- 2026-12-06 14:13 PT: audit 2 re-review: **PASS** (sharpened Remark 3.4 confirmed by exact code; gluing proof correct; journal quote verbatim,
  p. 926, §5; scripts byte-identical). Awaiting audit 1's confirmation.
- 2026-12-06 14:15 PT: audit 1 re-review: **PASS** (R1–R4 correct; sharpened Remark 3.4 correct — 27/34 approached, never attained; [CHMPW], [VV]
  accurate; [NV] cited only through [VV]). **FINAL**: both paper audits PASS on the current version (15 pp.).
- 2026-12-22 16:09 PT: **published version of the source taken into account** (it has arbitrary fixed coefficients a_J > 0): title, abstract and Section 1.1 now say "coefficients ±1"; new Section 8 (Proposition 8.1, Remark 8.2, with complete proofs: the answer depends on the sequence); all other sections unchanged. 17 pp., clean build, `main.tex` md5 ea41d11c71456b37eb115ec38425e89a. The statement of Section 8 is verified (`targets/five-conditions/AUDIT.md`, last section); its text has not been read by a paper auditor.
- 2026-12-28 11:40 PT: **Section 8 read by a second reader** (the coordinator of the run, who had not written it; automated, like all readers of this project). Proposition 8.1 and Remark 8.2 were checked line by line and every constant was derived again: correct, no change. New: `code/check_section8.py` (evidence only). The two auditors of the paper have not read this section. Present md5: `main.tex` c8b30b02346b6afd658377cdf4e960f4, `main.pdf` c37e2079cb261da08db2c8f99930e82a; the text differs from the version of 22 December, 16:09 PT, only by the standard acknowledgment sentence.
