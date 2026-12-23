Curated by Paata Ivanisvili

# AUDIT — target `zygmund-union-2` (problem N132; 22 December 2026, PT)

**Subject.** Nazarov (Algebra i Analiz 5 (1993), §3.4) proved that ‖f‖² ≤ C(E,Λ)∫_E|f|² for f with spectrum in Λ, with C(E,Λ) depending only on μ(E) and R(Λ), and wrote: "It remains unclear, for example, whether the estimate of the constant C(E,Λ) depending only on the measure of E is possible if Λ is a union of two spectra, each of them satisfying (3.1)", that is, R(Λ_i) < ∞. The first two passes are in `targets/zygmund-union/AUDIT.md`. This target settles the question for sets E of measure larger than 1/2.

## Verdict (06:20 PT): VERIFIED — N132 stays PARTIAL
Notation: R(Γ) = sup_{r≠0} #{(λ,λ′) ∈ Γ² : λ − λ′ = r}.
1. **Theorem 1.** For J, R ≥ 1 and m > 1 − 1/J there is F(J,R,m) < ∞ with C(E,Λ) ≤ F(J,R,m) whenever Λ ⊂ Γ_1 ∪ … ∪ Γ_J, R(Γ_j) ≤ R and μ(E) ≥ m. For J = 2: a bound by a function of R and μ(E) for all E with μ(E) > 1/2.
2. **Corollary 2.** Equivalent form: μ{|f| < δ‖f‖} < 1 − 1/J + ε for all these Λ and all f ∈ L²_Λ, with δ = δ(J,R,ε) > 0.
3. **Proposition 3, in the wording of F1.** The threshold 1 − 1/J is sharp for the two properties of the pieces used in the counting step. It says nothing about the truth for smaller sets on 𝕋.
4. **Proposition 4.** Cube model: unions whose points differ pairwise in at least κr coordinates satisfy P(|f| ≤ ε) ≤ 32(1+R)ε^γ, γ = κ/(4(n−1)log 3).

**Comparison with the question.** The source asks for a bound for all sets E of positive measure. Theorem 1 gives it for μ(E) > 1/2 only, so the question is not completely answered: partial. By monotonicity in E the open part is exactly μ(E) ≤ 1/2. Literature status: STILL OPEN (unchanged).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 16c6827c3ee398acfdde822c8d8754cb (audited); f62eb77ad22e1320677f7552bef1ff28 (now) | Theorem 1, Corollary 2, Propositions 3, 4. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 50bbf84d2a40113ca7a496fcaa8d1812 | hostile audit, fixes F1–F6, accepted wording |
| `blind_statements_A.md` | 00a9f11d166d7df657ef4c4dbaa41a4a | statements given to the blind reader |
| `blind_hints_A.md` | 46445d38e6aaa805fe5549e0e8760498 | hints for level 2; not opened by the blind reader |
| `blind_reconstruction_A.md` | 6ae560f3ba31a4e33ccd81c7cebf2e88 | blind reconstruction, final version (05:58 PT) |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks. No proof depends on them.

## Checks
- **Hostile audit A** (05:09–05:36 PT): VALID WITH FIXES, F1–F5 minor, F6 optional. No gap; no claim is wrong. Own shorter proofs of Lemma 4.1 and Proposition 3; Nazarov's Corollary 3.5′ compared with the source.
- **Blind reconstruction A** (level 1, from the statements only; 05:09–05:58 PT): all four claims VALID with own complete proofs, no correction of a statement. The first attempt at Theorem 1, with shifts in arithmetic progression, left one lemma unproved (05:51 PT); the final proof chooses the shifts one after another and does not need it.
- **Third reading** (recorder, from 06:01 PT): `constructor_A.md` and `audit_hostile_A.md` read completely, no error found. The recorder is the author of the blind reconstruction; both files were opened only after that report was final.
- **Reading of the printed proof** (06:09–06:15 PT): the proof on the sheet is the one of the blind reconstruction, so the hostile audit does not cover it. A separate reader, who saw only the statement, the proof, the remark on the threshold and the cube statement, checked every line: no gap, no error; changes of wording, applied (one credit made precise, the bound of the second proof stated). This reader did not check the references, the novelty and the second proof.

**The two proofs of Theorem 1.**
| | constructor | blind reader |
|---|---|---|
| few exceptional directions for sets of measure > 1 − 1/J | roots of unity: Σ_s\|f_s\|² = JΣ_j\|g_j\|² | the same count; Cauchy–Schwarz on the complement, then a spectral subspace |
| enlargement of E | Nazarov's Corollary 3.5′ (quoted), shifts kt with small t | shifts t_1, …, t_N chosen one after another by the intermediate value theorem; a pivot in the linear relation |
| imported results | Nazarov's Corollary 3.5′, lemmas of `paper/zygmund-union` | none |
| bound | log C(E,Λ) ≤ A·(JR/s)⁶, s = μ(E) − 1 + 1/J, A absolute (read off by the recorder from the constants n, ν_0, W, L of Section 5) | much larger (iterated roots) |

The blind reader's proof is shorter and self-contained (about one page), so it is printed on the sheet; the other proof is mentioned there, with its better bound.

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet.
- F1: the threshold is sharp only for the properties used in the counting step; the sheet uses the example on 𝕋 × ℤ/J. Added there: Γ has to be infinite.
- F2: credits for the standard inequality (Horn–Johnson; Audenaert) and for the criterion for two Λ(2)-sets (Fournier). The recorder compared Audenaert's (5) and Fournier's Remark 5 with the texts.
- F3: the consequence for counterexamples only in the cube model, for fixed n and R.
- F4: the letter M_{R,J} instead of F_{R,J}.
- F5: references of Drury and Kovrizhkin.
- F6 (optional): superseded by the printed proof.

## Known and new
- *Known.* J = 1 (Nazarov 1993, Theorem 3.6, with a better bound). The scheme and the Hilbert–Schmidt count (Nazarov). ‖A‖ ≤ Σ_j‖A_jj‖ for positive semidefinite block operators. For general unions of two spectra only the elementary range μ(E) ≥ 1 − 1/(16(1+R)) (`paper/zygmund-union`, Lemma 2.2).
- *New as far as three searches can tell* (22 December 2026: constructor; auditor: arXiv, OpenAlex, zbMATH, Crossref, DataCite/Zenodo, HAL, web; blind reader, 05:59–06:03 PT, after the proofs were written: arXiv 12 queries, web 6): Theorem 1 for J ≥ 2 and Corollary 2. They are elementary. Proposition 4 is a corollary of item (6b) of N127.

## What stays open
Nazarov's question for μ(E) ≤ 1/2, in both forms; the smallest case is that of two sets with R = 1. For J ≥ 2 the behaviour of the best constant as μ(E) decreases to 1 − 1/J.

## Not recorded
- `NOTE_below_half.md` (attempts for μ(E) ≤ 1/2) was not audited. The recorder did not open it, and nothing from it is on the sheet or in the index.
- Checked by the auditor only: the consequences in Section 8 of `constructor_A.md` for quasi-independent and dissociate sets and for the cross differences; the variant of Lemma 4.1 for pieces with different constants (audit, 3.1).
- Seen by the blind reader only: Steps 1–5 of the printed proof use of 𝕋 only that it is a compact connected abelian group, so the theorem should hold on every such group.

## Paper
The result does not belong to `paper/zygmund-exponent`, which treats one spectrum and the power of 1/μ(E). Recommended: a new short paper with the self-contained proof, the second proof with its bound, the small-ball form and the example on 𝕋 × ℤ/J. The alternative is a version 3 of `paper/zygmund-union`, the paper on this question; it is final (22 pages) and would need new paper audits.

No sentence of an earlier paper is false now. Incomplete, for a later dated note: `paper/zygmund-union/main.tex`, lines 51, 75, 158, 637 and 750 (the question is called open without "for μ(E) ≤ 1/2"); `paper/random-sparse-zygmund/main.tex`, line 108. *(Done on 22 December 2026, 22:48 PT: a dated note in the first paper, one changed sentence in the second.)*

## Record
06:20 PT. Sheet N132 (7 pages): progress partial (before and after), literature status STILL OPEN (unchanged). New: the theorem with a complete proof, the small-ball form, the threshold, the cube model, credits, "What remains open"; in "Previous results" the range of measure close to 1, Kovrizhkin's theorem on the line, and the openness statement. Openness file `catalog/openness/E1_uncertainty.md` (P005-Q3), index entry N132.
