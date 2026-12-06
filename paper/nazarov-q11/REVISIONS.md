# REVISIONS: response to AUDIT_paper_1.md and AUDIT_paper_2.md

**Paper:** "Parseval's identity for functions with disjoint spectra fails: an answer to a question of F. Nazarov" (Curated by Paata Ivanisvili).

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

## I. Third round (reviser, 2026-12-06 18:10 UTC)

**Requests answered:**
- `AUDIT_paper_1.md`, section "Re-review, round 2": required changes Q1–Q3 (V4) and optional O1–O5.
- `targets/nazarov-q11/check_CMP.md`: wording fixes R1, R2 and R4 for the remark (P2.3), and the precisions for Q1 (P2.4). Its verdict in `targets/nazarov-q11/AUDIT.md` (last section) is VALID.

**Versions:**
- Base: `main.tex` md5 `7f56c11ffc3068abb5e929366eb63b4d`, 661 lines (commit `ed07875`). This is the version reviewed in round 2.
- Revised: `main.tex` md5 `bb66b7325418024205364e8899885764`, 681 lines; `main.pdf` md5 `6d630cc4c910174f01239d356ce8482e`.
- `git diff ed07875 -- paper/nazarov-q11/main.tex`: 9 hunks, +23/−3 lines.
- The coordinator's commit `e92e4fa` captured an intermediate `main.tex` (md5 `2f7f8893…`) during this round. It differs from the revised version only by the `\nobreakdash` change in item 9 (line 126). The version to audit is the one with md5 `bb66b732…`.

**Page count:** 14 pages instead of 13. The bibliography now starts on page 13 and ends on page 14.

**Numbering:**
- The only new numbered item is Remark 6.7 (label `rem:CMP`). It is the last item of Section 6, so no other theorem, lemma, remark, equation or section number changes.
- New bibliography keys: CMP, FK, MiP, Ur.
- No statement or proof outside the new remark was changed.

**Git:** no git write command was run. Only `paper/nazarov-q11/main.tex`, `main.pdf`, `REVISIONS.md` and `STATUS.md` were written. Scratch files (the Frank–Klotz arXiv PDF, page renders, logs) are in `/tmp/rev3_nq11/` only.

### Item 1: Q1 (required), Section 1.1, line 126

**Request:** credit the prediction-theory literature at the end of the paragraph containing the Miamee sentence, with the checker's precisions.

**Paragraph break:** the Miamee sentence now starts its own paragraph (line 126). The preceding paragraph (line 124) now ends with "…so that nothing like [BBB, Theorem 1.2] holds there."

**New text** appended at the end of that paragraph (line 126), verbatim:

```latex
In prediction theory the identity $E_A(w)=L^2_A(w)$ of Theorem~\ref{thm:equiv}, which says that every $h\in L^2(w)$ with $\spec h\subset A$ lies in the closed linear span of $\{e_n\}_{n\in A}$, has also been studied for individual sets $A$. For a stationary sequence $X$ with spectral density $w$ it says that $A$ belongs to the family $\Lambda(X)$ introduced by Urbanik~\cite{Ur}, and Frank and Klotz~\cite[Section~3]{FK} call a set $\Z$-exact if the corresponding identity holds for all (also matrix-valued) weights $W$ with $W$ and $W^{-1}$ integrable. Urbanik~\cite[Propositions~2.4--2.7]{Ur} (see also \cite[Lemma~3.8, Theorem~3.9, Corollary~3.10 and Theorem~3.11]{FK}) proved the identity for every admissible $w$ when $A$ is a half-line or a finite or cofinite set, and showed that it is preserved under finite modifications of $A$; the half-line case had been obtained earlier by Miamee and Pourahmadi~\cite[Lemma~3.6]{MiP}, as Frank and Klotz note. By Theorem~\ref{thm:equiv}, this gives $\Pa(A)$ for every finite union of intervals. Frank and Klotz wrote that whether this equality holds ``seems to be a difficult problem, in general''. By Theorem~\ref{thm:weights}(a), it fails for $A=\As$ and $w=w_1$, the weight of Theorem~\ref{thm:C}; this also disproves the case $p=2$ of a duality theorem of Cheng, Miamee and Pourahmadi \cite[Theorem~1]{CMP} (Remark~\ref{rem:CMP}).
```

**Differences from the auditor's text:**
- Checker's precisions (P2.4):
  - "call a set exact" became "call a set $\Z$-exact".
  - "all (also matrix-valued) weights" became "all (also matrix-valued) weights $W$ with $W$ and $W^{-1}$ integrable".
  - A clause credits [MiP, Lemma 3.6] for the half-line case, as Frank and Klotz state. This also covers the auditor's O4.
- Kept unchanged: the statements about [Ur, Propositions 2.4–2.7] and [FK, Lemma 3.8, Theorem 3.9, Corollary 3.10 and Theorem 3.11], the consequence for finite unions of intervals via Theorem 6.3, the quotation, and the pointer to the new remark.
- Editorial changes:
  - A relative clause explains the identity $E_A(w)=L^2_A(w)$, because $E_A(w)$ and $L^2_A(w)$ are defined only in Section 6.
  - "Λ" became "Λ(X)", Urbanik's notation.
  - "$w=w_1$, the weight of Theorem C" is used, because the name $w_1$ is introduced only in Section 6.
  - "whether equality holds" became "whether this equality holds".
  - "Theorem 6.4(a) shows that it fails …; it also disproves …" became "By Theorem 6.4(a), it fails …; this also disproves …".
- Macros and labels: the paper's own (`\As`, `\Pa`, `\Z`, `thm:equiv` = Theorem 6.3, `thm:weights` = Theorem 6.4, `thm:C`, `rem:CMP`).

**Source check (Frank–Klotz):** I re-read arXiv:math/0106056v1 and confirmed the following.
- Section 2 defines W̃_q(G*) as the integrable functions with values in the positive Hermitian q×q matrices whose inverse is integrable.
- Section 3 contains:
  - the definition "S ⊆ G is G-exact if for any q ∈ ℕ and any W ∈ W̃_q(G*) the set identity M̃(G∖S) = M(S)^d holds", which is "ℤ-exact" for G = ℤ;
  - Lemma 3.8, Theorem 3.9 and Corollary 3.10;
  - "A univariate version of the assertion stated thereafter was given in [MiP, Lemma 3.6]", immediately before Theorem 3.11 ("The set ℕ is ℤ-exact", with ℕ = {1, 2, …});
  - the quotation, verbatim.
- For q = 1, M(S)^d = L²_{ℤ∖S}(1/w) and M̃(ℤ∖S) = E_{ℤ∖S}(1/w). Through g ↦ g/w their identity is therefore equivalent to E_S(w) = L²_S(w), so "the corresponding identity" is accurate.
- Urbanik's Propositions 2.4–2.7 were checked against the full text by the checker (check_CMP.md, P2.4). I did not re-read them.

### Item 2: Q2 (required), new Remark 6.7, lines 455–457

**Request:** a new remark after Remark 6.6, labelled `rem:CMP`. It should contain the auditor's text with the checker's insertions R1 and R2, optionally R4, and keep the final sentence about the unproved equality in [CMP].

**Inserted text** (verbatim; line 456 is the body):

```latex
\begin{remark}[a duality identity of prediction theory]\label{rem:CMP}
Let $w$ be an admissible weight. For $S\subset\Z\setminus\{0\}$ put $S^c=(\Z\setminus\{0\})\setminus S$ and $\sigma(w,S)=\dist_{L^2(w)}(1,E_S(w))$, the quantity $\sigma_2(w,S)$ of \cite{CMP}, and let $P_X$ denote the orthogonal projection onto a closed subspace $X$ of $L^2(w)$. For $p=2$, \cite[Theorem~1]{CMP} asserts that $\sigma(w,S)\,\sigma(1/w,S^c)=1$ for every admissible $w$ and every such $S$, provided that one of the two factors is positive. This is false. Let $A=S\cup\{0\}$ and $\mathcal N=L^2_A(w)\ominus E_A(w)$. The functional $h\mapsto\hat h(0)=\langle h,1/w\rangle_w$ vanishes on $E_S(w)$, and $E_A(w)=E_S(w)+\C$, so every $h\in E_A(w)$ is $\hat h(0)+u$ with $u\in E_S(w)$; hence $\sigma(w,S)=\|P_{E_A(w)}(1/w)\|_{L^2(w)}^{-1}\ge\|1/w\|_{L^1}^{-1/2}$. The map $g\mapsto g/w$ is unitary from $L^2(1/w)$ onto $L^2(w)$, sends $1$ to $1/w$, and sends $E_{S^c}(1/w)$ onto the closed span of $\{e_n/w\}_{n\notin A}$, whose orthogonal complement is $L^2_A(w)$; hence $\sigma(1/w,S^c)=\|P_{L^2_A(w)}(1/w)\|_{L^2(w)}\ge\|w\|_{L^1}^{-1/2}$, because $1\in L^2_A(w)$ and $\langle 1/w,1\rangle_w=1$. Thus both factors are positive, and the proviso is automatic for $p=2$. Since $L^2_A(w)=E_A(w)\oplus\mathcal N$, we get $\sigma(w,S)\,\sigma(1/w,S^c)\ge1$, with equality if and only if $\hat h(0)=0$ for every $h\in\mathcal N$. Now let $0\neq h\in L^2_{\As}(w_1)\ominus E_{\As}(w_1)$ (Theorem~\ref{thm:weights}(a)) and choose $k$ with $\hat h(k)\neq0$ (possible since $0\neq h\in L^1$ by Lemma~\ref{lem:exact}; note $k\in\As$, so $0\in\As-k$). Multiplication by $e_{-k}$ is unitary on $L^2(w_1)$ and shifts spectra by $-k$, so $e_{-k}h\in L^2_{\As-k}(w_1)\ominus E_{\As-k}(w_1)$; its coefficient at $0$ is $\hat h(k)\neq0$, so the identity fails for $w=w_1$ and $S=(\As-k)\setminus\{0\}$. The same argument shows that the identity holds for a given admissible $w$ and all $S$ if and only if $\{e_n\}$ is hereditarily complete in $L^2(w)$; by Theorem~\ref{thm:equiv}, the case $p=2$ of \cite[Theorem~1]{CMP} is therefore equivalent to a positive answer to Nazarov's question. The proof in \cite{CMP} rests on the equality $L^2_{S^c}(1/w)=E_{S^c}(1/w)$, which, as Frank and Klotz \cite[Section~3]{FK} pointed out, is used there without proof.
\end{remark}
```

**Differences from the auditor's text:**
- The checker's fixes:
  - R2: after "$E_A(w)=E_S(w)+\C$" the text continues ", so every $h\in E_A(w)$ is $\hat h(0)+u$ with $u\in E_S(w)$".
  - R1: after "choose $k$ with $\hat h(k)\neq0$" comes "(possible since $0\neq h\in L^1$ by Lemma 6.2; note $k\in\As$, so $0\in\As-k$)".
  - R4 (optional, applied): the two projection formulas end with the lower bounds $\ge\|1/w\|_{L^1}^{-1/2}$ and $\ge\|w\|_{L^1}^{-1/2}$, the latter "because $1\in L^2_A(w)$ and $\langle 1/w,1\rangle_w=1$". They are followed by "Thus both factors are positive, and the proviso is automatic for $p=2$." This replaces the auditor's "$>0$" after the first formula.
- Editorial changes:
  - The remark opens with "Let $w$ be an admissible weight."
  - It notes that $\sigma(w,S)$ is the quantity $\sigma_2(w,S)$ of [CMP].
  - It defines the notation $P_X$ for orthogonal projections, which the paper did not have.
  - The defect space is called $\mathcal N$ instead of $N$, because $N$ denotes a period throughout the paper.
  - "Therefore" became "Since $L^2_A(w)=E_A(w)\oplus\mathcal N$, we get".
  - The shift step states why it works: "Multiplication by $e_{-k}$ is unitary on $L^2(w_1)$ and shifts spectra by $-k$".
  - The last sentence keeps its content and is reworded to avoid "uses … used": "The proof in [CMP] rests on the equality …, which, as Frank and Klotz [FK, Section 3] pointed out, is used there without proof."
- Not applied: the checker's optional R3 (k = 0 already works, with a numerical value). The checker itself calls the existential proof complete and preferable.

**Mathematics:** the argument is the auditor's V3(c), which is also the checker's independent Lemma 1 and Theorem 2; the lower bounds are the checker's Lemma 1(d). I rechecked each step:
- ‖P_{E_A}(1/w)‖ ≤ ‖1/w‖_{L²(w)} = ‖1/w‖_{L¹}^{1/2}.
- ‖P_{L²_A}(1/w)‖ ≥ |⟨1/w, 1⟩_w| / ‖1‖_{L²(w)} = ‖w‖_{L¹}^{−1/2}, because 1 ∈ L²_A(w) as 0 ∈ A.
- The product of the two factors equals (1 + ‖P_𝒩(1/w)‖² / ‖P_{E_A}(1/w)‖²)^{1/2}.
- Multiplication by e_{−k} maps E_B onto E_{B−k} and L²_B onto L²_{B−k}.

### Item 3: Q3 (required), bibliography

| Key | Lines | Position |
|---|---|---|
| [CMP] | 632–633 | between [BBB2] and [Du] |
| [FK] | 638–639 | between [Du] and [HMW] |
| [MiP] | 661–662 | between [Mi] and [Naz] |
| [Ur] | 676–677 | after [Se] |

- The entries use exactly the requested data. "Szegő" is typeset as `Szeg\H{o}`. The widest label is still [HMW], so the `thebibliography` argument is unchanged.
- I verified the data against Crossref (queried 2026-12-06):
  - CMP, DOI 10.1090/S0002-9939-98-04275-0: Proc. Amer. Math. Soc. 126, issue 8, 2333–2340, August 1998.
  - FK, DOI 10.1002/1522-2616(200210)244:1<64::AID-MANA64>3.0.CO;2-P: Math. Nachr. 244, issue 1, 64–77, October 2002. Crossref has no title for it; the title was taken from arXiv:math/0106056.
  - Ur, DOI 10.4064/cm-86-2-153-162: Colloq. Math. 86, issue 2, 153–162, 2000.
  - MiP, DOI 10.1112/jlms/s2-38.1.133: J. London Math. Soc. (2) 38, issue 1, 133–145, August 1988. The Crossref title is "Best Approximations in L^p(dμ) and Prediction Problems of Szegö, Kolmogorov, Yaglom, and Nakazi".

### Item 4: O1 (optional, applied), line 126

"the exponentials form an M-basis exactly when" became "the exponentials form an M-basis (a complete and minimal system whose biorthogonal system is complete) exactly when". It says "complete and minimal" rather than "exact" because "exact" is defined only in Section 6.

### Item 5: O2 (optional, applied), line 126

"(that is, are hereditarily complete; see Section 6)" became "(for $p=2$: hereditarily complete; see Section 6)".

### Item 6: O3 (optional, applied), line 476

A new unnumbered paragraph follows the proof of Lemma 7.1:

> Through Theorem 6.3, parts (i) and (iv) correspond to [FK, Lemma 3.8 and Theorem 3.9], and the case of finite unions of intervals (Corollary 7.4(a) below) also follows from [Ur, Propositions 2.4–2.7]; see Section 1.1.

Every set in Corollary 7.4(a), including its "more generally" clause, is finite, cofinite, or a finite modification of a half-line, so Urbanik's propositions cover all of it.

### Item 7: O5 (optional, applied), line 122

"We have not found Nazarov's question, its answer, …" became "We have not found Nazarov's question in this form, its answer, …". O4 is covered by items 1 and 3.

### Item 8: novelty statements

**Section 1.1, first paragraph (line 122).** It now reads, after the first sentence:

> …; equivalent forms of the question in prediction theory are discussed below. As far as we can tell, the following results are new: the negative answer to the question and the counterexamples of Sections 3–5; the case 1/p+1/q>1 of Theorem B; the 'if' direction of Theorem C; the weights of Theorem 6.4; and Theorem D apart from the case of finite unions of intervals. A new consequence is that the case p=2 of a duality theorem of Cheng, Miamee and Pourahmadi [CMP, Theorem 1] is false (Remark 6.7). Two parts of our results are not new: the 'only if' direction of Theorem C is essentially contained in recent work of Pai, Rocha and Yu [PRY], as explained at the end of this subsection, and the case of finite unions of intervals in Theorem D follows from work of Urbanik [Ur] together with Theorem 6.3. The constructions are short, however, and we cannot rule out that some of them are known in some form.

- This replaces "…and as far as we can tell the main results of this note are new, with one exception: [the PRY direction]…".
- "Theorem B(ii)" from the request is written as "the case 1/p+1/q>1 of Theorem B". Theorem B is not split into numbered parts in the introduction; this case is Theorem 4.3(ii).

**Abstract (line 57).**
- New sentence after "…but not hereditarily complete.": "These weights also disprove the case $p=2$ of a duality theorem of Cheng, Miamee and Pourahmadi in prediction theory."
- "for instance when $A$ is a finite union of intervals" became "for instance when $A$ is a finite union of intervals (this case also follows from work of Urbanik)". This parallels the abstract's existing credit to Pai, Rocha and Yu.
- The abstract source has 1614 characters, up from 1450.

### Item 9: typography, line 126

The three occurrences of "M-basis" in that paragraph are written `M\nobreakdash-basis`, because the first build broke the line after "M-" on page 3. There is no change in wording.

### Checks after revision

- **Build:** `latexmk -pdf -interaction=nonstopmode` exits with 0. `main.log` has no errors or warnings, no undefined or multiply defined references or citations, and no overfull or underfull boxes.
- **PDF:** 14 pages. Title correct, Author "Paata Ivanisvili", Creator, Producer, Subject and Keywords empty.
- **Rendered text:** I read every changed passage in the pdftotext output: the abstract, all of Section 1.1, Remark 6.7, the paragraph after Lemma 7.1, and the bibliography.
  - There is no "??".
  - The new references resolve: Remark 6.7 (three times), [CMP, Theorem 1] (four times), [FK, Section 3] (twice), [MiP, Lemma 3.6], [Ur, Propositions 2.4–2.7] (twice), [FK, Lemma 3.8 and Theorem 3.9], and Corollary 7.4(a).
  - Page renders of pages 1, 3, 10, 11 and 14 were checked.
- **Cleanup:** `latexmk -c` was run. The directory contains only `main.tex`, `main.pdf`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `REVISIONS.md` and `STATUS.md`.
- **Writing rules:** a case-insensitive scan of `main.tex` and of the PDF text for company and product names finds only the prescribed acknowledgment, "This work was done with Grok Bot and Cursor agents." (now line 622, unchanged). The only author is `\author{Paata Ivanisvili}`.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Round 4 (audit 2, round 3: PASS WITH MINOR REVISIONS; audit 1, round 3: PASS)
- R1 applied verbatim: Remark 6.7 now credits Urbanik [Ur, Theorems 3.2 and 3.1] for the inequality and for equality under E_S(w) = L²_S(w), and says the example shows this hypothesis cannot be dropped.
- R2 applied verbatim: the [FK] entry now gives the issue number and arXiv:math/0106056, and states that section and result numbers refer to the arXiv version.
- Optional O1 (Cheng 1992, Theorem 4.1, refuted by the same example), O2 and O3 are not added in this round; O1 is recorded in STATUS.md as an auditor observation that has not been independently checked.
- Recompiled: 14 pages, clean log.
