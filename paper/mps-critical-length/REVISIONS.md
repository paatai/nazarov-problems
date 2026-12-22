Curated by Paata Ivanisvili

# REVISIONS — paper/mps-critical-length

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 | 6d047395bc81ce169a2a550347a67da7 | 658 lines, 14 pages; read completely by both paper auditors |
| **final** | ce163593cbfa70fa2cc21dce4a97a8a0 | 658 lines, 15 pages; this version (06:12 PT, 22 December 2026) |

## Changes against draft 1

A1 = `AUDIT_paper_1.md` (I1–I6, `code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (M1, m1–m5, `code_audit2/fixes.diff`), N = found while the merge was prepared, in neither audit. These are all changes.

| Place | Change | Source | Text used |
|---|---|---|---|
| Abstract; Section 1.1, last paragraph; Section 9, after Question 9.2 | "if the arguments of the nonzero coefficients lie in a fixed arc of length less than π"; before: "if the coefficients lie in a half-plane". Theorem 1.7 bounds the integral by ΣRe(ω̄a_j)/j, and for real coefficients of both signs this is 0 | A1-I1, A2-M1 | A2 ("nonzero": the number 0 has no argument) |
| Abstract | "on intervals of every length that are centred at 0"; before: "intervals of every length". The condition on the arguments is not invariant under translations in t; for λ_j = j, a_j = 1 the integral over [¼, ¾] is at most √2/2 for all N. Both audits had kept the old words | N | — |
| Section 1.2, before Corollary 1.4 | the survey [JS, Section 5, Question 3] asks for a quantitative version; an argument of Haraux gives an explicit L² bound | A1-I3 | A1, with [JS, Section 2.3] in place of [JS, Corollary 2.6]: the corollary only states that a constant exists, the explicit constant is in the lines after its proof |
| After Theorem 1.7 | real coefficients of both signs satisfy the hypothesis with ω = i, but then the right-hand side is 0; by Remark 9.1 it is enough to answer the question for them | A1-I1 (3), A2-m1 | merged: first half A2, reference to Remark 9.1 from A1 |
| After Theorem 1.7 | one sentence with the example for [¼, ¾] | N | — |
| Section 1.4, Bonami–Révész | how their Theorem 5 gives the assertion: exponent 1, gaps at least 2, the set ¼ < \|t\| < ½, then t replaced by t/2 | A1-I4, A2-m2 | merged |
| Section 1.6, last paragraph | "For Theorem 1.7 all u_k can be taken equal"; before: "For coefficients in a half-plane all u_k can be equal" | N, follows from A1-I1 = A2-M1 | — |
| Section 1.7 | credit: on intervals longer than the density, biorthogonal functions with quadratically decaying Fourier transforms occur in the proof of Kahane's theorem [Ka, Lemme 6] (compared with p. 304 of the source) | A1-I2 | A1 |
| Remark 9.3 | "all integers in [−δp, p+δp] are removed"; before: "all integers at distance at most δp from S" (compared with the script) | A1-I5 | A1 |
| Bibliography, [BR] and [We] | "numbering as in the arXiv version" | A2-m3 | A2 |
| `code/free_points.py`, `code/cleared_zones.py`, first line | "Evidence for Remark 9.3"; before: "the remark on critical chains (Section 8)" | A1-I6, A2-m4 | A1 |

A2-m5 and the same change of A2-M1 in the other paper: see `paper/mps-inequality/REVISIONS.md`, "Version 4".
