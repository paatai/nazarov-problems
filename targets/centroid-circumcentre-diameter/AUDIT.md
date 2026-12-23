Curated by Paata Ivanisvili
# AUDIT — target `centroid-circumcentre-diameter` (N121; 22 December 2026, PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (constructor A, 12:58 PT) | 5814aa04abf6a422f8c82dfc72008b3e | audited version bdc951b2437c5c40af7e0ec666cbd58f; only Section 15, "Errata after the audit", was added |
| `constructor_A_supplement.md` (13:05 PT) | a7c5285c479d9e9c70d32c9dacd022ee | unchanged |
| `code_A/cover.cpp`, `make_table.py`, `planar.py`, `planar_zero.py` | ac2d1013464d02130b9ed88d0ab0b63c, 70ca64961c1dc056a9882e29ae177ee2, f32269a60ef9c320b4dbf46498224225, b005c359f9ad9f3c93efe023b433a19d | programs of the first proof |
| `blind_statements_A.md`, `blind_hints_A.md` | 7b58a0f445aec8f18b983f1952d9e62d, e12722a31ccaff7dbf493d7f4ec8725f | the second reader opened the hints at 14:02 PT |
| `audit_hostile_A.md` (bc-4267ccef) | e5696448545c72f94445f1d81db59535 | final 14:20 PT |
| `code_audit_A/indep.cpp`, `indep_A.cpp` | bda93e367bdda14912ef2119dcba0883, 7bd5a84561d0946a99ab226890e229f2 | second program for the first proof |
| `blind_reconstruction_A.md` (bc-01706c60) | 2ae4e7579fec9486df9cf2af1ce0364e | final version 14:36 PT |
| `code_blind_A/planar.cpp`, `main3.cpp` | 2c9e97509c2cec595de06dd5f63b8e95, 55a3e4becd8c1f7820f52d456bc329d8 | programs of the second proof |
| `code_record/statement2.patch`, `statement2_output.txt` | 26fef56350aa7bd0d059bb3f1a63b7cf, efad16926531fb713ffc87f5d9f1b8b9 | correction of the second proof by the recorder |

## Verdict (14:45 PT): VERIFIED, a further partial answer to N121
Let c_3 = (3/4)cos θ_0 = 0.597082517…, 3(θ_0 − sin θ_0 cos θ_0) = cos³θ_0; g centroid, o circumcentre.
1. **Theorem 1.** |g−o| < (c_3/2)·diam K for every convex body K ⊂ ℝ³. The constant c_3/2 = 0.2985412… is sharp. So Δ_3 = c_3/2, where Δ_d = sup|g−o|/diam K.
2. **Lemma A.** Let o = 0, R = 1, let v be a unit vector and let K contain two points p, q of the unit sphere with |p+q| ≤ 0.15·|p−q| and ⟨q,v⟩ ≤ ⟨p,q⟩⟨p,v⟩. Then ⟨g,v⟩ < (c_3/2)|p−q|. (The second reader: also with 0.2 in place of 0.15.)

* **Hostile audit (14:20 PT): VALID WITH FIXES** F1 (a missing hypothesis in Lemma 3, satisfied in all applications) and F2 (a sentence on rounding errors). Both are in the errata. The auditor repeated the author's computations completely and wrote a second program with directed rounding for the whole covering (Lemma A for 0.01 ≤ b ≤ 0.15, Lemma B on the whole five-dimensional box; near the regular triangle with v orthogonal to its plane it needed a finer grid of directions).
* **Blind reconstruction (14:36 PT): VALID**, no correction of a statement. Lemma A at level 1. Theorem 1 at level 2: the reader had the reduction and four of the criteria on file before the hints were opened, and finished with them open. The proof is different: Ball's theorem is not used. For three contact points it uses sections by the half-planes bounded by the axis ℝ(g−o) (they contain g itself), sections through the line of two contact points, the inequality 16|g|² + 2(1+3t)|g| ≤ 8 of the sheet, and Lemma A; then a covering of the five parameters with an own program. For Lemma A it compares the gain near the maximal sections with the loss in the tetrahedron o, p, q, w.
* **Third reader.** The recorder is the hostile auditor. After my report was final I read the second proof line by line and ran its two programs again (same results). I found one slip and two missing remarks. All three are repaired, and the second proof stands:
  1. *(4.2) and part (e) of `planar.cpp`.* The term l·def(arcsin v_e) must be l·a·def(β), sin β = v_e/a. A factor a ≤ 1 is missing, so the bound D_φ is too small for some φ. With the correct term the program passes again, for 0.15 and for 0.2; for 0.2 it needs a finer grid in φ for the small boxes (`code_record/`). The main program `main3.cpp` uses only the result for 0.2 and is not affected.
  2. *Section 4, "The remaining case".* The text uses that D_φ ≤ 0 for all φ outside [0,π] (for the choice of φ_2 and for the case that there is no φ_2). It is true; the corrected program checks it in every box where it is needed.
  3. *Lemma 3 (i).* If h(e_−), h(e_+) < C and the two rays meet inside E, then Q' is a triangle with the base [e_−,e_+] and an apex t ∈ E, not the hull of the chord and an arc. For the functions h that are used its integral is r_t²(h(t) − 2C)/6. So it is ≤ 0, or it increases when t moves to ∂E on the ray from the midpoint of the chord. Hence the bounds that are derived from the lemma are right.

## What depends on a computation
* First proof: the table of the planar maximum and the inequality (S) (ball arithmetic, 1 minute), Lemma A for 0.01 ≤ b ≤ 0.15 and Lemma B (interval arithmetic, 14 minutes; 9851419 settled boxes). Lemma A for b ≤ 0.01 is proved by hand, except for three numbers from the table.
* Second proof: its table in interval arithmetic; its covering in machine numbers with safety distances and an error estimate by hand (2 minutes).
* Theorem 1 does not depend on earlier computations of the project (supplement, S1). The sharpness uses the known bodies with diam K = 2R.

## Known and new
Known: d = 2, Δ_2 = c_2/2 (Eggleston 1969); the convexity theorem behind Lemma 1 (K. Ball, Studia Math. 88 (1988), 69–84); Jung's theorem; the inequality of Minkowski and Radon. The question for d ≥ 3 is asked in Croft–Falconer–Guy, A25 ("This problem has obvious analogs in three or more dimensions"). New as far as we can tell: Theorem 1 and Lemma A. Searches: constructor; auditor 13:49–13:51 PT (web, arXiv, Crossref, OpenAlex); second reader in the morning. Nothing on this pair and the diameter was found for d ≥ 3.

## The sheet
Theorem 1 is Theorem B (e), and the entry ½c_d (d ≤ 3) in the table. The sheet has an outline of the first proof, with Lemma A, and two sentences on the second one; the complete proofs are here.

## The paper `paper/centres-of-convex-bodies`
Its "Remark on dimension three" (`main.tex`, line 139; md5 a17707275490ab1e39f966c4a76a98ae) is correct word for word. Line 87 says "A dash means that we do not know the sharp constant"; for this one entry and d = 3 the remark and the first sentence of Section 9 correct this. The paper was not changed.

## Open
The value of Δ_d for every fixed d ≥ 4. For d = 4 the numerical experiments do not contradict Δ_4 = c_4/2 (the regular contact triangle comes within 0.5 per cent). For d ≥ 5 we have Δ_d > c_d/2.

## Recorded
Sheet N121 (stays partial), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 14:45 PT.
