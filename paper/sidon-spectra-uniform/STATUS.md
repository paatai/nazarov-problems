Curated by Paata Ivanisvili

# STATUS — paper/sidon-spectra-uniform

Status: DRAFT, paper audit pending

"A uniform Zygmund theorem for Sidon sets". Version 1.0 (draft 1), 29 December 2026, 16:52 PT. 16 pages, 32 references, `amsart`. Problems N132, N233, N127. Target: `targets/sidon-spectra-uniform`, Part A.

| File | md5 |
|---|---|
| `main.tex` | `2a92be889fbbec1660e439e2b55c42c9` |
| `main.pdf` | `31094cdd92d4caaacad7f99c64431f4a` (contains a time stamp, changes with every build) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes. Only `main.tex` and `main.pdf` are kept.

## Sources (folder `targets/sidon-spectra-uniform/`)

| File | md5 | Used for |
|---|---|---|
| `constructor_A.md` | `e1336b58edd164d869075b03a0eebc67` | statements; the argument with small shifts (Step 3), the largest approximable zero set |
| `audit_hostile_A.md` | `aca7446817cdd8bf77cf53fc860e2c26` | all fixes; Sections 1.7, 1.8, 1.9 (examples, second proof, random spectra with B log n terms) |
| `blind_reconstruction_A.md` | `85ef825c4a021e74dbc8d68dc0d53193` | dimension bound, limit objects without nonstandard analysis, Sidon facts, by-product 6 |
| `blind_statements_A.md` | `63857fa1843f7e02ee0c4b9e263b6c81` | statements A1–A5 |

## Which statement was checked by whom

| Paper | Target | Checked by |
|---|---|---|
| Theorem 1.1 | Theorem 1; A1, A2 | hostile audit (two proofs); blind reconstruction (own proof) |
| Theorem 1.2(b) | Theorem 2; A3 | hostile audit; blind reconstruction |
| Theorem 1.2(a) | by-product 6 of the blind reconstruction (its Section 13) | blind reader and the writer; not seen by the hostile auditor in this form |
| Proposition 3.1 | Proposition 2 of the blind reconstruction; it replaces Step 2 of the constructor | blind reader (proof, numerical test), the writer line by line |
| Lemmas 4.1–4.4 | Lemmas 3–6 of the blind reconstruction; Step 0 of the constructor | blind reader; shorter proof of Lemma 4.1 and uniform form of Lemma 4.3 by the writer |
| Proposition 5.1 | Step 3 of the constructor; Theorem 7 of the blind reconstruction | hostile audit (this argument); blind reader (another argument) |
| Section 5.2 | Step 1 of the constructor; Section 7 of the blind reconstruction | both; the version in one real variable by the writer |
| Lemmas 6.1–6.4 | Lemmas 8–11 of the blind reconstruction | blind reader, the writer |
| Proposition 7.1(a) | example in Theorem 2 | hostile audit (arcs, dilates); Fejér means and Boolean combinations by the writer |
| Proposition 7.1(b) | example (3) of the constructor (Hadamard spectra, ratio ≥ 3) | hostile audit for that case; all Sidon spectra: only the writer |
| Corollary 1.3 | A4 | hostile audit; blind reconstruction |
| Corollary 1.4, Lemma 8.1 | Section 1.9 of the hostile audit | the auditor (proof); the writer line by line |
| Corollary 1.5, (8.1) | – | only the writer; the inequality is Bonami's |
| Section 9.1 | Remark in Section 5 of the blind reconstruction | blind reader, the writer |
| Example 9.1 and the text after it | A5; Section 1.7 of the audit, Section 13 of the blind reconstruction | both |
| Section 9.3 | Section 1.8 of the hostile audit | the auditor (proof); the writer, who also read the quoted parts of Wang's preprint |

## Points that a paper auditor should attack

1. Proposition 3.1, Step 1: the count of the large diagonal elements (almost disjoint translates Λ_l − v_i) and (3.3). Step 2: every component has at most k elements. All constants.
2. Lemma 4.3: one number D for all Z′ ⊂ Z with μ(Z∖Z′) ≤ κ. This is what makes the short proof of Proposition 5.1 possible.
3. Proposition 5.1: the choice of c and of the shifts (5.1), and the use of the largest set Z_f.
4. Section 5.2: convergence of the integrals for functions with two jumps; density of polynomials; (5.2) for H_f.
5. Theorem 1.2(a) in the general form, Proposition 7.1(b) and Corollary 1.5: they had fewer readers, see the table.
6. Section 8.2: the uniform form of Pisier's theorem (gluing in a direct sum), and the exponents in Lemma 8.1.
7. Section 9.3 rests on an unrefereed preprint (Wang, 28 December 2026). Nothing else depends on it. Check (9.1) against Section 3.4 of that text, and the last statement (no elements of small order in place of connectedness).
8. Section 1.5: completeness and wording of the comparison with the literature. The words "as far as we know" rest on the searches in Section 5 of the hostile audit and on a few more searches of the writer on 29 December 2026. They led to Déchamps-Gondim 1972, who quotes Bonami's theorem for a single set E.

## Literature opened by the writer

Bourgain 1983 and 1985 (Numdam, complete), Kahane arXiv:0709.4386 (complete), Rudin 1960 (Theorems 3.1 and 3.6, scan), Bonami 1970 (statements of Chapters II, III, IV), Hare 1988 (introduction, Theorems A and B, Lemmas 2.1 and 2.2; the constant of Lemma 2.2 depends on an open set that depends on the spectrum and on the set, so it is not a uniform estimate), Déchamps-Gondim 1972 (Numdam, Sections 1 and 6 with Remarque 6.2), Nazarov 1993 (author's English text: Theorems 1.4, 3.6, Corollary 3.7 and the remark after it), Nazarov–Nishry–Sodin arXiv:1301.0529 (introduction, Theorem 1.1), Wang (complete), Bonami–Révész arXiv:0711.0676 (Sections with Miheev's theorem), Bonami–Demange 2006 (Theorem 2.12). Only the abstract: Hare 1994 (publisher's page), Fan–Zhang 2005 (also the zbMATH review). Bibliographic data of the other references: zbMATH or Crossref. Not opened: Zygmund 1948, Miheev 1975, Fournier 1987, Pisier 1983, Drury 1970, Horn 1955, Offord 1967, Ullrich 1988, Favorov 1998, Asmar–Montgomery-Smith 1993, Kovrizhkin 2003, Saucedo–Tikhonov 2026, Nazarov 1995 (bound for Hadamard gaps, see `paper/rademacher-fourier-exponent-two`). These are quoted from the audit, from the other papers of this project or from the texts named above.
