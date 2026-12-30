Curated by Paata Ivanisvili

# AUDIT: target `union-two-spectra-7` (problem N132; one Λ(q)-spectrum with q > 6; components of the graph of popular differences; 30 December 2026, PT)

**Subject.** Nazarov (1993, Section 3.4) asks whether the constant C(E,Λ) in Zygmund's inequality can be bounded in terms of μ(E) if Λ is a union of two spectra, each with a bounded number R of representations of every nonzero difference (class 𝒵_R). This folder joins two texts: B3 = `constructor_B3.md` (constructor B, continuation of `union-two-spectra-6`) and A = `constructor_A.md`, Section 8 (constructor A, continuation of `union-two-spectra-5`).

## Verdict (30 December 2026): VERIFIED (hostile audits and blind reconstructions passed); the status of N132 stays PARTIAL
**New main result:** for ALL sets E of positive measure the answer is yes if one spectrum is in 𝒵_R and a Λ(q)-set for some q > 6 (‖f‖_q ≤ C‖f‖₂); the other one is any set from 𝒵_R; the bound depends on R, q, C and μ(E). More generally J − 1 such sets and one set from 𝒵_R. *(Note of 30 December 2026, 09:45 PT: a later theorem contains this one: such sets can be added to every uniform family of unions of at most J sets from 𝒵_R; `targets/union-two-spectra-6/AUDIT.md`, second part; sheet N132, Theorem F.)*
**Open:** two sets from 𝒵_R, neither of which is a union of a bounded number of B_3-sets or of Λ(q)-sets with bounded constants for one q > 6 (or of B_2-sets with few proper relations), and μ(E) ≤ 1/2. Already two B_2-sets. Every set in 𝒵_R is a Λ(4)-set with a bounded constant, so the gap is 4 ≤ q ≤ 6.

| Statement of the texts | Hostile audit | Blind reconstruction (level 1) | Paper `zygmund-union-lambda-q` | Sheet |
|---|---|---|---|---|
| B3, Theorem 8 | VALID | PROVED (two hints were in the statements) | Theorem 1.1 with (i) | Theorem D |
| B3, Proposition 12 | VALID; shorter proof with rates (3.1) | PROVED, the same shorter idea | Prop. 3.1, Lemma 3.2(a) | step (2) |
| B3, Lemma 13 (Gaussian thresholds) | VALID | PROVED | not needed, not printed | – |
| B3, Theorem 7, Lemma 9 | VALID | PROVED | Remark 4.2 | after Theorem D |
| B3, Corollary 11 | VALID | PROVED | Theorem 1.1 with (ii) | Theorem D (ii) |
| B3, Corollary 10 | VALID | not in the statements | Section 7, third property | counterexample (8) |
| B3, Remark (1) (random sets) | correct, one line missing | – | Corollary 1.2, with the missing step | Theorem D, examples |
| audit B3, 3.2 (q = 6 is sharp) | found by the auditor | – | Proposition 1.3 | (xxviii) |
| A, Theorem 15 (components) | VALID | PROVED | Corollary 1.5 with 𝒫 = ∅ | Theorem E |
| A, Corollary 16 (rank) | VALID, two comments corrected | not in the statements | sentence in Section 6 | Theorem E ("can be iterated") |
| A, Corollary 17 (classes) | VALID, simplified | PROVED | Corollary 6.1 | Theorem E, example (1) |
| A, examples (a), (b) | VALID, disjointness corrected | – | (a): sentence on the sheet | (xix) |
| audit A, Theorem 15+ (clusters and special pairs) | found by the auditor, "needs its own check" | – | Theorem 1.4 | Theorem E |

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_B3.md` | text above the line of the notes: 33014d78d5149ae507f9e0ba56c66251 | audited text; Section 2 is a log and was not audited |
| `constructor_A.md` | text above the line of the notes: a2962d7f17aff928328d2bfcd4b19590 | newest text; its Section 8 is identical with the audited one (1d4207b103442ced3d9f48f25cb1a1a6) |
| `blind_statements_B3.md`, `blind_statements_A.md` | 63b54ee2276eaf8e1f4ef0a99f99d6f2, cec0939876fcf8f73803532a740cff4e | statements for the blind readers |
| `audit_hostile_B3.md`, `audit_hostile_A.md` | 3ddcdb45eba6eeea85d3acd20d484463, 622141d1b6c7c22cc78aae1080e89da8 | hostile audits |
| `blind_reconstruction_B3.md`, `blind_reconstruction_A.md` | e3c25bb9592a6d1e1dc8490d0f29fa28, b62c640d19e54695da458c79d5b77ab6 | blind reconstructions |
| `log_A.md`, `log_B.md` | – | logs of the constructors |
| `code_B3/`, `code_audit_B3/`, `code_audit_A/` | – | programs of constructor B and of the auditors (evidence only) |
| `code_integrator/` | – | own programs: `check_lambda_q.py` (Prop. 3.1 step by step and Lemma 3.2(b), 70 random pairs), `check_exponent6.py` (Prop. 1.3, exact, p = 11, 13, 17): no violation |
| `INTEGRATION.md` | – | texts for `problems.yaml`, records and older targets |

## Points of the hostile audits and where they were carried out
| Point | Carried out |
|---|---|
| B3.1 (Section 0, item 3 claims too much) | note 1 in `constructor_B3.md`; exact form in Section 7 of the paper and in (6), (8) of the sheet |
| B3.2 (random sets: number of representations) | proof of Corollary 1.2: A_n ∈ 𝒵_4 with probability tending to 1 for β < 1/3 |
| B3.3 (shorter Steps 4–6) | Prop. 3.1 and Lemma 3.2(a) |
| B3.4 (q > 6 is sharp for the main step; B_3[g]-sets are not covered) | Prop. 1.3; sheet (xxviii) |
| B3.5–B3.7 (cosmetic) | v_a = 0 is treated in the definition of r(a,a'); disjoint sets in Section 4; numbers of the quoted statements in Section 2.2 |
| A.1, A.2 (comments after Corollary 16) | notes 1, 2 in `constructor_A.md`; Sections 6 and 7 of the paper |
| A.3 (Corollary 17 is a case of the cluster theorem, weaker condition (i')) | Corollary 6.1, stated with (i') |
| A.4 (0 lies in both sets) | note 4; the example is on the sheet only as a sentence, with the hypotheses |
| A.5, A.6 (cosmetic) | not needed |
| A, Section 6 (item (xix)) | sheet, end of (xix): placements with boundedly many representations across the pairs; the general statement there stays open |

## Deviations of the paper from the texts
1. One quantity Θ (a sum over relations of three elements with the kernel (ρ_aρ_{a'})^{1/2}r(a,a')²) for both properties (i) and (ii). For (i) this is the proof of the hostile auditor; the blind reader found the same kernel. For (ii), and for families that contain sets of both kinds, the proof through Θ is by the integrator. The rate for B_3-sets is weaker than in `zygmund-union-three-sums` (Θ^{1/2} instead of 1/N); this plays no role for the theorem.
2. The case J > 2 of (ii) is not in the texts (there J = 2). It follows from Propositions 2.4 and 3.1.
3. Theorem 1.4 (clusters and special pairs together) is from the hostile audit of A. It has one more reader, the integrator.
4. Lemma 13 of B3 is not needed.
5. Corollary 6.2 is by the integrator (Theorem 1.1 inserted in Corollary 1.5).
6. As third reader the integrator found no error in the texts beyond the points above.

## Statements that have not passed two independent proofs
Proposition 1.3, Theorem 1.4 with 𝒫 ≠ ∅, Theorem 1.1 with (ii) for J > 2, Corollary 1.2 (its last step), Corollary 6.2, and the second and third property in Section 7. They are marked in the STATUS.md of the paper.

Not in this folder: unfinished work of the two constructors on two B_2-sets (Section 2 of `constructor_B3.md` is a log of it).

## Recorded

30 December 2026, 06:41 PT. Published in commit 3a39aa522 (06:34 PT), with the draft paper `zygmund-union-lambda-q`. Entered: `problems.yaml` (N132; its target is this folder now), `catalog/openness/E1_uncertainty.md` (P005-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the dated notes of `INTEGRATION.md`, part (d). N132 stays **partial**, literature status STILL OPEN; no count changed.

30 December 2026, 07:06 PT. The paper `zygmund-union-lambda-q` is final (version 1.1, 10 pages, commit 659eeebbb, 06:59 PT). Both paper auditors derived again all statements that the section "Statements that have not passed two independent proofs" names. Entered: `problems.yaml` (N132), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`.
