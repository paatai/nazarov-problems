Curated by Paata Ivanisvili

# STATUS: `paper/abn-two-intervals/` (problem N131, second paper)

Status: **NOT FINAL.** One independent paper audit (ACCEPT WITH FIXES, all fixes applied). A second independent paper audit is still needed.

**Version 1.1**, 29 December 2026, 23:47 PT. "Two intervals of equal length against an arbitrary set in the uncertainty principle". 10 pages, 18 references, `amsart`. Target: `targets/abn-exponent-2/`. Merged by paper auditor 1.

**Why not final.** The report that was delivered as the second audit is the file `SELFCHECK_writer.md` (same md5). Its author wrote this paper, including Theorem 1.2, and the hostile audit of Theorem M2, and says: "this report must not be counted as one of the two independent paper audits". `AUDIT.md` and `INTEGRATION.md` of the target also ask for readers other than the integrator.

| File | md5 |
|---|---|
| `main.tex` | b19ab0c2fdd0b0bda24941cd290c0699 |
| `main.pdf` (contains a time stamp, changes with every build) | cb3773238f6c7e55c03308302bfcaf44 |
| `code/check_formulas.py` (evidence only), output in `check_formulas_output.txt` | 4559dd31e9406a0e7128fe90cea443d9 |
| `AUDIT_paper_1.md` (independent; programs in `code_audit1/`) | 0dd605cdb1576b0719763ff4fdfb2efd |
| `SELFCHECK_writer.md` (not an independent audit) | 6d015f193ddabd9ef5b871a0696276cf |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes. The numbers of all theorems, lemmas and equations are those of version 1.0.

## Changes from version 1.0 to 1.1

| No. | Source | Class | Place | Change |
|---|---|---|---|---|
| 1 | audit 1, issue 1 | minor | 1.2, [BG] | the range \|E\|\|Σ\| ≤ 1 is not proved in [BG]; version 2 of that paper withdraws it |
| 2 | audit 1, issue 2 | minor | 1.2 | Σ an interval, x_1 < x_2: contained in Abreu–Speckbacher |
| 3 | audit 1, issue 3 | minor | 1.4 | the smaller exponent for intervals that are far apart is not proved here |
| 4 | audit 1, issue 4 | minor | Theorem 1.2, end of Section 8 | strictness also for the third statement of Theorem 1.1 |
| 5 | audit 1, issue 5 | cosmetic | proof of Corollary 1.3 | P, Q ≠ 0 |
| 6 | audit 1, issue 6 | cosmetic | lines 2–3 | comment lines deleted |
| 7 | audit 1, optional (a); self-check P3 | optional | Section 5, inside I | shorter proof of (5.3) by a maximum principle; the argument is Lemma 3 of the blind reconstruction |
| 8 | audit 1, optional (b) | credit | 1.2, new [Og] | Oganesyan, characteristic functions of two intervals |
| 9 | self-check, Section 1 | credit | 1.2 | argument of Daubechies reported by Donoho and Stark, p. 921 |
| 10 | self-check P1 | credit | end of Section 2, new [SW], [CLM] | Stein–Weiss (Lemma 3 read in the original), Colzani–Laeng–Monzón (abstract read) |
| 11 | self-check P2 | credit | 1.2 | Theorem 1.2 proves the statement on the sets in Zelent's (3) |
| 12 | self-check P6 | cosmetic | Lemma 2.1, Section 6 | 𝒫 for the set of end points |

**Not applied.** P4 of the self-check (another last step in Section 8, without Lemma 8.1 and Titchmarsh's theorem): I read it and found no error, but the printed proof is the one that was audited, and the change would remove the number 8.1. P5 (remark with the more general inequality of the blind reconstruction): I found no error; an optional strengthening that is not in audit 1. **Contradiction between the two reports:** the self-check calls "|E||Σ| ≤ 1 (Baeza-Guasch)" correct; this is wrong, see No. 1 (quotation from version 2 of that paper in `AUDIT_paper_1.md`, issue 1).

## Who has read what

| Part | Readers |
|---|---|
| Theorem 1.1: Sections 2–4, 6, 7 | hostile audit (by the writer of the paper); blind reconstruction (same certificate, found independently); paper audit 1 |
| Section 5, outside I and Step 1 | the same |
| Section 5, Steps 2 and 3 (**new text**) | the argument: blind reader and his second reader; the text: written by auditor 1 and tested numerically (`code_audit1/positivity_short.py`); the writer has an equivalent text (`SELFCHECK_writer.md`, Appendix A). **The printed text has no independent reader yet** |
| Theorem 1.2, Section 8 | paper audit 1 (first independent reader). The writer has two other proofs (`audit_hostile_M2.md`, Section 3(b); `SELFCHECK_writer.md`, Appendix B) |
| Corollary 1.3 | hostile audit and blind reconstruction (without "strict"); paper audit 1 |

## For the second auditor

A reader who had no part in N131. Do not open `AUDIT_paper_1.md` and `SELFCHECK_writer.md` before your own report is written. Attack first:

1. Section 5, Steps 2 and 3: signs in (5.5), (5.6), behaviour of Y at 0 and at ∞, the case Y′(0) = 0.
2. Theorem 1.2, Section 8: superlevel set, the quotient at a pole of m, the two limits of θ, Titchmarsh's theorem, the inequality for c′. If a gap cannot be closed, delete Section 8, Theorem 1.2, one sentence of the abstract and "strict" in Corollary 1.3; nothing else depends on it.
3. Lemma 3.1 (boundary condition, simplicity, continuation); signs in (4.1) and in the Plemelj formula; Lemma 6.1 at the end points and poles.
4. Section 1.2: the statements on [BG], [AS], [Zel], [Og], [DS1], [SW], [CLM] and the novelty statement; Section 1.4.

## Record of version 1.0 (29 December 2026, 21:42 PT, main.tex md5 0627fa6c64ee534c93f23609e166bdd9, 9 pages)

Proof of Theorem 1.1: `A/section_M2.md` (md5 00b30f29…; hostile audit c94d8983…: valid, additions I1 to I4 and I6 built in; blind reconstruction 1330a388…: proved at level 1). Theorem 1.2: written during the integration. Changes against section_M2.md: Lemma 4.2(i),(ii) by the formula (4.2); Lemma 2.1(c) replaces the estimate of log⁺|m∓β|⁻¹; λ = λ_0(4cβ) is proved in Section 7. The text that was audited (md5 8b5df696…) differs from version 1.0 on the branch in two comment lines only.
