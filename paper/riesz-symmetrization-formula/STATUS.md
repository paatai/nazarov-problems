Curated by Paata Ivanisvili

# STATUS: paper/riesz-symmetrization-formula

**Status: DRAFT, paper audit pending**

"An exact symmetrization formula for Riesz kernels". **Version 1.0**, 30 December 2026, 10:34 PT. A note of 3 pages, 5 references, `amsart`. Problem N041 (background; it settles nothing there; N041 stays PARTIAL). Target `targets/riesz-near-planes`, Part 2.

| | |
|---|---|
| `main.tex` | md5 `d0051a2b2f09796137b5931abc5628b3` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes |
| Source of Theorem 1.1 | `targets/riesz-near-planes/constructor_D6_audited.md`, Theorem A (hostile audit VALID, blind reconstruction PROVED at level 1) |

**What is new.** Theorem 1.1: for every s > 0 the sum of the products K(x−y)·K(x−z) over the vertices of a triangle is an integral over an ideal triangle of the hyperbolic plane. The formula is new as far as the hostile auditor's search shows (Melnikov: s = 1; Prat: two-sided bounds for 0 < s < 1; Mateu, Prat, Verdera and Farag: change of sign for s > 1).

**For the paper auditors: points to attack first.** (1) Corollary 1.2(b): the two-sided bounds of Prat from the formula; written by the integrator, read by nobody else (300 random triples agree). (2) Corollary 1.3: finiteness of the integrals; written by the integrator. (3) The credits in Section 1: exact statements of Prat, of Mateu, Prat and Verdera, and of Farag. (4) Is the formula, or an integral over the hyperbolic plane of this kind, known?
