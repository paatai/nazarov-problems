Curated by Paata Ivanisvili

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

(This holds for version 1 and for the new parts of version 2. The record of version 1 is at the end of this file.)

**30 December 2026, 12:02 PT: dated note.** Section 10, first lines: many of the open questions are answered since; the present state is on the sheet N121 (Tables 2 and 3). No theorem and no proof was changed; version number and status stay. `main.tex` md5 55085c03010a84ab1273f9c1ee53be98 (before: bb94205b02d96a92c62a80a9003d0d22), `main.pdf` 32 pages.

**30 December 2026, 17:43 PT: dated note (credit).** Section 1.7: the review of Scott (1989), Zbl 0671.52001, says that he "also discusses the n-dimensional analogue of the problem"; the paper itself was not seen. The same remark is on the sheet N121. No theorem and no proof was changed; version number and status stay. `main.tex` md5 33134e1e1e36de2fb227e2810c2832f8 (before: 55085c03010a84ab1273f9c1ee53be98), `main.pdf` 32 pages.

# STATUS: Sharp bounds for the distances between five centres of a convex body (problem N121)

Version 2, final text of 29 December 2026, 17:43 PT. 32 pages, 21 references.
`main.tex` md5 bb94205b02d96a92c62a80a9003d0d22; `main.pdf` md5 be9597dccb81951ed57816cb75b861d7 (changes with every build).
Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Paper audits of version 2

| report | md5 | verdict |
|---|---|---|
| `audit1_v2.md` (programs: `code_audit1_v2/`) | 64711a4648e70f3258f6f483529f6685 | ACCEPT WITH FIXES; fatal 0, major 0, minor 1, cosmetic 6 |
| `audit2_v2.md` (programs and patch: `code_audit2_v2/`) | 7f345090f8ea9709fcd19c6cdcc44c04 | ACCEPT WITH FIXES; fatal 0, major 0, minor 1, cosmetic 4 |

Audited text: draft of version 2, 29 December 2026, 15:33 PT, `main.tex` md5 4f5184e4a55226280d63d6ad270c8d49, 32 pages; scope: everything that differs from version 1 (both auditors compared the two texts). Both auditors derived all new proofs again and found no error in a statement or a proof. Both ran the two programs of Section 9.5 again and read them against the text. Audit 2 has also proved all computer-assisted inequalities of Section 9.5 again with an own program in integer arithmetic (`code_audit2_v2/n121_sec95_integer.py`). No number of a theorem, lemma, section or formula changed.

## Fixes of both audits and where they were made

| place | audit 1 | audit 2 | text in the paper |
|---|---|---|---|
| Abstract: the constant for s, g and the mean width is best possible | 2 | - | audit 1 |
| Abstract: also the bound by R for s, g rests on the computation | - | 1(a) | audit 2 |
| 1.6, after Theorem 6: (a) without, (b) with a computation | - | 1(b) | audit 2 |
| 1.6: the bound 1/12 of the perimeter for g, b is in [NRY] | 1 | - | audit 1 |
| 1.7, first paragraph: [NRY] treat for d = 2 also the perimeter | 1 | - | audit 1 |
| 1.8: "For Theorem 6(a)", "For Theorem 6(b)", "For Theorem 7" | - | 3 | audit 2 |
| 9.2: the case s = 0 | 3 | 4 | same text in both |
| Remark 9.2(b): for d = 2 the lower number is 0 | - | 5 | audit 2 |
| 9.3, Step 3: why A is an arc; sign of the second derivative and the exceptional values | 5 | - | audit 1 |
| 9.3, Step 3: the whole arc from phi_3 to the bisector lies in N | - | 2 | audit 2 |
| 9.5: rounding of the library functions in the second program | 4 | - | audit 1 |
| Remark 9.4: conclusion written out | 6 | - | audit 1 |

**Not applied.** Audit 1, issue 7 (a sentence on Conjecture 4.23 in Durocher's thesis, Section 10): marked as optional and in one report only. Audit 2, remark on the similar letters l and ell in Section 9.4: the report requires no change.

**Checks at the merge.** The source was compared with the audited source word by word: only the places of the table are changed. The pages 1-5 and 25-32 of the new PDF were read. All programs of audit 2 were run again: same results, only the running times differ. The programs in `code/` were not changed. The texts taken from audit 1 (see the table) were written by the merger, who is the author of audit 1, and had no second reader. They are wording, one credit (checked in the text of [NRY]) and two reasons in Step 3 of Section 9.3. The texts taken from audit 2 were checked by the merger.

## New in version 2 (all changes: `REVISIONS.md`)

* **Theorem 6(a):** |s−g| < ((d−1)/(2(d+1)γ_d))·w̄(K) for every d ≥ 2; best possible.
* **Theorem 6(b):** d = 2: |s−g| < diam K/6 and < R/3; best possible. The last step uses a rigorous computation (Section 9.5; two independent programs).
* **Theorem 7:** d = 2: |s−o| ≤ ϰ·w̄(K), ϰ = 0.194512…, with all bodies of equality.
* Lemma 9.1, Remarks 9.2 and 9.4, four entries of Table 1, the credit to McMullen, the item on the Steiner point in Section 10.

**Sources (md5).** `targets/centres-revolution-positivity/`: `constructor_A.md` 882c62336eaed83d30e9d772f83049b4 (Part A), `audit_hostile_A.md` 3378248c3d31871b71c82857998549cb, `blind_reconstruction_A.md` 26692b0cc9def2f04ecd77b3defe7fd9; `catalog/recheck/sweep_2026_12_29_older/notes_F.md`, Result 1c (hand computations of Section 9.5).

| Part of the paper | Origin |
|---|---|
| Lemma 9.1, Section 9.2 | blind reconstruction, A1 |
| Section 9.3 | constructor, Theorem 2, with fix A2-1 of the hostile audit |
| Section 9.4 | constructor, Theorem 3; the case D ≥ 3 in a shorter form than fix A3-2 |
| Section 9.5 | notes_F, Result 1c, with fix A3-1; programs of the constructor and of the auditor |
| Remark 9.4 | constructor's remark; the proof follows the auditor's check |

**Points that were not in the audited texts of the target**: Remark 9.2(a), (b); in Section 9.3 the estimates ϰ < 0.2072, a < π/2, c > 0 without numerical values of α₀; in Section 9.4 the bound g₂ ≥ T/2 for D ≥ 3; the proof of N(f) ≥ 0 with the equality case; the formula 1+ζ−ζ²−ζ³+ζ⁴ in Section 10. Both paper audits checked them: correct.

| command (folder `code`) | output | time |
|---|---|---|
| `python3 cert_N121_diam.py` (python-flint) | `cert_N121_diam.txt` | about 2 s of computing time |
| `g++ -O2 -frounding-math check_A3_laststep.cpp -o check_A3 && ./check_A3` | `check_A3_laststep.txt` | about 10 s of computing time |

Numerical tests made for version 2 (evidence only, not in the folder): Lemma 9.1 for d = 2, 3, 4, 6, 10 and random polytopes, Theorem 6 for 40000 random polygons, the formulas of Section 9.3, Steps 2 and 3. No violation.

---

# Record of version 1

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 14:32 PT. 26 pages.
`main.tex` md5 a17707275490ab1e39f966c4a76a98ae; `main.pdf` md5 6908b55078d51d85c7ce61e6a827f4d1.
Compiled three times without errors, warnings, undefined references or overfull boxes.
Older paper on this problem: `paper/centers-mean-width` (cited, not repeated).

## Audits
| audit | md5 | result |
|---|---|---|
| `audit1.md` | baab74b9d8d683262fd07008a8da6d56 | ACCEPT WITH FIXES; fatal 0, major 0, minor 7; two optional additions |
| `audit2.md` | e5cc69ea4b92c4ab091cb59f1248b225 | ACCEPT WITH FIXES; fatal 0, major 0, minor 8 |

The audited version was draft 1 (13:12 PT, `main.tex` md5 cbcfca89246f3fc5b3ab905144a42d47, 25 pages). Both auditors derived all proofs again, ran all programs again and tested the inequalities on random bodies; no theorem and no proof had an error. No theorem, no number of a statement and no formula number changed.

**Changes.** (1) The internal comment before Section 9 is deleted. (2) Credits in Section 1: the first row of the table rests on an unrefereed preprint if d >= 3 (now also said after the table); the older paper has the entries for the mean width and R in this row, and the lower bound for the pair s, b; Sz.-Nagy expected his inequality in every dimension; the source of the number of Dekster's lemma. One new reference (arXiv:2509.05028). (3) New paragraph at the end of Section 3.3: Sz.-Nagy's bound in every dimension, sharp. (4) Section 9, second item: shorter, it uses (3). (5) Section 9, third item: lower bound 1.1153... for s, i and R, d >= 3, with proof. (6) One sentence each in the proofs of Proposition 4.2 and Lemma 4.3(a), at the beginning of Section 7 (the case g = o) and in Section 6.5 (language and library of the programs). (7) `code/mean_width_verify.py`: first line added, two comments; the first line was also added to the three output files.

**Deviations from the audits.**
* Audit 1, M2, asks to delete "Lemma 1.3" in the citation of Dekster, because no source for the number was known. Audit 2 found one: arXiv:2509.05028, Section 1, cites the inequality as "Lem. 1.3 (5)". The number stays, and both sources are cited.
* Audit 1, M3, and audit 2, fixes 3 and 6: instead of the short sentences the full text of the first optional addition of audit 1 is used (complete proof and sharpness). Both auditors had found the proof independently.
* Second optional addition of audit 1: included in a shorter form. Second check by auditor 2: proof read line by line; the number 1.1153 computed again; one example in R^3 computed.
* The remark on d = 3 after Theorem 4 and the change of the first item of Section 9 are not in the audits; they follow the order for the merge. Exact text: the paragraph "Remark on dimension three" after Theorem 4; in Section 9 the first sentence and "for every fixed d >= 4"; reference [11].

## Contents
* Theorem 1: table of the ten pairs of the five centres (width, diameter, mean width, circumradius).
* Theorem 2: |g-o| < c_d R for every convex body, d >= 3; sharp also for diam K = 2R. Computer-assisted (Section 6.5).
* Theorem 3: |g-o| < (d-1)/(2(d+1)gamma_d) * (mean width), d >= 4; sharp; false for d = 2. Computer-assisted for 4 <= d <= 9 (Section 7.4), and there it uses Theorem 2.
* Theorem 4: the constant relative to the diameter: bounds for every d, (1/sqrt 2)(1-4/d)+O(d^{-3/2}), structure of nearly extremal bodies. (The bound Delta_d <= (d/(2d+2))^{1/2} c_d uses Theorem 2; (b) and (c) do not.)
* Theorem 5: two more precise inequalities (boundary centroid; Steiner point against every point of K).
* End of Section 3.3 (added at the merge): Sz.-Nagy's bound for the boundary centroid in every dimension, with sharpness.
* Section 9, third item (added at the merge): for s, i and R the best constant is at least 1.1153... if d >= 3.
* The case d = 3 relative to the diameter (`targets/centroid-circumcentre-diameter`) is mentioned in one remark after Theorem 4, with a reference to the target and without a proof. It was not part of the paper audits. At 14:31 PT both check reports of the target were final and positive (hostile audit e5696448545c72f94445f1d81db59535: VALID WITH FIXES, both minor, the statement does not change; blind reconstruction f10c6df3c25201a81e7a3a660535b462: VALID, complete proof with an own program); its `AUDIT.md` was not written yet.

## Sources (md5 of the versions used)
| section | source |
|---|---|
| 2, 3, 6.1 | `centroid-circumcentre/constructor_A.md` 27b105aa4fd118b4196dfbde07c0c4bc; `centroid-circumcentre-2/constructor_A_part3.md` f34de7b3aece9e2c0e19366f30df4d2f; sheet N121 b0de8d01c3d944eff0f4f4fb8fa9a844 |
| 4, 5.5 | `centroid-circumcentre-2/constructor_A_part4.md` 2c9224100d200d8cd002af8d7c563810; `blind_reconstruction_A_part4.md` 345be612216106104fd0e1762cc39f96 |
| 5 | `centroid-circumcentre-3/constructor_A.md` ce254b296b0a04e425d33c7863548684; `blind_reconstruction_A.md` 302cfd98371bd49273e87d40208fd9c9; `centroid-circumcentre-2/constructor_A.md` 341de552698e2dd8c55b9bb2149466e8 and `blind_reconstruction_A.md` 82bf184f23b80eb7a2995e7f1e3cd863 |
| 6 | `centroid-circumcentre/blind_reconstruction_C3.md` 5816544fe364fc854e1d32f4a0d3ae80 (same route as `constructor_A3.md` c42300558a0ab14e71dd9c77a91c90b3) |
| 7 | `centroid-circumcentre-2/IDEA_mean_width.md` 208023ea37f404ba165e143e63eb4ef7; `centroid-circumcentre-3/blind_reconstruction_A2.md` 3334b871830cb59d6b2289f762c14049 |
| 8 | `centroid-circumcentre-diameter-large-d/blind_reconstruction_A.md` 1542e319899489985a6054e36ce3add1; `constructor_A.md` 59a160c3a7c3ccd8f685eb73a110808e |

## Differences from the reports of the targets
1. **Correction.** `blind_reconstruction_C3.md`, Lemma 1, claims (d+1)<g,v> < d max x_v + y_v for every y in K. This is false for cones with apex y (equality). The place where it is used is right. The paper has the correct statement (Lemma 2.1(b)) and the argument for the strict inequality (Section 6.1, "Low points").
2. **New in the paper, confirmed by both audits: Theorem 3 for d >= 10 (Section 7.2).** The reports prove d >= 7 with a stability form of Linhart's inequality. The paper uses instead the function phi_1, which is needed for small d anyway, and an estimate of two integrals. This saves about 1.5 pages. In exchange the program covers 4 <= d <= 9 instead of d = 4, 5, 6 (same formulas and code, new values of d).
3. **New in the paper, confirmed by both audits: the short proof of Linhart's inequality** (Lemma 2.2, (2.3)) and of its strict form (beginning of Section 7).
4. Lemma 8.2 is proved by the divergence theorem (one line) instead of a scaling argument.
5. In Case 2 of Section 7.4 the upper end of the range of rho comes from Theorem 2, not from the polynomial inequality of `IDEA_mean_width.md`, Theorem 2(b). This was allowed by the audit; that inequality and its program are not used.
6. Section 9, second item: the bounds 1-1/(2d) and c_{d-1} for the pair b, o and R are remarks of `constructor_A_part4.md`, Section 9, and of the sheet; the derivation of the first one is now at the end of Section 3.3.

## What is quoted and not proved
* First row of the table: Nazarov-Ryabogin-Yaskin (d = 2) and, for d >= 3, the unrefereed preprint arXiv:2611.11635. The paper says so. (The project has its own checked proof: `centroid-circumcentre-2/constructor_A.md`, Theorem 2; it could be added, about two pages.)
* Row s, g: the older paper. Plane: Eggleston, Dutkevich, Scott for g, o.
* Standard facts: Jung's theorem, Brunn-Minkowski, area and coarea formula.

## Programs (folder `code`, Python 3 with python-flint)
| command | output | time |
|---|---|---|
| `python3 circumradius_verify.py fixed 3 1000` | `circumradius_3_1000.txt` | 4 min |
| `python3 circumradius_verify.py boxes 125` | `circumradius_125.txt` | 2-3 min |
| `python3 mean_width_verify.py` | `mean_width.txt` | 10 s |

All three ended with OK / ALL PROVED on 22 December 2026. Afterwards only comment lines of `circumradius_functions.py` were changed; short runs (d = 3, ..., 12; d >= 3000) were repeated. Both auditors ran all three programs again: the outputs are the same except for the running times. At the merge two comment lines of `mean_width_verify.py` were changed and its first line was added; it was run once more with the same output.
Numerical tests made for this draft (evidence only, not in the folder): (2.3), Propositions 4.1 and 4.2, Theorem 5(a), Theorem 2 for d = 2, 3 (random polytopes), the pointwise inequality in Lemma 7.1 for phi_1 and phi_2, Lemma 7.2, and the closed form of J_{phi_2} against quadrature for d = 4, 7, 8, 9. No violation.

## What a referee should check first (checked in both audits: correct)
1. Lemma 6.1, Case B (null vector w), and Proposition 6.2, Steps 2-4.
2. The formulas of the uniform form in Section 6.4 against `circumradius_functions.py`.
3. Section 7: the criterion (7.3), Section 7.2, Lemma 7.3, and the two Lipschitz bounds in Section 7.4.
4. Proposition 8.5, Steps 3-6.
5. Proposition 4.2 for h_- = 0 and the passage from polytopes to general bodies.
