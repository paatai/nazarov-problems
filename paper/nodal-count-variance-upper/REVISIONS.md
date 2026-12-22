Curated by Paata Ivanisvili

# REVISIONS: "The variance of the number of nodal and level components of random waves: an upper bound and exact asymptotics"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 = version 1.0 (19 pages) | 6b700d58831568fd246594c4b835825b | read completely by both paper auditors: all proofs complete and correct, 0 fatal, 0 major |
| **final = version 1.1** (20 pages) | 431c47690e964bc9f092a31d2717fddf | this version, 22 December 2026 |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (M1–M10, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (1–9, `code_audit2/fixes.diff`). All 19 points are applied. The table lists every change.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract | the constant depends on the shape of the domain, not only on its area | M2 | – | A1 |
| Section 1.1 | exponent 4 − 2/15: both papers of Nazarov and Sodin are cited | – | 3 | A2 |
| Section 1.4, after Theorem 1.4 | Question 2.23 of Beliaev, McAuley and Muirhead (2022): exceptional levels exist, and all levels in {0} ∪ {ν⋆′ = 0} are exceptional | M3 | – | A1 |
| the same | "For the random plane wave it answers Questions 2.24 and 2.25" | – | 5 | A2 |
| the same | Proposition 5.3 at the exceptional levels; Proposition 7.1 | M4 | – | A1, with a reference to Remark 5.5 |
| Section 1.6, bounded diameter | Nourdin, Peccati and Rossi (2019): order 4 dominates for the nodal length of the plane wave; new reference [NPR19] | – | 2 | A2, placed one sentence earlier |
| the same | theorem numbers for [Gas25] | M9 | – | A1 |
| Section 1.6, levels ℓ ≠ 0 | O(R) coefficients: already in the proof of Theorem 2.15 of Beliaev, McAuley and Muirhead (2022) | M6 (i) | – | A1 |
| the same | Theorem 1.4 (a) "can also be derived, by a short argument, from" | M6 (ii) | 4 | both |
| the same | Euler characteristic: one random variable at all levels (Cammarota and Marinucci 2018), new reference [CM18]; lattice Gaussian free field: order 1, derivative in the level | M1 | – | A1 |
| the same | area, length, critical points, local maxima for the plane wave: Gass, Peccati and Stecconi (2026), Beliaev and Hegde (2026); new references [GPS26], [BH26] | – | 1 | A2; "if ℓ > 0" added for the local maxima, as in the original |
| Section 1.6, list of new results | Proposition 7.1 | M5 | – | A1 |
| Section 2.1 | definition of the norm of C^i(B) | M8 | – | A1 |
| Section 3, definition of int γ | n̄/2 in place of n̄/10 | – | 6 | A2 |
| Proof of Lemma 6.5 | the better rate made precise | M7 | – | A1 |
| Section 7.1 | "change" in place of "grow"; the deviation at ρ = 5.5 | – | 7 | A2 |
| Section 7.3 | the values of K; 5.0 to 6.8 with the normalization of the text | M10 | 8 | both |
| References | pages of [DST26] | M9 | 9 | the same in both |

Statements about other papers that the new sentences contain were compared with the originals (arXiv versions): Question 2.23 and Remark 2.16 (2022), Proposition 2.4.3 of [GPS26], the abstract of [BH26], [CM18], [NPR19], Theorem 1.4 of [MM25], Theorems 1.1 and 1.4 of [Gas25], Proposition 3.4 of [MW14] (even degree), Section 1 of [NS20]. The data of the new journal references agree with the DOI registry.

## Optional addition of audit 1 (checked in `SECOND_CHECK_optional.md`)

- **Included:** Remark 5.5, error O(R^{5/2}(log R)²) in the variance at every level, before O(R^{11/4} log R).

## Added at the merge (asked for by no auditor)

- Section 1.6, lower bounds: the companion paper `paper/nodal-count-variance-lower` proves cR also in squares.
- `code/README.md`: one sentence on the normalization in `check_order4.out`.

No theorem, constant or proof step changed. The numbers of all statements and formulas are those of draft 1.
