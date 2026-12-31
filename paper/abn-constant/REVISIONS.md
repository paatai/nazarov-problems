Curated by Paata Ivanisvili

# Revisions to `main.tex` in response to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`

Both audits returned **PASS WITH MINOR REVISIONS**. Every requested revision has been applied. Some optional suggestions were also adopted; see Part B.

Line numbers refer to the revised `main.tex`. Numbering of theorems, remarks and equations is unchanged.

## A. Required changes

### A1. Nazarov's Theorem 1.4 replaces "Theorem I"
*Source: audit 1, revision 1; audit 2, revision 4.*

**What was wrong.** The proof of [Na, Theorem 2.2] uses "the Turan lemma (Theorem 1.4)", which covers polynomials on the unit circle with arbitrary integer frequencies and has the explicit constant 16e/π. [Na, Theorem I] is the general version for exponential polynomials.

**Changes.**
- **Remark 4.6** (l. 244) now reads: "...in place of his Turán lemma for polynomials on the unit circle [Na, Theorem 1.4], the circle version of [Na, Theorem I]."
- **Section 5** (l. 267) now reads: "...an estimate of Turán type for trigonometric polynomials with arbitrary integer frequencies [Na, Theorem 1.4]..."
- **Introduction** (l. 95), for consistency: "his Turán lemma" now carries the citation [Na, Theorem 1.4].

### A2. Remark 4.7: "sharp" dropped; the bound is sharp only in the exponent
*Source: audit 1, revision 2; audit 2, revision 2.*

**Remark 4.7** (l. 256) no longer says "the sharp bound". It now displays

  C(E,Σ) ≤ C(I,J) ≤ 2e^{πT} + 3/2,

where I and J are intervals with |I| = |E| and |J| = |Σ|. It then states:
- the first inequality is an equality when both sets are intervals;
- the second inequality is sharp only in the exponent, since C(I,J) ∼ e^{πT}/(π√(2T)) by Proposition 1.1;
- the second inequality nevertheless removes the polynomial factor in (1.6).

The deduction now cites Lemmas 2.1 and 2.2 together with (1.3).

**Question 5.3** (l. 276), for consistency: "the sharp form … of Conjecture 5.1" became "would give C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2, and hence Conjecture 5.1".

### A3. Remark 4.7: two-interval asymptotics restricted to T ≥ 1
*Source: audit 1, revision 3.*

"For two intervals C′ ≍ T^{-1/2}e^{πT}" became "For two intervals, C′ ≍ T^{-1/2}e^{πT} for T ≥ 1 by Proposition 1.1 and the continuity of λ₀" (l. 256). The restriction is needed because C′ ∼ T as T → 0.

### A4. Abreu–Speckbacher mentioned where novelty is claimed
*Source: audit 2, revision 1.*

**Introduction** (l. 95). Immediately after "We have not found Theorem 1.2 in the literature…", the text now adds two sentences, citing the preprint neutrally as [AS]:
- "A recent unrefereed preprint of Abreu and Speckbacher [AS], if correct, implies a stronger result for the same pairs of sets, namely C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2, where I and J are intervals with |I| = |E| and |J| = |Σ| (Remark 4.7)."
- "Our proof of Theorem 1.2 is unconditional and does not depend on [AS]."

**Abstract** (l. 40), as audit 2 suggests: one sentence saying that the same unrefereed preprint, if correct, implies the stronger bound C(E,Σ) ≤ 2e^{π|E||Σ|}+3/2 in this case, and that our proof does not depend on it.

### A5. Donoho–Stark cited directly
*Source: audit 2, revision 3.*

**Remark 4.7** (l. 256). The phrase "the authors describe this as a conjecture of Donoho and Stark" became: "This is Conjecture 1 of Donoho and Stark [DS1, p. 921], who proved it when |E||Σ| ≤ 0.8 [DS2]."

**Question 5.3** (l. 276) now says: "This is a two-set version of Conjecture 1 of Donoho and Stark [DS1, p. 921], in which one of the sets is an interval; that case is announced in [AS] (see Remark 4.7)."

**New bibliography entries.**
- [DS1] D. L. Donoho and P. B. Stark, *Uncertainty principles and signal recovery*, SIAM J. Appl. Math. 49 (1989), no. 3, 906–931.
- [DS2] D. L. Donoho and P. B. Stark, *A note on rearrangements, spectral concentration, and the zero-order prolate spheroidal wavefunction*, IEEE Trans. Inform. Theory 39 (1993), no. 1, 257–260.

**How these were verified.**
- Conjecture 1 was read on the scanned p. 921 of [DS1]: "max ‖P_W P_T‖, where W is an interval and T ranges over measurable sets with |T||W| = C, is attained when both W and T are intervals."
- The same page says that the case |W||T| ≤ 0.8 is proved in a sequel.
- The volume, issue and pages of [DS1] were read from its first page.
- The data for [DS2] were checked against its DOI record and library catalogues.

### A6. Provenance of the Nazarov quotation
*Source: audit 2, revision 6; audit 1, nit 7.*

**Introduction** (l. 63). "We quote the English version; the Russian original [Na, p. 28] states the same inequality, with the same example" was replaced by:

> "We quote from the English TeX file of [Na] that the author posted on his web page. We could not compare it with the printed translation, so we give no page number there. The English wording is a translation of the Russian original [Na, p. 28], which states the same inequality, there called hypothetical, with the same example."

**Where the English text comes from.** The quoted file is the AMS-TeX file "Published/paper.tex", linked from the author's archived publication list (`data/pdf/arch_paper.tex`).

**English page number.** The printed St. Petersburg Math. J. pages could not be accessed: the publisher's site returned HTTP 403. Two audits independently reported the same. As requested, no English page number is given, and the text states that the English wording is a translation of the Russian original.

**Abstract** (l. 40). It no longer puts the translated wording in quotation marks. It now paraphrases: "far from the conjectured inequality C ≤ A_δ e^{(π/2+δ)|E||Σ|} for every δ > 0".

## B. Optional suggestions adopted

| Change | Source | Location |
|---|---|---|
| The identity C = 1 + C′ + √(C′(1+C′)) is attributed: "as noted in [Na, §2.2]". This was checked in the source, where Nazarov writes C = C′+1+√(C′(C′+1)) ≤ 2C′+3/2. | Audit 2, revision 5 | Proof of Lemma 2.1 (l. 112) |
| "it would give the exponent π+κ₁ and no better" became "this route gives the exponent π+κ₁". | Audit 2, revision 7 | Remark 5.2 (l. 272) |
| Jaming's derivation is now said to use "the case where one of the sets is convex, proved in [Ja1]". New entry [Ja1]: Ph. Jaming, *Nazarov's uncertainty principles in higher dimension*, J. Approx. Theory 149 (2007), no. 1, 30–41, as listed in the reference list of the published [Ja2]. The 2011 paper is now labelled [Ja2]. | Audit 1, §5 (optional); audit 2, revision 8b | Remark 5.2 (l. 272); bibliography (l. 298) |
| New sentence on why the sharp Remez constant matters. With the earlier bounds max\|Q\| ≤ e^{4ns} (for s ≤ π/2) and max\|Q\| ≤ e^{2ns}, quoted in [TY, §1], the same argument gives only the exponents 8π and 4π. Checked against the source of [TY]. | Audit 2, revision 8a | End of Remark 4.4 (l. 222) |
| Lemma 4.3 now states a > 0. | Audit 1, nit 4 | l. 198 |
| In the proof of Lemma 4.3, the point λ₀ ∈ ℝ was renamed ξ₀, to avoid a clash with the eigenvalue λ₀(c). | Audit 1, nit 5 | l. 203–216 |
| "C(E,Σ) ∈ [1,∞] be the smallest constant" became "C(E,Σ) be the smallest constant C ∈ [1,∞]", and likewise for C′. | Audit 1, nit 6 | §1 (l. 47, l. 51) |

## C. Suggestions not adopted

- **Citing the 2026 preprint arXiv:2610.01299** (audit 2, revision 8c). Not adopted: it is unrefereed and not needed for any statement in the note.

## D. Compilation

- **Build.** `latexmk -gg -pdf -interaction=nonstopmode -halt-on-error main.tex`, a forced full rebuild of three passes, exited with code 0.
- **Log.** `main.log` has no errors, no LaTeX or package warnings, no undefined or multiply defined references or citations, and no overfull or underfull boxes.
  - An intermediate build had a 1.9 pt overfull vbox on page 1. It was removed by shortening the provenance sentence of A6.
- **Output.** `main.pdf` has 7 pages and contains no "??" placeholders.
  - PDF metadata: Author is "Paata Ivanisvili"; Creator and Producer are empty.
  - The only company or product names in `main.tex` and the PDF text are in the required last line of the acknowledgments.
- **Cleanup.** `latexmk -c` was run afterwards; the directory keeps `main.tex`, `main.pdf`, the two audits and this file.
- **Git.** No git write commands were run.


## Coordinator's cosmetic edit after both final PASS verdicts (2026-12-06 03:32 PT)
- Abstract: "implies the stronger bound ..." replaced by "implies the bound ... (sharper than ours when |E||Σ| ≥ 1/(eπ))" — optional nit from AUDIT_paper_1.md re-review; no mathematical change.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (01:02 PT, 22 December 2026): acknowledgment and version line only; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 4.

1. First page (layout only). Old: "\maketitle" New: "\maketitle\enlargethispage{\baselineskip}"
2. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
3. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof, number or other sentence changed.

md5: `main.tex` 3d1a3ef06ba27a691d44846d00846462, `main.pdf` a7640c79e4fcde6bf1a4dfe2744b6364. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (20:49 PT, 22 December 2026): the case of two distant intervals

1. First page, version line.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Section on two general sets.
   - Old: `We do not know whether it holds when both sets are unions of two intervals.`
   - New: `We do not know whether it holds when both sets are unions of two intervals. (Added in version~1.2: for a given $\delta$ the bound holds if one of the sets is a union of two intervals whose distance is large compared with their lengths, and the other set is arbitrary \cite{N131}.)`
3. Bibliography, new entry.
   - Old: `\bibitem[Na]{Na} `
   - New: `\bibitem[N131]{N131} Curated by Paata Ivanisvili, problem sheet N131 (with proofs) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[Na]{Na} `

No theorem, proof or number of a statement changed.

md5: `main.tex` 56f6967314415e0801a51b4b38c6c185, `main.pdf` 82d4e2368dc09b1df7b0a095be823ac5. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 7 pages.

## Version 2.0 (15:42 PT, 29 December 2026): the exponent 8 log 2 for two arbitrary sets

Previous version: `main.tex` md5 `56f6967314415e0801a51b4b38c6c185`, `main.pdf` md5 `82d4e2368dc09b1df7b0a095be823ac5`. New: `main.tex` md5 `7e66beeb0cea82d342af5e05151f3e7d`, 10 pages (before: 7), 19 references (before: 16). Source: target `targets/sidon-spectra-uniform`, Part B. No theorem, proof or number of version 1.2 changed.

1. **New Section 6** before the Acknowledgments: Theorem 6.1, Corollary 6.2, Theorem 6.3, Remark 6.4, Corollary 6.5, equations (6.1)–(6.4). New environment "Corollary" in the preamble (same counter).
2. Version line.
   - Old: `\date{Version 1.2, 22 December 2026}`
   - New: `\date{Version 2.0, 29 December 2026}`
3. Abstract, last sentence.
   - Old: "For two general sets the optimal exponent remains open."
   - New: "For two arbitrary sets of finite measure we show that C(E,Σ) ≤ A_δ e^((8 log 2+δ)|E||Σ|) for every δ > 0, by means of a theorem of Akhtari and Vaaler on Mahler measures. So the optimal exponent for two general sets lies between π and 8 log 2 = 5.545…; its value remains open."
4. Introduction, last paragraph, after "For two general sets of finite measure the optimal exponent is open (Section 5).": three new sentences on Theorem 6.3 and its proof.
5. Section 5, paragraph after Conjecture 5.1.
   - Old: "For general sets we are not aware of an exponent better than Nazarov's w < 10.6."
   - New: "For general sets the best exponent that we know is 8 log 2 = 5.545… (Theorem 6.3, added in version 2.0); before, we were not aware of an exponent better than Nazarov's w < 10.6."
   - Old: "with arbitrary integer frequencies [Na, Theorem 1.4], which costs a larger exponent"
   - New: "with arbitrary integer frequencies, such as [Na, Theorem 1.4] or Corollary 6.2 below, which costs a larger exponent"
6. New references: [AV], [DoS], [Na2].

(At that time the new parts had not been read by the paper auditors; see the next section.)

## Version 2.0, final (18:10 PT, 29 December 2026): fixes of the two paper audits of Section 6

Audits: `AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md` (both ACCEPT WITH FIXES). Audited draft: `main.tex` md5 `7e66beeb0cea82d342af5e05151f3e7d`, 10 pages. Final: `main.tex` md5 `453f3aafe3f16265f66a8b1a10b63707`, 11 pages. The complete difference is in `code_audit1_v2/merged_fixes.diff`. No number of a theorem, lemma or equation changed; Proposition 6.6 is new at the end of Section 6.

1. **Introduction, last paragraph** (audit 2, no. 1). New: "with a bound for the coefficients of sparse polynomials by Mahler measures (Dobrowolski and Smyth [DoS], Akhtari and Vaaler [AV]) in place of his Turán lemma".
2. **Text after Theorem 6.1** (audit 2, no. 1; credit). Old: "For sparse polynomials an estimate of this type, with a worse constant, was proved before by Dobrowolski and Smyth." New: their Theorem 1 is quoted, max|c_n| ≤ 2^(N−1)M(f), and it is said that it would also be sufficient for Theorem 6.3.
3. **After Theorem 6.3** (audit 1, no. 4). New sentence: A_δ is explicit and very large for small δ, so for small δ the bound is better than 130e^(66|E||Σ|) only for large |E||Σ|.
4. **Proof of Theorem 6.3, step (iii)** (audit 2, no. 5). "By (ii), N_v < ∞ for almost every v. For these v let …" in place of "If N_v < ∞, let …".
5. **Remark 6.4(a)** (both audits). "The constant 2^(1/m) in the first inequality of (6.1) …".
6. **Remark 6.4(b)** (both audits). The sentence "With the estimate used there one needs A ≥ 24" is deleted; for A = 9 log 2 the remark refers to the new Proposition 6.6. Because of the deletion the sentence before it now says "with the values of A that we can prove this does not improve 8 log 2" (before: "this does not improve 8 log 2"; the best A is not known).
7. **Text before Corollary 6.5** (audit 1, no. 3). "improves the exponents" in place of "improves the constants", with a clause on the factor A_δ^(−1).
8. **Proof of Corollary 6.5(a)** (audit 2, no. 4). The existence of a set of measure exactly a is proved in three sentences.
9. **Proposition 6.6** (both audits; new, at the end of Section 6): ∫_F|p|² ≥ 2^(−9n(1−|F|))∫_0^1|p|² for polynomials with n terms and |F| ≥ 1/3. Both auditors found complete proofs, by the same splitting of the frequencies into even and odd ones and with different estimates. The text follows the shorter proof of audit 2 (own derivation, no. 4); auditor 1 checked it line by line during the merge. The proof of audit 1 is in its report, issue 1a.

Not applied: the sentence of audit 1, no. 2, that the method with |E| = 1/2 cannot give an exponent below 4 log(1+√2) (optional; it had only one reader; the shorter text of audit 2 is used).

## Note on later results (31 December 2026, 08:07 PT)

1. Section 5, end of the parenthesis on unions of two intervals, added: "Added on 31 December 2026: it does hold for unions of two intervals; more generally, for every $\delta$ the bound holds if one of the sets is a union of at most two intervals, of any lengths and at any distance, and the other one is an arbitrary set of finite measure [Iv, Theorem 1.1]."
2. References: [Iv] added.

No theorem, proof or number changed. The new sentences were not read by the paper auditors. `main.tex` md5 `89cb92fde92bc0015e0a8219b048e3dd` (before: `453f3aafe3f16265f66a8b1a10b63707`), `main.pdf` md5 `8652d6641e0217201ae61ccbbe555f1f` (before: `ce7951be2b8087d52992f628f564e698`).
