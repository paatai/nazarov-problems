# REVISIONS: response to AUDIT_paper_1.md and AUDIT_paper_2.md

**Paper:** "Parseval's identity for functions with disjoint spectra fails: an answer to a question of F. Nazarov" (Paata Ivanisvili).

**Audits answered:** `AUDIT_paper_1.md` and `AUDIT_paper_2.md`. Both returned PASS WITH MINOR REVISIONS, and neither found a mathematical error.

**Revised files:**
- `main.tex`: md5 `bc6086a8a17f31ef94df11dd770f006b`, 656 lines.
- `main.pdf`: md5 `ed2d05614e8425373ee8091ca2565c51`.
- `REVISIONS.md`: this file, new.

**Page count:** 13 pages instead of 12. The added text pushed the bibliography onto its own last page.

**Numbering:** no theorem, lemma, remark, equation or section number changed. The new paragraph after Example 4.2 is unnumbered. The only new label is `sec:lit` for Section 1.1.

**Git:** no git write command was run, and nothing outside `paper/nazarov-q11/` was written. Third-party PDFs and scratch files are in `/tmp/q11paper/` only.

## A. Required changes from audit 1

- **M1 (Remark 3.2).**
  - Old: "In any counterexample to (1.1) both spectra are infinite … Note also that f, g ∉ L² in Theorem 3.1, in accordance with Theorem 4.3."
  - New: "In any pair satisfying (1.1) with ∫ f ḡ dm ≠ 0, both spectra are infinite … By Theorem 4.3(i), f and g cannot both lie in L² in such a pair; for the pair of Theorem 3.1, neither of them does."
  - This also covers audit 2, item 4, third bullet. The general fact (they cannot both be in L²) is now separated from the fact about this particular pair (neither is in L²).
- **M2 (Theorem 4.1).** The coefficient index in part (a) and in the proof of (a) is renamed from j to l:
  - f̂(Nl) = binom(−α, l) and f̂(s − N(l+1)) = λ̄ binom(−α, l) for l ≥ 0;
  - "coefficients binom(−α, l) at s − N − Nl, l ≥ 0".

  The letter j is now used only for the translates t_j and ω^{−sj}. The letter k remains N − 1 − s.
- **M3 (cross-reference).** Added "Theorem A is Theorem 3.1(a)–(c)." directly after the proof of Theorem 3.1. Theorems B, C and D already had such sentences.

## B. Required changes from audit 2

- **Item 1: credit for [PRY, Theorem 3.7]; one direction of Theorem C.**
  - **Identification.** [PRY] is R. Pai, I. Rocha and P.-T. Yu, *Woven weighted exponentials*, arXiv:2608.14393v1. It was submitted on 14 Aug 2026 and is the only version posted (arXiv API, queried 2026-12-06).
  - **Verification.** I checked the statement of Theorem 3.7 against a rendered image of page 8 of the arXiv PDF, because text extraction drops overlines. For f, g ∈ L²[0,1], W(f, g) is wovenly complete if and only if f and g are nonzero a.e. and there are no nonzero p ∈ L² and J ⊆ ℤ with pf in the L¹-closed span of {e_n}_{n∈J} and pg in that of {e_n}_{n∉J}. There are no conjugations; the bar is closure. By their Lemma 3.6, membership in the L¹-closed span is the same as the spectral condition spec(pf) ⊂ J.
  - **Why it gives one direction.** Admissible weights satisfy w^{±1/2} ∈ L². With φ = w^{1/2} and ψ = w^{−1/2}, f = pφ and g = pψ satisfy (1.1) and fḡ = |p|². So the failure of hereditary completeness for some admissible w yields a pair with ∫ f ḡ dm = ‖p‖² > 0. This is the "only if" direction of Theorem C: a positive answer to Nazarov's question implies hereditary completeness for every admissible w. It is also the first half of the proof of Theorem 6.3.
  - **Changes in the paper:**
    - After Theorem C (introduction), a new sentence: "The 'only if' direction of Theorem C can also be derived from a characterization of woven completeness due to Pai, Rocha and Yu [PRY, Theorem 3.7]; see Section 1.1 and Remark 6.6."
    - Section 1.1, first paragraph. The novelty statement "as far as we can tell the results of this note are new." now reads: "… are new, with one exception: the 'only if' direction of Theorem C is essentially contained in recent work of Pai, Rocha and Yu [PRY], as explained at the end of this subsection."
    - Section 1.1, last paragraph. The old two-line mention of [PRY] is replaced. The new text describes their woven systems and Theorem 3.7, and explains how the unitary map turns Theorem 3.7 into the "only if" direction of Theorem C. It says that this direction "is not new", and lists what does not appear in [PRY]:
      - Nazarov's question;
      - the converse direction, i.e. the weight w = (1+|g|)/(1+|f|) in the proof of Theorem 6.3;
      - the weights of Theorem 6.4.

      It also states that Theorem 6.4(a) is "contrary to [PRY, Remark 3.8]" and points to the discussion of [PRY, Remark 3.18(c)].
    - Remark 6.6, second paragraph. This is new and gives the same derivation in detail; see item 3.
- **Item 2: [PRY, Remark 3.18(c)] near Theorem 4.1.**
  - **Verification.** I checked the remark on page 13 of the arXiv PDF. It says that there is no f with σ(f) and −σ(1/f) = σ(1/f̄) disjoint, provided that f has absolutely summable Fourier coefficients and never vanishes.
  - **New unnumbered paragraph after Example 4.2.** In Theorem 4.1, g = 1/f̄, so f and 1/f̄ have disjoint spectra. PRY observe that this cannot happen for nonvanishing f with absolutely summable Fourier series. That observation is a special case of Theorem 4.3(i): if f ∈ L^p and 1/f ∈ L^{p′}, then ∫ f · conj(1/f̄) dm = 1. In Theorem 4.1, f ∈ L^p and 1/f ∈ L^q for p < 1/α and q < 1/(1−α), which corresponds to 1/p + 1/q > 1.
- **Item 3: Remark 6.6, explicit about [PRY, Remark 3.8].** This is also audit 1, O4. The remark is rewritten in three paragraphs:
  1. The unitary map h ↦ w^{1/2}h. Combined with Lemma 6.1, it shows that hereditary completeness of {e_n} in L²(w) is the same as woven completeness of the woven system generated by w^{1/2} and w^{−1/2}. PRY work on [0,1] instead of 𝕋.
  2. [PRY, Theorem 3.7] in the present notation, the pair f = pφ, g = pψ with ∫ f ḡ dm = ‖p‖² > 0, and its relation to the first half of the proof of Theorem 6.3 (p = w^{1/2}h).
  3. Theorem 6.4(a) shows that the L^∞ hypothesis in [PRY, Proposition 3.4] cannot be relaxed to L². The old "compare [PRY, Remark 3.8]" becomes "In particular, Theorem 6.4(a) contradicts [PRY, Remark 3.8], which asserts …", followed by the explicit witness: p = w₁^{1/2}h ∈ L² ∖ {0}, where pψ = h has spectrum in A⋆ and pφ = w₁h has spectrum in ℤ ∖ A⋆.
- **Item 4: notation and wording.**
  - Remark 3.5 used w = r²e^{2it} and F(w), while w denotes weights in Section 6. It now uses ζ_r = r²e^{2it} and Φ_r = (1+ζ_r)^{−1/2} = Σ c_k ζ_r^k, consistent with ζ = e^{2it} and Φ in Theorem 3.1. The formulas for f_r, g_r, u_r and v_r, and the identity |re^{−it} + r³e^{it}| = r|1+ζ_r|, are rewritten accordingly. The mathematics is unchanged.
  - In the proof of Corollary 7.9(c), the third residue class was called t, the variable on 𝕋. It is now ℓ, including in "({r, ℓ}, {s}) or ({r}, {s, ℓ})".
  - The Remark 3.2 wording ("in accordance with") is fixed as in M1.

## C. Optional improvements applied

- **O1 (audit 1): arXiv versions.**
  - [PRY]: "preprint, arXiv:2608.14393v1 (2026)".
  - [Se]: "preprint, 2025, revised 2026, arXiv:2503.18131v4". The current v4 was posted on 29 Sep 2026; v1 was posted on 23 Mar 2025 (arXiv API, queried 2026-12-06).

  The internal numbers cited (PRY Theorem 3.7, Proposition 3.4, Remark 3.8, Remark 3.18(c); Semenov Question 1) refer to these versions.
- **O2 (audit 1): Kolmogorov attribution and strong M-basis.**
  - After Lemma 6.2: "For w ∈ L¹, the equivalence of the minimality of {e_n} in L²(w) with 1/w ∈ L¹ is Kolmogorov's minimality criterion for stationary sequences [Ko]; we include the short proof."
  - Section 6, first paragraph: "In Banach-space terminology, a hereditarily complete exact system is a strong Markushevich basis (strong M-basis); see, e.g., [LL]."
  - "strong Markushevich basis" was added to the keywords.
- **O3 (audit 1): Theorem 5.1.** The statement now reads F, G ∈ L^p(ℝ) for every 1 ≤ p < 2, instead of only L¹(ℝ). The proof applies the periodization bound to |f|^p and φ^p, giving ∫|F|^p dx ≤ 2π S(φ^p) ‖f‖_p^p, with S(φ^p) < ∞ for p ≥ 1.
- **O4 (audit 1).** Merged into audit 2, item 3.
- **O5 (audit 1): residual risk.** This sentence was added at the end of the [Kaz]/[Ni] sentences in Section 1.1: "Since the passage between Nazarov's question and hereditary completeness (Theorem 6.3) is elementary, an earlier example of an admissible weight for which {e_n} is not hereditarily complete would already answer the question, so this residual risk concerns the answer itself and not only Section 6."

## D. Further editorial changes

- **Remark 5.2.** It used the same informal phrase that M1 objected to: "In any counterexample on ℝ both spectra are unbounded". It now reads: "If F, G ∈ L¹(ℝ) have disjoint spectra, F Ḡ ∈ L¹(ℝ), and ∫_ℝ F Ḡ dx ≠ 0, then both spectra are unbounded." The proof is unchanged.
- **Section 1.1** now has the label `sec:lit` for the new cross-reference after Theorem C.

## E. New references and how they were verified

- **[Ko]** A. N. Kolmogorov, *Stationary sequences in Hilbert's space*, Bull. Moskov. Gos. Univ. Mat. **2** (1941), no. 6, 1–40 (Russian). Verified against zbMATH Zbl 0063.03291: title, journal, volume 2, no. 6, pp. 1–40, 1941. The minimality criterion (a stationary sequence with spectral density w is minimal if and only if 1/w ∈ L¹) is the classical result of this paper, as audit 1 also notes.
- **[LL]** M. S. Lambrou and W. E. Longstaff, *Some counterexamples concerning strong M-bases of Banach spaces*, J. Approx. Theory **79** (1994), no. 2, 243–259. Verified against Crossref, DOI 10.1006/jath.1994.1127: authors, title, journal, volume 79, issue 2, pp. 243–259, November 1994. It is cited only for the term "strong M-basis".

All other bibliography entries are unchanged and were verified in the original submission and by both audits.

## F. Effect of the PRY credit on what can be called new

- **No longer new.** The "only if" direction of Theorem C follows from [PRY, Theorem 3.7] via the unitary map of Remark 6.6. That direction says: if {e_n} fails to be hereditarily complete in some admissible L²(w), then Nazarov's identity fails. Section 1.1 now says so explicitly.
  - PRY do not give such a weight; their Remark 3.8 asserts the opposite in the relevant generality. So PRY's work does not answer Nazarov's question.
  - An example of such a weight, combined with their Theorem 3.7, would have answered it. Hence the residual-risk sentence (O5).
- **Still new, as far as we can tell:**
  - the answer to Nazarov's question and the explicit pairs (Theorem A, Corollary 3.3, Proposition 3.4, Theorem 4.1);
  - the sharp Lebesgue-scale threshold (Theorem B);
  - the real-line version (Theorem 5.1);
  - the converse direction of Theorem C (the weight w = (1+|g|)/(1+|f|));
  - the explicit weights of Theorem 6.4, which also refute [PRY, Remark 3.8];
  - the results on eventually periodic spectra (Section 7, Theorem D).
- **[PRY, Remark 3.18(c)]** is a special case of the standard Theorem 4.3(i), which is not claimed as new. It does not affect any novelty claim.

## G. Checks after revision

- `latexmk -pdf` exits with 0, and `main.log` is clean:
  - no errors or warnings;
  - no undefined or multiply defined references or citations;
  - no overfull or underfull boxes.

  One underfull line in the [Se] entry, caused by the unbreakable arXiv identifier, was removed by reordering the entry.
- 13 pages. PDF metadata: Title correct, Author "Paata Ivanisvili", Creator and Producer empty.
- `latexmk -c` was run. The directory contains only `main.tex`, `main.pdf`, the two audit reports and this file.
- Every changed passage was proofread in the typeset PDF. The pdftotext output was used for wording, and page renders were checked for the last pages.
- A case-insensitive scan of `main.tex` and of the PDF text for company and product names finds only the prescribed final line of the acknowledgments, which is unchanged.

## H. Second round (coordinator, 2026-12-06 09:07 PT), after both re-reviews
- Audit 2 re-review R1 (required): Miamee sentence added at the end of the second paragraph of §1.1 (exact wording of the request), and
  bibliography entry [Mi] A. G. Miamee, Period. Math. Hungar. 26 (1993), no. 2, 115–124.
- Audit 2 re-review R2 = audit 1 re-review S2 (optional): Remark 6.6, "Up to interchanging f and g, this is the first half of the proof of
  Theorem 6.3, where f = h = w^{−1/2}p and g = hw = w^{1/2}p with p = w^{1/2}h."
- Audit 1 re-review S1 (optional): abstract credits Pai, Rocha and Yu for one direction of the equivalence.
- Audit 1 re-review S3 (optional): §1.1 adds "see also [BBB2, Section 1.6]. None of these constructions is a system of integer exponentials in
  a weighted space", with [BBB2] A. Baranov, Yu. Belov, A. Borichev, Spectral synthesis in de Branges spaces, GAFA 25 (2015), no. 2, 417–452.
- Audit 1 re-review S4 (optional): "the main results of this note are new".
- Recompiled: 13 pages, no undefined references, no warnings.
