Curated by Paata Ivanisvili

# AUDIT: target `union-two-spectra-5` (problem N132; uniform families and popular differences; 30 December 2026, PT)

**Subject.** Nazarov (1993, Section 3.4) asks whether the constant C(E,Λ) in Zygmund's inequality can be bounded in terms of μ(E) if Λ is a union of two spectra with R ≤ R. Here: a general theorem for unions of J spectra and all sets E of positive measure, with a hypothesis on the pairs of points whose difference has many representations.

## Verdict (30 December 2026, 01:00 PT): VERIFIED (hostile audit and blind reconstruction passed)
The question itself stays **open for general pairs and μ(E) ≤ 1/2**, also for R = 1; the status of N132 stays **partial**.

| Statement of the text | Blind | Hostile audit A | Blind reconstruction A (level 1) | Paper `zygmund-union-transfer` | Sheet |
|---|---|---|---|---|---|
| Theorem 13 (special pairs and a uniform set of popular differences), general J | S12 | VALID | PROVED | Theorem 1.2 | Theorem A |
| the same for J = 2 with the condition for (1,2) only | S12 | VALID | PROVED | Theorem 1.2 | Theorem A |
| Theorem 9 (special pairs of bounded density) | S9 | VALID | PROVED | Corollary 1.3 | Theorem A, 𝓜 = {{0}} |
| Corollary 10 (two spectra) | S10 | VALID | PROVED | Corollary 1.3 | after Theorem A |
| Theorem 1 (transfer) | S1 | VALID | PROVED | Theorem 1.5 | Theorem B |
| Corollary 2 (one spectrum, Nazarov) | S2 | VALID | PROVED | Corollary 1.6 | after Theorem B |
| Corollary 3 (popular differences in a uniform family) | S3 | VALID | PROVED | Corollary 1.4(a) | after Theorem A |
| Theorem 7 (clusters) | S7 | VALID | PROVED | Theorem 1.7 | Theorem C |
| Corollary 8 (a), (b), (d) | – | VALID | – (consequences of S7) | Corollary 1.8(a), (b); Theorem 1.7 | items (ii), (iii) |
| Corollary 8 (c) (adding points) | S8 | VALID | PROVED | Corollary 1.8(c) | after Theorem C |
| Corollary 4 (graphs without 4-cycles) | S4 | VALID | PROVED | Corollary 1.8(d) | item (xv) |
| Corollary 5 (iteration) | S5 | VALID | PROVED | Corollary 1.4(b) | after Theorem B |
| Proposition 12 (density not on few frequencies) | S11 | VALID | PROVED, with another η_0 | Proposition 5.1 | outline |
| Corollaries 6, 11, 14 (counterexamples) | S6 for Corollary 6 | VALID | S6 PROVED | Corollary 1.9 | "What remains open" |

The two proofs are different. The text works with averages of orthonormal systems and L¹ bounds on E; the blind reader with subspaces of finite codimension, bounded dual functions and a growth argument for the set where f is small. The blind reader changed no statement.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | text above the line of the notes: b7371d49a6213db07afc14e167d4fbfe | audited text (00:30 PT); four dated notes of the integrator at the end |
| `blind_statements_A.md` | 12635f403ec440cb19b85d0d4ad78c7c | S1–S12 |
| `audit_hostile_A.md` | original report 3e16f72aaf346f8225dfc549e5619904 | hostile audit, 00:23–00:58 PT; a dated correction at the end |
| `blind_reconstruction_A.md` | 67fa3f56022ffb1eb85aa1c016b48a3c | blind reconstruction, 00:23–00:29 PT (S1–S11), 00:53–00:55 PT (S12) |
| `log_A.md` | 9a3396a9eb2a66d5a6c228e04d3d21ce | log of the constructor |
| `code_audit_A/` | – | 7 small programs of the auditor (evidence, counts); `baer_grid.py`, `baer_integers_check.py`: tests of Proposition 8.2 of the paper for q = 3, 4, 5 |
| `INTEGRATION.md` | – | text for `problems.yaml` and the records |

## Points of the hostile audit and where they were carried out
| Point | Carried out |
|---|---|
| 1: growth factors ≥ 3, R(Λ_1), R(Λ_2) ≤ 1 | note 1 in `constructor_A.md`; paper, proof of Corollary 1.8(d), where uniqueness of sums with coefficients −1, 0, 1 is the hypothesis; it contains both the B_4-sets and the growth condition |
| 2: credit to Nazarov for the scheme of Lemma 1 | note 2; paper, Sections 1.4 and 2, there also the relation to Lemma 2.2 of the fourth paper; sheet, credit |
| 3: item (x) is a negative statement | note 3; sheet: "the unions in (x)" |
| 4: N(m) ≥ ⌈2/ε_1⌉²R | note 3; paper, proof of Theorem 1.2, "Choice of the parameters" |
| 5: Φ is not explicit | paper, Section 1.2; sheet |
| optional: explicit bounds through (N1), (N2) | paper, Section 8.4, only a remark: no explicit bound is claimed |

## Corrections of the comparison with the sheet
The checks were made against an older sheet (md5 2f9b34ab…). The present sheet contains the items (xx)–(xxiii) of the target `union-two-spectra-popular`, which were found at the same time.
1. For **two** spectra Theorem 9 is contained in item (xxi)(a), which is stronger (one side of 0, partition into J pieces). The paper and the sheet say this. New are J ≥ 3, the uniform family of popular differences, pieces without a condition on R (Theorem 1) and clusters from a uniform family (Theorem 7).
2. Item (xxi)(b) (clusters of at most J nonempty blocks) follows from Theorem 7 and item (xvi)(b).
3. The pairs named in Section 5 of the hostile report as "not covered" are covered by item (xx)(b); proof in the correction at the end of that report.
4. Conversely (xvi) and (xx) are not contained in Theorem A with fixed data for 𝓜 = 𝒵_{R′}: paper, Proposition 8.1 (explicit pairs). Both paper auditors derived it again and found that Theorem 7 (Theorem C, clusters, 𝓜 = 𝒵_1, K = 2) applies to these pairs. Section 8.1 of the paper (version 1.1) now contains the proof that none of Theorems A, B, C, applied once with 𝓜 = 𝒵_{R′} and fixed data, contains (xvi) and (xx).
5. Is Corollary 3 with R(𝒦_T) ≤ R′ contained in item (xx)? Partial answer, paper, Proposition 8.2 (one proof, by the integrator): for every prime power q ≥ 3 there are A, B with R(A), R(B) ≤ 3, R(𝒦_1) ≤ 3 and about q² elements whose popular differences k have Σ M(k)² ≥ n²/64 with (q+1)/8 ≤ M(k) ≤ q+1. So the energy condition of (xx)(a) fails for them, with ε < 1/64. Whether (xx)(c), with a partition into pieces, always applies is not known.

*Added 01:44 PT:* the paper with the items (xx)–(xxiii), `paper/zygmund-union-popular-differences`, is final (version 1.1, two independent paper audits). Its corrections on the sheet (nonempty blocks in (xxi)(b), pieces in (xx)(c) that may be empty, wording of the one-sided condition) are contained in the sheet of this package. They do not affect the comparison above.

## Deviations of the paper from the audited text
1. Order: the main theorem (Theorem 13 with the addition for J = 2) comes first; Theorem 9 is its case 𝓜 = {{0}} and has no separate proof.
2. The steps of the proof of Theorem 9 (orientation, large and small points) are a lemma of their own (Lemma 6.1).
   The definition of a uniform family is written with a constant c ≤ 1, so that the empty family causes no exceptions; for families with a nonempty member it is the definition of the text.
3. Graphs: one hypothesis (uniqueness of sums with coefficients −1, 0, 1 and at most four terms) instead of B_4-sets.
4. In Corollary 8(c) the number of representations is 2n, not 2n+n². Remark 2 is Remark 2.3; Corollary 8(d) is contained in Theorem 1.7.
5. Added by the integrator: Section 8 (Propositions 8.1, 8.2, Lemma 8.3, the example with three spectra).

## Statements that have not passed two independent proofs
Corollary 1.8(a), (b) (consequences of Theorem 1.7; known before by other proofs), the part of Corollary 1.8(d) that goes beyond B_4-sets (known before, item (xv)), Corollary 1.9 except R(𝒦_T) → ∞, all of Section 8 (one proof, by the integrator) and the comparison in Section 1.3. They are marked in the STATUS.md of the paper.

*Not used:* the blind reader's own addition at the end of Section 8 of `blind_reconstruction_A.md` (for each j a set Γ_j ∈ 𝓜, condition only for i < j). It would contain both forms of Theorem 13. It has one proof and no second reader. It could replace Theorem 1.2 after a check.

## Independence
The author of the text and the blind reader are different readers, and neither saw the work of the other. The integrator is the hostile auditor of this target; so the paper needed two auditors who did not take part. Two such audits followed on 30 December 2026 (ACCEPT WITH FIXES, all fixes applied); the paper is final (version 1.1). All checks were made by automated readers.

**Added on 30 December 2026, 06:41 PT.** The text of constructor A has a fourth addendum (Section 8, components of the popular graph); audit, blind reconstruction and integration are in `targets/union-two-spectra-7`.
