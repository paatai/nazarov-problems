Curated by Paata Ivanisvili

# STATUS — paper/pv-cauchy-structure

**Status: draft 1, before the paper audits; the results are under check** (05:57 PT, 22 December 2026).

- Title: "The structure of complex measures with vanishing principal-value Cauchy transform". 17 pages, `amsart`.
- Target: `targets/pv-cauchy-measures-2` (problem N054).
- Verification of the results: hostile audit A (`audit_hostile_A.md`, final, 05:35 PT): all claims VALID; fixes F1–F5 concern credit and wording. The blind reconstruction was still running when this draft was written; its report must be compared with the paper.

| File | md5 |
|---|---|
| `main.tex` (783 lines) | d9210f8d80d42ebe313282548f62592e |
| `main.pdf` (17 pages) | a362cc7adf2ec07908a1f31860fcd1db |
| source: `constructor_A.md` (C) | d82e5553463f90e923d39fe1827f0c04 |
| source: `audit_hostile_A.md` (H) | 594e53a61f3379c207df15be2fe5338a |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## New paper, not a new version of `paper/cauchy-pv-zero-density`

1. The earlier paper (20 pages) is final: two paper audits and a third reading. A merger would reopen it and give a text of about 35 pages.
2. The methods are disjoint. There: an entropy inequality, duality and a localized theorem of Radó. Here: a stopping time, the T1 theorem for non-doubling measures, a symmetrized kernel, compactness. The new paper uses only Theorem 1 of the earlier one, quoted as Theorem C.
3. The new main result is about all complex measures with finite maximal Cauchy transform; the vanishing of the principal value enters only at the end.

*Consequence for the earlier paper (for the coordinator to decide; nothing was changed there).* It says in Sections 1.4 and 11 that it is not known whether the structure theorem holds for all complex solutions without atoms. This is now answered. One sentence with a reference to the new paper would be enough. Its Theorem 5 (finite upper density) is contained in Theorem 1 here.

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1, Corollary 1.1 | C Theorem 3 |
| Theorem 2 | C Theorems 1 and 2 |
| Theorem 3, Lemma 8.1 | C Theorem 4, (8.1) |
| Theorem 4 | C Theorem 5 |
| Corollary 1.2 | C Corollary 6 |
| Section 1.3 (earlier work) | C Section 11 with H F1–F3 |
| Lemma 3.1 | C (3.1)–(3.4) |
| Lemma 3.2 | C Lemma 3.1, in the stronger form H O1 |
| Proposition 4.1 | C Lemma 4.1 |
| Lemmas 5.1, 5.2 | C Lemmas 5.1, 5.2 |
| Lemmas 6.1, 6.2, Section 6 | C Section 6, without the error term that O1 makes superfluous |
| Proposition 7.1 | C Proposition 7.1 |
| Remarks 10.1, 10.2 | H S1; H S2 and F4 |
| Remarks 10.3, 10.4 | C Remark 9.5 (b), (a) |

## Fixes of the hostile audit

F1 (Jones–Poltoratski for complex measures on the line), F2 (Nazarov–Treil–Volberg, preprint of 2000, for finite upper density), F3 (Tolsa's Theorems 1.1 and 1.3; finite curvature): Section 1.3 and Remark 10.1. F4 (atoms do not split off as solutions): Remark 10.2; no other text claims this. F5 (numbers in the earlier paper): Theorem C quotes Theorem 1; the blow-up lemma is proved here. O1: used. O2/S3 (unbounded E of finite length in Theorem 4(a)): not included.

## Checked by only one of the two checks so far (complete proofs are in the paper; please check them line by line)

1. Lemma 3.2(a) in the form S >= 0 for every admissible Phi (H O1; rechecked while writing). If it failed, C Lemma 3.1(ii), with an error term, would be enough.
2. Remark 10.1 (H S1), Remark 10.2 (H S2 and the example in F4; rechecked while writing).
3. Remarks 10.3 and 10.4 (C, confirmed by H; they are not among the statements given to the blind reconstruction).

## What a referee should check first

1. Proposition 4.1: N does not depend on inf Phi; hypothesis (iii) is used only for discs centred in F; eps_1 depends on delta only.
2. Lemma 5.2, Step 2: no isolated clusters of mass, because F_0 contains no atoms.
3. Lemma 6.2: the constant c_0 does not depend on delta; order of the choices in Section 6.5: delta, Lambda, eps.
4. Theorem A: special case of the T1 theorem; linear dependence on B by scaling of the kernel.
5. Theorem 4(b), Step 1: exponential integrability with an exponent larger than 1/2.

## Bibliography

24 entries plus the companion paper, all cited. Data checked against Crossref or arXiv, except Ambrosio–Fusco–Pallara, Federer, Mattila's book, Volberg's lecture notes, Melnikov–Verdera and the survey of 2006 (data as in the earlier paper or as commonly given). Opened by the writer: Nazarov–Treil–Volberg (2003; preprint of 2000, Theorems 2 and 3), Jones–Poltoratski (Theorem 1.1), Tolsa's survey, Garcia–Mashreghi–Ross (Theorem 3.1), Martínez-Finkelshtein–Rakhmanov (Definition 3.6, Conjecture 5.13), the problem list of 2008 (Problem 5.1), Poltoratski–Remling (definitions). Not opened: Tolsa 2007 (numbers as in the audit), Federer, Coifman–McIntosh–Meyer, John–Nirenberg, Melnikov, Melnikov–Verdera. Koide's preprint: abstract only.
