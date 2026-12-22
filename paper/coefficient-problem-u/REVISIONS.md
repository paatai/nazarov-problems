Curated by Paata Ivanisvili

# REVISIONS: "Large spaces and the coefficient problem for uniformly convergent Fourier series"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | de680d32e9b07348304bdd64c14ab4c6 | read completely by both paper auditors (0 fatal, 0 major) |
| **final** | e8d28f9f336520196417da8989250cbf | this version (04:01 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md`, Section 5 (fixes 1–4; `code_audit1/fixes.diff`). A2 = `AUDIT_paper_2.md`, Section 1 (MINOR 1; `code_audit2/fixes.diff`). These are all changes.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Section 8, (2), end | a missing step: why a negative answer to question (2) disproves Nazarov's conjecture, although it means only that there is no uniform constant | 1 | MINOR 1 | merged, see below |
| Section 1.5, last sentence | the survey [20, §5.3] "discusses Nazarov's theorem, but it mentions neither the question on U(𝕋) nor later work on it"; before: "reports no progress on the question on U(𝕋)" | 2 | – (calls the old wording correct; both auditors say that the survey does not mention the question) | A1 |
| Section 1.4, before Theorem 7 | "for 𝕂 = ℂ" added, because Proposition 5.3 is for complex scalars | 3 | – | A1 |
| Preamble | the unused macro `\N` is deleted | 4 | – | A1 |

**Section 8, (2).** Both auditors found the same gap and closed it by the same idea, an ℓ²-sum. The two texts differ in one point. A2 writes the construction out, but for one space X with many families. A1 also admits that the space varies, but only sketches the construction. Theorem 3 has one constant for *all* spaces with the same cost, so the negation of (2) must admit a different space X_k for every k. The final text is the construction of A2 for a sequence of spaces X_k. It was checked at the merge:

- With F_k = F restricted to T_k and ‖F‖² = Σ 2^(−k)‖F_k‖²_(X_k), inequality (1.1) holds for the sum. The functions 2^(k/2)ψ_j^(k) on T_k satisfy (1.2), because the factor 2^k cancels the mass 2^(−k). For such a function ψ, (F,ψ) = 2^(−k/2)(F_k,ψ_j^(k)).
- *Dual condition, same constant c.* Let b_(kj) > 0, Σb² = 1, β_k² = Σ_j b_(kj)². Take f_k in X_k with norm 1 and Σ_j b_(kj)·abs((f_k,ψ_j^(k))) ≥ cβ_k, and F_k = 2^(k/2)β_k f_k. Then ‖F‖ = 1, and the sum in question is at least Σ_k β_k·cβ_k = c.
- *Not large.* If the sum were C-large, then for sequences on the k-th block 2^(−k/2)F_k would be a solution in X_k of norm at most C. So every X_k would be C-large, which is false for k ≥ C. By Lemma 2.2 the sum is not large.

This text is not word for word that of an auditor. It was read by its writer only.

## Optional additions of A1 (`code_audit1/optional.diff`): not included

Reason for both: one author, no second reader, not needed according to A1, and not part of the order.

- S1. A sentence in Section 8, (3): for H^∞ and the disc algebra both questions have positive answers for all families in L²(𝕋) with (1.2), by [9].
- S2. A paragraph after Proposition 5.3: Theorem 5 does not contain Theorem 1 for real scalars either.

No theorem, proof or number of a statement changed. `paper/hinf-large` (version 2.1) cites Theorem 1.
