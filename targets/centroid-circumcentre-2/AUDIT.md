Curated by Paata Ivanisvili
# AUDIT — target `centroid-circumcentre-2` (N121; 22 December 2026, PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (constructor bc-ccfb61b0, 05:29 PT) | 341de552698e2dd8c55b9bb2149466e8 | before the errata 17c78dd0124f68d3f95adb0a30f3fb93 (this version was audited); only the section "Errata after the audit" was added |
| `blind_statements_A.md` | 5bbc692f0feb4da9f631b01848248c4a | statements for the blind reader |
| `audit_hostile_A.md` (bc-700d7608) | 26bef669721a30930ef0019574472dc9 | final 06:01 PT |
| `blind_reconstruction_A.md` (bc-37da1b33) | 82bf184f23b80eb7a2995e7f1e3cd863 | proofs on file 05:55 PT, literature and disclosure added 06:03 PT |

`blind_hints_A.md` (d248772ae39aaf9367dd4edc04592783) was not opened by the blind reader. `code_A/`, `code_audit_A/`, `code_blind_A/` contain numerical checks only; no proof depends on a computation.

## Verdict (06:06 PT): VERIFIED, a further partial answer to N121
* **Hostile audit A: VALID**, all claims, line by line; no error in a proof. Required: one citation (R1) and three changes in the proposed sheet text (R2–R4). Own programs, no violation. The proof of Theorem 1.1 in the preprint arXiv:2611.11635 was read as well and found correct.
* **Blind reconstruction A, level 1: VALID**, all statements, no correction. Other proofs of all main steps: the bound for the Steiner point by pairing values of the support function; the bound for the boundary centroid from the volumes of the projections of K ∩ {x_1 ≥ t} (an almost monotone quantity, no cut at the height T and no use of the inequality of Minkowski and Radon); the one-dimensional inequality from a maximum over a family of functions with two parameters; a complete proof of the localization step (bisection), so no imported theorem except Brunn–Minkowski.
* *Disclosure of the blind reader.* After its proofs were on file (05:55 PT) the search tool showed it the abstract, the introduction and the first lines on sharpness of the preprint; it did not open the text. I see no influence on the proofs.
* **Third reader.** The recorder is the hostile auditor. After my verdict was saved I read the blind reconstruction completely, line by line; no error found.

**Verified twice:**
1. **Theorem 1.** |⟨s(K)−c(∂K),u⟩| < ((2d−3)/(2d−2))·w_K(u) for d ≥ 3; the constant is optimal for every d ≥ 3. (For d = 2 the same formula gives the known sharp constant 1/2, and the inequality is strict there too.)
2. **Theorem 1'.** For K with the projection [0,1] on the first axis: ⟨s(K),e_1⟩ ≤ (1+T)/2 and ⟨c(∂K),e_1⟩ ≥ T/(2(d−1)), d ≥ 2, T the supremum of the first maximum points of the widths of the sections. If one width is nondecreasing on [0,τ], then ⟨c(∂K),e_1⟩ ≥ τ/(2(d−1)).
3. **Theorem 2.** |⟨c(∂K)−c(K),u⟩| ≤ D_d·w_K(u), d ≥ 2.
4. **Theorem 3.** |c(∂K)−c(K)| ≤ D_d·diam K and |c(∂K)−c(K)| < (D_d/γ_d)·w̄(K), both constants optimal for every d ≥ 2.

Item 2 with T = 1 is the positive answer to Problem 6.4 ("the missing lemma") of `paper/centers-mean-width`. Item 3 is the hypothesis (H_d) of that paper.

## Fixes
| Fix | Status |
|---|---|
| R1: localization lemma, cite Lemma 2.1 of Kannan–Lovász–Simonovits (1995); the 1993 paper has "upper" in place of "lower" semicontinuous | errata; sheet |
| R2: credit to the preprint, same route | sheet |
| R3: the extremal bodies V_N written out | sheet |
| R4: the refined form with T | sheet |

## Known and new
* Known: Theorem 2 and the diameter part of Theorem 3 (d = 2: Nazarov, Ryabogin, Yaskin 2025; d ≥ 3: preprint of Myroshnychenko, Ryabogin, Tatarko, Yaskin, November 2026, unrefereed). Our proof has the same route; the constructor wrote it before the text of the preprint was read. From the earlier target `centers-mean-width`: Theorem 1 for d = 2, ⟨s(K),e_1⟩ ≤ (1+T)/2, the lower bound for the constant in Theorem 1.
* New as far as we can tell: Theorem 1 for d ≥ 3 and the bounds for ⟨c(∂K),e_1⟩ in Theorem 1'. The bound by the mean width for d ≥ 3 is an immediate consequence of the bound by the diameter; it was conditional on the preprint before.
* Older literature on the centroids of curvature, asked for by the blind reader: T. Kubota, Tôhoku Math. J. 14 (1918), 20–27, and B. Su, Japan. J. Math. 4 (1927), 195–201, were read by the recorder (06:04 PT): loci and coincidence of the centroids of parallel curves and surfaces, no estimates. R. Schneider, Abh. Math. Sem. Univ. Hamburg 37 (1972), 112–132 and 204–217, and R. C. Bose, S. N. Roy (1935) were not accessible; the titles and the citing works give no hint of a bound for the distance.

## The proofs printed on the sheet
Theorem E (= Theorems 1, 1'): complete, proof of the constructor, shortened by the recorder (Step 4 is written with H₊+H₋ = w_ω sin ψ). Theorem F (= Theorems 2, 3): main steps only; complete proofs are here in `constructor_A.md`, Sections 3, 5–7, and in `blind_reconstruction_A.md`, Sections 4–6.

## Not recorded: no second reader
`audit_hostile_A.md`, Section 9: (a) w_K(u)/(2d) ≤ ⟨c(∂K),u⟩−min_K⟨x,u⟩, sharp; (b) for bodies of revolution the sharp constant for the Steiner point and the *boundary* centroid is 1/2 for every d ≥ 2 (the first question of item 4 in Section 9 of the paper). Not on the sheet. The sheet said "1/2 for bodies of revolution" in the item on the boundary centroid; verified is the pair (Steiner point, centroid) (`targets/centers-mean-width/`, Proposition B4). The sentence was corrected.

## Open
|g−o| ≤ c_dR for all bodies, d ≥ 3 (`constructor_A.md`, Section 8, reports what was tried); the pair (g,o) relative to the diameter for d ≥ 3 and to the mean width; the boundary centroid with the incentre or the circumcentre; the Steiner point with the circumcentre, and with the two centroids relative to other sizes than the directional width.

## Recorded
Sheet N121 (stays partial; new Theorems E and F), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 06:08 PT.
Earlier paper: `paper/centers-mean-width`, Version 1.2 (06:04 PT) with a dated note. It would be better to have a Version 2 with the proof of Theorem 1 as a new part of Section 6 and without the conditional statements; this needs a paper audit.

---

# Parts 2–5 (22 December 2026, 11:50 PT)

The sheet N121 was rewritten when these parts were recorded. Letters of theorems in the sections above refer to the sheet of 06:08 PT. On the new sheet Theorem A is the table of all sharp constants, Theorem B collects what is known on the centroid and the circumcentre, Theorem C contains three further inequalities; the old Theorem E is in the table and in Theorem C (c), the old Theorem F is the first row of the table.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A_part2.md` (constructor bc-ccfb61b0, 08:36 PT) | 5464ab9f31638d16e3f1ac836beb7dd7 | audited version cf7009906170d4430ecc6682d08633e7; only "Errata after the audit" was added |
| `audit_hostile_A_part2.md` (bc-4267ccef) | 7cf0b893f4af5f872ecd6c5957faebd0 | final 09:29 PT |
| `constructor_A_part3.md` (same constructor, 09:23 PT) | f34de7b3aece9e2c0e19366f30df4d2f | audited version d3e017cb1c3247acf54d0c52caf0a259; only errata added |
| `audit_hostile_A_part3.md` (bc-bab3678a) | be655aa688e228df08f953b24d8ea061 | final 09:32 PT |
| `blind_reconstruction_A_part3.md` (bc-f8afb62e) | 0002cb828f11bbd942be84ec23bfdbcc | level 1, final 09:34 PT |
| `constructor_A_part4.md` (same constructor, 09:48 PT) | 2c9224100d200d8cd002af8d7c563810 | audited version eb9d497345980dec100d3d18d270fd9e; only errata added |
| `audit_hostile_A_part4.md` (bc-4267ccef) | 569c957ad81d489fb9f9f2e48ff972e5 | final 10:25 PT |
| `blind_reconstruction_A_part4.md` (bc-f8afb62e) | 345be612216106104fd0e1762cc39f96 | level 1, final 11:09 PT |
| `constructor_A_part5.md` (same constructor, 10:06 PT) | d49475982abdd240f56be1ef107e0ec4 | audited version c853ab3f54dcb1a8fcd78a91828120cb; only errata added |
| `audit_hostile_A_part5.md` (bc-4267ccef) | d27f1939e71ca49fc22794fe8f8ba370 | final 10:25 PT |
| `blind_reconstruction_A_part5.md` (bc-0b761883) | bf9ad89c9092de32dea5e1729d090863 | level 1, 10:24 PT, last change 11:19 PT; the proofs are in `../centroid-circumcentre-3/blind_reconstruction_A2.md` |

The statements files `blind_statements_A_part2.md` to `_part5.md` belong to them. The blind readers did not open the hints files.

## Part 2: a second proof of |g−o| < c_dR for 3 ≤ d ≤ 9. Hostile audit: VALID; no blind reconstruction
Theorem 4 is Theorem 10 of `../centroid-circumcentre/constructor_A3.md` in these dimensions. Other method (one contact point at a time, the divergence theorem with a weight, inequalities between functions of three variables); found without knowledge of `constructor_A3.md` (see the record there). Programs that belong to the proof: `code_A/oc_common.py` 7c76ba9db59644557c1235c7a88e37c2, `code_A/oc_near.py` 84e3b10e3ba8f3780af4d410704dcf13, `code_A/oc_far.py` a803d4d212c613b6cdd649759df85a7d; second program `code_audit_A_part2/own_rays.cpp` bf49cfa59ca8d476859eac42536a5dc1. The statement itself is verified for every d ≥ 3 (Supplement A3 there); the sheet mentions this proof as a further one.

## Part 3: boundary centroid and incentre. Verdict: VERIFIED
1. **Theorem 5.** d·⟨c(∂K)−p,u⟩ ≤ (d−1)·max_{x∈K}⟨x−p,u⟩ + d|K|/|∂K| − dist(p,∂K) for every p ∈ K and every unit vector u, d ≥ 2; equality for cones with apex p.
2. **Theorem 6.** For every incentre i: |⟨c(∂K)−i,u⟩| < ((d−1)/d)w_K(u), |c(∂K)−i| < ((d−1)/d)diam K, < (2(d−1)/d)R, < ((d−1)/(dγ_d))w̄(K); all four constants are sharp for every d ≥ 2.

Hostile audit VALID; required: two citations (F1, F2; both on the sheet) and one sentence for the proof of the sharpness (F3; in the errata, since the sheet no longer prints this proof). Blind reconstruction, level 1: VALID, complete own proof (comparison of ∂K and ∂(tK) by the nearest point map; a second proof by polytopes). The same theorem was found independently by the second author (`../centroid-circumcentre-3/constructor_A.md`, Theorem 1). The recorder read the proof line by line before the reports were opened: no error.

## Part 4: the circumcentre and the directional width; the Steiner point in the plane. Verdict: VERIFIED
1. **Theorem 7.** |⟨c(∂K)−o,u⟩| < ((2d−3)/(2d−2))w_K(u), sharp for every d ≥ 2.
2. **Theorem 8.** (a) |⟨g−o,u⟩| < ((d−1)/d)w_K(u), sharp for every d ≥ 2. (b) |⟨i−o,u⟩| < w_K(u), sharp for d ≥ 3; for d = 2 the bound is ½w_K(u), attained. (c) |⟨s(K)−o,u⟩| < w_K(u), sharp for d ≥ 3; for d = 2 the bound is ½w_K(u), strict and sharp.
3. **Theorem 9.** d = 2: |s(K)−o| ≤ R/π and ≤ diam K/(2π); equality exactly for half-discs.

Hostile audit VALID; one citation (F1: Durocher–Kirkpatrick 2006; on the sheet) and remarks on wording. Blind reconstruction, level 1: VALID, all statements, complete own proofs. Theorem 8 (c) and Theorem 9 (without the equality case) were found independently by the second author. No computation is used.
*Third reader.* The recorder is the auditor. After my verdict was final I read the blind reconstruction (version of 11:02 PT) line by line; no error found. Its proof of Theorem 7 for d = 2 is much shorter than Section 4 of the constructor's text.
*Correction to the audit report* (`audit_hostile_A_part4.md`, F1; found by the auditor at 11:04 PT, the report itself was not changed): "Conjecture 4.23" is wrong; there is no source for this number. In dimension three the thesis of S. Durocher has Theorem 4.22 (the constant is at least 1.2017) and the remark that this bound is conjectured to be tight. The auditor saw these passages (Theorem 4.20, Corollary 4.21, Theorem 4.22) in excerpts shown by a search tool, not in the complete thesis. (30 December 2026: withdrawn; Conjecture 4.23 is in the full text of the thesis. It is proved now, see sheet N121, Theorem G(a).)

## Part 5: centroid and circumcentre relative to the mean width. Verdict: VERIFIED (Theorem 11); an extension to 7 ≤ d ≤ 19 has one check only (out of date: see Part 6)
1. **Theorem 11.** Let κ_d = (d−1)/(2(d+1)γ_d). (a) |g−o| < κ_dw̄(K) for every K if d ≥ 20. (b) The same for d ≥ 4 if diam K = 2R. (c) κ_d is optimal in both classes for every d ≥ 2.
2. **Extension, not counted as verified:** (a) for every d ≥ 7. This is the proof of the blind reader (`../centroid-circumcentre-3/blind_reconstruction_A2.md`, Theorem A and Section 4). For 7 ≤ d ≤ 19 it is the only proof, and one other person (the recorder) has checked it. On the sheet it stands under "Checked by one reader only".

Hostile audit of Theorem 11: VALID; all numerical estimates verified in ball arithmetic by an own program. Blind reconstruction, level 1: VALID, own proof. *Check of the extension (recorder, after the verdict on Theorem 11 was final):* I read Lemmas 1–4, Theorem A and Section 4 line by line; the four cases of Lemma 1, the reflection argument of Lemma 4 and the three coefficients at the end are correct. Own tests (`code_record/check_mean_width_d7.py`): Lemma 1 on 200000 random data, the closed formula for J(χ) against numerical integration, and J(χ) ≥ 1+0.17 sin²χ in ball arithmetic for cos(χ/2) ∈ [.01,.9999] (near the end points the proof by hand was checked). The infimum of (J−1)/sin²χ is 0.1884…, so this method cannot give d = 6.
*What depends on a computation:* (b) for d = 4 uses |g−o| < c_4R for diam K = 2R (Theorem 7 of `../centroid-circumcentre/constructor_A2.md`, verified).
*Not used here:* `IDEA_mean_width.md` in this folder (all d ≥ 4). Its checks were finished later: see Part 6.
*Remark on a program.* `code_blind_A_part5/check_width.py` calls the integration routine of the library Arb without the flag that is necessary for powers with half-integer exponents. No proof recorded here uses it; the recorder found no changed number in 312 sample values.

## Known and new
* Known: the inequality of Minkowski and Radon; |K| < r|∂K|; for the boundary centroid the sharp ratio of the distances from two parallel supporting planes, d = 2, 3 (Sz.-Nagy 1949); for triangles |c(∂K)−i| < ½diam K (from Sz.-Nagy 1949 and Franzsen 2011); in the plane max_{x∈K}|x−s(K)| ≤ 1.1153…R (Durocher, Kirkpatrick 2006); w̄(K) ≥ 2γ_dR (Linhart 1977), stability with constants that depend on d (Böröczky, Hug 2020).
* New as far as we can tell: Theorems 5–9 and 11, with the exceptions just named; Theorem 8 (b), (c) for d ≥ 3 say that a trivial bound is sharp.

## Open
The boundary centroid and the circumcentre relative to R, the diameter and the mean width; the centroid and the circumcentre relative to the mean width for d ≤ 6 (d = 2, where the constant is larger; d = 3; 4 ≤ d ≤ 6 if diam K < 2R), and a second check for 7 ≤ d ≤ 19.

## Recorded
Sheet N121 (stays partial; new table of all ten pairs; ideas of the proofs, the complete proofs are here), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 11:50 PT.
Earlier paper: `paper/centers-mean-width/main.tex`, Section 9, items 3 and 4 (lines 826–827), are partly answered now; not changed.

---

# Part 6: the centroid and the circumcentre relative to the mean width, every convex body in every dimension d ≥ 4 (22 December 2026, 12:32 PT)

This part replaces what Part 5 says about 7 ≤ d ≤ 19 ("one check only") and about `IDEA_mean_width.md` ("not used").

## Files
| File | md5 | Remark |
|---|---|---|
| `IDEA_mean_width.md` (bc-0b761883, frozen 11:30 PT) | 208023ea37f404ba165e143e63eb4ef7 | audited version d07d7bd7f34cabca6614989c20c963d1; only "Errata after the audit" was added |
| `blind_statements_mean_width.md` | 4c6b1feb1a9e4a08dda1a30ec4cffa1c | statements for the blind reader |
| `audit_hostile_mean_width.md` (bc-3c41b338) | 027266f48704cbe22a9aa522ebb41a98 | final 11:54 PT |
| `blind_reconstruction_mean_width.md` (bc-a6579f6e) | 61ea1c39c90585bf0a673d9cb238b21f | level 1, final 12:28 PT; the hints were not opened |
| `../centroid-circumcentre-3/blind_reconstruction_A2.md` (bc-0b761883) | 3334b871830cb59d6b2289f762c14049 | base of the first proof: the case d ≥ 7 |

The author of `IDEA_mean_width.md` is the blind reader of Part 5; it is a continuation of that work.
Programs that belong to the first proof: `code_audit_mean_width/prove_width.py` c86ac53f9333f5f7d9aa06b5f8ac264c and `code_audit_mean_width/prove_poly.py` 36d94838d17829622d204549ef9474b3. Programs that belong to the blind proof: `code_blind_mean_width/verify_width.py` 3a8ddee8aa8e7fc0c9be0a2c66b58ab2, `code_blind_mean_width/corner.py` 076d11dea4b6b7e2c978e01f84737a6a, `code_blind_mean_width/make_poly.py` a7db6aa94fe96d7a6714189c56cff128 and `code_blind_mean_width/verify_Cd.cpp` cc2d99db91df8e42e77410b9b7d56dec with `fields.json`. All other files in these folders are tests.

## Verdict: VERIFIED
1. **Theorem 1.** For every d ≥ 4 and every convex body K ⊂ ℝ^d: |g−o| < κ_d·w̄(K), κ_d = (d−1)/(2(d+1)γ_d). (κ_d is optimal, also for diam K = 2R, and the inequality is false for d = 2: Part 5 and `../centroid-circumcentre-3/AUDIT.md`.)
2. **Theorem 2 (a).** For every d ≥ 2 and every K: (d+1)²|g−o|²+2(1+dt)R|g−o| ≤ (d²−1)R², where −tR ≤ 0 is the smallest height of the contact points of a representation of o in the direction of g−o. In particular (d+1)²|g−o|²+2R|g−o| ≤ (d²−1)R²; this is better than |g−o| < √((d−1)/(d+1))R.
3. **Theorem 2 (b).** |g−o| ≤ C_dR with C_2, …, C_6 = .4327, .6025, .6954, .7540, .7950. True, but weaker than the sharp bound with c_d (`../centroid-circumcentre/AUDIT.md`, Supplement A3). It is an auxiliary result and not on the sheet.

* **Hostile audit (11:54 PT): VALID; Theorem 2 (b) VALID WITH FIX F1.** F1: the author's program for the polynomial inequality (3.2) works in double precision and is not a proof; `prove_poly.py` of the auditor proves (3.2) with the same coefficients (exact rational numbers, ball arithmetic) and is a part of the proof. Applied as an erratum. The inequalities for d = 4, 5, 6 were proved again by `prove_width.py` with other formulas.
* **Blind reconstruction, level 1 (12:28 PT): VALID**, all three statements, no correction. *Another proof* of Theorem 1, for all d ≥ 4 in the same way: another lower bound for the mean width with an elementary closed form, a separate elementary argument if a contact point is close to the direction opposite to g−o, and a computation for the rest (4 ≤ d ≤ 19 one by one, all d ≥ 20 at once).
* **Third reader (the recorder, 12:23–12:31 PT).** I read both proofs line by line. Checked by hand: Theorem 2 (a) in both versions, the averaging of the pointwise inequality, inequality (4.1) for function 1 and the construction of function 2, the logic of both cases in Section 5; in the blind proof (2.2), Lemma 4.1 (four cases), Proposition 4.2 (its closed formula numerically), Lemma 4.3, Lemma 5.1 (its table of constants only by running `corner.py`) and Section 6. No error found. I ran `prove_width.py`, `prove_poly.py`, `verify_width.py`, `corner.py` and `verify_Cd.cpp` again from copies: the same results. Own spot checks: `code_record/check_part6.py`.

## What depends on a computation
| Range | First proof | Second proof |
|---|---|---|
| d = 4, 5, 6 | `prove_width.py`, and an upper bound for \|g−o\|/R: Theorem 2 (b) with `prove_poly.py`, or \|g−o\| < c_dR | `verify_width.py`, `corner.py`; for d = 4 also \|g−o\| ≤ .71R with `verify_Cd.cpp` |
| d ≥ 7 | nothing | `verify_width.py`, `corner.py` |

Theorem 2 (a) is proved by hand twice. For d ≥ 20 there is a third proof (Part 5).

## Known and new
Known: Linhart's inequality w̄(K) ≥ 2γ_dR; the inclusion of K−g in √(d(d+2)) times the inertia ellipsoid (Kannan, Lovász, Simonovits 1995); for d = 2 the sharp bound relative to R (Dutkevich, Scott). New as far as we can tell: Theorem 1; Theorem 2 (a) for d ≥ 3 (not sharp). Searches: auditor 11:45 PT, blind reader 12:26 PT; nothing on this pair and the mean width.

## The sheet
Theorem 1 is in the table and is Theorem B (b); Theorem 2 (a) is formula (4) there, with a short complete proof. The subsection "Checked by one reader only" was removed.

## Open
The mean width for d = 2 (the constant is larger than κ_2 = π/12) and for d = 3 (the best constant lies between κ_3 = 1/2 and c_3 = 0.5970…). Both methods fail for d = 3; the numerical experiments in Section 6 of `IDEA_mean_width.md` are inconclusive.

## Recorded
Sheet N121 (stays partial), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 12:32 PT.
