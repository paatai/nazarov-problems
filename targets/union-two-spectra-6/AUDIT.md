Curated by Paata Ivanisvili

# AUDIT: target `union-two-spectra-6` (problem N132; a B_3-set and an arbitrary set from 𝒵_R; first step below measure 1/2; 30 December 2026, PT)

**Subject.** Nazarov (1993, Section 3.4) asks whether the constant C(E,Λ) in Zygmund's inequality can be bounded in terms of μ(E) if Λ is a union of two spectra, each with a bounded number R of representations of every nonzero difference (class 𝒵_R).

## Verdict (30 December 2026): VERIFIED (hostile audits and blind reconstructions passed)
**New main result:** yes, for ALL sets E of positive measure, if one spectrum is a B_3-set (sums of three elements are unique up to the order) and the other one is any set from 𝒵_R; more generally for finitely many B_3-sets and one set from 𝒵_R. The question stays **open** for two sets neither of which is a union of a bounded number of B_3-sets (already for two B_2-sets) and μ(E) ≤ 1/2. The status of N132 stays **partial**. *(This was the state at 03:46 PT. Later on the same day more cases were settled: `../union-two-spectra-7/AUDIT.md`, and the second part of this file.)*

| Statement of the texts | Hostile audit | Blind reconstruction (level 1) | Paper `zygmund-union-three-sums` | Sheet |
|---|---|---|---|---|
| Theorem 5 (B2), J = 2 and J > 2 | VALID (B2), two more proofs for J = 2 | PROVED | Theorem 1.1 | Theorem D |
| Proposition 6 (B2) | VALID | PROVED, error term 2/N in place of 2N^{-1/2} | Proposition 3.1 | step (2) of the proof |
| Theorem 1 (B) | VALID | PROVED, with the explicit threshold 1/2 - c(R)^2/4 | Theorem 1.2 | (xxiv) |
| Proposition 2 (B) | VALID WITH FIXES (one sentence) | PROVED, other proof | Proposition 1.3 | (xxv) |
| Lemma U (B) | VALID, known (Hare 1988, Theorem B) | PROVED | Proposition 6.3 | (xxv) |
| Theorem 3 (B) | VALID | PROVED | Theorem 1.4 | (xxvi) |
| Theorem 4 (B) (B_4-set and B_2-set, μ(E) ≥ m_0, some m_0 < 1/2) | VALID, contained in Theorem 5 | PROVED | not printed: contained in Theorem 1.1 | not printed |
| direct proof for J = 2 (audit B2, 3.2) | found by the auditor | – | Lemma 4.1, Section 4.2 | step (3), (xxvii) |
| no large grids (audit B, 5.1) | found by the auditor, tested by computer | – | Proposition 5.1 | mentioned after Theorem D |

B = `constructor_B.md`, B2 = `constructor_B2.md`. So Theorem D has been proved in four ways for two sets: text, blind reader (same plan), direct proof, and the proof through item (xx)(b).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_B.md` | text above the line of the notes: 69b058e1b00b6295241e9277671cb207 | Theorems 1, 3, 4, Lemma U, Proposition 2 |
| `constructor_B2.md` | text above the line of the notes: f35d3f4a3950c35ae73df538a106e7ac | Theorem 5, Proposition 6 |
| `blind_statements_B.md`, `blind_statements_B2.md` | ca41f44a0329bf51cc3ab12dbc9b296c, 40db99a80808dcc82ec212a69eed9d33 | statements for the blind reader |
| `audit_hostile_B.md`, `audit_hostile_B2.md` | ce8dfb65a15bfab328b55d4546a9d474, ae748cc5d0d521b602ceb4302c8ff736 | hostile audits |
| `blind_reconstruction_B.md`, `blind_reconstruction_B2.md` | a914a768a3b021542b162609df8728ce, 8ae78cd808cd15e83012764e468253d5 | blind reconstructions |
| `log_B.md` | – | log of the constructor |
| `code_B/`, `code_audit_B/`, `code_audit_B2/` | – | programs of the constructor and of the auditor (evidence only) |
| `code_integrator/check_paper.py` | – | test of Prop. 3.1, 5.1 and Lemma 4.1 of the paper on 120 random pairs: no violation |
| `INTEGRATION.md` | – | texts for `problems.yaml` and the records |
| `NOTES_older_papers.md` | – | dated notes: a question in Section 1.8 of `paper/zygmund-union-large-sets` is answered; Question 9.1 of `paper/zygmund-union` in part |

Not in this folder: `constructor_B3.md` (unfinished work on two B_2-sets, not audited). *(Later: it was completed, audited, and is in `../union-two-spectra-7`. The fourth text of constructor B, `constructor_B4.md`, is described in the second part below.)*

## Points of the hostile audits and where they were carried out
| Point | Carried out |
|---|---|
| B.1 (numbers of the quoted lemmas) | note 1 in `constructor_B.md`; the paper quotes Lemma 2.2 with Lemma 2.1(b) of the fourth paper |
| B.2 (enumeration in Proposition 2) | the paper prints the proof of the blind reader, which does not need the sentence; note 2 |
| B.3 (Theorem 4 is contained in a stronger theorem) | Theorem 4 is not printed; note 3 |
| B.4, B.5 (cosmetic, Theorem 4 and Lemma 0) | not needed in the paper |
| B.6 (elementary proof for two residue classes) | Remark 7.4 of the paper |
| B.7 (better numerical pair) | recomputed by the integrator (0.98468, that is c(1) <= 0.1751 numerically); Remark 6.2, item (xxiv) |
| B, credit to Hare for Lemma U | paper, Section 6.2 and Section 1.3; sheet (xxv) |
| B2.1 (title and numbers of the quoted paper) | note 1 in `constructor_B2.md`; paper, bibliography |
| B2.2-B2.4 (cosmetic, Proposition 6) | the paper prints the blind reader's proof, where these points are explicit |
| B2.5 (better error term) | Proposition 3.1 of the paper (2/N) |
| B2.6 (direct proof for J = 2) | Section 4.2 of the paper. The explicit constants and the weaker hypothesis of 3.3 of the report are not used: the first are only an outline, the second "needs its own check" |

## What the paper changes against the audited texts
1. The proofs of Proposition 3.1, Theorem 1.2, Proposition 6.3, Proposition 1.3 and Theorem 1.4 are those of the blind reader (shorter, or with better constants), rewritten by the integrator. The hostile audits checked the constructor's proofs of the same statements. **So the printed proofs were read only by their author and by the integrator.** The two paper audits must read them line by line.
2. Added by the integrator: the example of a lacunary sequence and an arbitrary set from 𝒵_R (immediate); the use of the new family in Corollary 1.4(a) of the sixth paper (immediate); Remark 8.1 (structure of a counterexample, from Section 5 of audit B2).
3. As third reader the integrator found no error in the texts.

## Recorded

30 December 2026, 04:24 PT. Published in commit 7c2b267d2 (03:46 PT). Entered: `problems.yaml` (N132; its target is this folder now), `catalog/openness/E1_uncertainty.md` (P005-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N132 stays **partial**, literature status STILL OPEN; no count changed. The notes of `NOTES_older_papers.md`, Sections 1 and 2, are in the `STATUS.md` of the two papers and in `../union-two-spectra-2/AUDIT.md`. Left out: the same sentence in `constructor_A.md` there (its md5 is recorded), and the additions proposed in Section 3, because the sentences in question stay correct.

**Added on 30 December 2026, 06:41 PT.** Theorem 5 is contained in a stronger theorem (one spectrum a Λ(q)-set, q > 6, or a B₂-set with few proper relations), see `targets/union-two-spectra-7/AUDIT.md`. The paper `zygmund-union-three-sums` is final (version 1.1).

---

# Second part: the fourth text of constructor B (`constructor_B4.md`; 30 December 2026, PT)

**Subject.** Which sets can be added to a known uniform family; a form of the first step below the measure 1/2 without a set E; a random dense model.

## Verdict: VERIFIED for Sections 4, 5, 6 (hostile audit VALID, no fatal error; blind reconstruction PROVED, level 1). N132 stays **partial**, no label and no count changes
**New:** a bounded number of Λ(q)-sets from 𝒵_R (one q > 6, bounded constant) or of B_2-sets with few proper relations can be added to every member of a uniform family of unions of at most J sets from 𝒵_R; the bound holds for ALL sets E of positive measure. Theorem D of the sheet is the case of the family 𝒵_R.
**Not checked by anybody:** Sections 2 and 3 of `constructor_B4.md` (plan and working log). They are left out in version 2. One idea in 3.3 is wrong as stated, (FS) in 3.4 is a conjecture.

| Statement | Hostile audit (08:17–08:49 PT) | Blind reconstruction (08:17–08:47 PT) | Sheet |
|---|---|---|---|
| Theorem 16' (no mass on such subsets in a bad family) | VALID; own proof of the Turán step (T), new derivation of (F) | PROVED, level 1, with another selection (all types of points at once) | Theorem F, second statement |
| Theorem 16 (adding sets to a uniform family) | VALID | PROVED, level 1 | Theorem F |
| Corollary 17 (fractional form) | VALID; for Λ(q)-sets not more than Theorem D (own proof) | not in the statements | remark after Theorem F |
| Corollary 18 (removal from a counterexample) | VALID | not in the statements | (6), (8) in the list on counterexamples |
| Example (2) after Corollary 18 | false as written, corrected (issue 2, with a counterexample) | not in the statements | after Theorem F, corrected form |
| Theorem 15 (c(R) > 0 ⟺ κ(R) > 0) | VALID | PROVED, level 1, with Gaussian averages | (xxiv) |
| Proposition 14 (random dense model, all E at once) | VALID | PROVED, level 1, with other constants | (xxix) |
| inputs (K1), (F), (T), (C), (D), (L) | (K1) read line by line, (F), (T), (C) derived again | all proved again (Appendices A, B, C), up to Nazarov's form of Turán's lemma | – |
| threshold with κ(R)⁴, no phases for R = 1, examples with S → 3/4 and S → 31/54 | found and proved by the hostile auditor | – | (xxiv); checked by the integrator only |

## Files of the second part
| File | md5 | Content |
|---|---|---|
| `constructor_B4.md` | 2c1d9b95379d818983a8271d04746dc7 | audited text, unchanged; its Sections 2 and 3 are not checked |
| `constructor_B4_v2.md` | 15f831632eef09d7e59e20f6122096d7 | version 2 with all corrections, without Sections 2 and 3 |
| `blind_statements_B4.md` | 37a0a7cfa0671c464167906b6a45582c | statements for the blind reader (without hints) |
| `audit_hostile_B4.md` | 775702889e48062255c7b9801781041d | hostile audit |
| `blind_reconstruction_B4.md` | 78f2ed9ce62822fc7dc5ceb20ae01a6c | blind reconstruction, with proofs of the inputs |
| `log_B4.md` | – | log of the constructor |
| `code_B/dense_model_multiplicities.py`, `code_B/pairsum_overlap.cpp` | – | programs of the constructor (evidence only) |
| `code_integrator/check_pair_sums.py` | – | exact check of the auditor's pairs of B_2-sets for p ≤ 101 and of two of his examples (evidence only) |

## Points of the hostile audit and where they were carried out
| Point | Carried out |
|---|---|
| 1 (Corollary 17 advertised too strongly) | version 2, Section 0 and remark after Corollary 17; sheet, after Theorem F |
| 2 (example (2) false as written) | version 2, example (2); sheet, after Theorem F |
| 3–7 (quotations, wording, edge condition) | version 2, list in its Section 7 |
| 8 (table and trend of the search) | version 2, Section 5, Remark (4) and the Fact; sheet (xxiv) |
| 7(1), 7(2) (meaning, credit) | sheet, Theorem F ("Credit") and "What remains open" |

**Integrator (third reader):** read the text and both reports completely; no error found in Sections 4, 5, 6. The proof of Theorem F on the sheet follows the constructor's proof. It is not contained in a paper.

## Recorded (second part)

30 December 2026, 09:45 PT. Published in commit ec16cc5c1 (09:37 PT). Entered: `problems.yaml` (N132; its target stays `union-two-spectra-7`), `catalog/openness/E1_uncertainty.md` (P005-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and dated notes in the `STATUS.md` of `zygmund-union-lambda-q`, `zygmund-union-three-sums` and `zygmund-union-transfer` and in `../union-two-spectra-7/AUDIT.md`. N132 stays **partial**, literature status STILL OPEN; no count changed.

**Correction, added on 30 December 2026, 14:47 PT.** One sentence in Section 5 of `constructor_B4.md` and of `constructor_B4_v2.md`, which was on the sheet in item (xxiv), is wrong: "In 𝔽_2^n the answer is yes (A and A+v)". The question is about B_2-sets, and in 𝔽_2^n every set with two elements has R ≥ 2, because a−a' = a'−a. No theorem depends on this sentence. Correct examples are ℤ×ℤ/2 with A×{0}, A×{1}, and disjoint B_2-sets in 𝔽_3-spaces with all sums of two different elements in common. The second example also supersedes the share 3/4 for groups without elements of order 2 (`audit_hostile_B4.md`, 4.1). See `../union-two-spectra-8/AUDIT.md`.
