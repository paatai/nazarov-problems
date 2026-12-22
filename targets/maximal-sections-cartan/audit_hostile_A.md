Curated by Paata Ivanisvili

# N110: hostile audit A of `constructor_A.md` (bodies with the symmetry of Cartan's cubic)

Object: `targets/maximal-sections-cartan/constructor_A.md`, md5 832951492ca7398cd0c36d4324e37073, Theorems 1–3 and Corollary 4. Tuesday 22 December 2026, from 12:03 PT (end: last line).
I read the text line by line and re-derived every step by hand. The programs in `code_audit_A/` are my own and are evidence only, except the exact arithmetic for Lemma 6. Of the `blind_*` files I opened only `blind_statements_A.md`, which the task names; its statements agree with the claims.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (V_φ constant, φ odd, invariant, C^{1,1} ⟹ φ = 0; m = 1, 2, 4, 8) | **VALID** |
| Theorem 2 (ℓ_m(P_K−A_K) = 0 for all invariant convex bodies with C² boundary of positive curvature) | **VALID** |
| Theorem 3 (uniqueness near the ball in the class) | **VALID WITH FIX** F1 (one hypothesis is stated too narrowly in Section 6 and used at the end point in Section 7; the given proof covers it) |
| Corollary 4 (groups with an orbit of codimension ≤ 1) | **VALID**; it needs no classification of groups except Münzner's and Cartan's theorems |
| Lemmas 1–6, Proposition 3 | **VALID** |
| Section 12 (text for the sheet) | **VALID WITH FIX** F3 (wording) |

No gap was found that needs a new idea. Not audited: the differential equation for m = 2 in Section 9 and the remarks on higher cohomogeneity in Section 8 (no claims depend on them).

First version 22 December 2026, 12:18 PT. The detailed sections follow in the next version.
