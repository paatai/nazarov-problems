Curated by Paata Ivanisvili

# STATUS — paper/mps-critical-length

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Date:** 22 December 2026, 06:12 PT. **Pages:** 15, `amsart`.
- **Title:** "Biorthogonal functions and the McGehee–Pigno–Smith inequality for real frequencies".
- **Problem:** N138; target `targets/mps-critical-length`. N138 stays partial: the paper says in the abstract, in Section 1 and in Section 9 that the question is open in general.
- **Paper audits:** `AUDIT_paper_1.md` 69c41ade8110ce5230048da8600fff59 (ACCEPT WITH FIXES, 0 fatal, 1 major, 5 minor); `AUDIT_paper_2.md` 5566bce3be4edf60b566bd80acedbe83 (ACCEPT WITH FIXES, 0 fatal, 1 major, 5 minor). Both read all of draft 1 (`main.tex` 6d047395bc81ce169a2a550347a67da7) and the changed passages of version 4 of `paper/mps-inequality`. Both found all proofs complete and correct. The major point is the same: "if the coefficients lie in a half-plane" claimed more than Theorem 1.7 proves.
- **Changes against draft 1:** `REVISIONS.md`. No theorem, proof or constant changed.
- Companion of `paper/mps-inequality` (quoted as [Iv]); its outdated passages are corrected in version 4 of that paper, see `paper/mps-inequality/STATUS.md`.

| File | md5 |
|---|---|
| `main.tex` (658 lines) | ce163593cbfa70fa2cc21dce4a97a8a0 |
| `main.pdf` (15 pages) | 6c2f2abd9ef6311d3d1f16b0289f5ea7 |
| `code/free_points.py`, `.txt` | 519c5cf4f173c244ce54ea5a2c2a94eb, 512f5876f47c175832d9099d51c1d4f5 |
| `code/cleared_zones.py`, `.txt` | e22acab06914a1a6d528db62364e456c, 3f8e1dff0ab2bcf05a6d85d4266ee7c0 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs outside the repository; no warnings, no undefined references, no overfull or underfull boxes. The md5 of the PDF changes with every build.

## Deviations from the audits

1. Abstract (A1-I1 = A2-M1). Both audits kept "intervals of every length". The final text says "on intervals of every length that are centred at 0", because the condition on the arguments is not invariant under translations. After Theorem 1.7 one sentence gives the example: for λ_j = j and a_j = 1 the integral over [¼, ¾] is less than 1 for all N, since |Σ_{j≤N}e(jt)| ≤ 1/|sin πt| ≤ √2 there. This was found while the merge was prepared; it has one reader.
2. After Theorem 1.7 one sentence replaces the two proposals (A1-I1 (3), A2-m1).
3. A1-I3: the explicit L² bound is quoted from [JS, Section 2.3], not from [JS, Corollary 2.6]. The corollary only states that a constant exists; the explicit constant is in the lines after its proof.
4. Section 1.4, Bonami–Révész: the two proposals (A1-I4, A2-m2) are merged.
5. Section 1.6, last paragraph: "For Theorem 1.7" in place of "For coefficients in a half-plane". No audit asked for it; it follows from the major point.

## Why a second paper and not a longer version of the first

1. The first paper has 25 pages. Its proofs carry explicit constants, and a third of it is numerics. The new results have other proofs, no explicit constants and no numerics. One text would have about 40 pages and two unrelated sets of tools.
2. The new text is self-contained: all proofs are complete, except for one quoted theorem (Kahane), which is used only in Corollary 1.3. The first paper is quoted for comparison and in Remark 7.1 only.
3. The first paper needs changes only in the passages that became outdated. No theorem, proof or table of it changes.

## Statements, sources, checks

"Audit" = hostile audit, "blind" = blind reconstruction, both in `targets/mps-critical-length/` (verdicts in `AUDIT.md`). In addition both paper audits checked every statement and every proof line by line.

| Paper | Source | Checks before the paper audits | New in the paper; checked by both paper audits |
|---|---|---|---|
| Thm 1.1 | A3, Thm 7 | audit A3 (F1), blind A3 (R5) | closed form (ρA)^{3/2}/L² of the constant (audited: the longer formula (2.9) of A3) |
| Cor 1.2 | A3, Cor 8 | theorem: both; exponent 3: audit A3 only | the exponent follows from Thm 1.1; Ingham's step written out |
| Cor 1.3 | A3, Cor 9 | audit A3; (a) also blind A3 §7, (b) for L = γ = 1 also blind A3 (R6) | — |
| Cor 1.4 | A3, Cor 11 | audit A3 (wording F4), blind A3 §7 (without constant) | constant from Thm 1.1 |
| Thm 1.5 | A5, Thm 18 (K' = 0: Thm 16) | audit A5 (F1), blind A5 (R10, R11), with the factor 1/(1+K') and without the condition that the runs avoid θ+Z | reduction to runs outside θ+Z (first lines of Section 7) |
| Cor 1.6 (a) | A4, Cor 14 | audit A4, blind A4 (R8) | — |
| Cor 1.6 (b) | A3, Cor 10 and 12 | audit A3 (F2), blind A3 (R6, R7) | derived from Thm 1.5, without Kahane's theorem (A5, Remark 1; audit A5) |
| Thm 1.7 | audit A §4; A, Thm 1 | audit A, blind A (Theorem R1⁺) | — |
| Remarks after Thm 1.7 | sheet N138 | Bonami–Révész Thm 5 and Weber Thm 1 opened again in arXiv:0711.0676, 0907.4767 | — |
| Cor 1.8 | A5, Cor 19; Thm 1.7 | audit A5 | (b) is immediate from Thm 1.7 |
| Lemmas 2.1, 2.2 | McGehee–Pigno–Smith, Nazarov; A3 Steps 3, 4; A4 Lemma 2.2 | content: both | common form of Lemma 2.2 for Sections 3 and 4 |
| Lemma 2.3 | A4 (2.7); blind A4 (F2) | both | proof by density of polynomials |
| Lemma 2.4 | blind A Lemma 1, blind A4 (F1) | — | constant 3 |
| Lemma 2.5 | (i) A4 (2.5), audit A (4.1); (ii) A4 (2.6); (iii) A5 (3.1) | audits A, A4, A5 | — |
| Lemma 2.6 (Ingham 1950) | blind A5 Lemma 4 | read by the recorder; identity checked numerically | — |
| Prop 4.1 | A4 §2.5, A5 §3.1–3.4 | audits A4, A5 | bounds for the logarithms in (c) in a shorter form |
| Remark 4.2 | audit A4 §2 (5), blind A5 Remark 3 | — | full proof in the remark |
| Lemma 5.1 | blind A5 Lemma 5 | read line by line and tested by the recorder | upper bound for Q through the lines Im ξ = ±1 |
| Prop 6.1 | statement: first paper, Thm D (audited), and blind A5 Prop 8 | statement: yes | **the proof is new**; dual function tested numerically (own error ≤ 0.04, sums over the other frequencies bounded) |
| Remark 7.1 | A5, end of §3, with F1 | audit A5; Thm H of the first paper | — |
| Remark 9.1 | A2, Prop 6, with 2/π (audit A) | audit A only | full proof in the remark |
| Question 9.2 and discussion | first paper, Question 9.2; A4 §4 | — | failure of the L² bound on Λ_n written out |
| Remark 9.3 | `NOTE_critical_chains.md` | **not proved**; title and text of the remark say so | the numbers come from the two scripts in `code/` |

## Differences from the reports

- The matching of A5 §2 and the criterion with (M1)–(M3) (A4, Thm 13) are not in the paper. Lemma 5.1 (from blind A5) replaces both and is shorter. Proposition 4.1 is stated for every set with functions as in (4.1), so the generality of the criterion is kept in this form.
- Not in the paper, because only one check exists or because they are side results: A2, Theorems 2–5 and Proposition 5; A, Propositions 2–4.
- Theorem 1.7 is not one of A3–A5. It is included because it settles Question 9.6 of the first paper and makes ll. 851, 919, 939 of its version 3 outdated.
- All corrections demanded by the audits are in the text: A3 F1 (bounds instead of suprema; the quantities no longer occur), F2 and A5 F1 (Theorems D and H instead of Corollaries E and I), F3 (any exponent larger than 7), F4 (constant through the L² constant), A5 F2 (only y_j − y_i ≥ j − i is used).

## Sources (md5)

`constructor_A2.md` 3f5d3ff121896d91c6cd0200e65cef79; `constructor_A3.md` 0ddb15358c248a2fe999d9362ffc7679; `constructor_A4.md` f4eebe4dd6f988dcd1339a1b99f41c3f; `constructor_A5.md` cc4cd7ca7f06f615fc41a7f74291c701; `audit_hostile_A.md` 154aa1cb333514cfb3b1f3237eb35766; `audit_hostile_A3.md` 91ecade8ac7eb383ed5701dbe8bb52e2; `audit_hostile_A4.md` 7344875e52a26cda123ec999056609ac; `audit_hostile_A5.md` 473fd51aa6929218c141589679f7a63d; `blind_reconstruction_A.md` d88437100fd053808bb5c2cbdf6bea84; `blind_reconstruction_A3.md` 304d32d524e6b12e169ba2a4ebaa9c12; `blind_reconstruction_A4.md` 7874b5281211c97fd3dfdb14a4e3411d; `blind_reconstruction_A5.md` c1019a4c263ff8ab759a965ccbe02bba; `NOTE_critical_chains.md` faa75362811f0b3eb95bba41061bce0a; `AUDIT.md` e082449a6d575c1e6eef8c7a4b8270b6.

Bibliography: data checked on Crossref on 22 December 2026 for BR, In1, In2, JKS, JKSW, JS, Ka, Ko (translation), MPS, We; taken over from the first paper or the sheet for Av, HL, Na. Statements opened in the sources: JKS Thm 1.1, JKSW Thm 1.5 and the text after it, JS Thm 4.2 with the last sentence of its Section 4 and Question 2, Ka Théorème 4, BR Thm 5, We Thm 1. The sentence of Nazarov (p. 107 of the Russian original) is taken from the sheet, where the page image was read.
