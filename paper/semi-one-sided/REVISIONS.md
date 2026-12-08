# Revisions — paper/semi-one-sided

## Revision 1

Revision 1 answers the two paper audits of the first draft, with `main.tex` md5 284332af827ab2a2163b243e764045f0 and `main.pdf` md5
35274c98e2709d6482f6c3ecb97c709f (16 pp.):

- `AUDIT_paper_1.md` (audit 1): PASS WITH FIXES; required items M1a, M1b, S1, C1, C2, and the follow-up in `STATUS.md`.
- `AUDIT_paper_2.md` (audit 2): PASS WITH FIXES; required items S1, S2 (in `STATUS.md`), C1, C2, C3 (C2 and C3 in `STATUS.md`), P1.

Every required item of both audits is applied, with the auditors' exact replacement texts. Both audits address one passage, the pointer
in §1.5 (1-C1 and 2-C1). There the texts are merged: the new text is that of 1-C1, which contains the "Ch.~3" of 2-C1. Each change
replaces text inside one source line, so the line numbers below are valid for both versions of `main.tex` (747 lines). Item ids such as
"1-M1a" mean audit 1, item M1a.

Revised version: `main.tex` md5 df86c0547260a22048075401f5919e22, `main.pdf` md5 7057deef818de5d876541f81bdec5947, 16 pp.

### Required fixes

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1 | M1a | Proposition 5.3, statement (l. 424) | "… ≤ δ ≤ 1/20, δ > 0. Then" (exact text of 1-M1a). |
| 1 | M1b | Paragraph after Lemma 2.6 (l. 300) | Replaced by the exact text of 1-M1b: the bounds of Propositions 4.1, 5.3, 6.3 and Theorem D "are trivial if Σ_far has infinite measure. Proposition 5.3 is stated only for δ > 0. In the other three results, if the hypothesis holds with δ = 0, then it holds with every δ ∈ (0, ½], and the bounds tend to 0 as δ → 0; so the case δ = 0 follows from the case δ > 0. In the proofs we assume δ > 0 and that Σ_far has finite measure." The claim that all four bounds increase with δ is gone. |
| 1 | S1 | §9, second sentence (l. 696) | "Our arguments need the logarithmic factor in [Na, Theorem 2.4] only for the part of the spectral mass of f̂ on ℝ₋ that is spread over many distance scales." (was "We have shown that … comes only from …"). |
| 1 | C1 | §1.5, credit for annihilation by a polynomial (l. 197) | `\cite[introduction to Ch.~3, l.~2934--2945]{Na}` (was `\S2.5`). Merged with 2-C1. |
| 1 | C2 | Proof of Proposition 8.1(b) (l. 663) | `\cite[l.~2513--2546]{Na}` (was 2513–2545). |
| 1 | Follow-up | `STATUS.md` | The §2.5 pointer corrected in two places (the texts of 2-C2 and 2-C3) and the range 2513–2546 in one. The md5 values and the description of item 4 of the list of statements beyond the verified list (Lemma 2.6 and the paragraph after it) are updated. |
| 2 | S1 | `STATUS.md`, table "Contents and status of the results", row "Lemma 6.1" | Status cell replaced by the exact text of 2-S1: "hostile audit VALID (constructor Lemma 5.1); not named in the coordinator's verified list; its proof is reused in Theorem D (verified) through Lemma 7.1; re-derived independently in AUDIT_paper_2; NEW". |
| 2 | S2 | `STATUS.md`, same table, row "Thm C" | Status cell replaced by the exact text of 2-S2: "hostile audit VALID (constructor Thm C); not named in the coordinator's verified list; contained in Corollary D.2 (verified) up to constants, Remark 7.3; re-derived independently in AUDIT_paper_2; NEW". |
| 2 | C1 | §1.5 (l. 197) | Merged into 1-C1 (above): "introduction to Ch.~3" contains "Ch.~3". |
| 2 | C2 | `STATUS.md`, "Literature tags", sub-bullet on Lemma 6.1 | "cites Nazarov's ∏(· − λ_j) in the introduction to Ch. 3 (lines 2934–2945)". |
| 2 | C3 | `STATUS.md`, "References", lines used in [Na] | "the annihilation by ∏(· − λ_j) in the introduction to Ch. 3 (2934–2945)". |
| 2 | P1 | l. 406, 537, 610, 663 (twice), 674, 681, 685 (twice) | Each bare "Lemma~2.5" that means Nazarov's lemma is now "Nazarov's Lemma~2.5". The nine places are the title of Lemma 5.2 ("block form of Nazarov's Lemma~2.5"), Remark 6.2, the line after Proposition 7.2, the proof of Proposition 8.1(b) (twice), the first item of the list after Proposition 8.1, Remark 8.2 and Remark 8.3 (twice). No bare "Lemma~2.5" remains, and the paper's own Lemma 2.5 is cited only through `\ref{lem:half}`. |

### Optional items taken (no change of content)

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1 | P1 | §1.2, example with no uniform inequality (l. 99) | "\|f(x)\| = ε/(1 + x²)" and "(π/2)ε²"; the sentence ends "; let ε → 0." (was η, which is also the scale ratio of §§6–7). |
| 1 | P2 | §1.3, sentence after (L\*) (l. 189) | "for n = 0, N = 0, h ≡ 1, \|F\| = ½ and ρ = 2^{−1/2} the inequality fails." |
| 1 | P3 | §5, before Lemma 5.1 (l. 387) | "Nazarov's Lemma 2.5 [Na, l. 2388–2396] states:" (was "reads:"; the italic text paraphrases the source's definition of G(f)). |
| 1 | P4 | §1.5, part (B) of Morgan's theorem (l. 197) | `\cite[l.~2151--2168]{Na}` (was 2150; l. 2150 of the source is blank). |
| 2 | O2 | `STATUS.md`, "References", bullet "Not inspected" | The first two sub-bullets ([Hv] and [De]) are replaced by the texts of 2-O2, under a new bullet "Inspected by the paper audits". |

### Optional items not taken

- 1-P5 (abstract: "16 + ε" in place of "64 + ε"). It changes what the abstract claims.
- 2-O1 (Remark 7.3: replace Λ_k by max(Λ_k, b_k), κ by max(κ, 1) and η by min(η, ½)). It changes the wording of a mathematical
  remark by adding the replacements of κ and η. Audit 2 found the claim itself, that Corollary D.2 contains Theorem C up to the
  constants, true.

### Not changed

- The title, the author line and the acknowledgment line are unchanged.
- No statement changes except the added hypothesis δ > 0 in Proposition 5.3, which is applied only with δ > 0 (Theorem B and
  Corollary B.1).
- No proof changes except the paragraph after Lemma 2.6.
- The numbering of results, equations and references is unchanged.
- `code/` is unchanged; rerun from a /tmp copy, it passes 44/44 with output identical to `code/check_constants_output.txt`.

### Build

- Three pdflatex passes in a fresh /tmp directory, with the PDF copied back. No warnings, no undefined references or citations, no
  over- or underfull boxes and no rerun request. No auxiliary files are in the paper directory.
- 16 pp. `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- The PDF text differs from that of the first draft only at the passages listed above (word-level `pdftotext` diff).
- A grep over `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/` for names of companies or software agents finds only the mandated
  acknowledgment line.
