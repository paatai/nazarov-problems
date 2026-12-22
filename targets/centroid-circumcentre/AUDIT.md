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

---

# Supplement A2: Theorem 7, bodies with diam K = 2R (22 December 2026, 05:32 PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` (constructor bc-63bd641b, the author of `constructor_A.md`, 04:37 PT) | 2747335feaec147cbf7514089b23d200 | before the errata bffb6d4abbdd7bd8f11ca36fda087281 (this version was audited); only the section "Errata after the audit" was added. (Until 22 December 2026, 08:57 PT, this line named the auditor of `constructor_A.md` as the constructor by mistake.) |
| `blind_statements_A2.md` | 7e16ccb08218201117b1351bfd401736 | statement for the blind reader |
| `audit_hostile_A2.md` (bc-700d7608) | 7f59c4d60ecb2776f328665c4afbfc85 | verdict 05:02 PT, final 05:23 PT |
| `blind_reconstruction_A2.md` (bc-86a611db) | 39159b31b6cab34fd919b4ae8c1bd439 | final 05:10 PT |

Programs: `code_A2/two_contacts.py` 7b05dcbf53646db9b5858978ea7a5451, `code_audit_A2/verify_own.cpp` 042e6b532344f2236f5cc64810a8ece5, `code_blind_A2/verify_small_d.py` 2dd2085d46d69dad7f7d4462554b7f4d. The other files in `code_A2/`, `code_audit_A2/`, `code_blind_A2/` are checks and are not needed for the proof.

## Verdict: VERIFIED
**Theorem 7.** Let d ≥ 3 and let K ⊂ ℝ^d be a convex body that contains two antipodal points of its circumsphere (equivalently diam K = 2R). Then |g−o| < c_dR. The constant c_d is sharp in this class for every d ≥ 3.

* **Hostile audit A2 (05:02 PT): VALID.** No fatal or major issue; three remarks on wording (errata R1–R3). Own program, written from the text before the programs of the constructor were opened, with another scheme and another arithmetic; own proof of the inequality (6.4) for d ≥ 1000 by a table with nine lines.
* **Blind reconstruction A2, level 1 (05:10 PT): VALID.** No correction of the statement, no hints. The reduction to the plane is the same (half-planes bounded by the line through the two contact points). The rest is different: an extremal problem for the centroid of planar sets, the divergence theorem (only the arc counts), and for d ≥ 100 a change of variables without any computation.
* **Third reader.** The recorder is the hostile auditor. After my verdict was saved, I read the blind proof line by line, recomputed every constant of its Section 4 and ran its program again; no error found. The two one-variable functions agree: E_d(s)/(d+1) = Λ(s)/((d−1)s) (13 digits, d = 3, 4, 7, 30, 200).

## What depends on a computation
Only the one-variable inequality for **3 ≤ d ≤ 99** (interval or ball arithmetic).

| Range of d | Proofs or programs |
|---|---|
| 3–99 | three programs, written separately: constructor (3–999), auditor (3–3000), blind reader (3–400). The auditor's program uses formulas of the constructor's text, the blind reader's program uses his own formula |
| 100–999 | blind reader by hand; the programs of the constructor and of the auditor |
| ≥ 1000 | blind reader by hand; constructor by hand, with (6.4) from interval arithmetic or from the auditor's table |

## Known and new
* Known: d = 2, without strictness (Dutkevich 1976, Scott 1989; for the diameter Eggleston 1969).
* New as far as we can tell: Theorem 7 for d ≥ 3. Searches by the auditor (04:52–04:56 PT) and, separately, by the blind reader: nothing for d ≥ 3.
* The planar inequality |c(Q)| ≤ c_d (weight y^{d−2}, all convex Q between the segment and the half disc) is a step of the proof on the sheet. It is also Proposition 2 of the blind reconstruction. Not claimed as a separate result.

## The proof printed on the sheet
Steps 1–3 follow the blind reconstruction, Sections 2 and 3, and are complete. Step 4 (d ≥ 100) is a description; the complete text is in `blind_reconstruction_A2.md`, Section 4. The wording of the sheet was written and checked by the recorder.

## Open
Whether |g−o| ≤ c_dR for all convex bodies, d ≥ 3. A counterexample would have no two antipodal contact points and no half-turn symmetry. The method uses that the two contact points and o lie on a line; it does not extend directly to more contact points.

## Recorded
Sheet N121 (stays partial; new Theorem D), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 05:32 PT.
Earlier paper: `paper/centers-mean-width/main.tex`, Section 9, item 4: see above; it is still a question and not false. No other paper is affected.
