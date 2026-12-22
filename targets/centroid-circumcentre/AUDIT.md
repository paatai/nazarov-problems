Curated by Paata Ivanisvili

# AUDIT — target `centroid-circumcentre` (N121; 22 December 2026, PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (constructor bc-63bd641b, finished 00:48 PT) | 27b105aa4fd118b4196dfbde07c0c4bc | before the errata 3eb3306688de875d3974b2e83845a510; only the section "Errata after the audit" was added |
| `blind_statements_A.md` | 6db7d333b80d4f7e52764ce3dd5b26fb | statements for the blind reader |
| `audit_hostile_A.md` (bc-ccfb61b0) | ede45e7d6f6ba2d8be291ffec83cf01d | final 02:25 PT |
| `blind_reconstruction_A.md` (bc-80a7546c) | 6eab5eabc4d6b05c4354abfcdcf3d4d2 | final 02:06 PT |

`code_A/`, `code_audit_A/`, `code_blind_A/` are evidence only, with one exception: the bound c_3 > 0.59 (a number quoted with Proposition 6) is a sign check in interval arithmetic in `code_A/check_centres.py`. The blind reader proved c_3 > 0.589 by hand, which is enough for Proposition 6.

## Verdict (02:45 PT): VERIFIED, a partial answer to N121
* **Hostile audit A: VALID WITH FIXES.** Theorems 1–4, Lemmas A–D, Propositions 5, 6 VALID, line by line. One overclaim: the header and the sheet text said "d ≥ 3" where Proposition 6 proves d = 3 (F1). The other fixes concern definitions, credits and wording (F2–F7).
* **Blind reconstruction A, level 1: VALID**, no correction of a statement; own proofs of all claims, most of them different (a piecewise linear field on the cells of the contact normals instead of the matrix M; Jung's theorem for the projections; sections and mixed volumes instead of the map Φ; second moments for Theorem 4). Two disclosures of the reader: it listed the target folder once before it had read the rule against it, saw three file names and opened none of the files; and it knew from another task that the planar bound for |g−o| is due to Dutkevich and Scott. I see no influence on its proofs.
* The recorder is the hostile auditor, so there was no third reader of the complete text. Of the blind proofs the recorder re-read line by line the parts that are used on the sheet (Section 3; Section 4, Steps 1–4).

**Verified twice, for every d ≥ 2** (g centroid, i any incentre, r inradius, o and R circumcentre and circumradius):
1. |⟨g−i,v⟩| < ((d−1)/d)w_K(v), |g−i| < ((d−1)/d)diam K, |g−i| < (2(d−1)/d)R, |g−i| < ((d−1)/(dγ_d))w̄(K); all sharp.
2. |i−o| < R and |i−o| < √((d−1)/(2d))·diam K; both sharp. (The upper bounds are not new, see below.)
3. dist(g, aff P) ≤ c_dR for every set P of contact points with o ∈ conv P; |g−o| ≤ c_dR if K has a half-turn symmetry; c_d is sharp in both, and both are strict for d ≥ 3.
4. |g−o| < √((d−1)/(d+1))·R for all K; best constant 1−(1+o(1))/d.
5. For d ≥ 3 the trivial bound |⟨s(K)−i,v⟩| < w_K(v) for the Steiner point is sharp.
6. For **d = 3** the hulls of a cap and two antipodal points have |g−o| < 0.58R < c_3R.

## Fixes
| Fix | Status |
|---|---|
| F1: d = 3 in place of d ≥ 3 for Lead 6 | errata; the sheet says d = 3 |
| F2: definitions of half-turn, γ_d, incentre | errata; sheet |
| F3: d = 2 is the theorem of Dutkevich and Scott | errata; sheet |
| F4, F5: elementary bounds | errata; sheet |
| F6: literature | sheet |
| F7: ledger line S | errata |

## Credit corrected when the result was recorded
The bound |i−o| < √((d−1)/(2d))·diam K is **known in substance**. It follows from |i−o| ≤ R−r and the inequality r² ≥ R² − ((d−1)/(2d))(diam K)² of B. V. Dekster (Israel J. Math. 50 (1985), 169–180, Lemma 1.3), quoted in B. González Merino, B. Marín Gimeno, M. Runge, arXiv:2606.30241, remark at the end of Section 3. I read the quotation, not the original. The novelty verdicts for Theorem 2 in `constructor_A.md`, `audit_hostile_A.md` and `blind_reconstruction_A.md` are too favourable on this point. The sheet has the credit.

## Known and new
* Known: item 3 for d = 2 (Dutkevich 1976, Scott 1989); |i−o| < R; |i−o| < √((d−1)/(2d))·diam K (Dekster); the bounds with d/(d+1) (Minkowski, Radon).
* New as far as we can tell: item 1 for every d, also d = 2; the sharpness in item 2 for d ≥ 3; item 3 for d ≥ 3; item 4 for d ≥ 3 (a gain of second order); items 5 and 6.

## Not recorded: no second reader
`audit_hostile_A.md`, Section 5 (item 6 for every d ≥ 3) and Section 6 (S1: |⟨g−o,v⟩| < ((d−1)/d)w_K(v), sharp; S2: |i−o| < w̄(K)/(2γ_d), sharp, from Linhart's theorem; S3: |⟨i−o,v⟩| ≤ ½w_K(v) for d = 2, constant 1 for d ≥ 3). No written confirmation existed at 02:45 PT. These statements are not on the sheet; it calls the three pairs of S1–S3 "not treated here", not "open".

## The proofs printed on the sheet
Theorem A and Theorem C (c): proofs of the constructor. Theorem B: proof of the blind reader. The lemma behind Theorem C (a), (b) combines both: the sections and the two monotone quantities are from the blind reconstruction, Section 4; the treatment of large σ and the final comparison (1−σ)(1+σ)⁵ ≥ 1 are from the constructor, Section 7. Inequality (3) of the sheet, S(Q) ≥ (ρ/s)|Q|, has a shorter proof there: the constructor's matrix is used as a linear map. **This combined text was written and checked by the recorder only.** The statement itself does not depend on it, since it has two complete proofs.

## Open
Whether |g−o| ≤ c_dR for all convex bodies if d ≥ 3; the pair (g, o) relative to the diameter for d ≥ 3 and to the mean width; the boundary centroid with i or o; the Steiner point with o, and with i except for the directional width, d ≥ 3.

## Recorded
Sheet N121 (stays partial), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 02:45 PT.
Earlier paper: `paper/centers-mean-width/main.tex`, Section 9, item 4 (line 815), asks how far apart the centroid and the circumcentre can be for d ≥ 3. This is now answered in part. The sentence is a question and is not false; it was not changed.
