Curated by Paata Ivanisvili

# STATUS: paper/square-function-riesz-all-odd-kernels

Status: draft 1, before the paper audits

- **Title:** Square functions, Riesz transforms and all odd kernels of dimension greater than one. **Pages:** 28, 29 references, `amsart`. **Date:** 22 December 2026, 08:15 PT.
- **Problems:** N058 for s > 1 (partial); N037, N041, N045, N050, N056 for all positive pairs (partial).
- **Targets:** `targets/square-function-sio-direct/` (parts 2–5; `AUDIT.md`, Parts 2–4) and `targets/riesz-null-forms-integer/` (`AUDIT.md`).

## Files

| File | md5 |
|---|---|
| `main.tex` (1281 lines) | 2d6f9cfb08d85f4dda80af25f18b6549 |
| `main.pdf` (28 pages) | 49a8efaf7e268cb0530791e4866186f3 |
| `anc/verify.py` (exact arithmetic, standard library, about 3 minutes) | 20dc9f2269af0c2163aa5c539679ba27 |
| `anc/certificates.json` (14 positive kernels, 2 dual certificates) | e2269c35e10d9c21f94519f41b53b3ad |
| `anc/verify.txt` (output of the program in this folder: ALL 14 + 2 CERTIFICATES VERIFIED) | 5163a644424519a039d75540cc0b0591 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. No git command that writes was run.

Sources (md5 on 22 December 2026, 08:08 PT):
`square-function-sio-direct/`: `AUDIT.md` e86b48ed377c0a26223de35c47bb59f1; `constructor_A2.md` 2e1548fb33d2f1392f440d4670acc257; `constructor_A3.md` a0a61009566bd5a29dd9b5e2069775c4; `constructor_A4.md` caabc5e097375345534ccf6f65ebf4ef; `constructor_A5.md` 2acdc3cb2967325891db2a7430ef11c9; `blind_reconstruction_A2.md` af2e63ca60914a9e81f9fea8fdb7bc46; `blind_reconstruction_A4.md` 806a0d1c8ef39f7dad91da3d8c87e9b7; `blind_reconstruction_A5.md` 80228ecfb6c9f3329c0edb34966879fd; `audit_hostile_A2.md` b60560d4814b84e329f92b6ee7580203; `audit_hostile_A3.md` bbd672d5061c0a747c4785fd541d31f2; `audit_hostile_A4.md` 4d1a5263a0d0cfb385afa0444b02623f; `audit_hostile_A5.md` 1d8d18b118c3f09389e9e3d5b131d8c0.
`riesz-null-forms-integer/`: `AUDIT.md` 5ee739f0b1418005443e63b0548eaf60; `constructor_A.md` 0b85293272c59f8cec96ea6f1c93fda6; `constructor_A2.md` 2644929f5bb3337fc2486221e020dfe5; `blind_reconstruction_A.md` d4c37c269b7c7468d7133c0bd0295f66; `blind_reconstruction_A2.md` 616213b2edaaaf0e6b49859ab1056693; `audit_hostile_A.md` 72bf9d88a2a8d2bd2431520454d63163; `audit_hostile_A2.md` 4ba8a31d5bd53f931b144e65bc45acd8.
`NOTES_FROM_AUDIT_A5.md` in this folder is a hand-over note of the recorder of part 5; it can be removed when the paper is finished.

## Theorems, sources, problems

| Paper | Content | Source (audit and blind reconstruction: VALID) | Problem |
|---|---|---|---|
| Theorem 1.2 | positive pairs: min(s,d−s) ≤ 13; d ≤ 51; integers s, d ≤ 53; pairs from Σ | `riesz-null-forms-integer`, Theorems 1, 3; `square-function-sio-direct`, Part 3 (duality, Corollaries 2, 3) | all six |
| Theorem 1.3 | duality s ↔ d−s | Part 3, Theorem 1 | all six |
| Theorem 1.4 | no positive form for s ≥ 62, d−s ≥ 36 and for s ≥ 32, d−s ≥ 60 | `riesz-null-forms-integer`, Theorems 4–6 | limit of the method |
| Theorem 1.5, Corollary 1.6 | direct proof: the square function, or the Riesz transform alone, bounds all odd kernels; positive pairs, s an integer or not | Part 2 (constructor A2, A3; blind A2) | N058 |
| Theorem 1.7 | all non-integer s ∈ (0,d): the square function bounds the Wolff energy, no compactness; goes through (iv) | Part 4 (constructor A5; blind A5, second proof) | N058, no answer to the question |
| Theorem 1.8 (a) | Wolff energy, capacities, homogeneous kernels | `riesz-null-forms-integer`, Theorem 2 | N041, N056 |
| Theorem 1.8 (b) | s-dimensional measures | the same | N045 |
| Theorem 1.8 (c) | rectifiability | the same | N050 |
| Theorem 1.8 (d), (e) | two criteria (Jones energy; form of Menger type) | the same | N037 |

## Deviations from the order

1. The order asks for the proof of the N058 theorem through the Wolff energy (part A5). That proof needs a non-integer s and goes through (iv), so it does not prove the recorded range and is no answer to the question of the source. The main theorem has the direct proof of Part 2; part A5 is Theorem 1.7, with the credits demanded by its audit (K1–K6).
2. A paper `riesz-square-function-all-pairs` does not exist. The certificates and the obstruction are in no paper; they are proved here. Quoted are only `paper/riesz-square-function` [RSF] and `paper/square-function-direct` [SFD].
3. Therefore 28 pages. A split is possible without changes in the proofs: Sections 2–6 (forms, duality, limits, consequences) and Sections 7–10 (all odd kernels; they use Definition 1.1, Section 2.1 and Proposition 6.1 only).

## Which proofs are printed, and what is new against the checked reports

- *Theorem 1.5:* the proof of the blind reconstruction A2 (Sections 3.1, 4–8), which is shorter than the one of the constructor. The writer re-derived every step. Changed: Lemma 7.2 is stated for profiles that depend on the scale (needed in Section 9; proof by a Fourier series), and one fixed interval I = (1/64, 8) is used.
- *Theorem 1.7:* the second proof (blind reconstruction A5, Sections 1–6).
- *Theorem 1.2:* one kernel of order 13 for all d ≥ 19 (found by the second reader) and 13 of the 14 kernels of the constructor; (49,57) is superfluous by (a).
- *Theorem 1.3 and the rule (R3) for regular kernels (**new as a complete proof; please check first**).* The reports prove the duality for finite sums of monomials and remark (audit A4, Section 7; blind A4, Remark 4; one check each) that the class of kernels with the natural derivative bounds is closed. The paper proves this: Definition 2.2, Lemma 2.3 (regularity from the condition (C2)), Lemma 3.2, Step 1 of the proof of Theorem 1.3, and "Regularity" in the proof of (R3). It is used only for pairs that are recorded. It avoids the separate case 0 < j < 1 of the reports.
- *Not claimed:* the rules (R1)–(R3) give a few further pairs with non-integer s and d ≥ 52 (for d = 52 the audit names the interval (19,33) as the rest). One check only, so they are not in the paper.
- *Program:* `anc/verify.py` is new. The same certificates were verified before by the programs of the constructor, of the audit and of the second reader.
- *Theorem 1.8:* the paper lists the places in [RSF] where the kernel enters (Section 6) and does not repeat the proofs.
- *Good pairs with equality in the criterion of [RSF]* (s = s_d or d−s = s_d): there B^♯ satisfies (A3) only with τ⁴ for l = 0. The paper says so (it uses B^♯ only if min(s,d−s) < s_d) and covers these pairs by Theorem 1.2 (a).

## Corrections of the audits that are included

`riesz-null-forms-integer`: the hypothesis s′−j < d in (R3); "positive semi-definite" means for real functions of any sign (Sections 1.8, 5). Part 2: F3 and G2 (exceptional values), F7 (forms need not be symmetric), G4 (K real), G5 (both ranges without positive forms; credit to Dąbrowski–Tolsa, Corollary 1.4). Part 3: F1, F2 (tempered distributions, formula for complex exponents and l = 0), F3 (degenerate triangles), F6 (some pairs with d ≥ 52 are settled; first open integers d = 54, 20 ≤ s ≤ 34), F7 (dual kernels are not sums of monomials). Part 4: K1–K6.

## What to check first

1. The items marked as new above (Sections 2.2, 2.3, 3).
2. Section 4: the reduction to polynomials (Corollary 2.6, Proposition 4.1) and the logic of `anc/verify.py`; the order-13 kernel is used for all d ≥ 19.
3. Section 8: Lemma 8.3 (two moments) and Proposition 8.5 at the vertices y, z, where one side may be small (factor 2^(−is)).
4. Section 9: Steps 1–3 in the proof of Proposition 9.1, in particular the three integrals (9.2) and the remaining forms in (2), (4), (5).
5. Section 10: Case 3 (number of large eigenvalues) and the order of the constants λ, κ, ε.
6. Section 6: the list of the places in [RSF].

## Numerical checks of the writer (evidence only; not used in proofs, not in the folder)

- Corollary 2.6 against a closed form (order 3, d = 5, 7; 12 digits) and against direct integration (order 3; and the order-13 kernel for d = 21, (l,τ) = (1, 0.8), (3, 2)): 3 to 4 digits, the accuracy of the quadrature.
- (3.3) for order 3 and real j = 1.3, 1.5, 1.7: Cyc B = Cyc T_s up to the error of the quadrature (relative 10⁻⁴, smaller with more nodes).
- (8.1), (8.3) for the three pairs of fields, and (8.4) for H_x, H_y, H_z: exact, by computer algebra on a test polynomial.
- Lemma 7.1, large l+|τ|: seven pairs (s,d).
- The list of open pairs in Section 1.8: integers for 52 ≤ d ≤ 60.

## Not in the paper

Theorem B of part 2 (no comparison with L^(−2s)); the first proofs of parts 2, 3 and 5; growth of the constant in Theorem 1.7 for s near an integer; removal of the last term in (1.7) by the same method; a weaker sufficient condition for N058. The last four have one check only or none.

## After acceptance

The sentences on further pairs in Section 1.8 of `paper/riesz-square-function` (d ≤ 50, s ≤ 13; left: d ≥ 51, s > 13, d−s > 3) describe an older state and cite the problem sheets. They are still true as far as they claim positive pairs, but the list of the pairs that are left is too long now; they can cite Theorems 1.2–1.4 and 1.8 of this paper instead.
