Curated by Paata Ivanisvili

# Status — paper/cantor-sums

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Version 1.1 (21:09 PT, 29 December 2026): λ = 1 and algebraic λ are settled for all pairs of algebraic numbers; the paper stays FINAL.** After this paper was written, questions (Q1) and (Q2) were answered with yes for all pairs of integers 1/a, 1/b by S. Hokanson (unrefereed preprint, 22 December 2026) and for all pairs of algebraic numbers in `paper/cantor-sums-algebraic` (final, passed two independent paper audits; problems N189 and N190, `targets/cantor-sums-algebraic/AUDIT.md`: hostile audit and blind reconstruction passed). The abstract, the text after the questions, after Theorem 8 and in Section 1.3, and Sections 7.1 and 7.2 say so now; new references [CSA] and [Hok]. The question stays open for pairs in Shmerkin's exceptional set with a transcendental member. The paper has no version line. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `c34f7a77cba08690c25caf7d052df12e`, `main.pdf` md5 `ca220e7711a46b8e82b781516fb9219d`, 16 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `65c7ae9fff4eb31066e93f429989d08d`, `main.pdf` md5 `a797a561f000c988f4b6482464a560fc`.

Merged 22 December 2026, 06:32–06:38 PT. FATAL 0, MAJOR 0 in both audits; MINOR 6 in each. No theorem, no proof and no number of a statement or formula has changed. Every finding is answered in `REVISIONS.md`. The new PDF was read once completely.

| | |
|---|---|
| Title | *Sums and convolutions of two central Cantor sets* |
| Problems | N189 and N190 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Sections 4 and 5; Y. Peres, P. Shmerkin). Both stay partial |
| `main.tex` | md5 `c34f7a77cba08690c25caf7d052df12e` (before the notes of 29 December 2026: `65c7ae9fff4eb31066e93f429989d08d`), 722 lines (before: 714) |
| `main.pdf` | md5 `ca220e7711a46b8e82b781516fb9219d` (before the notes of 29 December 2026: `a797a561f000c988f4b6482464a560fc`), 16 pages, 41 references (before: 16 pages, 39 references) |
| `AUDIT_paper_1.md` | md5 `eef1246f229027911825ac57fb570a6a` |
| `AUDIT_paper_2.md` | md5 `4f5ad0966778270f39c11ac511dab8f9` |
| Audited version | draft 1, `main.tex` md5 `c015bbebf2055ccc022d49762b960eaf` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` outside the repository; no warnings, no undefined references, no over- or underfull boxes. The md5 of the PDF changes with every build. No git command that writes was run.

## Results and where they come from

| In the paper | Source | Checks |
|---|---|---|
| Theorem 1, Corollaries 2, 3 (zero–one law; stable intersection) | `targets/cantor-sums-pisot-2`; sheet N190, Proposition D | hostile audit, blind reconstruction, both paper audits |
| Theorem 4, Corollary 5, Remarks 3.4, 3.6 (Pisot pairs) | `targets/cantor-sums-pisot`; sheet N190, Theorem B | the same |
| Theorem 6, Proposition 4.2 for Q_0 (the pair 0.2826, 0.3755) | `targets/cantor-sums-2`, `targets/cantor-sums-measure`; sheet N190, Theorem A | the same; the set with property (P) was found again by the programs of both paper audits |
| Theorem 7 (computable ratio outside E) | `targets/cantor-convolution-explicit-pair`; sheet N189, Theorem A | hostile audit, blind reconstruction, both paper audits |
| Theorem 8, Proposition 7.1 (computable scaling; condition at λ = 1) | `targets/cantor-convolution-integers`; sheet N189, Theorem B and part C | the same |

Before the paper audits these items had been checked by one reader only. **Both paper audits checked each of them line by line: proofs complete and correct.**
- Remark 4.3 and Proposition 4.2 for Q_1 (infinitely many pairs of Pisot numbers below the thickness line without a null scaling). Source: Theorem C (ii), (iii) of `targets/cantor-sums-2/audit_hostile_A.md`, Section 6. Property (P) for the whole rectangle was confirmed by two further programs (`code_audit1/my_return_set.py`, `code_audit2/check_return_set.py`). Since the merge the statement is on the sheet N190 (part B), with reference to the paper.
- Remark 2.5, the bound |C_a+λC_b| ≥ c·min(1,|λ|). Source: Theorem 1* of `targets/cantor-sums-pisot-2/audit_hostile_A.md`.
- Remark 5.2 (a* transcendental) and Remark 6.2 (λ* transcendental).

## Deviations from the audits

1. Hochman's question (audit 1, M1; audit 2, 1): one text in place of the two proposals. It has the formulation of audit 1, names Branch as audit 2 does, and adds that (Q2) for two integers is a part of the question that stays open.
2. The scalings (2/3)·4^m·3^k (audit 1, M3; audit 2, 3): the argument is in Remark 2.5, as audit 2 proposes, not in Section 7.2.
3. "Thickness" in Section 1.3 (audit 1, M5): the open set of λ has a name (V), so that the order of the quantifiers is clear.
4. `code_audit1/optional.diff` (Λ*(N) = 1/(N−1) for integers N ≥ 2) is not applied, because the task did not ask for it. The second auditor has read its proof: complete and correct.

## Not read by anybody in this project

Pourbarat's paper of 2025 ([Po6]) is cited as in [Po3]. The numbers 6/97 and 2/3 of [Po5, Example 2] come from `targets/cantor-sums-2/audit_hostile_A.md`; both paper auditors saw only the abstract of [Po5].

## Programs (`code/`, unchanged)

- `return_set.py` finds and checks the sets of Proposition 4.2 in exact integer arithmetic (about 1 minute for Q_0, 2 to 3 minutes for Q_1); output in `return_set_output.txt`.
- `check_constants.py` checks all numerical inequalities of the text with rational enclosures; output in `check_constants_output.txt`.

Both paper auditors ran the programs again, with the same output.

## Source files (md5)

| File | md5 |
|---|---|
| `targets/cantor-sums-pisot-2/constructor_A.md` (with errata) | 0494099d981b4212db385cbcba90f511 |
| `targets/cantor-sums-pisot-2/audit_hostile_A.md` | fdefc6ed4f146823502f202b563e5816 |
| `targets/cantor-sums-pisot-2/blind_reconstruction_A.md` | 629b19ac026c473e4b1f8437b01b24df |
| `targets/cantor-sums-2/constructor_A.md` | 7fe4bf875e5467dde921286837b5380b |
| `targets/cantor-sums-2/audit_hostile_A.md` | 4af69dab3463731c204d9215dfb79f19 |
| `targets/cantor-sums-2/blind_reconstruction_A.md` | 89c57137029a715cffcff8cf499358c9 |
| `targets/cantor-sums-pisot/constructor_A.md` | 88f95288014825bf50e4115a508610f6 |
| `targets/cantor-sums-pisot/audit_hostile_A.md` | 13a3bc67dc65f16e4f63b6bada662c7f |
| `targets/cantor-sums-pisot/blind_reconstruction_A.md` | a6aa68777693df2de64bc4f5c737611f |
| `targets/cantor-convolution-explicit-pair/constructor_A.md` | bd6c732b4700af81c6cc425bcab4ccd3 |
| `targets/cantor-convolution-explicit-pair/audit_hostile_A.md` | 57f4ff34b736b22dfb0201994368fa57 |
| `targets/cantor-convolution-explicit-pair/blind_reconstruction_A.md` | 8d4c45b0e5dacfbac54bccb262b605ab |
| `targets/cantor-convolution-integers/constructor_A.md` | 63e1ef05530ffdfec68c262737a222b5 |
| `targets/cantor-convolution-integers/audit_hostile_A.md` | bcab50f5e97d4a5b378a335d995334dd |
| `targets/cantor-convolution-integers/blind_reconstruction_A.md` | ebf83f25ec92d60a48c7a61b210cb359 |
