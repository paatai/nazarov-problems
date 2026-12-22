# Revisions — paper/hinf-large

## Revision 1
- **Audited version:** `main.tex` md5 27a3b64ef478e2bf1ef8c52288ccc326, 680 lines; `main.pdf` md5
  4edc9258bd2255a510e5d24b8c6a179f, 15 pp.
- **Revision 1:** `main.tex` md5 35372423875ff14f355fbd6e0308062b, 679 lines; `main.pdf` md5
  8abef5bca30b4ecd47936b904e8122f9, 15 pp.
- **Build:** four pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes. Auxiliary files
  removed. The author line, PDF metadata and acknowledgment line are unchanged.

Every required fix of both audits is applied, with the auditors' exact replacement texts. Where both audits address the same
passage, the two texts are merged; these rows are marked "merged".

### Required fixes

| Audit, item | Location (revision 1) | New text, in brief |
|---|---|---|
| 1-M1 | Prop. 1.7(b), statement | "…, $1\le j\le n$, with $n\ge2$, satisfies $(B_\R)$ …" |
| 1-M1 | Proof of Prop. 1.7(b), §8 | "(for $n=1$ it is obvious)" deleted. |
| 1-M2 | Proof of Thm 4.1, display (4.2) and the next sentence | (4.2) is restricted to $(1\le j\le n,\ a_jb_j>0)$. The next sentence is "For $j$ with $a_jb_j=0$ we use only the trivial inequality $\lvert\Re\langle F_\lambda,\psi_j\rangle\rvert\ge0=a_jb_j^4/K_0$." |
| 1-M3 + 2-M1 (merged) | Remark 6.2 | "… would force $\overline{\hat\psi(n)}=\langle z^n,\psi\rangle=0$ for all $n\ge0$, that is, $\psi=0$." This is audit 2's text, which contains audit 1's conjugation bar. |
| 1-M4 | Corollary 1.5 | "Let $J$ be a countable set and let $\{\psi_j\}_{j\in J}$ be a system in $H^2$ that satisfies $(B_\R)$." |
| 1-S1 + 2-S1 (merged) | Remark 4.11 | Audit 1's text: "An independent argument, not reproduced here, gives a smaller constant. In it … That argument gives … $K\approx77.47$ … the bound $\frac\pi2K\beta^{-4}\approx121.7\beta^{-4}$ in Theorem 1.2 and every $C>\frac\pi2K\beta^{-4}$ in Theorem 1.3." It ends with a sentence merging both audits' disclaimers: "Since the argument is not reproduced and we have not verified it in full, these constants are not claimed in this paper, and nothing in the paper depends on them." |
| 2-S2 | Appendix A, paragraph "The variant of Remark 4.11" | "An implementation of the variant, which is not proved in this paper, gave …" |
| 2-S3 | Abstract | "… but to their corrections by anti-analytic functions obtained from a regularized partial minimization, so that the gradient stays bounded and becomes analytic in the limit as the regularization is removed, …" This replaces "best anti-analytic corrections", so no λ = 0 minimizer is presupposed. |
| 2-S4 | Appendix A, paragraph "Pipeline at λ = 0" | Retitled "Pipeline at λ = 0 (discrete model only)". New text: "In the discrete model the infimum over the discrete anti-analytic part is attained, so the discrete gradient at the maximizing signs has no negative discrete frequencies; this says nothing about the case λ = 0 of the paper (Remark 4.10)." |
| 1-S2 (first change) | §1.5, item (2) | "… we know no explicit form of the metric projection: it is characterized by a variational inequality, and formally by a Lagrange multiplier supported on the set where $\lvert P_Bf\rvert=s$." |
| 1-S2 (second change) | §1.5, item (2) | "… the estimates we tried, which are not included here, lose a factor that grows as $\min_ja_j\to0$." |
| 1-S3 | §1.5, item (3) | "But a numerical check, not reproduced here, shows that its derivative is in general not self-adjoint, so it is not the gradient of a functional on $H^2$; in particular, it is not the metric projection onto $sB_{H^\infty}$, which is the gradient of the convex functional $\frac12\lVert f\rVert_2^2-\frac12\operatorname{dist}(f,sB_{H^\infty})^2$. So Bang's inequality …" The rest of the sentence is unchanged. This also covers audit 2's optional O2. |
| 2-P1 | §1.3, after Thm 1.4 | Inserted after "Theorem 1.2 follows from Theorem 1.4 …": "The proofs give Theorems 1.2–1.4 in a stronger real-part form, with $\lvert\Re\langle F,\psi_j\rangle\rvert$ in place of $\lvert\langle F,\psi_j\rangle\rvert$ (Theorems 4.1 and 5.1); this form is used in Remark 9.5." The following sentence now reads "Together with the necessity of $(N_\beta)$, Theorems 1.2 and 1.3 give a characterization", to keep the flow. |
| 2-C1 | [dLKK] | "; Zbl 0372.42004" appended. |
| 2-C2 (= 1-C1, optional there) | [Ki2] | ", doi:10.5802/aif.1138" appended. |
| 2-C3 | [Na] | "407--419; Zbl 0908.42002. Quoted from …" |
| 2-C4 | [Ba2] | ", doi:10.1016/S1874-5849(01)80006-1" appended. |
| 2, STATUS.md | `STATUS.md` table | Row "Thm. 1.4": "\|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀ (real-part form proved; see the sentence after Thm 1.4)". Row "Remark 4.11": "worded as unproved (fix S1)". md5 values recomputed. |

### Optional suggestions taken
These change only presentation or bibliographic data. No statement, proof or constant changes.

| Audit, item | Location | New text, in brief |
|---|---|---|
| 1-C2, 2-O8 | [Bg]; [Bo] | [Bg]: "no.~6" added. [Bo]: "; Zbl 0574.46039" appended, as in zbMATH. |
| 1-P1 | §1.1, after the Part 5 quotation | "Here $U(\T)$ is the space of functions on $\T$ whose Fourier series converges uniformly, with the norm defined as the supremum of the $L^\infty$-norms of the partial sums (lines 714--718)." |
| 1-P2 | §6, first paragraph | "… compared with $a_j$ times the trivial upper bound $\lvert\langle F,\psi_j\rangle\rvert\le\lVert F\rVert_\infty\lVert\psi_j\rVert_*\le\frac\pi2\lVert\psi_j\rVert_*$, it loses the factor …" |
| 1-P3 | Remark 7.2 | "… that is, for $2\le p\le\pi/\arcsin(1/3)=9.244\ldots$." |
| 1-P4 | §5, proof of Thm 5.1, Steps 0–2 | The auxiliary weights $b_j$ are renamed $\tilde a_j$, to avoid the clash with $b=\lVert\psi\rVert_*$ of Lemma 4.8. The scale index $k$ is not renamed. |
| 1-P5 | Remark 9.5 | "… in the form with $\lvert\Re\langle F,\psi_j\rangle\rvert$ obtained in its proof (Section 4), gives …" |
| 1-P6 | §1.4 | "… so we take the cutoff height $R\asymp\beta^{-2}$ (by Remark 9.2, with only this information the test-function bound cannot be improved by more than a logarithm); …" |
| 2-O4 | Proof of Prop. 1.7(a) | The sentence pointing to `code/constants.py` is deleted. |
| 2-O7 | §1.6 | "… Nazarov's theorem applied to the real system $(\sqrt2\,\Re\psi_j,\sqrt2\,\Im\psi_j)$ on $\T\times\{1,2\}$ …" |

### Optional suggestions declined
These add or change content, so they are declined as instructed.

| Audit, item | Reason |
|---|---|
| 2-O1 | It would add a new interpretive statement to (A3); the point is already made in Remark 6.2. |
| 2-O3 | It would replace the proof in Remark 2.3. |
| 2-O5 | It would add a formula to Remark 6.2. |
| 2-O6 | It would add a new mathematical claim (equality in the weighted infimum). |

## Revision 2 (cosmetic, after both re-reviews of revision 1 passed)

| Point | Location | Change |
|---|---|---|
| Audit 1 re-review note | Proof of Proposition 1.7 | blank line restored between parts (a) and (b) (paragraph break; no text change) |
| Audit 2 re-review optional polish | Remark 4.11 | "gives" → "would give" (twice), for the unverified constants 77.47 and 121.7β^{−4} |

`main.tex` md5 df07c301bc917646a219f4cb878d718e; `main.pdf` md5 7eb603f0c08e91eb52ebacb10092415d (15 pp.; clean build).

## Version 2

- **Base:** version 1 after revision 2: `main.tex` md5 df07c301bc917646a219f4cb878d718e, 680 lines; `main.pdf` md5
  7eb603f0c08e91eb52ebacb10092415d, 15 pp.
- **Version 2:** `main.tex` md5 de8f32928bd39f44741b6f163efc6544, 974 lines; `main.pdf` md5 cd0c7e0de3134eb4cd6f42dfa189a020,
  22 pp.
- **Build:** four pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes. Auxiliary files
  removed. The title, the author line, the PDF Author field, the acknowledgment line and the bibliography are unchanged.
- **Content:** bounds of order β⁻² (Theorems 1.8 and 1.9), the matching lower bound for the real-part form (Proposition 1.10),
  and the consistency updates they require. The statements and proofs of version 1 are kept, and Theorem 1.2 (143β⁻⁴) stays.
  Sources, credits, the items beyond the double-verified list and the fixes F1–F9 of hostile audit B are recorded in `STATUS.md`,
  part "Version 2".

### Numbering
| Version 1 | Version 2 |
|---|---|
| — | §1.4 Exponent 2: Theorems 1.8, 1.9, Proposition 1.10 |
| §1.4 The method, §1.5 What does not work, §1.6 Related work and credit, §1.7 Notation | §1.5, §1.6, §1.7, §1.8 |
| — | §9 Exponent 2: Lemmas 9.1–9.4, Corollary 9.5, Lemmas 9.6, 9.7, Theorems 9.8, 9.9, Lemma 9.10, Corollary 9.11, Lemma 9.12; displays (9.1), (9.2) |
| §9 Open problems: Problem 9.1, Remarks 9.2–9.5, display (9.1) | §10 Open problems: Problem 10.1, Remarks 10.2–10.5, display (10.1); new Remark 10.6 |

All other numbers (§§1.1–1.3, §§2–8, Appendix A) are unchanged. The labels are unchanged, so cross-references follow
automatically.

### Changes by location (version 2 numbering)
| Location | Change |
|---|---|
| Abstract | "F can be chosen with ‖F‖_∞ ≤ 143β⁻⁴" → "A first argument gives F with ‖F‖_∞ ≤ 143β⁻⁴; a refinement gives ‖F‖_∞ ≤ 27.09β⁻², and a variant of it gives ‖F‖_∞ ≤ π√6β⁻² < 7.70β⁻²." Disc algebra: "with the same bound" → "with bounds of the same orders". Non-uniform form: π/2 and a_j‖ψ_j‖_*⁴/91 → π√6/2 and a_j‖ψ_j‖_*²/2. "built from outer functions" dropped. New sentence on testing the first-order condition against bounded analytic functions (weak L² and L² bounds, uniform in the regularization). The sentence on BMOA and H^p is dropped. New: the order β⁻² is optimal for the conclusion \|Re(F,ψ_j)\| ≥ a_j. The order of growth lies between β⁻¹ and β⁻² (was β⁻⁴). |
| §1.3, paragraph after Prop. 1.6 | "in particular we do not prove that 3πβ⁻² is an admissible constant in Theorem 1.2" → "in particular, Proposition 1.6 does not show that 3πβ⁻² is an admissible constant in Theorem 1.2. Theorem 1.9 below gives the smaller constant π√6β⁻² by a different argument." |
| §1.3, after Prop. 1.7 | "So 1.144β⁻¹ < C_*(β) < 143β⁻⁴; Subsection 1.4 improves the upper bound to the order β⁻². By (c), …" |
| §1.4 (new) | Definition of C_*^{Re}(β); Theorem 1.8; Theorem 1.9; Proposition 1.10; the display 1.144β⁻¹ < C_*(β) ≤ C_*^{Re}(β) ≤ π√6β⁻²; a paragraph on the modulus form. The "Scope" paragraph is moved here from the end of §1.3; it now also says that Theorem 1.8 gives a uniform constant of Nazarov's order β⁻², and that the order of growth lies between β⁻¹ and β⁻² (was β⁻⁴). |
| §1.5 | "The minimizers are controlled …" → "In the proof of Theorem 1.2 the minimizers are controlled …"; "the source of the exponent 4 instead of Nazarov's 2" → "the source of the exponent 4 in Theorem 1.2". New paragraph: the identity of Lemma 9.3, the weak-L² and L² bounds, the norming function as test function without cutoff, and the functionals Φ_{α,s} with the credit to Nazarov's functional for L^p. |
| §1.7 | Two sentences added before the novelty sentence: the profile of Φ_{α,s} is that of Nazarov's functional for L^p (Part 2, lines 410–442; s = 1, α = 1 − 2/p); Proposition 1.10 is known in substance (Nazarov's Remark 1, lines 335–370, transferred as in Prop. 1.7(b); the new point is the bound (3/(2n))^{1/2} for the dual norms). The novelty sentence ("As far as we can tell, … are new") now lists Theorems 1.2, 1.3, 1.4, 1.8 and 1.9. |
| Remark 4.10 | "If … were attained …, the argument … would show …; … and we do not know whether the infimum is attained. We neither claim nor use this." → "If … is attained …, the argument … shows …". New: for ‖f‖₂ ≤ 1 the minimizers are bounded in L² uniformly in λ (Corollary 9.5), so a weak limit point attains the infimum. "We do not use this." |
| Remark 4.11 | Last sentence added: "Theorems 1.8 and 1.9 give bounds of the better order β⁻² by a different argument (Section 9)." |
| Remark 6.1(a) | ", or π√6 < 7.70 by Theorem 1.9" appended. |
| Remark 6.2 | Last sentence added: "With Theorem 1.8 in place of Theorems 1.2 and 1.3, the bound becomes Cβ⁻²log²(e/β)." |
| Remark 7.2 | Last sentence added: "Admissible constants of order β⁻² in Theorem 1.2 are given by Theorems 1.8 and 1.9, by a different argument." |
| §8, end | Proof of Proposition 1.10. |
| §9 (new) | §9.1 the functionals Φ_{α,s} (Lemma 9.1, transfer Lemma 9.2, credit); §9.2 the first-order condition tested on H^∞ (Lemma 9.3, Lemma 9.4, Corollary 9.5); §9.3 the moment bound (σ_α, quadrature and Riemann sums, Lemma 9.6); §9.4 proof of Theorem 1.8 (Lemma 9.7, Theorems 9.8, 9.9); §9.5 an L² bound and the proof of Theorem 1.9 (Lemma 9.10, Corollary 9.11, Lemma 9.12). |
| §10, introduction | "Theorem 1.2 answers" → "Theorems 1.2 and 1.8 answer"; "the sharp constant" → "the order of growth of the best constant". The display now reads 1.144β⁻¹ < C_*(β) ≤ C_*^{Re}(β) ≤ π√6β⁻² and C_*^{Re}(β) > 0.675β⁻² − 0.451. The BMOA sentence is dropped. New: Nazarov's lower bound transfers to C_*^{Re}(β) (Proposition 1.10), so an order better than β⁻² for C_*(β) needs an argument outside the real-part form (Remark 10.6). The last sentence also says how Section 9 removes the exponent 4. |
| Problem 10.1 | "is C_*(β) ≤ Cβ⁻², as in Nazarov's theorem (1.2) for real L^∞?" (answered by Theorem 1.8) → "does β²C_*(β) tend to 0 as β → 0, and is βC_*(β) bounded?" |
| Remark 10.2 | "We do not know whether functions like u can occur as minimizers." → Section 9 supplies such information: by Lemma 9.4(b), ∫(\|g\| arctan\|g\|)² dm ≤ π²/2 for minimizers with ‖f‖₂ ≤ 1, while u gives more than 5.29 when ℓ ≤ 1/25 (in particular when ε ≤ 0.008), so for such r the function u is not a minimizer. |
| Remark 10.3 | Title "A conditional bound of order β⁻²" → "Bounds of order β⁻² from L² bounds". "We do not know whether such an S exists." is deleted; "controls" → "alone controls". The last sentence (on the numerical experiments) is replaced by: "Such an S exists": S = 16 + 2c₂ (Corollary 9.5) gives (π/2)(17 + 2c₂)β⁻² < 30.3β⁻²; S = 6 (Corollary 9.11) gives (7π/2)β⁻² < 11β⁻²; rescaling the amplitudes gives π√6. |
| Remark 10.5 | Added: "Theorems 1.8 and 1.9, which are stated in the real-part form, improve 143 to 27.09 and to 7.70." |
| Remark 10.6 (new) | Real signs and complex phases. The conclusion is worded "This suggests, but does not prove, …" (hostile fix F5). |
| Appendix A, "Minimizers" | "This is weak evidence, on one family only, for the hypothesis of Remark 9.3." → "These values are consistent with Corollary 9.11, which gives ‖g‖₂² ≤ 3‖f‖₂² for λ > 0." |
| Appendix A, "Section 9" (new) | `code/check_v2.py` (Lemma 9.4(a), (b), Lemma 9.6 and Corollary 9.11 in a discrete model on 1024 grid points) and the pipeline of constructor B (§8.2). |

### Code
New: `code/constants_v2.py` with `code/constants_v2_output.txt` (constants of §9.3, Lemma 9.10, Remarks 10.2, 10.3,
Proposition 1.10), and `code/check_v2.py` with `code/check_v2_output.txt` (evidence for Lemmas 9.4, 9.6 and Corollary 9.11).
`code/constants.py` and its output are unchanged. Both new scripts were rerun after the last edit and reproduce their outputs.

### Hostile audit B, fixes F1–F9
F1 Lemma 9.1(ii); F2 and F3 §1.7 (and §1.5, §9.1 for F3); F4 Theorem 1.8(a) (13.543); F5 Remark 10.6; F6 orders written out, no
undefined exponent symbol; F7 §9.3; F8 not applicable (the constructor's Remark B.6 is not used); F9 Lemma 9.4(b), Corollary 9.5
and Remark 10.3. Details in `STATUS.md`.

## Version 2, revision 1

- **Audited version:** `main.tex` md5 de8f32928bd39f44741b6f163efc6544, 974 lines; `main.pdf` md5
  cd0c7e0de3134eb4cd6f42dfa189a020, 22 pp. Both version-2 paper audits (`AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`): PASS WITH
  FIXES, presentation only.
- **Revision 1:** `main.tex` md5 e86566b1d24d79d03f6ebcb61f5829cc, 974 lines; `main.pdf` md5
  0f1474f1a8e23fddfb81a784bb72ea80, 22 pp.
- **Build:** four pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes. Auxiliary files
  removed. The author line, the PDF metadata and the acknowledgment line are unchanged.

Every required fix of both audits is applied with the auditors' exact replacement texts. No statement, proof or constant changes.
The two P2 fixes address the same sentence of §1.5; they are applied in sequence, audit 2's text up to "with the functionals" and
then audit 1's text from "the functionals" on, and this row is marked "merged". A word-level diff against the audited version
shows changes on lines 208, 726, 728, 730, 732, 737, 748, 750, 752, 756, 771 and 894 only.

### Required fixes

| Audit, item | Location (line in the audited version) | New text, in brief |
|---|---|---|
| 1-P1 | §9.3, display (730) | "m_{3/4} = 2.622057…, q_{3/4}(1) = 0.452481…, σ_{3/4} = 13.33754…, 2m_{3/4}(2σ_{3/4})^{1/2} = 27.08476…": truncated, which is what "…" means elsewhere in the paper (were 2.622058…, 0.452482…, 27.08477…). The same values are now in `STATUS.md`. |
| 1-P2 + 2-P2 (merged) | §1.5, second paragraph (208) | "With these bounds the norming function ν_ψ itself serves as test function for the Bregman term, and no cutoff is needed: for Theorem 1.9 we combine the L² bound with the functional Φ, and for Theorem 1.8 the weak-L² bound with the functionals Φ_{α,s}(z) = φ_{α,s}(\|z\|), where φ_{α,s}(0) = φ_{α,s}'(0) = 0 and φ_{α,s}''(r) = (1+r²/s²)^{−α}, ½ < α < 1; this profile is …". This is audit 2's text followed by audit 1's text; the rest of the sentence is unchanged. |
| 1-P3 | Remark 10.2 (894) | "… for such r no minimizer g = f + k_λ(f) with ‖f‖₂ ≤ 1 has \|g\| = u." (was "the function u is not a minimizer") |
| 2-P1 | §9.3 and the proof of Lemma 9.7 (726–771) | Ψ_α is renamed Υ_α, including Υ_α' and Υ_α'': all 27 occurrences, on lines 726, 728, 732, 737, 748, 750, 752, 756 and 771; no other change. Υ is not used elsewhere in the paper. The rename is also made in `STATUS.md` and in the comments of the two version-2 scripts. |
| 2-P3 | §9.3, numerical paragraph (732) | "… left Riemann sums on a geometric grid in [1,X], X = 10¹⁶, bound the integral over [1,X] from above; since Υ_α''(x) ≤ 2αx^{2α−2} and b_α(x) ≤ 2m_α²/(p_α(X)²x) for x ≥ X, the integral over [X,∞) is at most 2αm_α²X^{2α−2}/((1−α)p_α(X)²); and right Riemann sums of the decreasing function (1−t)(1+t²)^{−α} bound q_α(1) = ∫₀¹(1−t)(1+t²)^{−α}dt from below. Such a computation in floating-point arithmetic, with p_α evaluated through the regularized incomplete beta function and decreased by the relative margin 10⁻⁹, gives …", with Υ_α'' as 2-P1 requires. The text was checked against `sigma_upper` in `code/constants_v2.py`: a geometric grid up to 10¹⁶, left sums, the same tail bound, right sums for q(1), and `betainc` with the factor 1 − 10⁻⁹. |

### Other files

| File | Change |
|---|---|
| `STATUS.md` | Version 2 part: md5 values and page count of revision 1, the truncated constants of 1-P1, Υ_α (2-P1), the version-2 audit record, the code md5 values, and the status line "Version 2: awaiting confirmation of revision 1 by both paper auditors". |
| `code/constants_v2.py`, `code/check_v2.py` | The comments, and the local variable `Psi2` (now `Ups2`), follow the rename Ψ_α → Υ_α. Both scripts were rerun and reproduce their output files byte for byte. md5: `constants_v2.py` 0d38ea220201be2d0cbeae712c17141b, `check_v2.py` 2f84f5f9d37f68796c5a4a59e925ba1a; the output files are unchanged (31e2e6c0…, b2cd7ac1…). |

### Optional suggestions declined
Revision 1 applies the required fixes only, and no statement or constant may change.

| Audit, item | Reason |
|---|---|
| 2-O1 | It would sharpen the statement of Proposition 1.10 and the proof of Proposition 1.7(b). |
| 2-O2 | It would change the hypothesis and the reference in Remark 4.10. |
| 2-O3 | It would add a statement to Lemma 9.4(a). |
| 2-O4 | It would add a sentence of content to §1.4. |
| 2-O5 | It concerns how the code is distributed (for example as an ancillary file), which is decided outside the paper. |
| 2-O6 | It would reorder Remark 6.2; not required. |
| 2-O7 | The auditor calls the overlaps harmless in context; no change. |

## Version 2.1 (03:18 PT, 22 December 2026): the question on U(𝕋) has been answered

Reason: Nazarov's question whether U(𝕋) is large (N139) has a positive answer (`targets/coefficient-problem-u`, hostile audit and blind reconstruction: VALID; `AUDIT.md` there). It is Theorem 1 of the companion paper `paper/coefficient-problem-u` (draft 1, before its paper audits). The two sentences of this paper that called the question "not addressed here" are adapted. No theorem, lemma, proof, constant, number or script changed. Places of `main.tex` that differ from version 2, revision 1:

1. *version line (after the author line).*
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}} \date{Version 2.1, 22 December 2026}`
2. *Section 1.4, "Scope", last sentence.*
   - Old: `Nazarov's question about $U(\T)$ in the same passage is not addressed here.`
   - New: `Nazarov's question about $U(\T)$ in the same passage is answered affirmatively in the companion paper \cite{CP2}, by a different method.`
3. *Remark "The space U(T)", first sentence.*
   - Old: `Nazarov's main question in the quoted passage, whether $U(\T)$ is large under the a priori assumption and $\int_\T|\psi_j|\,d\mu\ge\beta$, is not addressed here. Our argument uses that`
   - New: `Nazarov's main question in the quoted passage, whether $U(\T)$ is large under the a priori assumption and $\int_\T|\psi_j|\,d\mu\ge\beta$, has a positive answer: by \cite[Theorem~1]{CP2} there is always a solution $F\in U(\T)$ with $\|F\|_{U(\T)}\le C\beta^{-3}\log\frac2\beta$, where $C$ is an absolute constant. The proof in \cite{CP2} combines Bang's method with Kislyakov's correction theorem and does not use the argument of the present paper. Our argument uses that`
4. *Acknowledgments.* The old sentence is replaced by the sentence prescribed for new versions.
5. *bibliography, new entry after [CP].*
   - Old: `\emph{On two questions of Nazarov about large spaces in the coefficient problem}, preprint, 2026.`
   - New: `\emph{On two questions of Nazarov about large spaces in the coefficient problem}, preprint, 2026. \bibitem[CP2]{CP2} Curated by Paata Ivanisvili, \emph{Large spaces and the coefficient problem for uniformly convergent Fourier series}, preprint, 2026.`

Build: four runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; 22 pages; only `main.tex` and `main.pdf` were copied here.
md5: `main.tex` e237bcb6ebe2514387ea45c25ed4222f, `main.pdf` a640a50b7034aa2d5c5d9638cfd364aa. Version 2, revision 1, the audited text: `main.tex` e86566b1d24d79d03f6ebcb61f5829cc, `main.pdf` 0f1474f1a8e23fddfb81a784bb72ea80.
