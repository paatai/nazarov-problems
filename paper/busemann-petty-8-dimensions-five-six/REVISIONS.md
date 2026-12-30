Curated by Paata Ivanisvili

# Revisions: paper/busemann-petty-8-dimensions-five-six

## Final version (22 December 2026, 16:37 PT), from the two paper audits

- Audited version: `main.tex` md5 87e212088f2806bc0555cbfaa93e617a, `main.pdf` md5 4fd0647aad45b6a1f99e0ba9fb3b0c9c (19 pages).
- Final version: `main.tex` md5 8f570c84e02437fab5b5eb0063975c80, `main.pdf` md5 9db3cab2e179e9b5970f87d3146378fb (19 pages; no warnings, no undefined references, no overfull or underfull boxes).
- Audit 1 (`audit1.md`, md5 8aa5de596b0416c1c44ba3fb69ba1563): ACCEPT WITH FIXES, 14 minor points, texts in `code_audit1/changes.md`. Audit 2 (`audit2.md`, md5 b2000c153ab6eee07861b7436e4f8be6): ACCEPT WITH FIXES, 7 minor points, texts in `code_audit2/changes.md`. Neither audit found an error in a statement or a gap in a proof.
- All points of both audits are applied. No theorem, no proof and no formula number was changed. The merged paper was read once more from the beginning to the end.

| Line | Place | From | Change |
|---|---|---|---|
| 39 | Abstract | audit 2, F1 | the contradiction concerns a solution *in isotropic position* that is not a ball |
| 86 | Section 1.2 | audit 1, 13 | Petty 1955, p. 279, cited for the planar case |
| 91 | Section 1.3 | audit 2, F3 | Fish, Nazarov, Ryabogin and Zvavitch 2011, Section 2, cited for removing the harmonics of degree 2 by a linear map near the ball |
| 220 | Section 3 | audit 2, F2 | Hensley 1980 and Fradelizi 1999 cited for the bounds of type (d) in Lemma 3.1 |
| 377 | Section 5.1 | audit 1, 2 | the superfluous condition λ_b ≤ (n+2)/3 deleted |
| 397 | Section 5.1 | audit 2, F6 | A_p + l_p s_max > 0 for p > 2, with the reason |
| 419 | Proposition 5.1 | audit 1, 1 | b, b′ ≥ 0 instead of b ≥ b′ ≥ 0 |
| 593, 599 | Section 7.1, Table 1 | audit 1, 9; audit 2, F4 | directions of rounding stated; C = 5.5788 for n = 5 |
| 630 | Section 7.1 | audit 1, 3; audit 2, F5 | P is constant on (0, r₀/s_b] |
| 637 | Remark 7.1 | audit 1, 10 | the statement on five multipliers restricted to the cells of Tables 1 and 2 |
| 641 | Section 7.2 | audit 1, 5, 6 | one exception from interval arithmetic announced; "at least eight units" |
| 657 | Section 7.2(4) | audit 1, 4 | the case of an empty minimum |
| 659 | Section 7.2(5) | audit 1, 5 | how `verify6.cpp` computes g, and why this is safe |
| 668 | Section 7.3 | audit 1, 7, 8 | `convert6.py` adds the levels X_j; what the second verification treats in double precision |
| 676 | Section 7.5 | audit 1, 11 | "of the form in its third line" (p = 20) |
| 708 | Section 7.5 | audit 1, 12; audit 2, F7 | `convert_second_n6.py` named |
| References | | both | [FNRZ11], [Fra99], [Hen80], [Pet55] added |

**Programs.** `code/verify5.cpp` and `code/verify_n5.py`: audit 1, point 14 (`code_audit1/strict_covering_n5.diff`): the covering in N and in λ for n = 5 is now checked strictly. Both programs were compiled and run again after the change: outputs unchanged (ALL PROVED; 235 of 235). `code/README.txt`: the description of the second verification agrees with Section 7.3 now. All other files in `code/` are unchanged.

**Where the audits are not followed literally.**
1. F1: "contradictory for a solution in isotropic position that is not a ball" keeps the order of the old sentence; audit 2 proposed the same content in another order.
2. Table 1, C for n = 6: audit 2 asked for 8.7183 (nearest value). The rule of audit 1 is used (C upward, g₁ downward, stated in the text), so 8.7184 stays and the value for n = 5 becomes 5.5788. With these numbers (6.2) stays true.
3. For the points found by both audits (P on (0, r₀/s_b), the converter script) the shorter text, that of audit 1, was taken.

## 29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public

The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `ba77ecb406bc16c2a42f2ff437a29dbf`, `main.pdf` md5 `4d5b8d658b0d95e0c5fb1c25eab87439`, 19 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `c1d824ec9bba8685cc1ae128e4aa1d2a`, `main.pdf` md5 `1c926ffcf31db66b6a77ac010d53da9a`.
