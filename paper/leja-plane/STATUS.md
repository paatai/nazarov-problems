Curated by Paata Ivanisvili

**30 December 2026, 10:09 PT: the general question is answered; the paper stays FINAL.** Note added that polynomial growth is false for some uniformly perfect sets in the plane (N162, Main Theorem of the sheet; paper leja-superpolynomial-uniformly-perfect). No theorem or proof changed. Places: the last sentence of the abstract and Section 1.5, question (a). Question (b), the bound ‖w_n‖_K ≤ cⁿn^C, stays open in general. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 c65296729588bff91c93aedaab71d3d0 (before: 1f5c96119bb1bb291c72b1f984697071), `main.pdf` 15 pages.

**30 December 2026, 06:16 PT: a note on question (d); the paper stays FINAL.** Section 1.5, question (d): the answer is yes for every analytic Jordan curve and for two circles that lie outside each other, also without the additional separation; for two nested circles it is open. Source: Corollary 6 of `paper/leja-graphs-cantor`, version 1.1 (final, two independent paper audits; problem N162). One reference added. No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 1f5c96119bb1bb291c72b1f984697071 (before: 6048907a6c6624f7c2afb3ef5cba4fc6), `main.pdf` 15 pages.

**29 December 2026, 19:40 PT: notes on questions (a), (b), (c).** Section 1.5: question (a) is settled for the boundary of a square, for the bent segments and for all outer boundaries that are finite unions of piecewise C^{1,1} curves with convex corners and arcs without cusps; question (b) for the same sets; question (c) is answered with exp(C log⁴n) for all sets with (H) (`paper/leja-planar-sets` (final, passed two independent paper audits; problem N162, `targets/leja-general-2/AUDIT.md`)). Cusps and general uniformly perfect sets stay open in (a). New reference [11] (later numbers moved by one). No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `6048907a6c6624f7c2afb3ef5cba4fc6`, `main.pdf` md5 `121fb55f208d6858876bbd56f7948deb`, 15 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `79d6bd5cac69361be76268524a0f51fe`, `main.pdf` md5 `e597bcbacd65f3cf875361d03a9afbf6`. Other md5 sums in this file are older.

**22 December 2026, 19:35 PT: a note on question (c).** Section 1.5, question (c): the bound is proved for sets whose outer boundary is uniformly perfect and whose equilibrium measure is doubling on it, for example the square, all other Jordan polygons and the bent segments in (a) (`paper/leja-doubling`). In general the question is open. New reference [10]; the later references have moved by one. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `79d6bd5cac69361be76268524a0f51fe`, `main.pdf` md5 `e597bcbacd65f3cf875361d03a9afbf6`, 15 pages. The text before (commit 807d3bcb): `main.tex` md5 `5bd2263e3be08b1728266aa3595c13e1`, `main.pdf` md5 `e9f4dbe21f4fa5c25fcd41ed5b4bd428`. Other md5 sums and page numbers in this file are older.

# STATUS — paper/leja-plane

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *Lebesgue constants of Leja points in the plane: the disc, convex arcs and general compact sets*. Problem N162 (after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607, Section 2). 15 pages, 19 references. 22 December 2026, 07:19 PT.
- Paper audits: `AUDIT_paper_1.md` 6dcd1835fde278bf6c0bb1d6a5d72bca (0 fatal, 1 major, 7 minor), `AUDIT_paper_2.md` 248bedb0ffa820e2e46830fda331d9ad (0 fatal, 0 major, 7 minor). Both read draft 1 (`main.tex` 9768b8df218b76df8e8c6421f9f3c640) completely and independently of each other; every proof was found complete and correct. The major point of audit 1 is a sentence of credit (fix 7 of audit 2): special cases of Theorem 1 that are contained in `paper/leja-complex` were not named.
- Changes against draft 1: `REVISIONS.md` 1c8a850638031bedb4e28941b33435c0.
- Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The merged PDF was read once completely. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` (714 lines) | 5bd2263e3be08b1728266aa3595c13e1 |
| `main.pdf` (15 pages) | e9f4dbe21f4fa5c25fcd41ed5b4bd428 (changes with every build) |

## Deviations from the audits
No point of the audits was left out. Where both audits treat the same point, the texts were combined (`REVISIONS.md`). Two small additions: the sentence on novelty also names the known cases of Theorem 2(ii) (subsets of segments and of circular arcs), and the two problem numbers in open question (d) are in the order of the question.

## Theorems
1. (disc) 𝕋 ⊂ K ⊂ closed unit disc: Λ_n ≤ n^(C_τ) for every τ-Leja sequence, every τ ∈ (0,1], every starting point, nodes allowed inside.
2. (convex arcs, corners allowed, turning ≤ π/4) Key Lemma I_τ ≤ (4/τ²)(D/Δ)^(8+15 log(1/τ)); Λ_n ≤ (4n/τ²)[diam(K)e^(nG(δ))/(τδ)]^(8+15 log(1/τ)); polynomial growth for uniformly perfect K.
3. (general K with Hölder continuous Green function) c^m ≤ ‖w_m‖ ≤ c^m exp(C log² m); Λ_n ≤ exp(C√n log n); C depends only on A, b, τ, c.
4. (same K) the geometric mean of ‖L_(k,n)‖ over k < n equals ‖w_n‖/c^n up to factors n^(±C); all but εN² pairs k < n ≤ N have ‖L_(k,n)‖ ≤ N^(C/ε).

Proposition 5: criterion for polynomial growth, and a necessary bound for the norms. Proposition 6: asymptotics off K, power sums. Proposition 7: the main estimate for Theorem 1.

## Sources and checks
| Statement | Proof in the paper | Source | Checks |
|---|---|---|---|
| Theorem 1 | constructor's proof, Section 6 | `targets/leja-complex-2/constructor_A.md` | hostile audit; blind reconstruction with a different proof; both paper audits |
| Theorem 2 | blind reader's proof (turning ≤ π/4) | `targets/leja-complex-3/blind_reconstruction_A2.md` | for turning ≤ arctan(1/6): two independent proofs; for ≤ π/4: one proof, read line by line by three readers independently of each other (the recorder of the target and both paper auditors), and three independent numerical tests |
| Theorem 3, norms | averages over windows that end at n | `targets/leja-complex-3/blind_reconstruction_A.md` | audit and blind reconstruction of `leja-complex-2`; both paper audits |
| Theorem 3, Λ_n | circles instead of points, Cauchy–Schwarz for the energy | `targets/leja-complex-2/blind_reconstruction_A.md` | same |
| Theorem 4, Propositions 5, 6 | constructor's proofs, two-sided form of the audit; Proposition 6 by Harnack's inequality | `targets/leja-complex-3/constructor_A.md` | audit and blind reconstruction of `leja-complex-3`; both paper audits |

The paper claims nothing beyond the sheet N162.

## What the paper says about novelty and sources
- Known before, with credit in Sections 1.1 and 1.3: subsets of the line (Andrievskii–Nazarov; Pouchol 2026, a preprint); subexponential growth for all nonpolar K (Totik; Taylor–Totik); the disc for τ = 1 with a start on the circle (Calvi–Phung, Chkifa, Ounaïes, Irigoyen); ‖w_n‖ ≤ c^n exp(C√n log n) (Pritsker); averages on the circle (in a proof of Steinerberger); subsets of circles, and τ = 1 with a start in the open disc (`paper/leja-complex`).
- New as far as we know: Theorems 1–4, apart from these cases.
- Not opened in the original by the paper auditors: Saff–Totik, Lemma I.1.8 (standard); Totik 2023, Taylor–Totik 2010 and Götz 2001 were checked by abstracts and by quotations in other papers.

## Not in the paper
- The theorem for sets whose outer boundary is a finite union of disjoint smooth curves and arcs (`targets/leja-smooth-curves`, sheet item (b)). The open questions name only sets that are open according to the sheet, and say nothing about smooth boundaries.
- Larger turning, corners of closed curves, cusps, general uniformly perfect K beyond Theorems 3 and 4 (open).

## Other files changed at the merge
- `paper/leja-complex`: revision 3.5, dated note on the results of this paper.
- Sheet N162: links to both papers.
