Curated by Paata Ivanisvili

# STATUS: "Sign changes of harmonic functions near the boundary: the square Dini condition"

Status: draft 1, before the paper audits

- **Date:** 05:13 PT, 22 December 2026. **Pages:** 19, `amsart`, 23 references. **Problem:** follow-up to N099; two questions of Gallegos, Calc. Var. 62 (2023), "Further questions" (the dimension of the set where h changes sign for a small Lipschitz constant; its rectifiability): both have a negative answer for harmonic functions and d ≥ 3, and the sharp conditions are proved for functions with bounded doubling index.
- **Targets:** `targets/boundary-sign-change-lipschitz` (Theorem 1), `targets/boundary-sign-change-square-dini` (Theorems 2 and 3, Corollary 4). Both have a hostile audit and a blind reconstruction, all positive; verdicts in the two files `AUDIT.md`. On the sheet N099 these are Theorems 4 and 5.
- **md5:** `main.tex` 7c4c39f774c27e509ed90e86f1289b6e, `main.pdf` 762ddd81039538a51afd3d7c1895960b.
- **Compilation:** `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.
- The paper relies on no computation; there is no folder `code/`.
- Companion papers that are cited: `paper/boundary-doubling-c1-domains` (Theorem 1, Corollary 4, Theorem 5, Corollary 6) and `paper/boundary-doubling-cones`. No proof uses them; they are used in the discussion only.

## Source reports (md5)

| File | md5 |
|---|---|
| `boundary-sign-change-lipschitz/constructor_A.md` | 759292be1303be7dc7b22bdd0e528a74 as audited, 68ef2d93ac76320eed30b079d157c0bf with errata |
| `boundary-sign-change-lipschitz/constructor_A2.md` | 081b18f4971f6f12c4c12e80280e79fa |
| `boundary-sign-change-lipschitz/audit_hostile_A.md` | 441172c119e2872468dd684c1f9c802c |
| `boundary-sign-change-lipschitz/blind_reconstruction_A.md` | 2bc90af4563b06c94f0f8514527a9e12 |
| `boundary-sign-change-lipschitz/AUDIT.md` | 8eedb0bf5eccf26565fa9521a25a2cf5 |
| `boundary-sign-change-square-dini/constructor_A.md` | 35b5dd7962ad732486f97401bbbb2a16 as audited, 69c5890f43a1b0deb6cabbb5739f720f with errata |
| `boundary-sign-change-square-dini/constructor_A2.md` | acc0841171b8365b24378ae874fd8983 |
| `boundary-sign-change-square-dini/audit_hostile_A.md` | f64d40e2626b07aae746fc23a015a1e4 |
| `boundary-sign-change-square-dini/blind_reconstruction_A.md` | 2a075cd4589fe554e229d570c50cb7d3 |
| `boundary-sign-change-square-dini/AUDIT.md` | a95670a38bd7455c2e38c26842818f71 |

## Map

| Paper | Source |
|---|---|
| Theorem 1, Proposition 5.1, Section 5 | `boundary-sign-change-lipschitz/blind_reconstruction_A.md` (shorter than the first proof); normalization f(0) = 0 as on the sheet |
| Lemma 2.1 | both reports on the square Dini condition |
| Lemmas 2.2, 2.3, 3.2, 3.3 | `boundary-sign-change-square-dini/blind_reconstruction_A.md` (recursion for the ratio of the parts of low and of high degree) |
| Lemmas 2.4, 3.4 | written for the paper |
| Lemmas 3.5, 3.6, Proposition 3.8, Sections 4.1–4.4 | `boundary-sign-change-square-dini/constructor_A.md`, Sections 3, 4, 6, 7 |
| Lemma 3.7 | statement: `constructor_A.md`, Lemma 5.1; the proof is a shorter compactness argument, written for the paper |
| Proposition 3.9, estimate (1.5), Remark 6.1 | `boundary-sign-change-square-dini/audit_hostile_A.md`, Section 7 (Theorem U), adapted |
| Corollary 4 | both constructors, and Section 6 of the audit |
| Remarks 6.2, 6.3 | written for the paper |

## Deviations from the reports

1. Two targets in one paper, with one notation. The proof of Theorems 2 and 3 is a mixture of the two verified proofs: the recursion of the second proof and the covering argument of the first one. So Sections 2 and 3 have to be read as a new proof.
2. **Lemma 2.4** (a bound for the index at one scale gives a bound at all smaller scales, if the boundary is flat) replaces the lemma on the index at half-integer levels. It is a direct consequence of the recursion.
3. **Lemma 3.4** (if the linear part dominates at one scale, h has one sign near the point) replaces the lemma on small index.
4. The packing Lemma 3.6 uses Theorem 2.20, part U), of Edelen, Naber and Valtorta instead of Theorem 3.4 of Naber and Valtorta. It needs the hypothesis on the β-numbers only at the largest scale and gives the bound without a smallness condition that depends on a constant of the theorem. The hypotheses were compared with arXiv:1612.08052v3.
5. **Checked so far only by the author of the audit and by the writer:** Proposition 3.9, the estimate (1.5) and Remark 6.1. Proposition 3.9 is used in the proof of Theorem 3. (Theorem 3 itself has two other verified proofs.) They are not on the sheet.
6. Stronger than the sheet, with complete proofs: S(h) ≤ C(d) in Theorem 1 (from Lemma 2.4); the constant in Theorem 2(a) depends only on d, ω and S(h) (`constructor_A.md`, errata, item 7); Theorem 2(b) says that the points with unbounded index form a relatively closed set and that the measure is locally finite outside of it (errata, item 8).
7. All changes demanded by the two audits are in the paper: the credits (Mattila–Vuorinen, Bishop–Jones, Becker–Pommerenke, Anderson–Becker–Lesley, Toro, Badger–Gill–Rohde–Toro, Jiang–Wang, Kenig–Zhao), the scope d ≥ 3, the relation of {∇h = 0} and 𝒵(h) in Dini domains, the bibliographic data. The remark on tangent planes that is not proved in the first report (R5) is left out.

## Points that a referee should check first

1. Lemmas 2.2 and 2.3: the linear error Cτ and the constants in part (b).
2. Lemma 2.4 and, as its application, S(h) ≤ C(d) in Section 5.7.
3. Lemma 3.4 (the distance from y to the nearest boundary point p′ and the scale s).
4. Lemma 3.6: the hypothesis of Theorem A, the inequality (3.11) for radii up to 32r, the exchange of the sums.
5. Lemma 3.7: Steps 2–4 of the compactness argument.
6. Proposition 3.8: the order of the constants κ, κ₀ → ϱ(d) → δ, τ′ → κ_m → τ_m, and that C₅ in (3.13) depends only on d.
7. Proposition 3.9: the blocks of scales, and that each scale lies in at most two of the intervals.
8. Sections 5.4–5.6: that the constants C do not depend on b, λ, τ_*, k; the choice b → λ → τ_*; the estimate (5.16) for all later steps.
9. The remarks on the literature in Section 1.4.
