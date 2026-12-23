## Version 3.2 (20:49 PT, 22 December 2026): the quantitative problem (Problem 4) is answered; the paper stays FINAL

Problem 4 asks for a bound of the doubling index by its values at the scales between R/64 and R/16. The answer is no for d ≥ 3 (sheet N099). For d = 2 it is yes for L ≤ 1 and no for L ≥ 1200, and for every L such a bound holds if smaller radii, down to c_L R, are admitted (`paper/boundary-doubling-c1-domains`, Proposition 8.1). A dated note after Problem 4 says so, and one sentence of Section 1.5 now refers to it.
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 3.2".
Acknowledgments: standard acknowledgment sentence.
36 pages. `main.tex` md5 `6a06b3a2979bb4945eb6dcba6319ec85`, `main.pdf` md5 `d61e77bbbc38e042a92daa1dea46e497`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; one underfull page, as before; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `f00430fd700fb6cca83158fa5b4c5b5f`, `main.pdf` md5 `091a52ce1bd85c2f9a300dd7262da36a`; its record follows.

## Version 3.1 (02:28 PT, 22 December 2026): the general question is answered in the negative; the paper stays FINAL

The question whether the boundary doubling index is bounded in Lipschitz domains has been answered since, in the negative, for every d ≥ 3 and already for C¹ domains with arbitrarily small Lipschitz constant (sheet N099, Theorem 1). Changed: the abstract, the paragraph after the quotation in Section 1, two sentences in Section 1.5; a dated note after Problem 1 with the counterexample, the failure of strong unique continuation and the bounded cases beyond the Dini condition; Problem 4; references [Gal] and [N099] added. All theorems of the paper concern special classes of domains and are not affected.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 3.1".
Acknowledgments: standard acknowledgment sentence.
36 pages. `main.tex` md5 `f00430fd700fb6cca83158fa5b4c5b5f`, `main.pdf` md5 `091a52ce1bd85c2f9a300dd7262da36a`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; one underfull page, as in version 3; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `71dd587d97faa833618625687d5992a8`, `main.pdf` md5 `332149adbfa11a0df22000cf8d10813e`; its record follows.

# Status — paper/boundary-doubling-cones

# Version 3: FINAL (2026-12-09 14:27 PT; both version-3 paper audits passed with fixes and both confirmed version 3, revision 1 with PASS: `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md`, sections "Confirmation round (version 3, revision 1)"; `main.tex` md5 `71dd587d97faa833618625687d5992a8`, `main.pdf` md5 `332149adbfa11a0df22000cf8d10813e`, 36 pp.)

# Version 3, revision 1 (2026-12-09, after the two v3 paper audits; confirmed)

- Paper: `main.tex` / `main.pdf`, **version 3 revision 1, 36 pp.** (revision 0: 35 pp.; five bibliography entries now
  fall on p. 36).
  - `main.tex` md5 **71dd587d97faa833618625687d5992a8**, `main.pdf` md5 **332149adbfa11a0df22000cf8d10813e**.
  - Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, pdfauthor "Curated by Paata Ivanisvili" and the
    acknowledgment the prescribed acknowledgment sentence are unchanged. pdfinfo: Author "Curated by
    Paata Ivanisvili", Title the paper title, Creator and Producer empty.
  - Build: scratch directory `/tmp/bdc_v3r1_build`, four passes of `timeout 600 nice -n 10 pdflatex
    -interaction=nonstopmode main.tex`, each with exit status 0. Final log: no undefined references or citations, no
    errors, no LaTeX warnings, **no overfull boxes**; the only message is the underfull vbox on p. 6 that was already in
    revision 0 (page-break glue before §1.5; cosmetic, audit 1 optional item 12). Every bibliography key is cited
    ([Ke] once). Only `main.pdf` was copied back.
  - `code/` is unchanged (md5s in the version 3 tables below); no script was rerun for this revision. The double-precision
    cross products of Corollary 10.23(a) were rechecked in /tmp against exact arithmetic: minimum 1.049·10⁻² on all four
    meshes, double minus exact at most 5.2·10⁻¹⁷ (agrees with `code_audit1_v3/check_polygon_exact.txt`).
  - No git writes; the audit files and `code_audit*_v3/` were not modified.
- Audits (committed in b1ed983d), both **PASS WITH FIXES**:
  - `AUDIT_paper_1_v3.md` (md5 11244a13aae23ffaef90ffeecd317ee7): required R1–R6, optional items 1–13;
  - `AUDIT_paper_2_v3.md` (md5 befce7861ad6a17b332df645102080fa): required F1–F2, optional O1–O7.

## V3 revision 1: fix table

| Audit | Item | Location | Done |
|---|---|---|---|
| 1 R1 + 2 F1 (merged) | history of Lemma 10.11 | §1.6 | yes, audit 2's wording: "the proof of Lemma 10.11 through the Gram matrix, with the explicit constant g₀ (the positivity of c_Q, which is all that Theorem Y uses, was proved in the original write-up by a compactness argument on a torus and confirmed by both checks)" |
| 1 R1 / 1 opt. 13 / 2 F1 | STATUS flagged item 1 | `STATUS.md`, V3 flagged items | yes, rewritten |
| 1 R2 | cross-product check is double precision | proof of Cor. 10.23(a) | yes, audit 1's wording (exact: orientations and edge chain; double precision: cross products, which exceed 10⁻²) |
| 1 R2 (task item 2) | what is exact and what is outward-rounded | proof of Cor. 10.23, first paragraph | yes, new sentence: exact rational arithmetic for the orientation and edge checks in (a) and the gradients in (d); outward-rounded double-precision interval arithmetic for the bound in (d); ordinary double precision with large margins for the cross products in (a) and the values of F_β in (b) |
| 2 O4 | "every interior edge occurs in exactly two triangles" does not follow | proof of Cor. 10.23(a) | yes, "Hence, for a point z ∈ P_I on no edge, …" |
| 1 opt. 5 + 2 O5 | "every operation" rounded outward | proof of Cor. 10.23(d) | yes, "every operation, or short chain of operations on nonnegative quantities" |
| 1 R3 | Euler defect of a rotating tilt; non-applicability only in these coordinates | Remark 11.1 | yes, audit 1's wording, with the term −\|y′\|²φ′ψ |
| 1 opt. 7 | e(r) is defined only for r < r₀ | Remark 11.1 | yes, "for 17t < R and 4t < r₀" and "17ρ₀ < R and 4ρ₀ < r₀" |
| 1 R4 + 2 O1 | GGK chapter for det₃ | §10.4, fact (1) | yes, [GGK, Chs. IX and XI] |
| 1 R5 + 2 O7 | overfull hbox 2.48pt | proof of Prop. P | yes, the identity is displayed; no overfull box remains |
| 1 R6 + 2 F2 | [Ke] not cited | §1.4, method paragraph | yes, "Keldysh's completeness theorem [Ke] (see also [Ma])" |
| 1 opt. 1 | "not under dilations" | abstract, §1.1 | yes, "in general not under dilations"; the abstract also says ψ ∈ C² |
| 1 opt. 2 | pass 2 of the blind reconstruction | §1.6 | yes, adapted: "the blind reconstruction also obtained a version of Corollary F.1 and qualitative versions of Corollaries G.3 and G.4" (checked against the verdict table of `blind_reconstruction_B.md`: H2 VALID, H3 VALID for the classes of its §4; its H2 constant is explicit, so "without explicit constants" was not used) |
| 1 opt. 3 | Remark 4.9 was hostile-only | §1.6 | yes, Remark 4.9 joins Lemma 4.6 |
| 1 opt. 4 | independent check samples the containment | §1.6 | yes, "re-certified the bounds of Corollary 10.23 … with a sampled check of the containment" |
| 1 opt. 6 + 2 O3 | blind range [0.99, 1.15] | Remark 10.25 | yes |
| 1 opt. 8 | χ₀ real | Lemma 10.10 | yes |
| 1 opt. 9 | Fubini step | proof of Prop. 10.20 | yes, band of circles with τ_g ≥ \|β\| sin ϑ₁ − ε on a set of positive area |
| 1 opt. 10 | f ≡ 0 | proof of Lemma 10.16 | yes |
| 1 opt. 11 | real frequencies | §1.3, log-spiral paragraph | yes, "with real, possibly incommensurable, frequencies" |
| 2 O2 | β = 2 statements are proved by Prop. 10.20 | Remark 10.28; §11 after Lemma M | yes, audit 2's wording |
| 2 O6 | resolvent bounds outside every larger double sector | §1.3, log-spiral paragraph | yes |
| 1 opt. 12 | underfull vbox on p. 6 | — | not done (cosmetic; removing it would need \raggedbottom or rewording elsewhere) |
| 1 R2 (alternative) | make the cross-product check exact in the script | `code/certify_gauge.py` | not done; the text fix was chosen, so the code md5 and the certified output are unchanged |
| — (not from the audits) | the present version was also audited | §1.6 | "Each version of this paper was checked by two further audits"; the details written for this paper "are covered only by the two audits of its present version" (both v3 audits checked Lemma 10.11, Lemma 10.17 and Remark 11.1) |

No certified content changed: the statements, constants, intervals and bounds of Corollary 10.23 and the scripts in
`code/` are as in revision 0.

# Version 3, revision 0 (written 2026-12-09 from 21:01 UTC; audited by `AUDIT_paper_1_v3.md` and `AUDIT_paper_2_v3.md`)

- Paper: `main.tex` / `main.pdf`, **version 3, 35 pp.** (version 2: 22 pp.), same title "The boundary doubling index at
  conical points of Lipschitz domains".
  - `main.tex` md5 **fe31f3e69612028c5349f563ff288290**, `main.pdf` md5 **14866729d981a63339559e433531c35d**.
  - Author line unchanged, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; pdfinfo: Author "Curated by Paata
    Ivanisvili", Title the paper title, Creator and Producer empty. Acknowledgment unchanged (the prescribed sentence). No company names, e-mails or affiliations.
  - Build: scratch directory `/tmp/bdc_v3_build`, four passes of `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode
    main.tex`, each with exit status 0. Final log: no undefined references or citations, no errors, no LaTeX warnings, one
    overfull hbox of 2.48pt (proof of Proposition P, `main.tex` l. 1291–1292), none over 5pt, and one underfull vbox
    while the output routine builds p. 6 (page-break glue before §1.5; the page looks normal). Only `main.pdf` was copied
    back.
  - No git writes were made (instruction of the task).
- Answer to N099: unchanged in scope (PARTIAL), with a new partial answer to Problem 3 (`prob:ML2`): S(h) < ∞ for the
  log-spiral cones of Proposition D when |β| < (1 + ((min ψ)₊)²)^{1/2}, for every ψ ∈ C² and every Lipschitz constant
  (Corollary U.1), and beyond this in the cases of Corollaries 10.22 and 10.23. Large twist reduces to Lemma M (§11);
  log-periodic vertices (invariance under one similarity) are open.

## V3 sources (all in `targets/boundary-doubling-lipschitz/`)

| File | md5 | Use |
|---|---|---|
| `AUDIT.md` | 41a8470c56a74efdeff01ec9a301f1cf | "Third pass" and "Coordinator's verdict, third pass (2026-12-09 13:01 PT)": VERIFIED (hostile + blind) for Theorems S, X, D, U, Cor. U.1, Theorem U′ with Props. 4.6–4.7 and Cor. 4.8, Cor. 4.9 (computer-assisted), Prop. P; first- and second-pass verdicts (l. 38–48, 82–90) for §1.6 |
| `constructor_C.md` | f0b7f92601ec40f70af9422ca5b3f128 | statements and proofs of §10 |
| `code_C/certify_gauge.py` | 2ccd5fc3959c17cabc6b5cf900c42e19 | base of `code/certify_gauge.py` |
| `code_C/output_certify.txt` | c7dc9abc6942cf1a53c050ecb9919ea1 | compared with the rerun |
| `code_C/gauge_sector.py` | f28459fcf90a54e49e4f19936d3c3880 | copied unchanged |
| `code_C/spiral_pencil_fem.py` | 2129c149961d042442c4a5c6e42e2861 | copied unchanged |
| `code_C/output_pencil.txt` | b77745f803b62edfdf32ca49a9f2f9b3 | compared with the rerun |
| `code_C/output_gauge.txt` | 8e51b4245e49267df4a7b65f86ebe3af | compared with the rerun (see below) |
| `audit_hostile_C.md` | ac24db3b7e68c3b2509775f30d01816e | fixes m1–m9 (table below) |
| `code_hostile_C/independent_certificate_check.py` | 136b61f1c6d6b610f4ba223e7c63a9ea | base of `code/independent_certificate_check.py` |
| `code_hostile_C/independent_certificate_check.out` | 1a40088f94499fd3514ebd5705c86670 | compared with the rerun |
| `code_hostile_C/rerun_certify.out` | 646b7fd96996d15b583d24b7fcee32d1 | the auditor's rerun of the constructor's script |
| `blind_reconstruction_C.md` | f2d7c6baf671b1a9a2738677afd6dac7 | adoptions below |
| `blind_statements_C.md` | 6ef7afaa559de8b6b977cea8bcbccc48 | items R1–R6 given to the blind reconstruction |
| `NOTE.md` | 3073d98b8d5d3cfa7cc48e959f5707c6 | context |

## V3 changes

- New **§10 "Logarithmic-spiral vertices"** (pp. 22–33): §10.1 spiral coordinates and the cylinder equation; §10.2 the
  quadratic pencil and Theorem S; §10.3 Theorem X, Lemma 10.11, Theorem Y; §10.4 unique continuation (Lemmas 10.13–10.17,
  Theorem U, proof of Corollary U.1, Remark 10.18); §10.5 the gauge form (Lemma 10.19, Theorem U′, Propositions 10.20–10.21,
  Corollaries 10.22–10.23 with the certificate, Remarks 10.25–10.26); §10.6 exact modes (Lemma 10.27, Proposition P,
  Remark 10.28).
- Abstract: one sentence on the log-spiral result added; the sentence "The key estimate is a bound, uniform up to the
  vertex, for the one-sided Euler defect …" removed (the next sentence still names the criterion).
- §1.1: one sentence on Section 10. §1.3: the sentence after Proposition D now points forward; new paragraph "Log-spiral
  vertices" (Theorems S, X, Y, U), **Corollary U.1** (stated on p. 5, proved in §10.4), and a paragraph on Theorem U′,
  Corollaries 10.22–10.23, Proposition 10.20, Proposition P and Remark 10.28.
- §1.4: new method paragraph (Agmon–Nirenberg [AN], Kondrat'ev [Ko], [KMR], Lax [La], Keldysh [Ke] via [Ma]; spiral-specific
  inputs: Lemma 10.1, Theorem S, the angle condition entering only through Lemma 10.17); credit paragraph extended:
  statements of Theorems S, Y, U, U′, Corollaries U.1, 10.22, 10.23, Propositions 10.20, 10.21, P new as far as we can
  tell, methods known in substance, Theorem X known in substance [AN, Ko]. No "Mellin–Floquet reduction" novelty claim.
- §1.5 Scope: large twist (Lemma M) and log-periodic vertices stated as open. **New §1.6 "Verification"** (three passes;
  see flagged item 5); Organization is now §1.7.
- §11 (was §10): Remark 11.1 on C¹ boundaries (new; flagged item 3); Problem 3 retitled "self-similar vertices; answered
  for moderate twist by Corollary U.1", the formal-computation paragraph replaced by the reduction to **Lemma M** and the
  statement that log-periodic vertices are open; Remark 11.2 (was 10.1) ends with the comparison with Corollary U.1; the
  constraints paragraph adds the log-spiral constraints (infinite-order vanishing, no gauge with θ_g < π/4).
- Bibliography: added [AN], [GGK], [Ke], [KMR], [Ko], [La], [Ma], [RS], [Si], [Ti]. DOIs of [AN], [La], [KMR], [Ma], [Si],
  [GGK] checked on Crossref (2026-12-09); [Ko], [Ke], [RS], [Ti] have no DOI.
- §§1–9 keep their v2 numbering; the open problems moved from §10 to §11 (Remark 10.1 → 11.2; Problems 1–4 unchanged).

## V3 numbering map (`constructor_C.md` → paper)

| Constructor | Paper |
|---|---|
| Lemma 1.1 (spiral coordinates) | Lemma 10.1 (`lem:spiralcoord`) |
| — (spiral invariance, m_X, ∂Σ ∈ C²) | Lemma 10.2 (`lem:spiralcone`), new packaging of constructor §1 facts |
| Lemma 1.2 (weak formulation, bounds) | Lemma 10.3 (`lem:weak`), (10.4)–(10.5) |
| Lemma 2.1 (Fredholm) | Lemma 10.8 (`lem:fredholm`) |
| Theorem S | Theorem S (`thm:S`); Remark 10.9 |
| Lemma 3.1 (Laplace transform) | Lemma 10.10 (`lem:laplace`) |
| Theorem X | Theorem X (`thm:X`) |
| Lemma 3.2 (trigonometric polynomials) | Lemma 10.11 (`lem:trig`), **new proof** (flagged item 1) |
| **Theorem D** (dichotomy) | **Theorem Y** (`thm:Y`), renamed because Proposition D exists; limit (10.12) |
| Lemmas 4.1–4.4 | Lemmas 10.13–10.16 (`lem:schatten`, `lem:linearize`, `lem:order`, `lem:quotient`) |
| — (Phragmén–Lindelöf step inside the proof of Theorem U) | Lemma 10.17 (`lem:PL`), after the blind reconstruction |
| Theorem U | Theorem U (`thm:U`); Remark 10.18 |
| Corollary U.1 | Corollary U.1 (`cor:U1`), stated in §1.3 |
| Lemma 4.5 (gauge) | Lemma 10.19 (`lem:gauge`) |
| Theorem U′ | Theorem U′ (`thm:Uprime`) |
| Proposition 4.6 | Proposition 10.20 (`prop:orbits`) |
| Proposition 4.7 | Proposition 10.21 (`prop:strict`) |
| Corollary 4.8 | Corollary 10.22 (`cor:beyond`) |
| Corollary 4.9 | Corollary 10.23 (`cor:explicit`), chart formula (10.24); Remark 10.25 (certificate runs) |
| §4 numerics (gauge thresholds) | Remark 10.26 (`rem:gaugenum`) |
| Lemma 5.1 | Lemma 10.27 (`lem:regular`) |
| Proposition P | Proposition P (`prop:P`) |
| §6 numerics | Remark 10.28 (`rem:modesnum`) |
| §8(a) (C¹ models) | Remark 11.1 (`rem:C1`), proved part only |
| §8(b) (rotating C¹ spirals) | last sentences of Remark 11.1, labelled heuristic |
| §9 (credit) | §1.4 |

## V3 hostile fixes (`audit_hostile_C.md`)

| Fix | Where | Status |
|---|---|---|
| m1: restatement of Theorem X omits σ > 0 | Theorem X and §1.3 | applied: σ > 0 with σ ∉ Re 𝔖 |
| m2: Π is not a finite trigonometric sum | Theorem Y(i), (10.12), §1.3 | applied: Π = (2+2a)log 2 + log(G(s+log 2)/G(s)), the logarithm of a ratio of two positive trigonometric polynomials (also the blind's formulation) |
| m3: tiling argument incomplete | Corollary 10.23, step (a); `code/certify_gauge.py` | applied: oriented-boundary (edge) check and degree argument in the text; exact edge check added to the script (`tiling_check`, 144/144 edges) |
| m4(i): ±10⁻¹⁰ gradient padding not compared with the float error | step (c); script | applied: exact rational recomputation of the gradients in the script (`exact_gradient_error`, max 1.12·10⁻¹⁵) |
| m4(ii): library log and cos not correctly rounded | step (b) | applied: errors below 10⁻¹⁵, far below the margin 1.3·10⁻² |
| m4(iii): right endpoint 1.15 rounds down | step (d); script | applied: `np.nextafter(1.15, 2.0)` in the script, and the text notes the relative outward rounding |
| m5: regularity citation skips H² | Lemma 10.27 | applied: [GT, Thm 8.12] for H², then [GT, Thm 9.15] with uniqueness by [GT, Lemma 9.17] at p = 2 |
| m6: P3 angle 50.8° vs 52.2° | Remarks 10.26, 10.28 | applied: the paper quotes only the n = 64 pencil value |arg μ| ≈ 52° and attributes gauge thresholds to `gauge_sector.py` |
| m7: Γ = 9 valid but loose | Lemma 10.15 | not adopted (optional; 9 is valid) |
| m8: Agmon–Nirenberg precedent | §1.4, bibliography | applied: [AN], [La], [Ko], [KMR], [Ke] via [Ma]; Mellin–Floquet novelty claim not made; Theorem X "known in substance" |
| m9: §8(a) rests on the hostile-only Cor. F.2 | Remark 11.1 | applied: Corollary 9.5 (`cor:iterE`) with η̄ = 4e(4t), and Theorem E(b),(c) at each scale |

## V3 adoptions from `blind_reconstruction_C.md`

- Phragmén–Lindelöf applied to a matrix element of the resolvent, isolated as Lemma 10.17; the angle condition enters only
  there (blind R3: "angle condition = order 2 < π/(2θ₀)").
- The dichotomy limit as the logarithm of a ratio of positive trigonometric polynomials (blind R2; hostile m2).
- Proposition P at ν = 0: the hypothesis Re φ ≢ 0 (blind R6, "ν = 0 caveat"); the proof uses A + Re C = ‖Re φ‖²/(1+a).
- Remark 10.25 quotes the blind's double-precision value tan θ_g ≈ 0.968 on [1, 1.15] as evidence only (blind R5).

## V3 code (`code/`)

| File | md5 | Notes |
|---|---|---|
| `certify_gauge.py` | 7d7180cf5e72cea9c463f61ef7b748e8 | constructor's script (md5 2ccd5fc3…) plus the m3/m4 checks; single-thread defaults |
| `certify_gauge_output.txt` | f9911a89c9fdab449ff392503407e0e3 | rerun 2026-12-09, 1 core, nice 10, 157 s: τ ≤ 0.9035, 0.9377, 0.9717, 0.9972 on [0.99,1.04], [1.04,1.08], [1.08,1.12], [1.12,1.15] (OK); [1.15,1.17] FAIL (1.0141); tiling True (144/144); gradient error ≤ 1.12·10⁻¹⁵; same bounds as `code_C/output_certify.txt` |
| `independent_certificate_check.py` | e2f2cbbe8e0960c5e736269cdf99990c | hostile script (md5 136b61f1…); only change: modules imported from the script's own directory; docstring gives the run line |
| `independent_certificate_check_output.txt` | d21705017a44b9cd501ec5a7bc9bb1bd | rerun, 1 core, 139 s: 0.8903, 0.9235, 0.9565, 0.9811; identical to the hostile `.out` except one blank line |
| `spiral_pencil_fem.py` | 2129c149961d042442c4a5c6e42e2861 | unchanged |
| `spiral_pencil_fem_output.txt` | af79d696972ae09f7ec707c20b4bc3eb | rerun, 1 core, 10 s; equal to `code_C/output_pencil.txt` except entries at rounding level (all differing entries of columns 6, 7, 10 are below 2.8·10⁻¹¹ in absolute value), signs of zero, and three last-digit differences in column 8; all eigenvalues agree to the printed digits |
| `gauge_sector.py` | f28459fcf90a54e49e4f19936d3c3880 | unchanged |
| `gauge_sector_output.txt` | d746b91ca1d81233ad8f87f06e2e91ca | rerun, 1 core, nice 10, 690 s; identical to `code_C/output_gauge.txt` except the order of one conjugate pair in line 24; thresholds β ∈ [1.1804, 1.1848] (ψ = 0.3 + 0.5 cos 2x) and [1.4900, 1.4966] (ψ = 1 + 0.3 cos 2x), quoted as ≈ 1.18 and ≈ 1.49 in Remark 10.26 (numerical only) |
| `constants_check*.py`, `*_output.txt` | unchanged from v1/v2 | see below |

## V3 flagged items

1. **Lemma 10.11 has a different proof** (corrected in revision 1, after both v3 paper audits). The constructor's
   Lemma 3.2 (`constructor_C.md`, l. 212–216) proves c_Q > 0 by a complete compactness argument on a torus: along a
   sequence s_n with window integrals tending to 0, pass to a subsequence with e^{iν_k s_n} → e^{iθ_k}; the limit
   exponential sum vanishes on an interval, so all q_k = 0. The hostile audit rated it VALID and the blind reconstruction
   (R2) used the same argument. Revision 0 of this file wrongly described it as the false claim "a positive almost
   periodic function has a positive infimum"; that phrase does not occur in `constructor_C.md`. The paper instead proves
   c_Q ≥ g₀ Σ‖q_k‖² from the Gram matrix of e^{iν_k u} on (0,1), a valid alternative that adds the explicit constant g₀.
   Theorem Y uses only c_Q > 0. The Gram-matrix proof was written for this paper and was checked by both v3 paper audits.
2. Lemma 10.17 (Phragmén–Lindelöf for the resolvent) is a repackaging, after the blind reconstruction, of a step that both
   checks contain; its formulation was written for this paper.
3. Remark 11.1 (C¹ boundaries): the proved part is the pointwise bound at 0 via Corollary 9.5 / Theorem E (hostile m9).
   S(h) < ∞ in that setting (via Theorem G) is stated as expected, not proved; rotating C¹ tilts and the limit 5 log 2
   are labelled heuristic.
4. Constructor's Theorem D is the paper's **Theorem Y** (name clash with Proposition D).
5. §1.6 Verification is new. Its account of passes 1–2 follows `AUDIT.md` and the v2 records: Proposition D and
   Lemma 4.6 are hostile-only plus the paper audits of v1; in pass 2 the blind reconstruction covered Theorem F only, so
   Corollary F.1 and Theorem G with G.2–G.4 are described as checked by the adversarial audit. Paper audits should
   confirm this wording. (Revision 1: both v3 paper audits confirmed it; their optional additions on Remark 4.9 and on
   blind reconstruction B were applied.)
6. Book citations by theorem number were taken from the constructor, hostile and blind write-ups and not checked against
   the books: [RS, Thm VI.14], [Ti, §§5.61, 8.22–8.24], [GT, Thm 8.12, Thm 9.15, Lemma 9.17], [Si, Chs. 1 and 9],
   [GGK, Ch. IX]. [Ke] page range 11–14 and [Ko] pages from the sources, not checked against the journals.
   (Revision 1: v3 paper audit 2 checked these numbers against scans, tables of contents or secondary sources and found
   them correct except [GGK, Ch. IX], now [GGK, Chs. IX and XI]; it also found the data of [AN], [Ko], [Ke], [La], [Ma]
   and [KMR] correct.)
7. Proposition P: the existence of an eigenvalue with ν ≠ 0, c ≠ 0, ν log 2 ∉ πZ (non-monotone doubling index) is
   numerical only (Remark 10.28); the paper says so.
8. Corollary 10.23 is computer-assisted (interval arithmetic in double precision with outward rounding, exact rational
   tiling and gradient checks); `certify_gauge.py` differs from the constructor's script (md5s above).
9. Proposition D itself remains hostile-only plus the two v1 paper audits (unchanged from v1).
10. The abstract is longer (one sentence added, one removed).

## V3 md5s (revision 0; for revision 1 see the top of this file)

- `main.tex` fe31f3e69612028c5349f563ff288290; `main.pdf` 14866729d981a63339559e433531c35d (35 pp.).
- `code/`: as in the table above; `constants_check.py` 35e6280ae780de647a356df71af5eafc, `constants_check_output.txt`
  7f9aff7989f2554a7d965c3684b2569b, `constants_check_v2.py` 35b529fd5a655fafd859c8babcaa4f50,
  `constants_check_v2_output.txt` 6ecc950a8234b7c62d496f73fbb2f0b4.

# Earlier records (versions 1 and 2; version 2 FINAL, 22 pp.)

- Target: boundary-doubling-lipschitz (P132-Q1; problem N099).
  - The source is A. Logunov, E. Malinnikova, N. Nadirashvili and F. Nazarov, *The sharp upper bound for the area of the
    nodal sets of Dirichlet Laplace eigenfunctions*, Geom. Funct. Anal. 31 (2021), no. 5, 1219–1244
    (doi:10.1007/s00039-021-00581-5), arXiv:2104.09012v1. The passage is the remark right after Lemma 4, in §3.2 "The
    doubling index on the boundary", p. 6 of arXiv v1 (TeX source `data/src/P132/DnodalArxiv.tex`, git-ignored,
    l. 256–259, footnote on l. 256; PDF text `data/pdf/P132.txt`, l. 246–254).
  - §1.1 quotes the passage verbatim, from "We remark that a stronger result holds when the boundary of the domain is
    smooth." to "… which is sufficient for our purposes." (checked against both files). The original's citation "[10]" is
    printed with the paper's label [KN] (the same work of Kukavica and Nyström), and the footnote after it (pointing to
    [AEK] and [AE]) is described in the sentence after the quotation. Before the quotation, §1.1 paraphrases
    [LMNN, Lemma 4] with its inequality (8) (TeX l. 249–254, p. 6).
  - Every number cited from [LMNN] is a printed number of arXiv:2104.09012v1, and the bibliography entry says so: §2.1
    (pp. 2–3, boundary uniqueness), Definition 1 and Remarks 1, 2 (p. 3), (2) (p. 4), §3.1 with (3) and (4) (p. 5),
    Lemma 3 (Kukavica–Nyström, inequality (7), p. 5), Lemma 4 with (8), the remark after it and its proof (auxiliary
    centre x₀ + 16τr e_d, p. 6). PDF page numbers equal printed page numbers.
- Answer, with the scope of `targets/boundary-doubling-lipschitz/AUDIT.md` (coordinator's verdict, 2026-12-08 12:12 PT):
  **N099 PARTIAL (modest).**
  - Not answered: (Q) for general Lipschitz domains in d ≥ 3, also for C¹ boundaries and for small Lipschitz constant; no
    counterexample. The paper says so in the abstract ("We do not answer this question; for general Lipschitz domains in
    dimension d ≥ 3 it remains open, even for C¹ domains."), in §1.1 ("We do not answer it: …"), in §1.5 Scope ("We do
    not answer (Q) for general Lipschitz domains in dimension d ≥ 3, nor for C¹ domains, nor for Lipschitz domains with
    small constant; we have no counterexample.") and in §9 (Problem 1).
  - Proved and new as far as we can tell, but elementary combinations of known tools: Theorem A (Lipschitz graph cones that
    are Dini-flat off the spine; any d, any L) with Proposition 5.1; the examples of Corollary B (circular cones of every
    aperture, their complements, their products with ℝ^m); Proposition D (log-spiral cones in ℝ³ reduce to the vertex;
    hostile only, flagged item 1).
  - Proved, folklore-level: Theorem C (d = 2, any L), by the standard conformal method ([KZ1, §3 and Theorem 1.6], [Vi]).
  - Proved and known, with credit: Proposition 3.1 and Corollary 3.2 (classical; [KL, Lemma 2.2 and Appendix B]);
    Proposition 4.3 ([LMNN, Lemma 4] at one scale, explicit constant 32); Corollary 4.5 (iteration); Corollary 4.7
    (equivalent to the C^{1,Dini} case of [AE, KN] by Remark 4.9; only the factor e^{47I} is new); Corollary 4.8 (only
    the explicit constants are new); Theorem 6.3 (known in substance from [CZ, Lemma 4.1]; our proof is an alternative).
  - All bounds for S(h) are qualitative (§1.5); the quantitative version is Problem 4, open even for d = 2.
- Paper: `main.tex` / `main.pdf`, **revision 1**, **13 pp.**, titled "The boundary doubling index at conical points of
  Lipschitz domains" (short title "Boundary doubling at conical points").
  - `main.tex` md5 **9800061bec7e0d5c7fbe40650ff6d6fa**, `main.pdf` md5 **c0be8608f4726804882aa667bca79605**.
  - Revision 0 (commit 29dad358, 13 pp.): `main.tex` md5 306c8c68d86b2753c0f0ac86295a2d9d, `main.pdf` md5
    876896eea68214efafd912d762515f38. Revision 1 applies the fixes of the two paper audits; every change, with its old
    and new text, is listed in `REVISIONS.md` (summary below, under "Paper audits and revision 1").
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (amsart), with no affiliation, address or
    e-mail. Checked with pdfinfo: Author "Curated by Paata Ivanisvili", Title the paper title, Creator and Producer empty
    (`\hypersetup{…, pdfcreator={}, pdfproducer={}}`). hyperref is loaded with `hidelinks` and `hypertexnames=false`.
    The preamble follows `paper/reflectionless-products/main.tex` (amsart, one shared counter numbered within sections,
    lettered environments `thmL`, `corL`, `propL`), with a `definition` environment, a `problem` environment with its own
    counter, and its own notation macros.
  - Revision 1 was built in /tmp with four pdflatex passes (`nice -n 10`, each exit status 0): the final log has no
    warnings, no undefined references or citations and no over- or underfull boxes. Only `main.pdf` (443922 bytes) was
    copied back; no auxiliary file is in the repository. A second four-pass build of the same `main.tex` in another
    /tmp directory gives a PDF identical to `main.pdf` after masking /CreationDate, /ModDate and /ID.
  - The only mention of software agents is the required unnumbered acknowledgment line before the bibliography, in the
    required wording. A search of `main.tex`, the PDF text, `code/`, `REVISIONS.md` and this file for company, lab and
    product names and for e-mail addresses finds nothing else (repeated for revision 1).
  - Third-party sources (the arXiv sources of [CZ], [KL], [KZ1], [Vi], a scan of [GT], the API records; for revision 1
    also the arXiv source of arXiv:2305.00612 and the Crossref and zbMATH records of [KZ2] and [Po]) were kept in /tmp
    only. The LMNN source `data/src/P132/DnodalArxiv.tex` was read in place.
  - Numbering: the main results are lettered (Theorem A, Corollary B, Theorem C, Proposition D; stated in §1.3, proved in
    §§5, 5, 7 and 8). Everything else is numbered by section with one shared counter (equations included); Problems 1–4
    are numbered separately.
  - Structure:
    - §1 (pp. 1–4): §1.1 the question (paraphrase of [LMNN, Lemma 4], verbatim quotation); §1.2 setting ([LMNN,
      Definition 1], (H), S(h), (Q), the flatness τ_D(p,ρ), Lipschitz graph cones, spine V_T, Definition 1.1 with (1.2),
      the link Z_T); §1.3 results (Theorem A, Corollary B, Theorem C, Proposition D, the paragraph "Known ingredients");
      §1.4 method and earlier work (credits); §1.5 scope; §1.6 organization;
    - §2 (pp. 4–5): conventions; Lemmas 2.1 (continuity), 2.2 (localization), 2.3 (change of centre), 2.4 (subharmonic
      extension), 2.5 (Lipschitz graph cones, (a)–(d)); the class 𝒢_A(T); Lemma 2.6 (compactness);
    - §3 (pp. 5–6): Proposition 3.1 (vertex monotonicity, Steps 1–4), Corollary 3.2 (spine points);
    - §4 (pp. 6–8): Lemma 4.1 (star-shapedness), Lemma 4.2 ([LMNN, Lemma 3]), Proposition 4.3 (one scale, 1 + 32τ),
      Remark 4.4 (constants), Corollary 4.5 (iteration, factor 47), Lemma 4.6 (flatness from a modulus), Corollary 4.7
      (uniformly Dini-flat boundaries) and the C^{1,Dini} paragraph, Corollary 4.8 (growth bounds) and the paragraph on
      case (i), Remark 4.9 (Dini flatness and C^{1,Dini});
    - §5 (pp. 8–9): Proposition 5.1 with (5.2), proof of Theorem A, Remark 5.3 (localization), proof of Corollary B;
    - §6 (pp. 9–11): polyhedral cones, Lemma 6.1, the local cones (T_ζ, 𝒜_ζ), Proposition 6.2, Theorem 6.3 with the
      [CZ] credit paragraph, its proof;
    - §7 (p. 11): proof of Theorem C, with the sup-doubling (7.1);
    - §8 (pp. 11–12): Lemma 8.1, Proposition 8.2, proof of Proposition D;
    - §9 (pp. 12–13): Problems 1–4 (after Problem 2, the remark that the proof of Proposition 4.3 may extend), the
      formal gyroscopic paragraph, constraints on a counterexample; acknowledgment; references (14 items).
    - The page ranges were re-derived from the revision 1 PDF; they are those of revision 0, except that revision 0's
      list had "§6 (pp. 9–10)" (paper audit 2, O7).
- Written from `targets/boundary-doubling-lipschitz/`: `AUDIT.md` (md5 5618fb828f789f7e0cfdf739d4cb7158), `NOTE.md`
  (54fbb714afc20f2da55a06d2558eaf61), `constructor_A.md` (b2ed59bd3e00b20650e399dd6b5685fc), `audit_hostile.md`
  (296fba6dbca8765269bba2bef463522f), `blind_reconstruction.md` (bcd761cdd924970365cf4b4f75f5c270). Numbering map
  (constructor → paper):
  - Lemmas 1.1–1.3 → Lemmas 2.1–2.3. Fact 1.4 (LMNN (2)) → Lemma 2.4. Fact 1.5 (LMNN (4)) → cited in §7 as [LMNN, (4)].
  - Theorem E → Theorem A. Proposition E.1 → Proposition 5.1. Definition (DF) → Definition 1.1, (1.2). Examples E-ex →
    Corollary B (proof in §5). Lemma G → Lemma 4.6.
  - Theorem A (d = 2) → Theorem C (§7), with the proof of blind H1 (reflection across the graph) in place of the
    constructor's quasidisk construction.
  - Proposition E.2 → Proposition D, with Lemma 8.1 and Proposition 8.2.
  - Theorem B → Proposition 3.1; Corollary B.1 → Corollary 3.2 (and Lemma 2.5(b)).
  - Theorem D: Lemma D.1 → Proposition 4.3 (constant 32 in place of 84, centring of blind H4); Corollary D.2 →
    Corollary 4.5 (47 in place of 122); Corollary D.3 → Corollary 4.7 (e^{47I} in place of e^{122I}); Corollary D.4 →
    Corollary 4.8 (exponent 47τ₀ etc.). Hostile Proposition H → Remark 4.9.
  - Theorem C → Theorem 6.3; Lemma C.1 → Lemma 6.1; Lemma C.2 → the paragraph after Lemma 6.1; Lemma C.3 and its
    boundary Hölder citation [BH] → replaced by Lemma 2.6 (blind Lemma 0.4, interior convergence only); Proposition C.4 →
    Proposition 6.2 (in the form of blind H3).
  - Blind Lemma 0.1 → Lemma 2.4; blind Lemmas 0.2, 0.3 → Lemmas 2.1–2.3; blind Lemma 0.4 → Lemma 2.6; blind Lemma 0.5 →
    the graph-cone part of Lemma 6.1; blind Lemma S → Lemma 4.1; blind H1 → §7; blind H3 → Lemma 6.1, Proposition 6.2,
    Theorem 6.3.
  - §7 of the constructor: ML1 → Problem 2; ML2 → Problem 3; evidence item 1 → first sentence of "Constraints on a
    counterexample"; item 2 (formal part) → the gyroscopic paragraph of §9; item 4 → "Constraints on a counterexample".
    Items 2 (Kondrat'ev-type expansion), 3 (adiabatic twisting) and 5 are not included.

## Hostile-audit fixes and where they are applied
- Theorem B wording (hostile §3): Proposition 3.1, Step 1 — "On a component of T ∩ B(0,R) (these are the sets (0,R)Σ_i,
  Σ_i the components of Σ) where h ≢ 0, the set {h = 0} is null by real analyticity; on a component where h ≡ 0, ∇h = 0."
- Measurability of τ̄ in D.3/D.4 (hostile §5.3): Corollary 4.7, statement ("a measurable function (for instance the
  nondecreasing τ*(t) := sup{…}, whenever τ* < 1/64 on (0,ρ₀]) such that …") and proof ("the function τ_Ω(x₀,·) is
  nondecreasing, hence measurable"); Corollary 4.8 inherits it ("Under the hypotheses of Corollary 4.7 except I < ∞").
- Lemma G (hostile §6): Lemma 4.6, statement and full proof as supplied by the auditor (with the "in particular" clause
  under (H)); used in the paragraph after Corollary 4.7, in the proof of Corollary B and in Lemma 8.1(c).
- Theorem E, δ_p and r_p (hostile §7.2): proof of Theorem A, case (i) "Take δ_p = λ and r_p = λ/4", case (ii) "Take
  δ_p = s_p/2 and r_p = ρ₀/2".
- Examples E-ex (hostile §7.3): proof of Corollary B, (a), (b) and the last paragraph (circular cones; ω₀(u) = |a|u for
  d ≥ 3, ω₀ = 0 on [0,2) and ω₀(2) = 2|a| for d = 2, the value at 2 added in revision 1 (paper audit 1 O3 = paper
  audit 2 O1); a < 0 is the complement of a closed convex cone).
- Proposition E.2, rescaling at the vertex (hostile §7.4): proof of Proposition D ("For p = 0, let λ = R/64 and
  G = h∘Λ_λ …", with M₀ := sup_{0<t≤R/8} N_h(0,t), finite by Lemma 2.1), and Proposition 8.2, which assumes
  N_h(0,t) ≤ M for 0 < t ≤ 8 instead of using vertex monotonicity.
- Novelty of the polyhedral case (hostile §8.3): the paragraph after Theorem 6.3, §1.3 ("Known ingredients") and §1.4
  ([CZ, Lemma 4.1], [CZ, Lemma 2.3]); the polyhedral case is not claimed as new.
- Cai–Zhuge's remark on piecewise smooth/convex domains (hostile §8.5): §1.4.
- Credits (hostile §9): Theorem C as "not found stated", credited to the standard conformal method ([KZ1, §3],
  [KZ1, Theorem 1.6], [Vi]) in §1.4; Theorem B, D.1–D.3 not new (§1.3, §1.4, first sentence of §3, title of
  Proposition 4.3); D.3 "equivalent to C^{1,Dini}" (§1.3, paragraph after Corollary 4.7, Remark 4.9); [FF] and
  [KL, Theorem 1.3] for single conical points (§1.4).
- Proposition H (hostile §5.3): Remark 4.9 (flagged item 3). A sketch in revision 0; since revision 1 a complete
  argument, with the missing tangent-plane step supplied by the secant argument of paper audit 2 (O3).
- Labels required by `AUDIT.md`: the gyroscopic computation is labelled formal ("We have not turned this formal
  computation into a proof."). The ML1 heuristic after Problem 2, labelled as a heuristic in revision 0, was removed in
  revision 1 because it was false (paper audit 1 R3): §9 now says that the proof of Proposition 4.3 may extend, records
  the star-shapedness criterion F − y′·∇F < aρ and the bound |F − y′·∇F| ≤ C_Lβ|y′|, and ends with "We have not
  written out the details."
- Not used: the hostile pointer to Tao (Studia Math. 2002) for the form of D.4 and its remark that the complement of a
  convex cone is not quasiconvex at the vertex (neither cited). arXiv:2305.00612, described in revision 0 as a survey,
  is Z. Li's extended abstract (Trends in Mathematics, 2024), whose Dirichlet boundary results are those of [KL];
  checked in revision 1, not cited (paper audit 2, O6; see `REVISIONS.md`).

## Contents and status of the results
Numbering is as in the compiled paper. "Verified" refers to `AUDIT.md` (hostile audit + blind reconstruction H1–H5 +
coordinator's verdict). "Hostile only" means VALID (with fixes) in the hostile audit but not in the blind list.

| Item | Statement | Source in target files | Status |
|---|---|---|---|
| §1.1 | verbatim quotation; paraphrase of [LMNN, Lemma 4], (8) | `data/src/P132/DnodalArxiv.tex` l. 249–259; `data/pdf/P132.txt` l. 239–254 | checked against the source |
| §1.2, Def. 1.1 | (H), S(h), (Q); τ_D; Lipschitz graph cones, V_T, Z_T; Dini-flat off the spine, (1.2) | [LMNN, Definition 1, Remarks 1–2]; constructor §§1, 4, 6; hostile §7.1 | definitions; (DF) as in the constructor |
| Lemmas 2.1–2.3 | continuity; localization; change of centre | constructor Lemmas 1.1–1.3; blind Lemmas 0.2, 0.3 | verified |
| Lemma 2.4 | subharmonic extension; sup vs. L² | constructor Fact 1.4; blind Lemma 0.1 | known, elementary (proved) |
| Lemma 2.5 | Lipschitz graph cones (a)–(d) | constructor §4, Cor. B.1; blind Lemma 0.5; hostile §§7.1, 7.3 | elementary; assembled by the writer |
| Lemma 2.6 | compactness, Ψ_{T,𝒦}(A) < ∞ | blind Lemma 0.4 | verified (blind) for cones; stated for open T with T ∩ B(0,24) connected, same proof (item 4) |
| Prop. 3.1, Cor. 3.2 | log-convexity of H_h(0,e^t); monotonicity at the vertex and at spine points | constructor Thm B, Cor. B.1; blind H2; hostile §3 | verified; known (classical; [KL, Lemma 2.2, Appendix B]) |
| Lemma 4.1 | star-shapedness when x_{1,d} − g(x₁′) > 2τσ | blind Lemma S | verified (blind); elementary |
| Lemma 4.2 | Kukavica–Nyström inequality | [LMNN, Lemma 3], (7); [KN] | known (cited) |
| Prop. 4.3 | N_u(p,ρ) ≤ κ(a(τ))N_u(p,2ρ) ≤ (1+32τ)N_u(p,2ρ) for τ < 1/64 | constructor Lemma D.1; blind H4 | verified; known ([LMNN, Lemma 4] at one scale); constant 32 from blind H4 (item 7) |
| Remark 4.4 | sup ≈ 29.444; limits 18/log 2 and 36/log 2 (LMNN's centre) | blind `code_blind/h4_constant.py`; `code/` | evidence only; the comparison with LMNN's centre is the writer's (item 4) |
| Cor. 4.5 | iteration, factor exp(47∫τ_D dt/t) | constructor Cor. D.2; blind §4.4 | verified; form known |
| Lemma 4.6 | τ_Ω(x₀,t) ≤ (4/3)ω(25t) | constructor Lemma G (sketch); hostile §6 | hostile proof; standard; not in the blind list (item 2); checked in full by both paper audits |
| Cor. 4.7 + paragraph | uniformly Dini-flat ⇒ S(h) ≤ e^{47I}A; C^{1,Dini} graphs qualify, 47·4/3 < 63 | constructor D.3; blind §4.4; hostile §§5.3, 6 | verified; known (C^{1,Dini} case of [AE, KN]); only e^{47I} new |
| Cor. 4.8 + paragraph | growth bounds (i)–(iii); a = 47τ₀ | constructor D.4; hostile §5.3 | verified; form known, explicit constants new |
| Remark 4.9 | uniformly Dini-flat ⇔ C^{1,Dini} | hostile Proposition H; paper audit 2, O3 | hostile only; a sketch in revision 0, complete since revision 1 (secant step); not used in any proof (item 3) |
| Prop. 5.1 | unit-scale bound, Φ_T(M) = max{9M, e^{47I_T}Ψ_T(3M)} | constructor E.1; blind H5; hostile §7.1 | verified; 3M form of (5.2) by the writer (item 4) |
| Thm A | cones Dini-flat off the spine: S(h) < ∞ (any d, any L) | constructor Thm E; blind H5; hostile §7.2 | verified; new as far as we can tell, elementary |
| Remark 5.3 | localization | — | writer's addition (item 4) |
| Cor. B | (a) homogeneous g, C¹ off 0, Dini modulus of ∇g on S^{d−2}; (b) products; circular cones and complements | constructor E-ex; hostile §§6, 7.3 | verified (examples listed in the coordinator's verdict); proof via Lemma 4.6; (b) for every Dini-flat T₀ by the writer; ω₀(2) = 2|a| for d = 2 added in revision 1 |
| Lemma 6.1, Prop. 6.2, Thm 6.3 | local polyhedral cones; induction on the number of hyperplanes; S(h) < ∞ | constructor Lemmas C.1–C.3, Prop. C.4, Thm C; blind H3; hostile §§4, 8.3 | verified; known in substance ([CZ, Lemma 4.1]); alternative proof |
| Thm C (§7) | d = 2, any L: S(h) < ∞ | constructor Thm A; blind H1 (followed); hostile §2 | verified; folklore-level; transfer details by the writer (item 4); ACL step (absolute continuity on almost every vertical segment, by the area bound and Fubini's theorem) repaired in revision 1 (paper audit 1 R2 = paper audit 2 R1) |
| Lemma 8.1, Prop. 8.2, Prop. D | log-spiral cones: S(h) < ∞ ⇔ lim sup_{r→0} N_h(0,r) < ∞ | constructor E.2; hostile §7.4 | hostile only (item 1); checked in full by both paper audits |
| Problems 1–4 | (Q) in d ≥ 3; conical almost monotonicity (ML1); self-similar vertices (ML2); quantitative version | constructor §7; `AUDIT.md`; `NOTE.md`; paper audit 1, R3 | open; Problem 4 formulated by the writer; Problem 2 is no longer presented as beyond our methods: since revision 1, §9 says that the proof of Proposition 4.3 may extend to it (details not written out) |
| §9, last paragraphs | formal gyroscopic computation; constraints on a counterexample | constructor §7, items 1, 2, 4 | labelled formal; convex constraint via [CZ, Lemma 2.3] by the writer (item 4) |

## Items flagged for the paper auditors
1. **Proposition D (constructor E.2), with Lemma 8.1 and Proposition 8.2:**
   **beyond the double-verified list; needs a check by the paper audits.**
   It is VALID WITH FIXES in the hostile audit, was not part of the blind reconstruction, and is
   listed as "hostile only" in the coordinator's verdict. The paper applies the hostile vertex fix and uses Lemma 4.6.
   Written by the writer: the connectedness argument of Lemma 8.1(b) (spiral orbit, then a vertical and a horizontal
   segment, following the check in hostile §7.4); the explicit constants of Lemma 8.1(c) (C = (100/3)C₂ and
   c₁ < min{1/32, µ/50, 3/(6400C₂)}, so that Cc₁ < 1/64 and ω(25ρ) ≤ 1/4); the case split of Proposition 8.2, which
   applies Lemma 2.6 to the non-conical domain T (item 4) and Corollary 4.5 with D = T ∩ B(0,31). To check: Lemma 8.1(a)–(c);
   that Proposition 8.2 never uses invariance under dilations; the vertex step in the proof of Proposition D.
   *Paper audits:* both checked all of this in full and found it correct (audit 1 §1, audit 2 §§C–D).
2. **Lemma 4.6 (Lemma G)**: proof as supplied in hostile §6 (a quantitative implicit function theorem); not in the blind
   list. Corollary B, the paragraph after Corollary 4.7 and §8 depend on it. `AUDIT.md` refers to "Lemma G as proved in
   the audit". *Paper audits:* both checked it in full and found it correct.
3. **Remark 4.9 (hostile Proposition H)** was a sketch in revision 0: the step "the tangent planes at x₀ and x₁ lie in
   the double cone of aperture arctan τ′ around e^⊥" was stated without proof. Paper audit 1 (R1) required either a
   sketch label or the missing step. Revision 1 supplies the step with the secant argument of paper audit 2 (O3): every
   secant of the graph lies in the closed double cone, and at a point of differentiability the tangent plane consists
   of limits of secant directions. It also makes explicit that τ′ may be any number in (τ*(t),1). The remark is now a
   complete argument; it is still used only for credit statements (§1.3, the paragraph after Corollary 4.7), not in any
   proof.
4. **Writer's additions**, each proved in the paper or labelled:
   - Remark 5.3 (localization).
   - The convex constraint in §9: for ρ ≤ R/2, Ω ∩ B(x₀,3ρ/4) is star-shaped about x₀, and [CZ, Lemma 2.3] applies,
     to the convex, hence Lipschitz, domain Ω ∩ B(p,ρ) (said explicitly since revision 1, paper audit 1, O7). CZ
     define the doubling index with log₂; monotonicity is unaffected.
   - Problem 4, and the remark in Problem 2 that a positive answer would still need uniformity in p.
   - The numerics of Remark 4.4: the limit 18/log 2, and 36/log 2 for LMNN's centre 16τ.
   - The details of the transfer in Theorem C: the inverse is η₁-quasisymmetric with η₁(t) = 1/η^{−1}(1/t), in place of
     the blind's direct appeal to the quasiconformality of g; the radii b(2r) and a(r/2); j = ⌈log₂(2η₁(4))⌉; the
     condition 2^j b(2r) < S.
   - The 3M form of (5.2), via Lemma 2.3 at the spine point v with centre 0, and hence Φ_T(M) = max{9M, e^{47I_T}Ψ_T(3M)}.
   - Lemma 2.6 for every open T with 0 ∈ T̄ and T ∩ B(0,24) connected. The blind proof uses only interior convergence;
     §8 needs this form.
   - Corollary B(b) for every Dini-flat T₀, and Corollary B(a) formulated with a Dini modulus of ∇g on S^{d−2}.
   - Proposition 3.1 under the hypothesis S^{d−1} \ Σ̄ ≠ ∅; Step 2 deduces λ₁ > 0.
   - Lemma 2.5, assembled from the constructor and the hostile audit.
5. **Citations checked only partly:**
   - [AIM, Theorem 3.5.3] (quasiconformal self-maps of ℂ are η-quasisymmetric, η depending only on K): the number was
     checked only via citing papers; the book was not accessed.
   - [GT, Theorem 2.14 and (2.34)] (solvability of the Dirichlet problem under an exterior sphere condition): checked in a
     scan kept in /tmp only; re-checked for revision 1 (paper audit 1, O6). Theorem 2.14 is on p. 26, and (2.34), the
     exterior-sphere barrier, is on p. 27 at the end of §2.8.
   - [Po, Theorem 2.6] (Carathéodory's extension theorem): checked only via citing sources.
   - [AEK]: its content (monotone Almgren frequency at boundary points of convex domains) was checked via the abstract and
     [KL, §1] only.
   - [KN]: cited without internal numbers; content as recalled in [LMNN, Lemma 3] and in the quotation.
   - [CZ]: no journal version found. The hostile audit's "to appear in Math. Res. Lett." was not confirmed and is not in
     the paper. Lemma 2.3, Lemma 4.1 and the remark in §1 were checked in the arXiv v1 source.
   - [KL]: Theorem 1.3, Lemma 2.2, Appendix B and §1 were checked in the arXiv v1 source; the journal numbering was not
     checked, and the bibliography says "numbers cited refer to this version". [KZ1]: §3 and Theorem 1.6 were checked in
     the arXiv v1 source; the entry says the same.
   - [Po]: revision 1 adds the Grundlehren volume number 299 (zbMATH Open, Zbl 0762.30001; Crossref gives none).
   - [KZ2] (added in revision 1, paper audit 2, O6): cited only as a survey; checked via its Crossref record, whose
     abstract describes it as an expository article on interior and boundary unique continuation.
6. **LMNN numbering in the target files** differs from the printed numbering of arXiv v1. `constructor_A.md` l. 263 and
   `audit_hostile.md` l. 131 call the Kukavica–Nyström lemma "Lemma 2", and `constructor_A.md` l. 170 calls its inequality
   "(6)"; `NOTE.md` l. 91 and `blind_reconstruction.md` l. 277 call the star-shapedness lemma "Lemma 3". In print, the
   star-shapedness lemma is Lemma 1, the Kukavica–Nyström lemma is Lemma 3 with (7), and (6) is the three-ball inequality.
   The paper uses the printed numbers.
7. **Constants.** Proposition 4.3 uses the centring of blind H4 (x₁ = aρe_d with a ∈ (a(τ′), 1/8)), which gives 32. The
   hostile audit checked the constructor's 84 (centre at height 17τρ) for the same method. The paper carries 32 through
   to 47 > 32/log 2 and to 63 > 47·4/3. The constructor's 122 and e^{122I} do not appear.
8. **Literature statements**: "new as far as we can tell" (Theorem A, Corollary B for nonconvex non-polyhedral cones,
   Proposition D) and "we have not found it stated in this form" (Theorem C) rest on hostile §8 and `AUDIT.md`.

## Credits (as printed in §§1.3, 1.4, 3, 4 and 6)
Theorem A, Corollary B for nonconvex non-polyhedral cones and Proposition D: new as far as we can tell, elementary
combinations of known tools. Theorem C: folklore-level, not found stated in this form; the method is standard
([KZ1, §3], which maps planar C^{1,Dini} domains onto the half-plane and reflects, see [KZ1, Theorem 1.6]; [Vi]).
Proposition 3.1: classical (separation of variables); [KL, Lemma 2.2] for Lipschitz graph cones, proof in
[KL, Appendix B]. Proposition 4.3: [LMNN, Lemma 4] at one scale; its proof applies [KN] in the form [LMNN, Lemma 3]
after smoothing. Corollary 4.7: the C^{1,Dini} case of [AE, KN]; only e^{47I} is new. Corollary 4.8: only the explicit
constants are new. Theorem 6.3: known in substance from [CZ, Lemma 4.1] (via [CZ, Lemma 2.3]); our proof is an
alternative. Context: [AEK] for convex domains (see also [KL, §1]); [ZZ] for quasiconvex Lipschitz domains; the remark of
[CZ, §1] on piecewise smooth/convex domains; [KL, Theorem 1.3] and [FF] at single conical points; [KZ2] as a recent
survey of interior and boundary unique continuation (added in revision 1).

## References
Fourteen items (thirteen in revision 0; [KZ2] added in revision 1, and the earlier Kenig–Zhao entry relabelled [KZ1]
with the same citation key). Each DOI was checked against its Crossref record (2026-12-08), and each arXiv identifier
against the arXiv API, which lists the cited version as the latest one in every case.
- [AE] Comm. Pure Appl. Math. 50 (1997), no. 10, 935–969, doi:10.1002/(SICI)1097-0312(199710)50:10<935::AID-CPA1>3.0.CO;2-H
  (cited without numbers).
- [AEK] Rev. Mat. Iberoam. 11 (1995), no. 3, 513–525, doi:10.4171/RMI/182.
- [AIM] Princeton Math. Ser. 48, Princeton Univ. Press, 2009, doi:10.1515/9781400830114 (Crossref record dated
  2008-12-31; the imprint year 2009 is used).
- [CZ] arXiv:2403.00279v1 (2024); cited numbers refer to this version.
- [FF] Proc. Roy. Soc. Edinburgh Sect. A 143 (2013), no. 5, 957–1019, doi:10.1017/S0308210511001314; arXiv:1107.4518v1.
- [GT] Classics in Mathematics, Springer, 2001, doi:10.1007/978-3-642-61798-0.
- [KL] Rev. Mat. Iberoam. 41 (2025), no. 3, 837–866, doi:10.4171/RMI/1513 (Crossref's print date is 2024-12-17;
  volume 41 is the 2025 volume); arXiv:2307.10517v1, cited numbers refer to this version.
- [KN] Proc. Amer. Math. Soc. 126 (1998), no. 2, 441–446, doi:10.1090/S0002-9939-98-04065-9.
- [KZ1] Trans. Amer. Math. Soc. 378 (2025), no. 5, 3721–3754, doi:10.1090/tran/9418; arXiv:2402.08881v1, cited numbers
  refer to this version.
- [KZ2] La Matematica 5 (2026), no. 2, Paper No. 34, doi:10.1007/s44007-026-00218-9 (Crossref: article number 34,
  published online 2026-04-30).
- [LMNN] Geom. Funct. Anal. 31 (2021), no. 5, 1219–1244, doi:10.1007/s00039-021-00581-5; arXiv:2104.09012v1, cited
  numbers refer to this version.
- [Po] Grundlehren der mathematischen Wissenschaften 299, Springer, 1992, doi:10.1007/978-3-662-02770-7 (volume number
  from zbMATH Open, Zbl 0762.30001; the Crossref record gives none).
- [Vi] Bull. Lond. Math. Soc. 58 (2026), no. 5, Paper No. e70356, doi:10.1112/blms.70356; arXiv:2405.04388v4 (the arXiv
  record carries this journal reference and DOI).
- [ZZ] Adv. Math. 502 (2026), Paper No. 111150, doi:10.1016/j.aim.2026.111150; arXiv:2303.02046v1.

## Reproducibility (`code/`)
- `constants_check.py` (md5 35e6280ae780de647a356df71af5eafc; Python 3.12, standard library only, single core at
  `nice -n 10`, under one second) → `constants_check_output.txt` (md5 7f9aff7989f2554a7d965c3684b2569b); a rerun gives a
  byte-identical output (rerun again for revision 1: byte-identical; `code/` is unchanged in revision 1). Evidence only;
  no proof depends on it, as Remark 4.4 and the docstring say.
- It checks: a(1/64) = 4/33; max of (κ(a(τ)) − 1)/τ on a grid of 199999 points in (0, 1/64) is 29.444040, with no
  violation of κ(a(τ)) ≤ 1 + 32τ; the limits 18/log 2 = 25.968511 and 36/log 2 = 51.937021 (LMNN's centre); the elementary
  bounds 95/58, 97/128, 0.6012911 and 3.98494 (×8 = 31.8795) of the proof of Proposition 4.3; the choice of σ there;
  32/log 2 = 46.16624 < 47, 47·4/3 = 62.67 < 63, 17√2 = 24.04 < 25; the closed forms of the integrals in Corollary 4.8;
  ‖DR‖² = (|f′| + √(1+f′²))² (relative error 8.2e−14) and K_L for L = 0.5, 1, 10; the ball inclusions of Sections 5 and 8.

## Paper audits and revision 1
- `AUDIT_paper_1.md` (md5 7227abea9efc117827030af164dc6bdf): **PASS WITH FIXES**, with required fixes R1–R3 and
  optional suggestions O1–O7.
- `AUDIT_paper_2.md` (md5 5f46983e10eb8fd27ea7283310b495fe): **PASS WITH FIXES**, with required fix R1 and optional
  suggestions O1–O7.
- Revision 1 applies every required fix. The full list, with old and new texts, line numbers, deviations from the
  auditors' wording and the suggestions not adopted, is in `REVISIONS.md`.
  - **Remark 4.9** (audit 1 R1) is now a complete argument, using the secant step of audit 2 O3, instead of being
    labelled a sketch.
  - **Theorem C, quasiconformality** (audit 1 R2 = audit 2 R1): absolute continuity on almost every vertical segment,
    by the area bound and Fubini's theorem. The two auditors' paragraphs are merged.
  - **§9** (audit 1 R3): the false heuristic after Problem 2 and the framing "isolates what our methods lack" are
    removed. §9 now says that the proof of Proposition 4.3 may extend, and §1.5 says that §9 "states open problems"
    instead of "a missing lemma".
- **Optional suggestions adopted:**
  - The d = 2 value ω₀(2) = 2|a| in the proof of Corollary B.
  - The sub-mean-value wording in the proof of Lemma 2.6.
  - The [Po] volume number.
  - The re-check of [GT, (2.34)], which needed no change.
  - The domain to which [CZ, Lemma 2.3] is applied in §9.
  - The dilation invariance of log-spiral cones (§1.3, with a correction: only β log s that are periods of ψ).
  - The Kenig–Zhao survey [KZ2].
  - The §6 page range in this file.
- **Not adopted:** audit 1 O1 (superseded by audit 2 O3) and audit 1 O2 beyond its l. 144 wording (the extension to
  Problem 2 is being written separately). From audit 2 O6, the citation of arXiv:2305.00612 is not adopted.
- No theorem statement changed, and the page count is still 13.

## Status
**FINAL** (2026-12-08 14:49 PT; passed two independent paper audits: both PASS WITH FIXES on revision 0, and both confirmed revision 1 with PASS — `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, sections "Confirmation round (revision 1)"; revision 1: `main.tex` md5 9800061bec7e0d5c7fbe40650ff6d6fa, `main.pdf` md5 c0be8608f4726804882aa667bca79605, 13 pp., commit 0982f6da). Problem 2 (conical almost monotonicity) is under attack separately (`targets/boundary-doubling-lipschitz/constructor_B.md`); a verified answer would go into a version 2. (History) Status: revision 1 — awaiting confirmation by both paper auditors.

---

# Version 2

The version-1 record above is unchanged. Version 2 adds the answer to Problem 2 (Theorem F, with Corollary F.1) and, by iterating the
one-sided Euler defect criterion (Theorem E), the bound for stratified domains (Theorem G).

## Version 2: files
- Title (unchanged): *The boundary doubling index at conical points of Lipschitz domains*. Author line "Curated by Paata Ivanisvili"
  (in `\author{\NoCaseChange{...}}` and in `pdfauthor`). The acknowledgment line before the bibliography is unchanged.
- **Revision 1, 22 pp.** (version 1: 13 pp.). `main.tex` md5 **e1ffcea020c515360c462c42a796fa00**, `main.pdf` md5
  **c3157a38172092712c46212567e50904** (545820 bytes).
  - Version 2 as audited (revision 0, commit b7df0563, 22 pp.): `main.tex` md5 44561ad7b87ee5e028187219172e07c3, `main.pdf` md5
    566d5337b04a5246301d9a16e2586f61.
  - Revision 1 applies the fixes of the two version-2 paper audits. Every change, with its old and new text, is listed in
    `REVISIONS.md`, section "Version 2, revision 1" (summary below, under "Version 2: paper audits and revision 1").
- Revision 0 was built from a copy in `/tmp` with four pdflatex passes. Its log is clean: no undefined references or citations, no
  overfull or underfull boxes, no LaTeX warnings.
- Revision 1 was built the same way (`timeout 600 nice -n 10`, each pass exit 0).
  - The log has no undefined references or citations, no LaTeX warnings and no underfull boxes.
  - It has one overfull box, below the 10pt threshold: `Overfull \vbox (3.21811pt too high) has occurred while \output is active`,
    on p. 1. The shortened abstract lets the quotation in §1.1 end exactly at the foot of p. 1, and amsart places the first-page
    footnotes below the depth of the last text line, so the footnotes sit 3.2pt lower than usual.
  - A second four-pass build gives a PDF identical to `main.pdf` after masking /CreationDate, /ModDate and /ID.
  - pdfinfo shows the title and the author line; Creator and Producer are empty. 22 pages.
- New script `code/constants_check_v2.py` (standard library; md5 35b529fd5a655fafd859c8babcaa4f50), with output
  `code/constants_check_v2_output.txt` (md5 6ecc950a8234b7c62d496f73fbb2f0b4). It checks the numerical constants of §9:
  - κ(a) ≤ 1 + 3.99a on [0, 4/33] (grid maximum of (κ(a) − 1)/a: 3.7955);
  - 8320/3969 < 2.1, the discriminant of 129L² − 128L + 255, and a random test of C ≤ (8320/3969)(1 + L²) in Lemma 9.7;
  - c_F < 33.46, 8320/(3969·68) < 1/32, β(1 + Λ) < 0.02, c_F/log 2 < 48.3 and 3.99/log 2 < 5.76;
  - the geometry of Lemma 9.9 and the scale bookkeeping of Theorem G.

  Remark 9.8(ii) refers to the script, as Remark 4.4 refers to `code/constants_check.py`; no proof depends on it. The version-1
  files in `code/` are unchanged. For revision 1 both scripts were rerun on copies in `/tmp` (Python 3.12.3, `nice -n 10`): both
  outputs are byte-identical to the stored ones, and `code/` is unchanged.

## Version 2: status
**Version 2: FINAL** (2026-12-08 17:46 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 e1ffcea020c515360c462c42a796fa00, `main.pdf` md5 c3157a38172092712c46212567e50904, 22 pp., commit 768c7c96). (History: version 2, revision 1 was awaiting confirmation by both paper auditors.)
(History: version 2, revision 0 — awaiting two independent paper audits; both returned PASS WITH FIXES, see "Version 2: paper
audits and revision 1".)

## Version 2: new results and their verification sources
Sources, all in `targets/boundary-doubling-lipschitz/`:
- `constructor_B.md`, the constructor's second pass (md5 b036598258fc2d1542795346d85337d3);
- `audit_hostile_B.md`, the hostile audit (md5 2815dd4a3589514da9aee5ef6b336527);
- `blind_reconstruction_B.md`, a blind reconstruction of Theorem F (md5 76b9cb3df37497832133008af509a921);
- `AUDIT.md` (md5 28fbfe078bdaf442100427a8885ee531, checked 2026-12-09), "Coordinator's verdict, second pass (15:48 PT)". Its
  verdict is VERIFIED for Theorem F, Corollary F.1 and
  Theorem G with G.2–G.4; N099 stays PARTIAL (stronger).

The new material is §9 "Perturbed cones and stratified domains" (pp. 14–21; "pp. 14–20" before revision 1, but Remark G.5 is on
p. 21 in both revisions), Definitions 1.3 and 1.4 in §1.2, and the statements
in §1.3.
- **Theorem F** (stated in §1.3, proved in §9.3). Let L ≥ 0 and β₀(L) = 1/(68(1 + L²)). Let T be a Lipschitz graph cone with
  Lip g ≤ L, and let Θ(0) = 0 and Lip(Θ − id) ≤ β ≤ β₀(L). Suppose D ∩ B(0,17ρ) = Θ(T) ∩ B(0,17ρ) and u = 0 on ∂D ∩ B(0,17ρ). Then
  N_u(0,ρ) ≤ (1 + c_F(1 + L²)β) N_u(0,2ρ), with c_F = 15.96·8320/3969 < 33.46.
  - **Problem 2 is answered positively** for families of cones whose Lipschitz constants have a common bound L, as in its example,
    with C = 34(1 + L²); since revision 1, §10 says so before Problem 2 (paper audit 2 v2, O4). The constants depend only on L,
    not on d.
  - Verification: constructor §4; the hostile audit finds it VALID and confirms the constants 2.1(1 + L²), 34 and 68; the blind
    reconstruction obtained it independently, with β₀ = 1/(100√(1 + L²)) and C = 41√(1 + L²) (these constants are not used in the
    paper); coordinator VERIFIED.
  - Credit: new as far as we can tell, elementary.
- **Corollary F.1** (stated in §1.3, proved in §9.4). If β(t) := β^L_Ω(p,t) < β₀(L) for 0 < t ≤ ρ₀, then
  N_h(p,r) ≤ exp(49(1 + L²)∫_r^{ρ₀} β(t) dt/t) N_h(p,2^k r). So N_h(p,·) is bounded when the integral is finite, in particular for
  dyadic representations Θ_j(T_j) with Σ_j Lip(Θ_j − id) < ∞.
  - Verification: constructor §5; hostile audit VALID; coordinator VERIFIED.
  - Credit: new as far as we can tell, elementary.
- **Theorem G** (Definition 1.4 with (1.5); stated in §1.3; Lemma 9.9 in §9.5; proof in §9.6).
  - (a) If Ω is stratified uniformly Dini-conical in B, then sup{N_h(q,r) : q ∈ Σ₀, 0 < r < R/16} < ∞.
  - (b) Under (H), S(h) < ∞ if every p ∈ ∂Ω ∩ closure(B(x,R/4)) has some R_p ∈ (0,3R/4] such that Ω is stratified uniformly
    Dini-conical in B(p,R_p).
  - Examples (§9.7): Remark G.1 (Theorem G contains Theorem A); Corollary G.2 (twisting cones in ℝ³ with a Dini twist);
    Corollary G.3 (C^{1,Dini} perturbations of polyhedral cones, any d and L); Corollary G.4 (cones in ℝ³ over curvilinear polygons
    with C^{1,Dini} sides).
  - Verification: constructor §6 (Lemma K, Theorem G and the examples); hostile audit VALID, with G.4 VALID WITH FIXES;
    coordinator VERIFIED.
  - Dependence: the proofs of Theorem G and of its examples use Theorem E (through Corollary 9.5), Lemmas 9.1, 9.9, 9.11 and 9.12,
    and Lemmas 2.1–2.3, but neither Theorem F nor Lemmas 9.6–9.7. Since revision 1 the abstract and §1.1 say that Theorem G comes
    from iterating the one-sided Euler defect criterion (paper audit 2 v2, R1).
  - Credit: for m = 0, known in substance ([ZZ, Remark 3.6]); for m ≥ 1, new as far as we can tell but modest, since Cai and Zhuge
    anticipated extensions of this kind ([CZ, §1]). §1.4 says so.
- **Known in substance, stated with credit** (§1.3, §1.4, §9.2):
  - Theorem E is the constructor's Theorem F′ ([LMNN, Lemma 4]; [ZZ, Proposition 3.1, (3.6), (3.16)]; [FF, (7)]).
  - Corollary 9.5 is the constructor's Corollary F.2. It is presented as known in substance, as the pointwise form of
    [ZZ, Lemmas 3.3 and 3.4, Remark 3.6] with multiplicative constants (coordinator's credit; hostile fix 7).
- **Sketch:** Remark G.5 (images under C^{1,Dini} diffeomorphisms) is labelled [sketch]; nothing uses it. The constructor's Remark F.4
  is omitted.
- **Still open:** Problems 1, 3 and 4 (§10). New Remark 10.1 (**hostile only**: it rests on the hostile audit's observation O2,
  which is not in the coordinator's verified list; both version-2 paper audits checked it) gives a polynomial bound at the vertex
  of a log-spiral cone when b_β = max(βψ′)₊ ≤ 1/32, and says that this does not answer Problem 3.
- **Updated text:**
  - abstract; §1.1 (last paragraph); §1.3; §1.4 (method, earlier work, credit); §1.5 (scope); §1.6 (organization);
  - §10: Problem 2 is stated in its original form, marked "answered by Theorem F", and the version-1 sentence that the proof of
    Proposition 4.3 "may extend" is replaced.

## Version 2: fixes applied
The hostile audit's consolidated list (`audit_hostile_B.md`, end of §9):
1. **(F.2-i)** Not applicable as worded: the sentence "In particular this holds if, in one fixed frame …" is not in the paper.
   Theorem E is stated in one fixed frame. Corollary 9.5 uses η_Ω(p,t), which allows a different admissible frame at each scale, and
   Remark 9.4 connects the two.
2. **(F.2-ii)** Not applicable: the claim "Corollary F.2 implies Corollary F.1 with a worse constant" is omitted. Corollary F.1 is
   proved directly from Theorem F.
3. **(F.2-iii)** Not applicable: the "strictly weaker / strictly more general" claims and Remark F.4 are omitted.
4. **(G.4-i)** Applied in the proof of Corollary G.4: c₂ ≤ min{1/34, c_Δ/(4√(1 + L²)), 1/(8√(1 + L²))}, shrunk so that η̄ ≤ 4/33 on
   (0, c₂].
5. **(S-i)** Applied in Remark 9.13 and in the sentence after Theorem G:
   - d ≥ 3 (Theorem C covers d = 2);
   - "φ not linear" in Corollary G.3;
   - quasiconvexity is excluded only for nonconvex profiles;
   - since revision 1 (paper audit 2 v2, R2), Remark 9.13 says that the modulus in [ZZ, Definition 1.1] does not depend on the
     point, and deduces the exclusion of nonconvex profiles from the convexity of the blow-up limits at 0.
6. **(cosmetic)** "L ≥ 0" in Theorem F, Corollary F.1 and Lemma 9.9.
7. **(novelty)** Corollary 9.5 (constructor's F.2) is presented as known in substance.

Writer's deviations from the constructor:
- Notation: the constructor's ε_Ω(p,t), ε̄, c₁ and I_ε are η_D(p,t), η̄, c₂ and I_η̄, because c₁ is the constant of Definition 1.1.
  The constructor's Λ_ε = e^{3.99 I_ε/log 2} is written Λ_η = e^{5.76 I_η̄}.
- Stratifications are nested, Σ₀ ⊃ Σ₁ ⊃ … ⊃ Σ_m. The constructor allowed any finite list; its proof does not use nesting, and all
  examples are nested.
- Corollary F.1 is stated for 0 < r ≤ ρ₀/2 and k ≥ 1, as in Corollary 4.5.

## Version 2: numbering map
- Version-1 numbers in §§1–8 are unchanged, and Problems 1–4 keep their numbers. Version-1 §9 (Open problems) is now §10. This
  covers Definition 1.1, (1.2), Theorems A and C, Corollary B, Proposition D, Lemmas 2.1–2.6, Proposition 3.1, Corollary 3.2,
  4.1–4.9, 5.1–5.3, 6.1–6.3, (7.1), 8.1 and 8.2.
- New in §1: Definition 1.3 (η_D); Definition 1.4 (stratified uniformly Dini-conical) with (1.5); Theorems E, F and G and Corollary F.1.
- New in §9: Lemma 9.1, Remark 9.2, Lemma 9.3, Remark 9.4, Corollary 9.5, Lemmas 9.6 and 9.7, Remark 9.8, Lemma 9.9, (9.10),
  Lemma 9.11, Remark G.1, Corollary G.2, Lemma 9.12, Corollaries G.3 and G.4, Remark 9.13, Remark G.5.
- New in §10: Remark 10.1.
- Revision 1 changes no number: the 79 `\newlabel` numbers in `main.aux` are those of revision 0.

| Source | Version 2 |
|---|---|
| constructor Theorem F′ | Theorem E (§1.3; proof §9.2) |
| constructor Theorem F | Theorem F (§1.3; proof §9.3) |
| constructor Corollary F.1 | Corollary F.1 (§1.3; proof §9.4) |
| constructor Corollary F.2 | Corollary 9.5 (with Remark 9.4) |
| constructor Remark F.4 [sketch] | omitted |
| constructor Lemma B.1 | Lemma 9.6 |
| constructor Lemma B.2 | Lemma 9.7 |
| constructor Lemma B.3; (E1), (E2) of §6.3 | Lemma 9.1(a)–(c) |
| constructor Lemma B.4 (star-shapedness) | Lemma 9.3 |
| constructor §1 normal identity; [ZZ, (3.16)] | Remark 9.2 |
| constructor (DC) and stratification | Definition 1.4, (1.5) |
| constructor Lemma K | Lemma 9.9 |
| constructor Theorem G | Theorem G (proof §9.6, with (9.10)) |
| constructor G.1 (Theorem G contains Theorem A) | Remark G.1 |
| constructor G.2, G.3, G.4 | Corollaries G.2, G.3, G.4 |
| constructor G.5 [sketch] | Remark G.5 [sketch] |
| constructor nearest-point fact (6) in §6.3 | Lemma 9.11 |
| constructor scope claims (§0, §6.3, §8) | Remark 9.13 and the sentence after Theorem G |
| hostile audit observation O2 | Remark 10.1 |
| (new) | Remark 9.8 (linear Θ; the script); Lemma 9.12 (fan lemma, via Hoffman's error bound [Ho]) |

Note on names: the paper's Theorem E is the constructor's Theorem F′. It is not the "Theorem E" of the first-pass `NOTE.md`, which is
the paper's Theorem A.

## Version 2: items flagged for the auditors
1. **Remark 10.1** rests only on the hostile audit's observation O2, which is not in the coordinator's verified list. The writer
   re-derived it: the formula E_g = β|y′|ψ′(θ − β log|y′|), then Theorem E(c) at every ρ ≤ R/32, then iteration. Please check it,
   or drop it.
   *Paper audits (version 2):* both checked it and found it correct (audit 1 §1.7, audit 2 §C.8). Since revision 1 it is labelled
   "hostile only" in the list of new results (audit 2, O8).
2. **Arguments written by the writer**, not taken verbatim from the constructor or the hostile audit:
   - the proof of Lemma 9.9, simplified so that a connected set W = {|y′| < 5, f < y_d < 5L + 6} ⊂ B(0, 5L + 11) suffices;
   - Theorem G(b), and the localization of Remark G.1 and Corollaries G.2–G.4 at every base point p with radius R_p, where the
     constructor works in the vertex frame;
   - in Corollary G.3, the local fan structure at p (faces not containing p′), Lemma 9.12, and the inequality
     dist(q′ − p′, P^p_{j+1}) ≤ dist(q′, P_{j+1});
   - in Corollary G.4, the constants C_ψ = π(‖ψ‖ + 2‖ψ′‖), ω_ϱ(δ) = C_ψδ/ϱ + ω₀(πδ/ϱ), η̄ and c₂;
   - Lemma 9.11;
   - the claims of Remark 9.13, including the reading of quasiconvexity via [ZZ, Definition 1.1];
   - Remark 9.4 and Corollary 9.5, stated with a nondecreasing majorant η̄;
   - the dyadic derivation in Corollary F.1.

   *Paper audits (version 2):* both checked these arguments and found them correct, except two sentences. The reading of
   [ZZ, Definition 1.1] in Remark 9.13 omitted that the modulus does not depend on the point (audit 2, R2). The sentence after
   Corollary F.1 said that Ω need not have a tangent cone at p, which is false under the hypothesis of the corollary (audit 1, R1).
   Both are corrected in revision 1.
3. **Citations:**
   - The new numbers cited from [ZZ] (arXiv:2303.02046v1) and [FF] (arXiv:1107.4518v1) were checked against the arXiv TeX sources,
     kept in `/tmp`. Their files carry the dates of the version-1 submissions, 3 March 2023 and 22 July 2011. The numbers are
     [ZZ, Definition 1.1, Proposition 3.1, (3.6), (3.16), Lemmas 3.3 and 3.4, Remark 3.6] and [FF, (7)].
   - [Ho] (Hoffman 1952) was checked only against its DOI record. Lemma 9.12 uses only the classical statement of Hoffman's bound.
   - *Paper audits (version 2):* both confirmed the [ZZ] and [FF] numbers in the arXiv sources and checked [Ho] against a scan of
     the article (pp. 263–265).
4. **Blind reconstruction:** its constants have the better dependence √(1 + L²). They are recorded above for information only; the
   paper uses the constructor's constants.
5. **Length:** the abstract is now long (one paragraph of about 380 words), and the paper has grown from 13 to 22 pp. Shortening is
   at the auditors' discretion.
   *Revision 1:* the sentence on the proof of Theorem A is removed from the abstract (audit 1, O3; audit 2, O5). The abstract now
   has 344 words (377 in revision 0, counted as whitespace-separated tokens of the source); the paper still has 22 pp.
6. Remark 9.8(ii) mentions the checking script, as Remark 4.4 of version 1 does.

## Version 2: paper audits and revision 1
- `AUDIT_paper_1_v2.md` (md5 58d4f13cc2314db4f06b1be1f671581a): **PASS WITH FIXES**, with required fix R1 and optional suggestions
  O1–O5.
- `AUDIT_paper_2_v2.md` (md5 7dc63568c0a2014c85d5dac1d28acb67): **PASS WITH FIXES**, with required fixes R1, R2 and optional
  suggestions O1–O9.
- Revision 1 applies all three required fixes with the auditors' exact texts. The full list, with old and new texts, line numbers,
  deviations and the suggestions not adopted, is in `REVISIONS.md`, section "Version 2, revision 1".
  - **After Corollary F.1** (audit 1, R1): the false clause "… so Ω need not have a tangent cone at p" is removed; the sentence now
    reads "The cones T_j and the maps Θ_j may vary with j."
  - **Abstract and §1.1** (audit 2, R1): Theorem G is no longer presented as a consequence of Theorem F. Both places now say that it
    comes from iterating the one-sided Euler defect criterion behind Theorem F, namely Theorem E.
  - **Remark 9.13** (audit 2, R2): it now says that the modulus in [ZZ, Definition 1.1] does not depend on the point. Hence the
    condition passes, with ω ≡ 0, to the blow-up limits of Ω at 0, which must then be convex; so the condition fails for every
    nonconvex profile, for instance if ψ + ψ″ < 0 somewhere in Corollary G.2. This supports the scope sentence after Theorem G.
- **Optional suggestions adopted:**
  - the credit to [ZZ] in §1.4: quasiconvexity "centred at the boundary points near the base point" (audit 1 O1 = audit 2 O3);
  - "≤ Λδ" in place of "< Λδ" in the proof of Theorem E (audit 1 O2);
  - the abstract without the sentence on the proof of Theorem A (audit 1 O3 and audit 2 O5, in part);
  - the qualification "for families whose Lipschitz constants are bounded by a common L" before Problem 2 (audit 2 O4);
  - the range c₂s < r ≤ 2s made explicit in Case 2 of the proof of Theorem G (audit 2 O6);
  - "letting δ → 0" in the proof that η_D ≥ 0 (audit 2 O7);
  - the `STATUS.md` items of audit 2 O8;
  - a sentence on the lettered numbering G.1–G.5 at the start of §9.7 (audit 2 O9).
- **Not adopted:** the rest of audit 1 O3 and of audit 2 O5; audit 1 O4 and O5; audit 2 O1 and O2. The reasons are in `REVISIONS.md`.
- No statement of a theorem, proposition, lemma, corollary or problem changed, and no number changed. Still 22 pp.
