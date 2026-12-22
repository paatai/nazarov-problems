Curated by Paata Ivanisvili

# Hostile audit A — target `jlm-constants-2` (problem N076, constants in the Jancovici–Lebowitz–Manificat law)

Audited file: `constructor_A.md`, md5 0f037cabbc70f9c81cb6f989be083db8 (checked). No `blind_*` file other than `blind_statements_A.md` was opened.
**FIRST VERSION (early save, Monday 21 December 2026, 22:15 PT). Numerics and literature search still running.**

## 1. Verdict table (preliminary)

| Claim | Verdict | Remark |
|---|---|---|
| Theorem 1 (1 < α < 2, both one-sided limits = −(2/3)δ³) | VALID (line-by-line check finished, no gap found) | range 1 < α ≤ 4/3 is the new part |
| Theorem 2 (α = 2, tail limits −Z_p) | VALID | but NOT NEW: Ghosh–Nishry (CPAM 2019, §4.4) prove the upper bound for the tail events {n(r) ≤ pr²}, {n(r) ≥ pr²} |
| L(2,δ) = −min(Z_{1−δ}, Z_{1+δ}) for δ < 1 | VALID, but should be simplified | Z_{1+δ} < Z_{1−δ} for all 0 < δ ≤ 1, so L(2,δ) = −Z_{1+δ} for EVERY δ > 0 |
| "Still open: α = 1 and α = ½" | FIX | α = ½ is settled by the central limit theorem in the source itself (Corollary 1.2 there) |

Details, numerics, novelty and accepted wording follow in the final version.
