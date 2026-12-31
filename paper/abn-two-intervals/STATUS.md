Curated by Paata Ivanisvili

# STATUS: `paper/abn-two-intervals/` (problem N131, second paper)

Status: **FINAL** (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Section 1.4 said that both questions are open for two intervals of different lengths against an arbitrary set. The one on the exponent is settled: it is π if one of the sets is a union of at most two intervals (`paper/abn-exponent-two-intervals`, Theorem 1.1; computer-assisted in part; sheet N131). No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: below. 10 pages. md5 values: table below. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

1. Section 1.4, after the second sentence, added: "(\emph{Note added on 31 December 2026.} The second question is now settled if one of the sets is a union of at most two intervals, of any lengths and at any distance: the exponent is $\pi$ (the proof is computer-assisted in part). The first question is still open in this case. See the problem sheet N131 of this project.)"

**Version 1.2**, 30 December 2026, 00:22 PT. "Two intervals of equal length against an arbitrary set in the uncertainty principle". 10 pages, 18 references, `amsart`. Target: `targets/abn-exponent-2/`. Version 1.1 was merged by paper auditor 1, version 1.2 by paper auditor 2.

**Dated note (30 December 2026, 02:51 PT); the final text is not changed.** The introduction says that Nazarov "raised the question of the best exponent". The source says more: Nazarov (1993, § 2.2) calls his bound "very far from the conjectured inequality C ≤ A_δ e^((π/2+δ)μ(E)μ(Σ))", with every δ > 0 (quoted from the sheet N131). This inequality is false already for two intervals, where the exponent is π (classical asymptotics, see the sheet). No theorem of the paper is concerned.

**Dated note (30 December 2026, 14:47 PT); the final text is not changed.** Section 1.4 says that the question on the exponent is open already for two intervals of different lengths, or for three intervals, against an arbitrary set. For two intervals of any lengths the exponent π is now proved, and for three intervals if each has at least a quarter of the total length, and in further cases (`targets/abn-exponent-4`, sheet N131). The exact inequality for two intervals of different lengths is still open.

| File | md5 |
|---|---|
| `main.tex` | 6b9c08609cb09745fbcc4747465c94fd (before the note of 31 December 2026: 2c804df82011206d21a2953d39ff1450) |
| `main.pdf` (contains a time stamp, changes with every build) | eae13e420da9010d4b545f8c157743ee (before the note of 31 December 2026: 8171d39e0302bd46c41a091a8afcaf13) |
| `code/check_formulas.py` (evidence only), output in `check_formulas_output.txt` | 4559dd31e9406a0e7128fe90cea443d9 |
| `AUDIT_paper_1.md` (independent, of version 1.0; programs in `code_audit1/`) | 0dd605cdb1576b0719763ff4fdfb2efd |
| `AUDIT_paper_2.md` (independent, of version 1.1; programs in `code_audit2/`) | 78dadc4d3015e446eb1a237f32fc08ff |
| `SELFCHECK_writer.md` (self-check of the writer, not counted as an audit) | 6d015f193ddabd9ef5b871a0696276cf |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes. The numbers of all theorems, lemmas and equations are those of version 1.0.

## Changes from version 1.1 to 1.2 (audit 2: 0 fatal, 0 major, 2 minor, 2 cosmetic)

| No. | Class | Place | Change |
|---|---|---|---|
| 1 | minor | abstract, last three sentences | the identity is the main step, not the whole proof; it is for finite unions Σ; the prolate function belongs to the pair J, I |
| 2 | minor | 1.4 | reference (sheet N131, "Separated pieces") for the assertion on two distant intervals of equal length |
| 3 | cosmetic | Section 7, second statement of Theorem 1.1 | two intervals with common inner points |
| 4 | cosmetic | 1.1 | the inequality ‖P_ΣP_E‖ < 1 is the theorem of Amrein and Berthier |

No theorem, lemma, constant or proof step was changed. The difference is in `code_audit2/merged_fixes_2.diff`. Not applied (optional items of audit 2): the sentence "Hence QR = 0" in Section 5, Step 1, is right but no longer used; the words "as in Lemma 2.1" in Proposition 6.2 (Section 6 begins with them).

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

**Not applied** (words of the merger of version 1.1). P4 of the self-check (another last step in Section 8, without Lemma 8.1 and Titchmarsh's theorem): I read it and found no error, but the printed proof is the one that was audited, and the change would remove the number 8.1. P5 (remark with the more general inequality of the blind reconstruction): I found no error; an optional strengthening that is not in audit 1. **Contradiction between the two reports:** the self-check calls "|E||Σ| ≤ 1 (Baeza-Guasch)" correct; this is wrong, see No. 1 (quotation from version 2 of that paper in `AUDIT_paper_1.md`, issue 1).

## Who has read what

| Part | Readers |
|---|---|
| Theorem 1.1: Sections 2–4, 6, 7 | hostile audit (by the writer of the paper); blind reconstruction (same certificate, found independently); paper audits 1 and 2 |
| Section 5, outside I and Step 1 | the same |
| Section 5, Steps 2 and 3 (text of version 1.1) | the argument: blind reader and his second reader; the printed text: paper audit 2, line by line, with own numerical tests (`code_audit2/ysign.py`). The text was written by paper auditor 1 |
| Theorem 1.2, Section 8 | paper audits 1 and 2. The writer has two other proofs (`audit_hostile_M2.md`, Section 3(b); `SELFCHECK_writer.md`, Appendix B) |
| Corollary 1.3 | hostile audit and blind reconstruction (without "strict"); paper audits 1 and 2 |
| Credits in Section 1.2 | paper audits 1 and 2: [AS], [BG], [Zel], [Og] and pp. 920–921 of [DS1] were opened by auditor 2 |

## Record of version 1.0 (29 December 2026, 21:42 PT, main.tex md5 0627fa6c64ee534c93f23609e166bdd9, 9 pages)

Proof of Theorem 1.1: `A/section_M2.md` (md5 00b30f29…; hostile audit c94d8983…: valid, additions I1 to I4 and I6 built in; blind reconstruction 1330a388…: proved at level 1). Theorem 1.2: written during the integration. Changes against section_M2.md: Lemma 4.2(i),(ii) by the formula (4.2); Lemma 2.1(c) replaces the estimate of log⁺|m∓β|⁻¹; λ = λ_0(4cβ) is proved in Section 7. The text that was audited (md5 8b5df696…) differs from version 1.0 on the branch in two comment lines only.
