Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss-different-weights

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1.1, 29 December 2026, 23:23 PT).

**31 December 2026, 08:25 PT: note on later results; the paper stays FINAL.** Section 8, items 2 and 4, is treated in `paper/sparse-information-loss-different-weights-2`, Corollaries 2 and 4 (sheet N028). No theorem, no proof and no number changed; the version number and the date on the first page stay. **The new text was not read by the paper auditors.** Exact text: below. 37 pages. `main.tex` md5 `c019930f9a290518897f40172a0bf2eb` (before: `513f8e839c9961f21f94cf74cfc9e65b`), `main.pdf` md5 `9953f0a4b32f022b1b1b1c8b4cca7b74` (before: `c0ebb7b173299ee51c42829c1d2afdea`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

1. Section 8, after the note of 30 December 2026, added: "(Note added on 31 December 2026. A second part of this paper treats items 2 and~4; see the problem sheet N028 of this project. It gives the best power of $N_2(\vw)$ for $m\ge3$, and for $m=2$ if $\pmin\le2$ or $n=1$ (computer-assisted for $m=2$, $n=1$, $\pmin>2$). It gives the best exponent in item~2 for $m\ge5$, and for $m=3$ and $m=4$ under conditions on the $p_i$.)"

**Dated note added.** 30 December 2026, 03:07 PT: one note at the end of Section 8 ("What is not treated here") on bilinear operators on the line with one bounded function without weight, and one reference at the end of the list. No theorem, proof or number changed. Now `main.tex` md5 513f8e839c9961f21f94cf74cfc9e65b, `main.pdf` md5 c0ebb7b173299ee51c42829c1d2afdea (the values in the table below belong to the version before).

"Multilinear sparse operators and multilinear Riesz transforms with different weights". 37 pages. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14). Record: `targets/sparse-information-loss-5B/AUDIT.md`.

| | |
|---|---|
| `main.tex` | md5 ed55929528a628bc930afb06a1835228 |
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 3 cosmetic), md5 140dec0f1b9eb9e18061dbb484e10715 |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 5 cosmetic), md5 3db133d05ed7de15f157757628521b8e |
| audited version | 0.4, md5 c14e48111f676bf84d4f62ddff938e4b |
| source of the proofs | `constructor_B.md`, md5 d783d3b0ce14e9d7b3d3c949bb4fdaab |
| hostile audit | Theorems 1, 3 VALID, Theorem 2 VALID WITH FIXES (md5 6f1f4076236b09a3fbf8d61d6d6a7ee0) |
| blind reconstruction | Theorems 1, 2, 3 and Corollary 4 PROVED, level 1, all upper bounds with one logarithm; finished 29 December 2026, 23:06 PT (md5 e23309664b7edd93103208079a0a87dd) |

**Checks.** All claims (Theorems 1 to 3, Corollary 4) have passed the hostile audit, the blind reconstruction and both paper audits. The hostile audit had higher powers of the logarithm in Theorems 1(b), 2(a) and 3; the single logarithm is confirmed by the blind reconstruction and by both paper audits.

**Upper bound in Theorem 3 (Claim 7).** The blind reconstruction gives a second proof of the statement as printed, with another auxiliary function for i = 1, 2 and its own programs; see Remark 6.7. When this version was made, these programs were run again with the same output, the properties of the auxiliary function were tested in floating point by separate code (`code_audit1/own5.py`), and Sections 14 to 18 of the reconstruction were read once. This is not an independent audit of the second proof.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes. The numbers of all theorems, lemmas and equations are those of version 0.4; Remark 6.7 is new.

## Fixes (merged by the first paper auditor)

| Fix | Place |
|---|---|
| 1-M1: the symmetric form with m+1 weights is due to Lerner and Nazarov; symmetry of the characteristic: Li, Moen, Sun | Section 1.4 "This project"; Section 1.5, first line |
| 1-M2: proof of the bound for √Π on abs(y) = 6/5 | Section 6.2, before (6.5) |
| 2-1: 𝓕 is the smallest set with the two properties | Lemma 2.2 |
| 2-2: the two principal values of the adjoint operators agree | end of the proof of Lemma 6.3, (E3) |
| 1-C1, 2-3: [ML, Theorem 1] is for m ≥ 3; 1/(mp) is a supremum | end of Section 1.3 |
| 1-C2: new meaning of τ_R | Section 6.4, before (6.13) |
| 1-C3: the ratio ς is now called ε_1; the signs keep ς | Sections 5.1–5.3, Lemma 6.5 and the line after it |
| 2-4: Section 5.3 instead of 5.2 | Section 6, first paragraph |
| 2-5: the ε of Step 5 | Lemma 6.4, Step 4 |
| 2-6: two meanings of κ_0, θ_* | Section 6.4, (c) |
| 2-7: no change of the text; see "Warning" | – |

Small optional points of the reports, taken because both readings support them: "in general" in Section 8, item 1; [LL, Corollary 2] in Remark 6.6; the places of Theorem 1(d) and Corollary 4 in Section 1.6; the remark on case (γ) after (6.13). Not taken: the principal cubes of Muckenhoupt and Wheeden (a new reference that nobody opened); the factor 3 instead of 6 in Section 2.4; the value C_* = √π for all m; the comparison with one weight for n = 1, m = 2; unused equation numbers.

**Warning (audit 2, issue 7).** Section 1.4 quotes [MSR, Section 1.4] in its final version (`paper/sparse-information-loss-multilinear/main.tex`, md5 a7fe03fe42e3dea4f53a186463b12eaf). An older draft must not be copied over it.

## Version 1.1

One change against version 1.0 (29 December 2026, 23:12 PT, never in the repository): Remark 6.7 on the second proof. No theorem changed; Theorem 3 had one logarithm in both inequalities since version 0.4.

## Older record (version 0.4, 29 December 2026, 21:56 PT)

Integrated by the reader who also made the hostile audit. New against the audited text: the fixes of the hostile audit; one logarithm in the upper bounds of Theorems 1(b), 2(a) and 3 (idea of the blind reconstruction: one family with a larger Carleson constant); Corollary 4; Sections 1.4–1.6; Appendix A with interval arithmetic. Both paper audits read these parts with special care and found them correct. Claim 8 of the target is not in the paper; see `paper/multilinear-llogl`, Corollary 2.

Continuation (30 December 2026): `paper/sparse-information-loss-different-weights-2` treats the cases that Theorem 2 leaves open for m ≥ 3 and p_min > 2, and the power of the norm. This paper (Part I) is not changed.
