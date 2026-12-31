Curated by Paata Ivanisvili

# Revisions — paper/riesz-max-principle

## Revision 1 (2026-12-08, about 02:25 UTC), after paper audits 1 and 2 (both PASS WITH FIXES)
- Before: `main.tex` md5 2e8b4739a99a7aaa50421ce0750112ed, `main.pdf` md5 dd28b36a0971e0d237389baede185a2f. A copy of that source
  is kept at /tmp/main_rev0.tex.
- After: `main.tex` md5 807c0c3001c0b8861150e3a6298f39e8, `main.pdf` md5 50c9254de1c53559aa8ea8d6282094e8 (16 pp.).
- Every required fix of both audits is applied. The auditors' exact texts are used. Where both audits address the same passage,
  their texts are merged into one.

| Audit and item | Location | New text (in brief) |
|---|---|---|
| Audit 1 M1 + audit 2 M1 (merged) | §8.2, paragraph after the proof of Prop. 8.2 | The text is auditor 1's two-input version, with auditor 2's λ-range, translation step and closing sentence. It reads: "Conversely, a positive answer to Problem 3 would imply MP(3,1) under two further inputs." The first input is the compactness step behind (C_1) in the form in which [EN18, proof of Theorem 2.3] proves it for 0<s<1: if (μ_n) is a counterexample sequence (7.2) with s = 1 and μ_n(B(x_n,r_n)) ≥ ½r_n, then every weak limit of ν_n = r_n^{−1}μ_n(x_n+r_n·) is 1-reflectionless. "This is stronger than (C_1) as stated, which only asserts that some nonzero reflectionless measure exists." The second input is that every 1-reflectionless measure in ℝ³ with linear growth is a multiple of H¹ on a line. "Then each such limit is λH¹\|_L with ¼ ≤ λ ≤ ½ and L ∩ B̄(0,1) ≠ ∅, and after a translation the measures ν_n violate Problem 3 for large n. This is a sketch, not a proof, and we have verified neither input." |
| Audit 2 M2 (= audit 1 O3) | Proof of Thm 3.8, second paragraph | "… and (a,b) ≠ 0 because e·R^sμ(x) = \|R^sμ(x)\| > 0, so \|a+bv/t\| > 0 for almost every v." The preceding sentence now reads "At a point x ∉ L with R^sμ(x) ≠ 0", so that the direction e is defined and the new clause applies. |
| Audit 1 S1 + audit 2 S1 (merged; audit 2's text, which contains audit 1's) | Abstract, item (1) | "(1) For measures with continuous density on an m-plane in ℝ^d, where 2 ≤ m < d, and m−1 ≤ s < m, the best constant is …" |
| Audit 1 S2 + audit 2 S2 (merged) | Abstract, last sentence | "We formulate two missing lemmas. Together with a compactness step that we have not verified for s ≥ 1 and, for s = 1, the flatness of 1-reflectionless measures in ℝ³, which we do not know, positive answers to them would settle the case d = 3." |
| Audit 1 S3 | §1.4, first paragraph | Auditor's text: "Section 8 states two missing lemmas: for non-integer s, the non-existence of nonzero reflectionless measures with growth, and for s = 1 a stability statement for lines. Either would give MP(3,s) only together with a compactness step that we have not verified for s ≥ 1, and for s = 1 also with the flatness of 1-reflectionless measures in ℝ³, which we do not know." |
| Audit 1 M2 + audit 2 P2 (merged; audit 1's text) | Paragraph after the proof of Thm D | "Steps 1 and 2 do not use the sign of f; Steps 3 and 4 use f ≥ 0." |
| Audit 2 P1 | Theorem D, last sentence | "For a fixed continuous angular profile f, the ratio of a thin spherical shell with angular profile f and a continuous radial profile tends to the ratio of μ as the thickness tends to 0; in particular it is less than 19.2 once the thickness is small enough, depending on f." |
| Audit 2 C1 | §1.1, quotation of [EN18, Conjecture 1.1] | The display tag is now "(1.1)", as printed in the source. After the quotation: "We refer to this inequality as (f2)." |
| Audit 2 C2 | §1.1, quotation of [Tol26, §4] | "… by the same techniques as in [NToV14] is the absence …" (auditor's text), followed by the explicit note "(In this quotation the label [NToV14] replaces the label [90] printed in [Tol26].)" Item 90 of the bibliography of the arXiv source of [Tol26] is the Acta Math. 213 (2014) paper, i.e. [NToV14]. |
| Audit 1 C1 | Bibliography, [Jay17] | "in: Real Analysis, Harmonic Analysis, and Applications, Oberwolfach Rep. …" |
| Audit 1 P1 | Appendix A.2–A.6; `code/check_constants.py` §4 | The 13 values are now truncated, as given by the auditor. A.2: 3.2051, 5.8476, 6.1960 (maximum of the in-plane field); 7.0495, 9.2940, 9.6393 (maximum of the normal field); 1.3533, 1.4909 (Q); the other entries are unchanged. A.4: 1.546 and 2.303 (disc), 1.8357 (cap, 96 panels). A.5: 1.035. A.6: 1.050. A.3: "(rounded to six decimals)" follows the list of ratios. The script now prints the A.2 values rounded down, with 7 decimals in brackets; its output reproduces the new table. `code/check_constants.txt` was regenerated, and all other lines are unchanged. |

- Not applied (optional suggestions): audit 1 O1, O2, O4, O5, O6, O8; audit 2 O1, O2, O3. Audit 1 O3 is covered by audit 2 M2. Audit 1
  O7 (md5 values in `STATUS.md`, regenerated script output) is done.
- Build: three pdflatex passes; no warnings, no undefined references, no over- or underfull boxes; 16 pp.; auxiliary files
  removed.
- Unchanged: the author line, the PDF metadata (Author "Curated by Paata Ivanisvili", empty Creator and Producer) and the
  acknowledgment.

## Version 1.1 (00:27 PT, 22 December 2026): one passage on the state of two related questions

Reason: the David–Semmes problem N046 is solved in the literature; N045 is solved in part; see `catalog/recheck/paper_credit_updates_C.md`.

1. Section 1.1, end of the paragraph on the motivation. Inserted: `Since version~1 of this paper, progress on both extensions has been made without a maximum principle. For AD-regular measures and all integers $1<n<d-1$ the David--Semmes question is answered positively in an unrefereed preprint \cite[Theorem~1.3]{UR26}. The extension to noninteger $s$ to which the first quotation refers is proved in part in \cite{N045}. Neither result settles the maximum principle.`
2. Acknowledgment.
   - Old: the earlier acknowledgment line
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
3. Reference [N045]. Inserted: `\bibitem[N045]{N045} Curated by Paata Ivanisvili, \emph{Unboundedness of the $s$-Riesz transform of $s$-dimensional measures for non-integer $s\in(1,d-1)$}, problem sheet N045 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
4. Reference [UR26]. Inserted: `\bibitem[UR26]{UR26} \emph{Riesz transforms and uniform rectifiability in higher codimension}, preprint dated 24 September 2026, released 6 October 2026, \href{https://doi.org/10.83295/x64v-efgw}{doi:10.83295/x64v-efgw} (unrefereed; no human author is named; automated assistance disclosed by the authors).`
5. Version line "Version 1.1, 22 December 2026" on the first page.

md5: `main.tex` d45f5bf1b5b4b7c8e22a0d8bcdee7516, `main.pdf` 2b86d6793a4ac13b2aa06b28746adb2b. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2 (15:05 PT, 29 December 2026): the maximum principle for s = 1 in every dimension

Reason: target `riesz-reflectionless-additions`, Part A (hostile audit and blind reconstruction passed; `targets/riesz-reflectionless-additions/AUDIT.md`). All numbers of theorems, equations, problems and sections of version 1.1 are unchanged (checked with the label files of both versions: 57 old labels, no change).

New:
1. **Theorem F** in Section 1.3 (the case s = 1: density bound, C*(d,1) < ∞ for every d ≥ 2, and the same constant for all measures with ν(B(x,r)) ≤ Λr^β, β > 1), with one paragraph after it.
2. **Section 9**, "The case s = 1 in every dimension" (Theorem 9.1, Lemmas 9.4, 9.6, 9.12, 9.15, 9.19, 9.20, Corollary 9.22, Remarks 9.11, 9.23, 9.24, credits). The proof is that of `blind_reconstruction_AD.md`, Sections 1 to 5, with the sign convention of the paper (Rμ(x) = ∫K(y−x)dμ(y)); the inequality (Q) used there is Theorem E(a) of the paper.
3. Reference [MPV11] (Mateu, Prat, Verdera).

Changed (sentences that said that s = 1 is open, or that named what is missing for s = 1):
- Date line: "Version 2, 29 December 2026".
- Abstract: the sentences on what is known and open; the last sentences on the missing lemmas.
- Section 1.2: the two sentences after Problem 1 (Problem 1 is answered for s = 1; the lowest dimension).
- Section 1.4: first paragraph; "As far as we can tell …" names Theorem F; the organization sentence.
- End of Section 7: "For s = 1 there are no counterexample sequences at all".
- Section 8, first paragraph; Section 8.1, the sentence on (C_s) for s ≥ 1; Section 8.2, a paragraph before Problem 3, the heading of Problem 3 ("answered") and the paragraph after Proposition 8.2; Question 5 (the constant is finite); the Summary.

No old theorem, proof or constant changed. The title is unchanged, because other documents cite it. Acknowledgment sentence unchanged.
Before: `main.tex` md5 7d603df298ad6d7356640daa99275472 (17 pages). After: `main.tex` md5 cec4b378bf8aadfec83c9de70b6df3ba, 22 pages. Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, three runs, no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.

## Version 2, final (29 December 2026, 17:38 PT): fixes of the two paper audits

Before: `main.tex` md5 cec4b378bf8aadfec83c9de70b6df3ba (22 pages). After: `main.tex` md5 210ae0e9669208a2d16ff09c5f2f2d6f, 23 pages.
1. Section 9, "Idea of the proof", item (1). Old: "because the symmetrization of each component of the kernel $K$ is nonnegative \cite[Lemma~1]{MPV11}." New: "because the symmetrization of one component of the kernel $K$ is nonnegative and at most the sum of the symmetrizations of the components in the directions orthogonal to it \cite[Lemma~1 and its proof]{MPV11}; see Lemma~\ref{lem:symm}."
2. Paragraph after Lemma 9.4. Inserted after "was known to S.~Semmes.": the formula of [MPV11] for the i-th component, and the sentences "From this control they derive … this is what we need."
3. Theorem F: "$\nu$" → "$\nu\ne0$"; new last sentence "All these measures also satisfy $\theta_\nu\le C\sup_{\supp\nu}|R^1\nu|$."; the proof of this sentence at the end of the proof of Theorem F.
4. Remark 9.23, first sentence. Old: "For $s\ne1$ Lemma 9.4 has no analogue." New: "For $s\ne1$ the symmetrization does not vanish for collinear points, and (9.7) is not available."
5. Section 1.4. Old: "It is now proved (Corollary 9.22), and it is one of the two steps in the proof of Theorem F." New: "It is now proved (Corollary 9.22); in the form of Lemma 9.19 it is one of the two steps in the proof of Theorem F."

No number changed. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode`, no warnings, no undefined references, no overfull boxes.

## Note on later results (31 December 2026, 08:25 PT)

1. Section 8, in the note of 30 December 2026, added: "(\emph{Added on 31 December 2026:} by now the maximum principle is proved also for $\frac43\le s\le1.4012$ in every dimension $d\ge3$, and for $d=3$ for $\frac43\le s\le1.471$, with the help of a computer; see the problem sheet N047 of this project.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 23 pages. `main.tex` md5 `3c818f293362b98a0fcdc7961e332213` (before: `3e85f3d80c7cf183b9ec2f62d3f1b113`), `main.pdf` md5 `7f9a45585cabcb575e0a14e3f23d52aa` (before: `ec0c6c448dddcb567cd19d599385d63c`).
