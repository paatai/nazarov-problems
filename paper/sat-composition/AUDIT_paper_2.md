# AUDIT_paper_2 — paper/sat-composition/main.tex ("Strongly asymptotically Toeplitz composition operators")

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read).
Status: IN PROGRESS (saved incrementally; verdict provisional until the end).

## Progress log

1. Referee pass from the paper alone: done. All proofs of Sections 2-7 re-derived line by line; no mathematical gap found so far.
2. Companion paper (`paper/wat-conjecture/main.tex`, compiled in /tmp to read label numbers): Lemma 2.2, Lemma 4.1, (2.1),
   Section 2.2, Remark 5.6, Example 7.2(b), Example 7.5 and Lemma 5.1 all exist under those numbers and say what is attributed.
3. Clean build in /tmp: 3 pdflatex passes, exit 0, no warnings, no undefined references, no overfull boxes, 13 pages.
   PDF Author = "Curated by Paata Ivanisvili"; Creator/Producer empty. The text of the repository PDF is identical
   (pdftotext diff) to the fresh build.
4. DOIs: all 11 resolve via Crossref to the cited works, with matching volume/issue/pages/year.
5. Nazarov-Shapiro preprint dated 1 Dec 2005 (author's site, /tmp only): quote of the outline verbatim on p. 2 (but it is in the
   unnumbered Introduction, not "Section 1"); Prop 3.1, Prop 3.2, Thm 3.3, (17), Thm 3.4, Thm 2.2, Section 2 Remark (c) and
   the p. 15 definition of the sup norm all match; the proof of Thm 3.4 uses the bound only on J_1 (pp. 17-18).
6. Shapiro 2010 survey (author's offprint, /tmp only): definition on p. 136 and quoted sentence on p. 137 verbatim.
7. Numerics (`code_audit2/spot_checks.py`, `code_audit2/theoremA_check.py`, single-threaded, evidence only): closed form (8.12)
   matches quadrature to 1e-30 and the antiderivative is verified symbolically; min g = 4 - pi at pi/2, g < pi; Herglotz beta
   equals (w/2pi) g; w* = 1.4178 with the maximum of |phi_w'| attained off E_0; Table 2 predictions reproduced to 5 digits;
   Table 1 predictions and the Example 8.9(b) closed form reproduced; Corollary 8.6(c) holds on 300 random Blaschke products;
   independent S_n computations converge to arccos|a|/pi (|a| = 0.5, 0.8) and, for phi_4, S_n minus the off-E mass is
   0.10657 at n = 1024 and 4096 against the prediction 0.10652.
8. Novelty: the 2023 weighted-composition paper (LMMN) has no arXiv version; its publisher text, the zbMATH review and the
   co-author's thesis PDF were not accessible (the thesis abstract lists three other articles). Only the abstract was read.
