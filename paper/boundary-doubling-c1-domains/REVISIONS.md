Curated by Paata Ivanisvili

# REVISIONS: "The doubling index at the boundary of C^1 domains"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | 8929cf5d96ba83a3176627ad617bea13 | read completely by both paper auditors (0 fatal, 0 major) |
| **final** | 4d40f98064c9d19d16a6582bc5177d36 | this version (04:10 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (fixes 1–11, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (fixes F1–F10, `code_audit2/fixes.diff`). All 21 points are applied. These are all changes.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract | the four authors "remarked that they did not know" (they did not ask) | 1 | – | A1 |
| Abstract | "over small balls", "locally uniformly bounded" (twice); "nonzero harmonic functions vanishing on an open piece of the boundary"; question of Gallegos "for harmonic functions in C^1 domains" | – | F4, F10 | A2 |
| Section 1.2, before Theorem 5 | the theorem and the question of Gallegos are for divergence form equations; Theorem 5 is for harmonic functions | – | F4 | A2 |
| Section 1.2, after Corollary 6 | Theorem 5 for compact subsets of the boundary piece | 2 | – | A1 |
| Section 1.3 | index of Kriventsov and Li defined by means over spheres; "infinite (d−2)-dimensional measure" | – | F6, F7 | A2 |
| Section 1.3 | earlier results on the bound d−2: Lin, Adolfsson–Escauriaza, McCurdy; two new references | 10 | F5 | A1 (contains A2; Lin checked in the introductions of Tolsa and of Kenig–Zhao) |
| Section 2, first sentence | where d = 3 is assumed | 3 | F2 | the same in both |
| Lemma 3.1, Step 5 | the constant C is fixed before p_* and ϑ | 4 | – | A1 |
| Lemma 6.2, (ii) | star-shaped about every point of a small ball | 5 | F1 | A1 (same content) |
| Section 8, conformal maps | the quasiconformal extension that fixes ∞; quasisymmetry; moduli of continuity | 6 | F8 | merged: the extension from A1, the two consequences from A2 |
| Section 8 | the disc ½Δ_q | 7 | – | A1 |
| Section 8, proof of (b) for L ≤ 1 | N_h(p,1/16) ≤ M by continuity | 8 | F3 | A1 |
| Last remark of Section 9 | the closure of a nodal domain contains a point of the sphere with h ≠ 0 | 9 | – | A1 |
| References | [FG] J. M. Gallegos, [Vi] article number, [KT] source of the numbers of the statements | 11 | F9 | [KT]: merged |

## Optional additions

- **Included:** `code_audit1/optional_plane.diff`. Proposition 8.1 (b) now holds for every Lipschitz constant L, with scales down to c'_L; new part (c): for L ≥ 1200 the scales ≥ 1/64 do not suffice. One sentence of Section 1.2 is adapted. Second check: `SECOND_CHECK_optional.md`, item 1. One word added ("for all small δ > 0").
- **Not included:** `code_audit2/optional_plane.diff` (same conclusion as (c)), `code_audit1/optional_sharpness.diff` and `code_audit2/optional_dimension.diff` (three pages each; read and found correct, see `SECOND_CHECK_optional.md`).

## Two changes at the merge that no auditor asked for in this form

- **Section 1.5, last sentence.** Draft 1 called two questions open: the bound d−2 for Lipschitz domains with a fixed small constant, and finite (d−2)-measure in C^1 domains. Both have meanwhile the answer no (`targets/boundary-sign-change-lipschitz`, waiting for its checks; independently `code_audit1/optional_sharpness.diff`). A1, Section 5.2, asks not to print them as open. The sentence now says that the paper does not discuss them.
- **Acknowledgments** moved from the end of Section 1 to the place before the references, as in the other papers (A1, note after finding 11).

No theorem, proof or constant changed, except Proposition 8.1 (b), (c) as described.
