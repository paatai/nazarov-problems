Curated by Paata Ivanisvili

# AUDIT: target `centres-planar-table` (problem N121, plane; 29 and 30 December 2026, times PT)

**Subject.** Sharp constants for the distances between the centres of a planar convex body K. Notation: c(K) centroid, c(∂K) centroid of the boundary, s(K) Steiner point, o circumcentre, R circumradius, w̄ mean width.

## Claims and verdicts

| Claim | Statement | Hostile audit 1 | Blind reconstruction 1 |
|---|---|---|---|
| Theorem I (a) | ∫_{∂K}(y−k)ds ≤ m(k) for 0 < k ≤ 0.78, o = 0, R = 1; equality only for K_k | VALID | PROVED (level 1) |
| Theorem I (b) | \|c(∂K)−o\| ≤ k₄R, k₄ = 0.38900467694… | VALID | PROVED |
| Theorem I (c) | \|c(∂K)−o\| ≤ ½k₄ diam K | VALID WITH FIXES (I1) | PROVED |
| Theorem I (d) | \|c(∂K)−o\| ≤ C₃ w̄(K), C₃ = 0.23788257399… | VALID | PROVED |
| Theorem II | \|s(K)−c(∂K)\| ≤ C₆ w̄(K), C₆ = 0.05790233889… | VALID WITH FIXES (I2, I3) | PROVED |

In each case the bodies of equality are determined (one body up to similarity). The blind reader had only the statements; he found other proofs and corrected no statement. On the sheet these are Theorem E(a) and (b).

**Part III** (`constructor_A_part3.md`): \|s(K)−c(∂K)\| ≤ C₅ diam K and ≤ 2C₅R, C₅ = 0.04057788123…. This text is a *second* proof of a theorem that was audited in another version (`../centres-table-complete/PLANE_1.md`, Part B, audit 2: VALID). The author of Part III knew the value of the constant and the optimal body, not the other proof. Part III itself was not audited line by line.

**The paper.** `paper/centres-planar-table` ("Seven sharp inequalities for the centres of a planar convex body", version 1.0, FINAL, 29 pages, `main.tex` md5 35afe17528c76cbd3c3b7fd851ef607b) contains Theorems I, II and III and the case of c(K) and o from `../centres-table-complete`. Two independent paper audits: ACCEPT WITH FIXES, all fixes applied; both auditors derived every proof again and ran every program (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `REVISIONS.md` there).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b8d7128b98626fb8b7d65180260ec578 | the audited text, Theorems I and II (final 20:02 PT) |
| `errata.md` | 848f9c3f2a29ac65816c61946d9437a0 | remarks of the author after the audit; a shorter proof of II.6 |
| `constructor_A_part3.md` | 0c9a12d6804c5a9901a43ffc6a1856a6 | Theorem III (23:00 PT) |
| `blind_statements_1.md` | 3babdd576474f2301968cd3bd4c6308f | input of the blind reader |
| `blind_statements_A.md` | 87667c74524d9fa49f8ef99a53f73585 | the statements in the words of the author |
| `audit_hostile_1.md` | e5f944e3d070d66be4154ab2f1132e0d | hostile audit 1, final 21:37 PT; programs in `code_audit_1/` |
| `blind_reconstruction_1.md` | ccb994f0d774ed9ab42eee1d0f09d0fc | blind reconstruction, 21:11 to 22:10 PT; programs in `code_blind_1/` |
| `planar_table.md` | f82cf2048864a5273f58e5728e99a4a9 | all 40 planar entries with sources and status |
| `code_A/` | | programs of the author: constants in ball arithmetic, tests. Exploratory programs were left out |

## Corrections required by audit 1

| Fix | Content | Where carried out |
|---|---|---|
| I1 | the lower bound for k₄ in the proof of (c): write 0.38898 < k₄ < 0.39 and k ≥ k₄√3/2 > 0.3368 | paper `centres-planar-table`: (3.9) and Section 3.7; the sheet does not contain the number |
| I2 | one sentence: why χ < π in II.5 | paper, Section 4.4 |
| I3 | one sentence: identity (2.4) for K₆ before the maximality is known | paper, after (4.4) and Section 4.7 |
| I4 | J₆ = 0.7276222499… (cosmetic) | paper: 0.72762… |

`constructor_A.md` was not changed after the audit. In the paper Lemma 4.3 (only one lower edge) has the shorter proof of `constructor_A_part3.md`, Lemma III.6 (see `errata.md`, item 3); this proof was derived again by the integrator and by both paper auditors.

## What is not claimed

Nothing for d ≥ 3 (see `../centres-table-complete` and `../centres-all-dimensions`). A computation is used in Theorems I and II only for the digits of the constants and for a few elementary inequalities between explicit numbers.

## Credits

The bounds use Linhart's inequality L ≥ 4R, Jung's theorem and Minkowski's theorem on polygons. Known neighbours: Eggleston 1969, Dutkevich 1976, Scott 1989 (centroid and circumcentre), Nazarov, Ryabogin and Yaskin 2025 (the two centroids). A search on 29 December 2026 found no earlier bound for c(∂K) against o or s(K).
