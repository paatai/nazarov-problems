STATUS: IN PROGRESS (paper auditor 1; started 2026-12-07 20:40 UTC; last save 20:50 UTC).

# Paper audit 1 — `paper/leja-complex/main.tex` (md5 ec66bcd9bb0309b8a33145205486b6a7)

Author: Curated by Paata Ivanisvili. Role: paper auditor 1 of 2 (independent; `AUDIT_paper_2.md` not read).

Scratch: /tmp/la1 (build, downloaded sources) and `paper/leja-complex/code_audit1/` (independent checks).

## Duty 6 — build, PDF, metadata, names

- `main.tex` md5 is ec66bcd9bb0309b8a33145205486b6a7, as required.
- Three pdflatex passes on a copy in /tmp/la1/build: all exit 0. The log has no LaTeX or package warnings, no undefined references or
  citations, no "Rerun" request, and no overfull or underfull boxes.
- The rebuilt PDF has 15 pages and the same size (465273 bytes) as the committed `main.pdf`. A byte comparison shows that the two files
  differ only in `/CreationDate`, `/ModDate` and the trailer `/ID`; `pdftotext -layout` output is identical. So the committed PDF matches
  the source.
- `pdfinfo`: Title "Polynomial Lebesgue constants for Leja points on circles and discs via a Moebius transfer"; Author "Curated by Paata
  Ivanisvili"; Creator and Producer empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. It prints as "Curated by Paata Ivanisvili" on p. 1 and in the running
  heads; there is no affiliation, address or e-mail.
- The sentence "This work was done with Grok Bot and Cursor agents." is the last text before `\begin{thebibliography}` (under the
  unnumbered heading "Acknowledgments").
- A case-insensitive search of `main.tex`, the PDF text, `STATUS.md` and `code/` finds no other company, lab, product or agent names.
  `code/` and `STATUS.md` name the open-source libraries numpy and mpmath, which are not company products.

Verdict: PASS.

## Duty 5 — numerics

- Reran `code/checks.py` and `code/lebesgue_table.py` (single-threaded) in /tmp/la1/code. Both outputs are byte-identical to the
  committed `code/checks.txt` and `code/lebesgue_table.txt`. Run times are 2.1 s and 6.8 s, as stated in §8.
- Every number quoted in the paper that comes from these files was compared:
  - Table 1: all 56 entries agree with `lebesgue_table.txt`. The row "arc |θ| ≤ 3, Leja, x_0 near 1" is the script's "x0=mid" row; the
    three other arc rows are its "x0=end" rows.
  - §8, Theorem C: |Q(a)| ∈ [0.700, 7.549], so "[0.70, 7.55]" (and "between 0.7 and 7.6" in Remark 6.1) is correct. The inequality of
    Theorem C(ii) holds with a large margin in all nine cases.
  - §8, Möbius transfer: max log-error 5.36·10⁻¹³ (< 6·10⁻¹³); max of log I_τ(y) − log I_τ(φy) is 2.2·10⁻¹⁶.
  - Remark 7.10: log I_1 = 4.0209, 6.2468, 8.0038, 8.8822 at q − 1 = 88, 986, 6764, 17710; log I_1/log q ∈ [0.8958, 0.9080] for
    54 ≤ q − 1 ≤ 17710; the optimal compositions are the Zeckendorf digits in all listed cases; min_{N≤10⁵} P_N^{1/z(N)} = P_1.
  - Remark 7.9: min_{N≤21} P_N^{1/z(N)} = P_1 = 1.86406… in 50 digits.
  - Corollary 7.6: P_1 = 1.864064…, P_2 = 2.518315…, P_1² = 3.474737….
- Small inconsistency (not in the paper): the docstring of `code/checks.py` says "about 15 s"; the script runs in about 2 s, as the paper
  and `STATUS.md` say (optional O-item below).

Verdict: PASS (evidence only; nothing numerical is used in a proof).

(Duties 1–4 and 7 follow.)
