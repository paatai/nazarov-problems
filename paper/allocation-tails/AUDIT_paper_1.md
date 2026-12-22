Curated by Paata Ivanisvili

# Paper audit 1: `paper/allocation-tails` (problems N066 and N067)

**Verdict: ACCEPT WITH FIXES for draft 1; ACCEPT for the merged version, which contains both fixes.** 0 FATAL, 0 MAJOR, 2 MINOR. Neither fix changes a theorem or an estimate.

- Audited versions: draft 1, `main.tex` md5 0cfba75866969c84a1928b02ec931fb8 (29 pages), and the merged version of 07:34 PT, md5 d6c2fb2007d3f2cf66b78ee34a041718, which appeared during this audit (Section 7). `code_audit1/fixes.diff` refers to draft 1.
- Work: 06:58–07:42 PT, 22 December 2026. All proofs were read line by line and every estimate was derived again. The second auditor's files were not opened.
- Numbers of statements and formulas are those of the PDF.

## 1. The points named in the task

**1.1 Lemma 5.3 and the order of the constants: correct, with one gap in the statement (MINOR 1).**
The order is free of circles: λ_0 and C_1 come from the model alone (Lemma 5.2(iii), and the error O(e^{−3X_1})), so they do not depend on X_1, Y_1. X_1, Y_1 are fixed in (5.15) from C_1, C_2, C_3, λ_0; then X_2, η_0, C_4 (Lemma 5.3), G (Lemma 5.7) and μ (5.6). C_2 in Lemma 5.7 and C_3 in (5.15) are absolute.
The gap: part (b) treats entrance heights |y| ≤ λ_0/4, but the inner separatrix leaves the box at a height ỹ up to 5λ_0 (for λ = ±λ_0 it is about 4.2λ_0). The modified paths of Section 5.7 need the exit point of the *ascending* separatrix, its position and its continuity, exactly for such ỹ. The remark "is a limit of exit points in Lemma 5.9" covers only |ỹ| ≤ λ_0/4. The printed proof (Steps 1 and 2) works without change for |y| ≤ 6λ_0, because the height at x = −2 is then at most 7λ_0 ≤ λ_2. So it is enough to change the constant in (b).

**1.2 Propositions 5.12–5.14: correct.**
- *5.12.* Y_v is continuous also across {y = ỹ}, by the one-sided limits. On the faces |Y_v| ≤ λ_0/8 < λ_0/2 ≤ |ỹ_v| with the right signs, so the theorem of Poincaré and Miranda applies. Claim 1: det(∇U, Z′) = e^{−2t} and Z′ vertical give (5.17); the coordinate changes keep the orientation. Claim 2 is a correct double induction, so at λ* no path is modified.
- *5.13.* θ_{v_k} ∉ I_v is used correctly; t*_v and β_v are finite by induction on the depth; Σ g_j^{−2} ≤ 8G^{−2} closes the recursion.
- *5.14.* The label argument is correct: |∇ϑ| = |∇U_F|e^{2t}, drift ≤ Cg²e^{2E−5.6E}; the curve can leave Σ_v only at the arrival side; total time ≤ 2E because n+4T ≤ E. Step 4 and Step 5 (areas) are correct.

**1.3 Crosses, Section 4.7, Steps 4–7: correct.** (4.14)–(4.21) derived again. Case I: the drift −0.9κφ_5(x) beats Cκ⁴e^{−x²}. Case II: T_1 is real on the imaginary axis, so |Im T_1| ≤ Cκ²nφ_5(y−2), and κ²n = κ′·κ^{1/2}n is small against 0.5κ′φ_5(y−2). At the corners |x| = R, |y| = R both boundary estimates hold.

**1.4 Union bound, Section 3.3: correct.** At most 25 cells are lost near o, 25 classes mod 5, 400 classes mod 20, P_1 = ⌈R/1600⌉. The bracket for slow cells is exp(3R+O(log R)−(R/6400)·log(R/log R)+O(R)) → 0, so R can be fixed; the counting factors e^{5n} and 2^n are beaten by e^{−1000n_1} ≤ e^{−10n}.

**1.5 Lemma 6.1 for D of order log R: correct.** The only places where D ≥ C_0 log R is used are log(CR²) ≤ D²/5600 (Step 3) and e^{D/100} ≥ R^{10} (Step 4); both hold for all R ≥ 2 if C_0 is a large absolute constant. The number of discs, D/200+9a² ≤ D/36 and D/36−0.99D/8 ≤ −D/12 are right.

## 2. Statements not covered by the checks of the targets (list in STATUS.md)

| Item | Result |
|---|---|
| Lemma 2.1 (one closeness lemma) | proof complete and correct (truncation at K = ⌈8eϱ²⌉, tail ≤ ε/2, cost Cϱ⁴ per disc). All uses satisfy ϱ_j² ≥ log(1/ε_j), ϱ_j ≥ 1 |
| Section 4.8, rewritten sum | correct: Σ b^{k−i}ℓ_i(1+log ℓ_i)² ≤ Cb^k since ρ/b ≤ ½ |
| Lemma 2.3 (second moment) | proof complete and correct: Rice formula, factor r^{−2} against r²S⁴, Jensen's inequality for the seminorm S. The remark before it is not correct (MINOR 2) |
| (4.14) without the factor 2 | correct for \|Im ζ\| ≤ 1 |
| Section 3, cell of 0; Section 5 with r = 2^{−1/10}; names "outer/inner", "sign ±" | correct and consistent |
| Lemma 6.1 with the covariances of [NSV07, Lemma 3.1] | correct (row sums ≤ ½ since \|w_i−w_j\| ≥ 20a\|i−j\|) |
| Figure 2(b) | recomputed: zero 1.42, saddle 1.06, all four curves agree; no proof uses it |

The other proofs (Lemmas 2.2, 3.2–3.5, 4.1–4.4, Steps 1–3 of Section 4.7, Lemmas 5.2, 5.4–5.11, Section 5.10, Lemma 6.2, both bounds of Theorem 3, Remark 6.3, Theorem 4) are correct as well.

## 3. Numerical tests (`code_audit1/`, outputs in `results.txt`)
- `check_cross.py`: the function at a junction computed from its definition with 60 digits, κ = 10^{−5}, 10^{−7}, h = 1, 2.1, 3. The gradient points into the cross on the hyperbolas (normal component ≈ −2β), the parent ridge falls everywhere, and the side ridge falls towards the parent everywhere (Case II).
- `check_tree.py`: F_2 from the recursion (5.9). The local form of Lemma 5.7(b) holds with an error of order (1+|ω|²)/g_j² for the trunk and both children; (a) holds with |h| ≤ 0.06 times the bound; (c) holds. This also checks the constants c_j^± and the frames.
- `check_fork.py`: Lemma 5.2 (x_s = 1.440, x_b = 1.687, ν = 16.6, y′(0) = −4.19), sides of exit and times in Lemma 5.3.
- `check_crest.py`, `check_constants.py`, `check_jets.py`, `check_figure.py`: Section 6.3, small constants, MINOR 2, Figure 2(b).

## 4. Claims, sources, credit
- Abstract, introduction and theorems claim what is proved and what the sheets N066 and N067 record; for N_z the paper says that the order is open.
- Opened and compared: arXiv:math/0510654v3 (Theorems 1.2–1.6 and 4.3, Lemmas 2.4–2.6, 3.1, 7.2, Claim 5.3, Sections 8.2, 9 and 12.3 with the quotation), the companion papers (Lemmas 7.3 and 7.4, Theorem A, the bounds for N_z, the notes in the last section, the length of the curves), arXiv:0903.4647 (Theorem 1.2), arXiv:2305.17586 (Theorems 1.1 and 1.13), arXiv:2510.06821 (Theorem 1.1), [Abr22] (Theorem 1; densities per zero there). All statements are used as they stand there, except for MINOR 2. Bibliographic data agree with Crossref. Not opened: [AW09], [Koo88], [Kul97], [Nad92], [PdM82], [Ran95], [Sid67]; the statements quoted from them are standard and are applied with their hypotheses.
- Three web searches (22 December 2026): no result on the tails of N_z or M. An independent preprint on the mean of N_z is credited on sheet N065; it says nothing about tails.

## 5. Form
Three runs of pdflatex: no errors or warnings, 29 pages; with `\farfalse` 24 pages, also without warnings. All references resolve, no unused bibliography entries. Author line, `pdfauthor` and the Acknowledgments sentence (once) are as required; no names of tools, companies or addresses. The abstract has about 1400 characters.

## 6. Issues

**MINOR 1 (Lemma 5.3(b), its proof, and "Modified paths" in Section 5.7).** See 1.1. Three replacements:
- in (b): "|y| ≤ ¼λ_0, y ≠ ỹ" → "|y| ≤ 6λ_0, y ≠ ỹ";
- in the conclusion of the proof: "with |y| ≤ ¼λ_0 is at x = −2 at a height ≤ λ_0" → "with |y| ≤ 6λ_0 is at x = −2 at a height ≤ 7λ_0 ≤ λ_2";
- in Section 5.7: "the exit point of the separatrix is a limit of exit points in Lemma 5.9 and satisfies the same inequalities" → "since |ỹ_{v_1}| ≤ 5λ_0, the exit point of the separatrix is a limit of exit points in Lemma 5.3(b), and the proof of Lemma 5.9 applies to it".

**MINOR 2 (Section 2.5, sentence before Lemma 2.3).** "All moments are finite by a general theorem of Gass and Stecconi" is not justified. For the moment of order p their Theorem 1.1 needs that the derivatives of order ≤ p−1 of g = f′−z̄f are non-degenerate. This is true for p = 2, but false for p ≥ 3, because ∂̄²g = 0. The paper needs only p = 2. The second moment also follows from the two-point estimates of Haimi, Odelius and Romero (arXiv:2510.06821, Theorem 1.1), who should be cited. Replacement:
> We need its second moment. It is finite by a general theorem of Gass and Stecconi [GS24, Theorem 1.1], and this also follows from the two-point estimates of Haimi, Odelius and Romero [HOR25, Theorem 1.1]. We give a short proof.

`code_audit1/fixes.diff` contains both, with the new bibliography entry. Tested: `patch -p1` applies; the result compiles without warnings with 29 pages, and with 24 pages without part (3).

## 7. The merged version (md5 d6c2fb2007d3f2cf66b78ee34a041718)
Compared line by line with draft 1. All changes are correct, and no further change is needed:
- MINOR 1 is applied; in addition Lemma 5.9 is now stated for heights up to 6λ_0, which its proof allows, so the remark on the exit point of the separatrix is right as it stands. Step 1 of the proof of Lemma 5.3 now asks for |η̂| ≤ λ_2 near [x_s, x_b] as well, which the outer separatrix needs.
- MINOR 2 is applied, with the reference to Haimi, Odelius and Romero.
- [5] in the quotation is identified as [DSZ04]; this agrees with the bibliography of the source, and the bibliographic data are right.
- "contained in [NSV07, Theorem 4.3]" for (log R)² ≤ D ≤ R² and L of order R: correct. The new sentences on Question 12.4 and after Theorem 4 are correct.
- Two unused macros were removed. Three runs of pdflatex: no warnings, 29 pages; 25 pages without part (3), also without warnings.
