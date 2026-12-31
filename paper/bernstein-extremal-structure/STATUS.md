Curated by Paata Ivanisvili

# Status — paper/bernstein-extremal-structure

**Status: FINAL** (21 December 2026, 16:24 PT).

**Dated note, 30 December 2026, 19:52 PT (the paper stays FINAL).** Three unrefereed deposits of E. Ercan (31 December 2026, 02:45 UTC; DOI 10.5281/zenodo.25819859, 10.5281/zenodo.25819867, 10.5281/zenodo.25819895) overlap with this paper. They are later and independent of it, and they do not refer to it.
A new paragraph "Note added on 30 December 2026" at the end of Section 1.4 says so, with three new references [5], [6], [7]; the numbers of the references after [4] increase by 3 (the references [6] and [12] named below are now [9] and [15]). Overlap: Theorem 1.2 (representation by the conformal map), Theorem 1.3 (uniqueness, there for symmetric maps with a stronger normalization), Theorem 1.7.
New there: for a given error above the minimal one the function with the alternation property is unique, and for p = 1 the function u is increasing (Question 2 of Section 10.3 for p = 1). The statements were read in the texts; the proofs were read only in part and not checked.
No theorem, proof or number of a statement changed. The note was not read by the paper auditors. `main.tex` md5 `3f9deff541bf69bdbbd51897da04f12b` (before: `21f017d89147498db1ba82a7636f3c3d`), `main.pdf` md5 `fc27a2237fad05f8310ee1624f370053`, 18 pages. Build: three runs, no warnings, no undefined references, no overfull boxes.


- Target: `targets/bernstein-extremal-structure` (problem N155, Conjecture 7.1 of Nazarov–Peherstorfer–Volberg–Yuditskii, arXiv:0903.3652).
- Paper: "The structure of the extremal entire function in Bernstein's approximation problem for |x|^p", author line "Curated by Paata Ivanisvili", 18 pages.
- Verification of the content: `targets/bernstein-extremal-structure/AUDIT.md` (hostile audit A: VALID WITH FIXES; blind reconstruction A, level 1: VALID;
  verdict VERIFIED).
- Two independent paper audits of draft 1 (`main.tex` md5 c45c6a73aef07a2cc55b71aea1836215): `AUDIT_paper_1.md` (md5 19ec72cf54fd147446a37cea639c6638), ACCEPT WITH FIXES, fatal 0, major 0, minor 8;
  `AUDIT_paper_2.md` (md5 30e86d79c491126e1f34a971918aa5d7), ACCEPT WITH FIXES, fatal 0, major 0, minor 8. No error in a theorem or in a proof was found.
- Applied fixes: all of M1–M8 (audit 1) and m1–m8 (audit 2): [p/2], E and the constant L explained, arcsin extended in Section 4, credit and the new references [6] and [12], Remark 3.4 deleted,
  Remark 9.3 clarified, wording. M8 is used without its numerical clause, as an open question; the optional text of audit 2 (its Section 8, item 1) is not in the paper.
- Files: `main.tex` (md5 21f017d89147498db1ba82a7636f3c3d), `main.pdf` (md5 aadb8710a97f6eadb5c41cf16805476c, 18 pages, one TikZ figure inside `main.tex`), `STATUS.md`.
  Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes; auxiliary
  files deleted.
- The map and the deviations below hold for the final version. The last two sections describe draft 1 (before the audits).

Short names of the sources: **C** = `constructor_A.md` (md5 bf0dca89…), **B** = `blind_reconstruction_A.md` (md5 270e7333…), **H** = `audit_hostile_A.md`
(md5 fd700fe9…), **S** = `problems/N155-*/problem.tex`.

## Map of the numbered statements

| Paper | Statement in the sources | Proof that is used in the paper |
|---|---|---|
| Definition 1.1 | B §0 (definition of a solution), C §2 | – |
| Theorem 1.2 (structure) | C Theorem 1(b)–(e), and u(x) > x from C Corollary 6; B B2, B3; S item 1 | §9.3: limit from Prop. 9.2; (b) Lemma 5.3; (c) Prop. 6.1, region as in C §10, u > x as in C §10; (d) Lemma 5.2 |
| Theorem 1.3 (uniqueness) | C Theorem 2; B B4; S item 2 | §9.4: B §5 (symmetry from Prop. 7.1(b), then Prop. 8.3) |
| Theorem 1.4 (classification) | C Theorem 3; B B5 with the remark at the end of B §6; S item 3 | §9.5: existence as in C §12 (index j_0(m)), uniqueness as in B §6 |
| (1.9) (minimal L) | C §15; S | from Theorem 1.4 |
| Proposition 1.5 (printed equation) | C Theorem 4; B B6 | §9.6: C §13 |
| Theorem 1.6 (alternation points) | C Corollary 6; B B8 | §9.7: B §8 |
| Theorem 1.7 (alternation does not characterize F) | C Corollary 5; B B7; S item (b) | §9.8: B §7 |
| Theorem 1.8 (sufficient condition) | C Proposition 9.3 and the last sentence of Corollary 5; B B7 (last sentence); credit: H F2 | §9.9: Prop. 8.3 |
| Lemma 2.1 (lifts through cos) | C 3.3; B Lemma 5 | B |
| Lemma 2.2 (elementary properties) | B Lemma 0; bound (2.4): C 3.4 | B for (a)–(c), C 3.4 for (2.4) |
| Lemma 2.3 (from ψ to an entire function) | B Lemma 1; C 11.2, 12.1, 3.6 | B, with the growth bound (2.4) |
| Lemma 2.4 (Descartes) | C 3.1; B Lemma 2 (finite sums only) | B |
| Lemma 3.1 (two families) | B Lemma 3; C Lemmas 4.2, 4.3 | B |
| Lemma 3.2 (argument principle) | C Lemma 4.1 (variable t = z²); B Lemma 4 | C, written in the right half-plane |
| Lemma 3.3 (comparison with arcsin) | B Lemma 5; C Lemma 7.1, Step 1 | B |
| Proposition 4.1 (scaling limit) | B Lemma 6; C 5.3, 6.1, 6.2, 7.1 | B |
| Lemma 5.1 (signs give v → 0 or π) | C Lemma 8.1, with the correction H F1 | C |
| Lemma 5.2 (expansion at infinity) | C Lemma 8.2; B Lemma 7, (4) and (5) | decay as in C, derivative and expansion as in B |
| Lemma 5.3 (univalence) | B Lemma 8; C 3.2, 6.1(iii), 6.2 | B |
| Proposition 6.1 (monotonicity) | C §10, (10.1)–(10.3); B Proposition 9 | C (shorter than the comparison with hyperbolas) |
| Remark 6.2 (hyperbolas) | B §4 (geometric meaning of v' > 0) | – |
| Proposition 7.1 (same L) | B Lemma 10 | B |
| Lemma 8.1 (zeros between sign changes) | C Lemma 9.2 | C |
| Lemma 8.2 (Jensen) | B Lemma 11; C Lemma 9.1 | B |
| Proposition 8.3 (characterization) | C Proposition 9.3; B Lemma 11 | C and B (same argument) |
| Lemma 9.1 (upper bound for E_n) | C Lemma 5.1; B §9 | C |
| Proposition 9.2 (Bernstein, Lubinsky; choice of ψ_0) | C Theorem 1(a), §9; B B1, §9 | B |
| Remark 9.3 (Akhiezer's condition) | H F2, F3; S item (c) | H, with the comparison written out |
| (10.1) (nonlinear equation) | C §13; S, precise restatement and item (iii) | – |
| Remark 10.1 (corner at 0) | C Remark 9.4 | C |
| §10.2 (numbers), Figure 1 | C §14, `code_A/`; H §5, F5, `code_audit_A/second_branch.py` | numerical, not used in the proofs |
| §10.3 (open questions) | C §15; S "What remains" | – |

## Deviations from the sources

1. Theorem 1.4 is stated for the radial normalization ψ(iy)/(iy) → 1 (Definition 1.1). C has ψ(z)/z → 1 in the closed half-plane; the stronger form is the
   remark at the end of B §6. The relation ψ(z)/z → 1 in the closed half-plane is a conclusion in the paper.
2. **Remark (a) of Lubinsky (2007).** H F3 and S say that Lubinsky's remark "this limit apparently fails" is wrong. In the author's version the condition is printed
   with e^{2y} in place of e^y (the form for exponential type 2, which is the normalization of Section 3 there). As printed, for type 1, it does fail; the
   correct condition of Akhiezer for type 1 has e^y and holds. Remark 9.3 says this precisely. The sheet has been corrected in the same way (`code_audit2/sheet_fixes.diff`).
3. **Bibliography.** (a) Bernstein 1938: Math-Net gives pages 169–190 (S: 169–180); Lubinsky's papers cite pp. 181–190 for the French version. (b) Bernstein
   1914: the title is "… de degrés donnés" (Crossref; S: "des degrés"). (c) Peherstorfer–Yuditskii is published: J. Math. Phys. Anal. Geom. 3 (2007), no. 1,
   95–108; Theorem 7.1 is cited from the arXiv version. (d) Akhiezer, Engl. transl.: pages 1–30 as in H and in Lubinsky's paper; Crossref has 1–31, but the next article
   of the volume starts on p. 31. The data of S in (a)–(c) are those before the correction of the sheet on 21 December 2026.
4. Remark 9.3 contains one short justification that is not in the sources: the points y_k are separated (Bernstein's inequality), so that Akhiezer's function Ω is
   of exponential type.
5. Lemma 3.3: the maximum principle with the exceptional point ∞ is proved with the function log|z + 2| instead of a citation.
6. Section 10.2 gives fewer digits than C §14 (only digits on which the two methods agree).
7. The two slips in the printed text of the conjecture (letters φ/ψ, right-hand side) are explained in §1.2, the third one (kernel) in §10.1.

## Bibliography check (2026-12-21)

Crossref: NPVY, Lubinsky 2007, Bernstein 1914, Eremenko–Yuditskii 2007 and 2012, Lubinsky 2017 (pp. 219–238), Varga–Carpenter, Garnett, Akhiezer (translation).
Math-Net: Bernstein 1938. Repository of Kharkiv University: Akhiezer 1965 (full text; Theorem 1 read, p. 113). Journal page and arXiv: Peherstorfer–Yuditskii. Boas: volume
data from the review of the book in Crossref; Theorem 6.2.4 as in B. The quotations from NPVY were compared with the TeX source of arXiv:0903.3652v1, those from Lubinsky (2007)
with the author's version of November 14, 2005; Problems 2.1 and 2.2 of Lubinsky (2017) with the author's version.
Added after the audits: Eremenko–Yuditskii 2011 (arXiv:1008.3765, journal data 114 (2011), 285–315) and Ortega-Cerdà–Radchenko–Seip (arXiv:2612.21879, abstract and introduction read).

## Checks of the draft

- Own numerical test of the transcribed formulas (30-digit arithmetic, outside the repository, evidence only), for p = 1/2, 1, 3, 3.7, 5.3 and m = 5, 6 or 7, both families: signs and
  alternation in Lemma 3.1, number of zeros ℓ in Lemma 3.2 (c = −0.93, 0, 0.6), inequality (3.4) at 12 random points, the identity in Remark 3.4 of the draft (now deleted; agreement to 10 digits or more), and, for family I,
  formulas (6.2)–(6.4) for the scaled polynomials with W ≥ p and v' > 0. All checks passed.
- Names: the Acknowledgments subsection contains exactly the disclosure sentence of `targets/ROLES.md`; no other names of tools or companies.

## What an auditor should check first

1. Proposition 7.1, Steps 2–4 (Laurent polynomial, behaviour at 0 and at ∞); the uniqueness in Theorems 1.3 and 1.4 rests on it.
2. Lemma 8.2 (the coefficient 1 − 2a of log k) and Proposition 8.3.
3. Lemma 3.1 for family II (position of the defect) and the step j_0(m) → ∞ / constant in §9.5.
4. Lemma 5.1 (transfer of the lower bound for S(R) to the axis) and Lemma 5.2 (uniformity up to the real axis).
5. Remark 9.3: the statement of Akhiezer's theorem and the comment on Lubinsky's Remark (a).

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 babf2aac0bf0f4012599cb17abbb2c7b). Verdict: **CONFIRMED**. Corrections applied: none.
