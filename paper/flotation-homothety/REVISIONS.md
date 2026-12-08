# Revision 1

This revision responds to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`.
- Paper audit 1 returned PASS WITH FIXES, with required fixes A–E and optional suggestions O1–O2.
- Paper audit 2 returned PASS WITH FIXES, with required fixes 1–3 and one optional suggestion.
- Both audits covered `main.tex` md5 4e5ed65a249a6401f3552b3717a6ce6a and `main.pdf` md5 487fa72627ae46d7a65dc917c5d7dd69.
- Neither audit found a mathematical error.

Every required fix was applied with the auditor's exact replacement text. Two passages had a fix from each audit, and in both
cases the two texts were identical, so one text was used (changes 2 and 6). No other statement, proof or constant changed.

**Line numbers.** Each fix stays within one source line, so the line numbers are the same in the audited and revised `main.tex`
(607 lines in both). A word diff against the audited version shows changes on lines 90, 536, 545 and 547 only.

**Build.**
- Four pdflatex passes were run on a copy of `main.tex` in /tmp, with `SOURCE_DATE_EPOCH=1796751699` (2026-12-08 17:41:39 UTC)
  and `FORCE_SOURCE_DATE=1`, using pdfTeX 1.40.25 (TeX Live 2023).
- The final log has no warnings, no undefined references or citations, and no over- or underfull boxes.
- Two independent builds give the same PDF.
- The paper has 13 pages.
- New md5 values: `main.tex` fc13e059a9ea1c62dd4c1ab99892e919, `main.pdf` 0e79ef47eaa0e0cfceb559ba99c8df5d.
- No auxiliary files were written to this directory.

No git write command was run. Only `main.tex`, `main.pdf`, `STATUS.md` and this file were written.

## Required changes

### 1. §1.2, line 90: what [ANRSY, Theorem 1.1] leaves open (audit 2, Fix 2)
- Old text: "[ANRSY, Theorem 1.1] does not exclude this, because its neighbourhood of the disc is not uniform as D → ½
  (Remark 6.1)."
- New text (audit 2's exact text): "[ANRSY, Theorem 1.1] does not exclude this: it concerns densities in a fixed compact
  subinterval of (0, ½), and its proof does not give a neighbourhood of the disc that is uniform as D → ½ (Remark 6.1)."
- Audit 1's optional O1 targets the same sentence and has the same content: compact subintervals, and the proof does not give
  a uniform neighbourhood. Audit 2's text was used because that fix is required. O1 is therefore covered and was not applied
  separately.

### 2. §6.4, line 536: name of the output file (audit 1, Fix A, and audit 2, Fix 1)
- Old text: "output in `code/test_radon.out`". New text: "output in `code/test_radon_output.txt`".
- The two audits give the same replacement text; audit 2 cites line 535, the heading line just before it. The file was
  renamed by the coordinator and its content is unchanged (md5 261cb2823850c5972aba6899c0dee9c5).

### 3. §6.4, line 536: regularity of the numerical body (audit 1, Fix B)
- Old text: "builds the Radon body of Example 4.5 from the quarter arc with support function h_1(s) = …, s ∈ [0, π/2]. Here
  h_1 − 1 vanishes to fourth order at 0 and π/2 instead of near them, and min 𝗋_1 ≈ 0.0817."
- New text (audit 1's exact text):
  - The script "builds, by the construction of Example 4.5, a Radon body K with constant 1 from the quarter arc with support
    function h_1(s) = …".
  - The sentence on fourth-order vanishing and min 𝗋_1 is kept.
  - Then: "The proof in Example 4.5 applies except at the junctions 0 and π/2 (mod π). There the two expressions for h_K are
    1 + 1.36t⁴ + O(t⁶) and 1 − 0.24t⁴ + O(t⁶) near 0, and 1 + 0.24t⁴ + O(t⁶) and 1 − 1.36t⁴ + O(t⁶) near π/2, with t the
    distance to the junction; the two expressions for 1/ρ are the same functions shifted by π/2. So h_K is of class C³ but not
    C⁴, which suffices for Lemmas 3.3 and 4.2. That K is not an ellipse is seen from the values of k below."
- The writer checked the four expansions with sympy, including the inverse series of φ_1 needed for 1/ρ_1. All four
  agree, and each remainder is O(t⁶) because the expressions are even in t.
- Audit 2's optional text for the same sentence ("so the completed body has a support function of class C³ (not C⁴), which
  suffices for Lemma 4.2") is covered by this fix and was not applied separately.

### 4. §6.5, line 545: proof of the implication after Problem 6.3 (audit 1, Fix E)
- After "… every K ∈ 𝒞 with K^D = λK and D ∈ (½ − ε, ½) is an ellipse." the auditor's exact paragraph was inserted:
  - "Indeed, let m, γ and ε_0 be as in a positive answer. Apply Corollary 1.4 with η < min{r/2, γ/C}, where C = C(m, r, R) is
    the constant below, and let ε be the smaller of ε_0 and the value given by the corollary."
  - "Write the ellipse given by the corollary as E = TB with T symmetric positive definite. Since h_E(θ) = |Te(θ)| and
    r ≤ h_K ≤ R, the eigenvalues of T lie in [r/2, 2R]."
  - "Moreover, h_{T⁻¹K}(θ) − 1 = |T⁻¹e(θ)|(h_K − h_E)(θ_T), where θ_T is the polar angle of T⁻¹e(θ)."
  - "Hence ‖h_{T⁻¹K} − 1‖_{C^m} ≤ C‖h_K − h_E‖_{C^m} < γ, with C depending only on m, r and R, and K is an ellipse."
- The writer checked the argument:
  - ‖h_K − h_E‖ < η < r/2 bounds the eigenvalues;
  - h_{T⁻¹K}(u) = h_K(T⁻¹u) because T is symmetric, and h_{T⁻¹E} = 1, which give the identity by 1-homogeneity;
  - the chain and Leibniz rules give C(m, r, R);
  - Problem 6.3 is then applied with A = T⁻¹.
- The sentence "would show …" is unchanged. It is now followed by its proof.

### 5. §6.5, line 547: the existence of non-C² limits of solutions is not known (audit 1, Fix C)
- Old text: "but these need not have C² support functions. Examples are the affine images of the regular (4n+2)-gons, …"
- New text (audit 1's exact text): "but our arguments do not show that these limits have C² support functions, and many Radon
  bodies do not have them. Examples of the latter are the affine images of the regular (4n+2)-gons, …"
- The rest of the paragraph is unchanged, including the list of open cases and the summary sentence on the hexagon.

### 6. §6.5, line 547: "with m = 2" (audit 1, Fix D, and audit 2, Fix 3)
- Old text: "the last possibility would be excluded by a positive answer to Problem 6.3." New text: "the last possibility would
  be excluded by a positive answer to Problem 6.3 with m = 2."
- The two audits give the same replacement text, so it was applied once.

## Optional suggestions not adopted
- **Audit 1, O2.** This suggests citations for John's theorem, Blaschke's selection theorem, the Arzelà–Ascoli theorem and
  Danskin's theorem. It was not adopted, because this revision changes only what the required fixes specify. These results
  remain uncited, as recorded in STATUS.md (flagged item 16), and audit 2 found this acceptable.

## STATUS.md
- STATUS.md was updated with the new md5 values, the build, the record of both audits, and the revision-1 status line.
- The inconsistencies that audit 2 noted after the file rename were corrected. The code section now names
  `code/test_radon_output.txt` throughout, and the out-of-date `.gitignore` note was removed; the file is now tracked.
