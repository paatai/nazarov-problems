Curated by Paata Ivanisvili

# Paper audit 2: `paper/heat-smoothing-l4`

Audited file: `main.tex`, md5 6d68758d66cf0132763553f5e3b4204c (the same at 11:46 PT and at 12:05 PT, 22 December 2026), draft 1, 12 pages. Read: the whole paper, `STATUS.md`, `code/`, `targets/heat-smoothing-p4/AUDIT.md`, item (viii) of the sheet N213, and the lines of the target's reports that mention [Cort26]. The files of the other paper audit were not opened.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1, MINOR 10. All theorems are correct as printed and all proofs are complete. The major point is a missing credit. The patch `code_audit2/fixes.diff` contains all fixes; it was tested (`patch -p1` inside the paper folder, three runs, no warnings, 12 pages).

## 1. Statements and proofs

| Statement | Checked before | Result of this audit |
|---|---|---|
| Lemma 2.1 | twice | correct |
| Lemma 3.1 (diagram formula), short new proof | statement twice | proof complete and correct |
| Lemma 3.2 and Theorem 1 in the form with κ_j (new form, new proof of positivity) | not in this form | **proof complete and correct**, read line by line; Lemma 3.2 also by direct counting (1699 cases); the whole proof tested with random polynomials (Section 3) |
| Remark 3.3 (not used) | no | correct after fix 6 |
| Theorem 2, window (1,3), printed matrices and table | new certificate | **correct**; all 12 matrices and 18 rows read from the TeX file and recomputed exactly |
| Theorem 2, the other seven windows | new certificates | **correct**, exact check with own program |
| Theorem 2, upper bounds | twice | correct, recomputed |
| Lemma 5.1, Theorem 3(a) | twice | correct |
| Theorem 3(b), Section 6 | proved once, read once | **proof complete and correct**; every step and every formula derived again, also the new bound in Step 5 (Cauchy's formula for the generating function) |
| Theorem 3(c), identity (5.1) | twice | correct, recomputed; f also integrated directly in the plane |
| Projections of f to lines (after the proof of Theorem 3(c)) | no | correct |
| The two remarks after Theorem 3 (loss (1+log₂ d)^(−2); exponents 1 < p < 2) | no | correct |
| Theorem 4 with its constants | twice | correct |

Details for Section 6, which is the longest proof. The equation for v_n, the limits v = 1/(1+w) and ρ_n → w, formulas (6.5)–(6.8), the derivative e′(0), the identity Φ(4) = p−4 = B(0,4) at θ = 0, and the reduction to L^p(μ_n) in Step 7 are right. The case |κ_n| → ∞ is treated. The compactness argument in Step 2 determines v because the two roots of the quadratic equation behave like 1/u and 1 at infinity.

## 2. Issues and fixes

The exact old and new texts are in `fixes.diff`.

**MAJOR 1 (credit), Sections 1.6 and 7.** The half of the proof of Theorem 4 that leads from (1.8) to (1.1) has the structure of the proof of the main estimate in [Cort26, Section 4]: the function H = sgn(f)|f|^{p/2}, its projection g to low degrees with ‖H−g‖₂² ≤ E HΔH/(k+1), a power of g in place of a power of H, the two-point inequality, and the sum over the edges of the cube. The paper cites this preprint only for its results. *Fix:* one sentence in Section 1.6 and one at the beginning of this half of the proof. The statement of Theorem 4 stays new as far as I can tell.

**MINOR 2, abstract.** "The conjecture is equivalent to such a comparison": Theorem 3(a) concerns only the Gaussian form. For the cube this is not known. *Fix:* "The Gaussian form is equivalent …".

**MINOR 3, abstract and Section 1.3.** "Criterion" can be read as "if and only if", but Theorem 1 gives only a sufficient condition. *Fix:* "a sufficient condition" in the abstract, and one sentence after Theorem 1.

**MINOR 4, Section 1.2.** (a) Eskenazis and Ivanisvili prove ‖Lf‖ ≥ cd‖f‖ in one variable; the estimate for the semigroup is a consequence (Lemma 5.1). (b) "For p > 2 and m ≥ 2 it is open" can be read as a statement on each fixed m. The open question is a constant that does not depend on m. *Fix:* "it follows from a theorem of …"; "functions of arbitrarily many variables".

**MINOR 5, Section 2.** For fixed y the operator f ↦ f(e^{−t}x+…y) is not a contraction on L^p(γ_m), so "an average of the operators …, so it is a contraction" is not a proof. *Fix:* Mehler's formula, Jensen's inequality, rotation invariance.

**MINOR 6, Remark 3.3.** The squares in question lead to kernels on pairs (I,S), not on subsets S, because several triples I can belong to the same size |S|. *Fix:* the index set.

**MINOR 7, Section 6, Step 5.** For α = −1/2 the factor u^α is not bounded near 0; the bound needs ∫₀^b u^α du = b^{α+1}/(α+1). *Fix:* added.

**MINOR 8, Section 7.** "Characters" are not defined in the paper; the case g = 0 is missing in "by homogeneity". *Fix:* both.

**MINOR 9 (credit), Section 1.6.** A sum of squares proof of a fourth moment inequality in all dimensions exists for hypercontractivity: Barak, Brandão, Harrow, Kelner, Steurer, Zhou (STOC 2012, arXiv:1205.4484), Lemma 5.1. *Fix:* one sentence and the reference.

**MINOR 10, wording.** The window is defined as [d,D] but written (d,D); "This proves Theorem 2 for the window (1,3)" is true only for the first part; "in the last column" of a double table; the letter s has two meanings after the proof of Theorem 3(c). *Fix:* four small changes.

**MINOR 11, [Cort26].** The name of the server does not help a reader to find the preprint. *Fix:* the address. (Version 2 is the current one on 22 December 2026.)

## 3. Computations (own programs, no code shared with `code/check.py`)

Outputs: `code_audit2/output.txt`, `code_audit2/sdp_output.txt`.

| Program | Content | Result |
|---|---|---|
| `verify_own.py` | all eight certificates: κ_j compared with direct counting, positivity by integer minors, (1.6) for every graph (not only for one in each class) and all 24 permutations | all equations hold, all matrices positive definite; the table in Section 4.3 is correct |
| `printed.py` | matrices and table of Section 4.2 read from `main.tex`; polynomials of Section 4.4; (5.1); f in the plane | all correct |
| `endtoend.py` | random f in V_{1,3}(R^m), m = 2, 3: E f³Lf − λE f⁴ directly, as the sum (3.1), and as the explicit squares (3.2) | the three numbers agree to all printed digits |
| `laguerre.py` | p = 4: n^{1/2}δ_α(n) for n ≤ 80 | tends to the values of Proposition 6.2; smaller for α = ⌊0.1n⌋, ⌊0.3n⌋ than for α = −1/2 |
| `sdp_own.py` | numerical, only for the sentence in Section 1.8 | see below |

`code/check.py` was run again; its output is identical to `check.txt`.

*Section 1.8, windows (2,10) and (3,11).* Own program, dual side of the semidefinite program, floating point. The largest λ is 1.61252 for (2,10) and 2.30942 for (3,11); the best constants found for one variable are 1.61259 and 2.30941. The differences are below 10^(−4), as stated. (For both windows the solver reports reduced accuracy; the second value of λ is larger than the constant for one variable only by an amount below this accuracy.) The paper calls this evidence, and no proof uses it. Calibration: 0.9209, 0.8926, 1.7641, 1.6878, 3.3689 for (1,3), (1,5), (2,4), (2,6), (4,6), all between λ and r of Theorem 2.

## 4. Literature

Opened: Mendel–Naor (arXiv; the quotation is exact), Heilman–Mossel–Oleszkiewicz (Conjecture 1.1, Theorem 1.2), Eskenazis–Ivanisvili 2020 (Theorem 10) and 2023 (Section 1.1, Corollary 2, Theorem 3), Cortooms (version 2: Theorems 1 and 5, Sections 1, 4, 5, 7), Heilman–Ivanisvili (Theorem 2, Gauss space and cube), Galatan (also for the statements on Janson and Larsson-Cohn), Barak et al. (Lemma 5.1). All statements quoted in the paper are there, with the hypotheses that are used. Not opened: the books of Janson, Stein and Szegő (Stein's Theorem 1 is quoted with the same number, p. 67, in arXiv:2607.08322), Larsson-Cohn's paper (its Proposition 5.1 is quoted by Galatan as in the paper), Nualart–Peccati, Schrijver. Bibliographic data: Crossref, all correct.
Searches (seven arXiv queries): no earlier version of Theorems 1–4.

## 5. House rules

Author line, `pdfauthor`, the Acknowledgments sentence and the absence of other names are in order. No statement goes beyond the theorems after the fixes. The paper says clearly that the conjecture stays open.
