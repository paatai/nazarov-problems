Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

(Version 2; only the new parts have to be audited. Version 1 was final: both paper audits ACCEPT WITH FIXES, all fixes applied.)

# STATUS: Sharp bounds for the distances between five centres of a convex body (problem N121)

Version 2, 29 December 2026, 15:33 PT. 32 pages, 21 references.
`main.tex` md5 4f5184e4a55226280d63d6ad270c8d49; `main.pdf` md5 b088dbe3ae2467eb4911b0b6b95ae7de (changes with every build).
Compiled three times without errors, warnings, undefined references, overfull or underfull boxes.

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

**Not in the audited texts (please check):** Remark 9.2(a), (b) (both are immediate from Lemma 9.1); in Section 9.3 the estimates ϰ < 0.2072, a < π/2, c > 0 without numerical values of α₀; in Section 9.4 the bound g₂ ≥ T/2 for D ≥ 3; the proof of N(f) ≥ 0 with the equality case; the formula 1+ζ−ζ²−ζ³+ζ⁴ in Section 10 (the auditor had checked its maximum).

**What a paper auditor should attack first.** 1. Lemma 9.1: the function φ and the use of Chebyshev's inequality. 2. Section 9.3, Step 3: the arc 𝒜, the second derivative when a bisector leaves N, the second move. 3. Section 9.3, equality. 4. Lemma 9.3: convexity in ξ, the set X, the function G. 5. Section 9.5: the reduction from (9.11) to (9.12), the corner, the ranges of the two programs against the text. 6. Remark 9.4: the count of the means, the exponent o(n).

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
