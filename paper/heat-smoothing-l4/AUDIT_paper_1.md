Curated by Paata Ivanisvili

# Paper audit 1: `paper/heat-smoothing-l4`

* Audited version: `main.tex` md5 `6d68758d66cf0132763553f5e3b4204c` (draft 1, 12 pages); the text of `main.pdf` is the text of my own build.
* Date: 22 December 2026, 11:45–12:17 PT. The other auditor's files were not opened.

## Verdict: ACCEPT WITH FIXES

**0 FATAL, 0 MAJOR, 11 MINOR.** All theorems are correct as printed and all proofs are complete. The certificates were verified again, with the program of the paper and with my own program. The fixes concern the wording of one sentence of the abstract, credit, and one short explanation; they are in `code_audit1/fixes.diff` (tested: applies with `patch -p1` inside the paper folder, builds without warnings, 12 pages).

## 1. Statements

"New" means: not checked twice before according to `STATUS.md`; I checked these proofs line by line.

| Statement | Checked before | Proof complete and correct? |
|---|---|---|
| Lemma 2.1 (derivative at t = 0) | both | yes |
| Lemma 3.1 (diagram formula) | statement: both; proof new | yes |
| Lemma 3.2 (pairs) | new | yes; also by enumeration for ℓ ≤ 7 |
| Theorem 1 (criterion with κ_j) | the criterion: both; this form and its proof: new | yes; the identity (3.2) was also tested exactly with random functions on R² |
| Remark 3.3 (not used) | new | correct; dimensions and orthogonality tested for ℓ ≤ 7 |
| Theorem 2, window (1,3), printed matrices | new certificates | yes; all 44 printed entries and all 18 lines of the table |
| Theorem 2, other windows | new certificates | yes, by exact computation |
| Theorem 2, upper bounds r, λ > 0.96 r | both | yes |
| Lemma 5.1 (one variable) | both | yes |
| Theorem 3 (a) | both | yes |
| Theorem 3 (b), Section 6 | written out completely here | yes, all seven steps |
| Theorem 3 (c), identity (5.1), the remark on projections to lines | both; the remark new | yes, exact |
| Theorem 4 with its constants | both | yes |
| the sentences after Theorem 3 on ε = c_p(1+log₂d)^{−2} and on 1 < p < 2 | new | correct |

## 2. What I derived again

**Theorem 1.** For |S| = a−k, |S'| = a'−k' the scalar product ⟨T_I^S,T_J^{S'}⟩ is the contraction along the graph with k₁₃ = |S∩S'|, k₁₄ = |S∖S'|, k₂₃ = |S'∖S|, k₂₄ = ℓ−|S∪S'|, k₁₂ = k, k₃₄ = k'. The number of pairs (S,S') for a graph is the multinomial coefficient, w(Γ) = c_Ic_J/(k₁₃!k₁₄!k₂₃!k₂₄!), and Lemma 3.2 gives κ_j(Γ). So (3.2) holds, and the average over S₄ is allowed because w(Γ)⟨Γ⟩_f is a class function. No step uses the dimension m. The signs in (4.1) are consistent: the exchange 1↔2 multiplies κ_j by (−1)^j (substitute r → j−r), the exchange (1,2)↔(3,4) leaves it fixed; so (1.6) and (4.2) are equivalent. The case λ = 0 and the identity E f³Lf = ¾E f²L(f²) are correct.

**Theorem 3 (b).** Checked: the formulas (6.1), (6.2); Lemma 6.1 (including the reduction to even functions for m = 1); e(0), w_*'(0) = (p−1)/p, u_*'(0) = 2 and the four logarithmic derivatives, whose sum is −(p−1)/p²; the row-sum bound of Step 1, also for the last row and for α = −½; the limit of v_n (the condition uv → 1 selects the root); ρ_n → w; (6.5)–(6.8); the generating function bound of Step 5 with r = 1/β and with r = 1−1/n; the equality Φ(4) = B(0,4) = p−4, which makes the strict inequality at θ = 0 depend only on the strict growth of Φ on [4,u_*]; the continuity argument for small θ; Laplace's method with the domination |Z_n| ≤ C|y|; the case |κ_n| → ∞. The constants c in (6.9) may depend on θ; this is harmless, because θ is fixed before n → ∞.

**Theorem 4.** Both directions, with the constants 5/9, 2^{3p−1}(ln 8)/c₀ and 4(p−1)c^p/(p²C(c^p+2^{p−2})): the cases D > n and k = 0; 2^{p−1}kt = 4^{−p}; c₀Dt ≥ ln 8; 1 ≤ ¼+δ+(1+δ)/8; D = max(1,⌈Ck⌉) ≤ d; the two-point inequality.

**Lemma 5.1** uses [EI23, Corollary 2] exactly in the form in which it is stated there (complex polynomials orthogonal to all polynomials of degree less than d), and Stein's theorem, which I know but whose book I did not open.

## 3. Computations

| Program | Result |
|---|---|
| `code/check.py` (rerun) | all checks passed; output identical to `code/check.txt` |
| `code_audit1/own_certificates.py` (own code, exact) | all eight windows: the full matrices over all ordered triples are symmetric and positive semidefinite, (1.6) holds for **all** graphs (143, 1377, 271, 2426, 440, 3788, 650, 901), not only for one of each class; κ_j is computed there from a generating function and not from (1.4). The numbers, matrices and tables of Theorem 2 and Section 4 are read from `main.tex` and agree |
| `code_audit1/own_identities.py` (exact, except the last part) | for random f in V_{1,3}(R²) and V_{2,4}(R²) the integral E f³Lf−λE f⁴ is equal to the sum of the squares (3.2), built from the tensors; (5.1); the example in the plane by integration in x₁, x₂; the projection 25He₄−He₆. Floating point: n^{1/2}δ_α(n) for p = 3, 4, 6 and n ≤ 800 agrees with the limits of Proposition 6.2 to three digits |
| `code_audit1/evidence_wide_windows.py` (floating point) | the numerical remark of Section 1.8. (2,10): largest λ 1.61252, one variable 1.61259. (3,11): one variable 2.30941; the maximisation of λ stopped with reduced accuracy at 2.30952, which is above the one-variable constant and so has an error of at least 10^{−4}; therefore I tested feasibility directly: λ = 2.3093 is feasible, but only with a margin of 7.6·10^{−7} for the scaled matrices. So the remark is confirmed as evidence, with "about 10^{−4}" (issue 11). For (4,6) the same program gives 3.3689, in accordance with λ = 3.36 |

## 4. Credit and literature

Opened: Mendel–Naor, Heilman–Mossel–Oleszkiewicz, both papers of Eskenazis–Ivanisvili (arXiv versions), Cortooms (version 2), Galatan, and the statements in the note of Heilman–Ivanisvili. Not opened: the books of Janson, Stein and Szegő, the papers of Larsson-Cohn, Nualart–Peccati and Schrijver. Of these the proofs use only Stein's theorem (Lemma 5.1) and the classical formulas (6.1), (6.2) for Laguerre polynomials.

* **Mendel–Naor**, Remark 5.5: the quotation is verbatim, (99) and (106) are described correctly, the remark on Cattiaux is there.
* **Heilman–Mossel–Oleszkiewicz**: Conjecture 1.1 and Theorem 1.2 with the constant 2(p−1)/(p²−2p+2) are quoted correctly. Missing: their Theorem 1.3 (all levels d for functions with values in {−1,0,1}); issue 4.
* **Eskenazis–Ivanisvili 2023**: Corollary 2 is the bound for the generator, not the decay of the semigroup (issue 2). For analytic polynomials they also prove the decay itself, with constant one (Lemma 9); issue 3.
* **Eskenazis–Ivanisvili 2020**, Theorem 10: this is a result on windows of degrees. The draft mentions it in half a sentence without the statement; issue 5.
* **Cortooms**, version 2 (still the current version): Theorems 1 and 5 are quoted correctly. His proof of Theorem 1 starts with the same function H = sgn(f)|f|^{p/2}, the same two-point inequality and the same comparison of H with its part of low degree as the second half of the proof of Theorem 4. The norming form itself is not there; issue 8.
* **Heilman–Ivanisvili**: Theorem 2 covers Gauss space and the cube for 1 < p < 2, also with a constant factor, as stated in the draft.
* **Galatan, Janson, Larsson-Cohn**: consistent with the discussion in Galatan's paper; for p > 2 that is not an even integer the question is still open (issue 6).
* Bibliographic data of seven entries compared with Crossref: correct. Two web searches found no earlier version of Theorems 1–4 and no solution of the conjecture for p > 2.

## 5. Does the paper say clearly that the conjecture stays open?

Yes. The last sentence of the abstract, Section 1.2, the text after Theorem 1, the text after Theorem 2 ("It gives nothing for functions without an upper bound on the degree, and nothing on the cube") and Section 1.8 say it. The title and the theorems do not suggest more. The only sentence that could be misread is the one on the equivalence in the abstract (issue 1). The paper claims nothing beyond the sheet N213, (vii)(e) and (viii), except the new form of the criterion, which is proved, the remark on projections to lines and the two sentences after Theorem 3 (window factor (1+log₂d)^{−2}; 1 < p < 2), which are correct.

## 6. Issues (all MINOR)

The exact old and new texts are in `code_audit1/fixes.diff`; every old text occurs exactly once.

1. **Abstract.** "The conjecture is equivalent to such a comparison on all windows": Theorem 3 (a) is about the Gaussian form (1.2), and it is not known that (1.2) implies the conjecture on the cube. New: "The Gaussian form of the conjecture is equivalent to …".
2. **Section 1.2.** The one-variable decay with the factor 2 "is a theorem of Eskenazis and Ivanisvili": it is a consequence of their theorem, proved in Lemma 5.1. New: "it follows from a theorem of …; see Lemma 5.1".
3. **Section 1.6, Gauss space.** State what [EI23] proves; the condition "without terms of degree less than d" was missing for analytic polynomials; add their Lemma 9.
4. **Section 1.6, cube.** Add [HMO17, Theorem 1.3].
5. **Section 1.6, cube.** State [EI20, Theorem 10]: ‖Δf‖_p ≥ c_p (d/(D−d)) ‖f‖_p for degrees in [d,D].
6. **Section 1.6.** Janson's question is open for p > 2 that is not an even integer; this is the range of the paper.
7. **Section 1.6.** "new as far as we know" → "new as far as we can tell" (house style).
8. **Section 1.7, cube.** One sentence of credit to [Cort26] for the use of H and of its part of low degree.
9. **Section 2.** The operators f ↦ f(e^{−t}x+(1−e^{−2t})^{1/2}y) with fixed y are not contractions of L^p(γ_m), so "it is an average of …, so it is a contraction" is not a reason. New: the invariance of γ_m and Jensen's inequality.
10. **`code/check.py`.** It does not test that each pair (ℓ,j) occurs only once in a window; with a repeated pair the later matrix would overwrite the earlier one without a positivity check of the result. The present file has no repeated pair (tested), so nothing is wrong. One additional line: `code_audit1/check_py.diff` (output unchanged).

11. **Section 1.8.** "up to 10^{−4}" → "up to about 10^{−4}" (numerical remark, see Section 3 above).

## 7. Form

Author line, pdfauthor and the sentence of the Acknowledgments are exact; no other tools, companies or addresses are named; no undefined references; no overfull or underfull boxes; no undefined symbols found.

## 8. Files in `code_audit1/`

`fixes.diff` (main.tex), `check_py.diff` (code/check.py), `own_certificates.py`, `own_identities.py`, `evidence_wide_windows.py` and their outputs `output_*.txt` (in the output of `own_identities.py` the lines repeated from `own_certificates.py` are omitted).
