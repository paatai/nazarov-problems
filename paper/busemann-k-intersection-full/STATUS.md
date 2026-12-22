Curated by Paata Ivanisvili

# STATUS: paper/busemann-k-intersection-full

Status: draft 1, before the paper audits; the results are under check (hostile audit and blind reconstruction of the target are not finished).

- Title: *A sharp Hausdorff–Young inequality for homogeneous functions and Busemann's inequality for k-intersection bodies*. Problem N118. 16 pages, 24 references. 22 December 2026, 08:32 PT.
- Target: `targets/busemann-k-intersection-52/`.
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The text of the PDF was read once completely, and the passages changed after that were read again. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | 62d63a03b7229bed42e7a0de28627910 |
| `main.pdf` | 1d0b4c520a554d4f1153af92b0376b3b (changes with every build) |
| source `constructor_A.md` (part 1) | 29ba841028e9985446702696125483c2 |
| source `constructor_A2.md` (part 2) | 13dedf124fcd7836998ff0d7336de095 |

## Why a new folder
`paper/busemann-k-intersection/` holds the finished paper on the case k | n. The new paper cites it (several bodies, remark on exponents below 1) and cites `paper/busemann-k-intersection-local/` (quadratic estimate near ellipsoids, iteration). Neither of the two is changed. Section 1.5 of the new paper says which of their results are now special cases and which give more.

## Statements and sources
| paper | source | what differs from the source |
|---|---|---|
| Theorem 1, inequality | part 1, Sections 4.1–4.4 | last step shorter: the ray is dilated until the linear functional has the value of the Gaussian, then the tangent inequality is used once; the deficit is kept |
| Theorem 1, equality cases | part 2, Lemma 2 and Proposition 1 | part 1 uses Lieb's theorem; the paper does not need it. If Lemma 4.2 fails in the check, the proof of part 1 (Section 4.5) can be used instead |
| Corollaries 2, 3 | part 1, Corollaries 2–4 | k > n/2 is deduced from Corollary 3(b) |
| Lemma 5.1 | part 1, Lemma D | shorter proof of the formula on subspaces, as in the finished paper, Lemma 2.4 |
| Remark 5.2 | part 1, Corollary 5 | stated as a remark |
| Theorem 4, Proposition 6.1 | part 2, Theorem 2, Proposition S | none; uses Theorem 4(a) of the local paper |
| Theorem 5 | part 2, Theorem 3 | none |
| Theorem 6 | part 2, Corollary 4 | none |
| Corollary 7 | part 2, Corollary 5 | credit to Rubin added (see below) |

If part 2 does not pass its checks in time, Theorems 4–6 and Corollary 7 (Sections 1.3, 6, 7, 8) can be taken out; Theorem 1 and Corollaries 2, 3 do not depend on them, except that Lemma 4.2 comes from part 2.

## Points that a referee should check first
1. Lemma 3.1(b), Step 3: the mirror term and the sign of the weight.
2. Lemma 4.2: the constants and the continuity in Step 1; the quadratic form in Step 3.
3. Section 6: Step 1 (positive definiteness replaces a rearrangement argument) and Step 3 (star-shapedness excludes mass at infinity).
4. Lemma 7.1 for p = 0, and the finiteness of J[G] for -2 < k <= 0.
5. Credits: Rubin (2023) for the boundedness in Corollary 7, found after part 2 was frozen.

## Sources that were and were not opened
Opened (complete or the cited statements): Gressman–Stein (author's preprint), Yaskin 2024, Adamczak et al., Langharst–Manui–Zvavitch, Haddad–Ludwig 2025, Rubin 2023, Christ (arXiv:1406.1210 for the exact form of the Hausdorff–Young inequality), abstracts and main theorems of Christ (arXiv:1106.0719), Drouot and Lutwak–Zhang.
Not opened for this paper: Babenko, Beckner, Lieb 1983 and 1990, Burchard, Busemann, Petty, Oberlin–Stein, Saroglou–Wannerer, Milman–Shabelman–Yehudayoff, the survey ANRY, the books of Gardner and Koldobsky (cited as in the two finished papers). Bibliographic data: Crossref, arXiv, Math-Net.Ru, or taken from the two audited papers.

## Consistency check of the constant
For k = 1 the constant of Corollary 7 agrees with the known sharp constant of the Radon transform, (|S^{d-1}|^d / (2|S^d|^{d-1}))^{1/(d+1)} for the probability measure on the directions (Christ, Drouot); checked for d = 2,…,8 with 30 digits, and by hand for all d.
