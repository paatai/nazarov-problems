Curated by Paata Ivanisvili

# REVISIONS: "Sharp constants in one-sided uncertainty principles"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (10 pages) | 12df677e896e23afa67562e8f088fed3 | read completely by both paper auditors (0 fatal, 0 major) |
| **final** (11 pages) | 9bb102498eae6b6243084a1da123f452 | this version (22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (six points, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (N1–N5, `code_audit2/fixes.diff`), O = `code_audit1/optional.diff`, checked in `SECOND_CHECK_optional.md`. These are all changes.

| Place | Change | A1 | A2 | O | Text used |
|---|---|---|---|---|---|
| Abstract | the infimum for sets E on the whole line is the one of the integral over ℝ∖E | 1 | – | – | A1 |
| Section 1.1 | Nazarov's remark of 1992 (p. 121 of the Russian original) and the reference [N92] | – | N1 | – | A2 |
| Section 1.2, after Theorem 2 | the generic set depends on the sequence of pairs | 2 | – | – | A1 |
| **Theorem 3** | C = π² in place of every C > π² | – | – | O | O |
| **Corollary 4(iii)** | "if and only if C ≥ π²" | – | – | O | O |
| Section 1.2, before Corollary 5 | integral over ℝ₋∖Σ | 3 | – | – | A1 |
| Section 1.3 | credit: Beurling's theorem on slits, reference [Pr] | 4 | – | – | A1 |
| Section 1.4, last paragraph | sketch of the new proof of Theorem 3 | – | – | O | O |
| Section 1.5 | the sentence that called C = π² open for one interval is removed | – | N2 | O | O (N2 corrected this sentence) |
| Section 3.2 | ‖f‖ = 1 is a normalization | 5 | N3 | – | A1 (same content) |
| **Lemma 5.2** and the definitions before it | bound at every point of ℂ∖[0,∞), with an explicit term A(ξ) that does not depend on a, b, M | – | – | O | O |
| Lemma 5.2, Step 3 | credit: mean exit time and exit probability of the Cauchy process, references [BGR], [Get] | – | N4 | – | A2, adapted to the interval (−b,0) of the new lemma |
| **Sections 5.2–5.4** (draft 1: Section 5.2) | new end of the proof of Theorem 3 | – | – | O | O |
| Section 5.2 | φ_k ≢ 0 for large k | 6 | N5 | O | O (contains both) |

All 6 points of A1 and all 5 points of A2 are taken care of. Theorems 1 and 2, Corollaries 4(i), (ii), (iv) and 5, Sections 2–4 and Lemma 5.1 are unchanged, except for the words listed above.

**Not used:** the second half of N5 (removing the parameter ε) refers to the old proof. `code_audit2/optional_1.diff` (second-order term for the old proof of Theorem 3) has only one check.
