Curated by Paata Ivanisvili

# STATUS — paper/coloured-noise-factorization

**Status: draft 1, before the paper audits** (04:49 PT, 22 December 2026).

- Title: "The factorization formula for Brownian polymers in random fields correlated in time". 20 pages, `amsart`, 24 references.
- Problem N215 (Hurth–Khanin–Navarro Lameda–Nazarov 2023, Section 1, remark 2). Target `factorization-coloured-noise`; Section 10: target `polymer-uniqueness-weak-disorder` (remark on L¹).

| File | md5 |
|---|---|
| `main.tex` (856 lines) | 8176290b698af727b9c4374359c55021 |
| `main.pdf` (20 pages) | de292b157ed3d4b9603e2d957e7255e8 |

Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. Creator and Producer of the PDF are empty. No auxiliary files here.

## Sources

| Short | File | md5 |
|---|---|---|
| C | `targets/factorization-coloured-noise/constructor_A.md` (with errata E1–E6) | eaac0ce51b9a8615466fec991429bdb4 |
| C2 | `constructor_A2.md` there (class M) | 344fc597c47ae6d9879806c65708d341 |
| H | `audit_hostile_A.md` there | 696bfacb4f966343679d174a8c216f0d |
| B | `blind_reconstruction_A.md` there | 1406e9579c168961640f010c529cf1e8 |
|  | `AUDIT.md` there | e89de8af2dcc2d937f3ec628adb5a33a |
| R | `targets/polymer-uniqueness-weak-disorder/remark_L1_failure.md` | 03fd53f126d9137d914575757110327c |
| R2 | `second_check_remark_L1.md` there | a3d31a373458786ee460216ebdb57e97 |

## Map: statements, sources, checks

"Both" means: hostile audit and blind reconstruction, both VALID, with complete proofs of their own.

| Paper | Source | Checked by |
|---|---|---|
| Theorem 1 (mean, local limit theorem) | B Sections 3.1–3.5; C Section 4 | both |
| Theorem 2, existence and rate T^(−γ/2) | B Sections 4, 5; C Section 5.2 | both |
| Theorem 2, continuity in the tilt, exponent ϑ = min{γ,1} | B Lemma 7 | B; line by line by the auditor (H Section 11, E6) |
| Theorem 3 (a), exponent ϑ/2; (b) with exponent ϑ | B Sections 6, 7 | B; line by line by the auditor (H Section 11, E6). The weaker exponents of C: both |
| Lemmas 3.1–3.4 (expansion and bounds), all three classes | B Sections 2, 10; C, C2 use another expansion | both |
| Proposition 9.1 (conditions for (F3)) | B Section 9; C Lemma 1 | both |
| Proposition 9.2 (class (M)) | B Section 11; C2 Section 1 | both |
| Proposition 9.3 (a), (b) (drift; no heat kernel) | H; sheet N215, remarks (i), (ii); E5 | constructor's errata and auditor |
| Proposition 9.3 (c) (no Gaussian kernel beyond T^(3/4)) | B Section 8; C Section 7.1 with E2 | both |
| Theorem 4 (failure in L¹) | R | R2 (VALID, step by step), and the recorder of N215 |
| **Remark 10.1** (lattice model) | R2 Section 2 | recorder of N215; **the renewal argument is written out here in more detail** |

## Deviations from the sources

1. The proof is that of B, for the three classes at once. The auxiliary exponent q̄ is always smaller than q (B allows q̄ = q in the classes (G) and (M)); nothing is lost, because γ < (q−2)/2.
2. Lemma 5.1 (b) is stated with the factor exp(s₀(|ζ|+|ζ′|)), which covers the fourth powers and the exponential factor of B at once.
3. The factors of B are called η, the functions ρ, ℓ, r are called a₀, a₋, a₊, the measures Λ_u are called μ_u, and I(v) is λ*(v).
4. The moment bound for fields in class (M) and the continuity (3.11) are derived from the crude bound in Lemma 3.4.
5. Proposition 9.3 is stated for one explicit field only.
6. Not in the paper: that β_{L²} < β_c for the Gaussian model (Proposition S of R2 has had one check only); numerical tests.

## Points that a referee should check first

1. Lemma 3.1 and the definition of the covers, in particular independence in class (F) and paths that are present on a part of the blocks only. (The identities (3.3), (3.4), exactly as printed, were tested in rational arithmetic for ten small examples of the three classes.)
2. Lemma 3.2: the second bound in (3.6), class (F) by interpolation and class (M) by replacing the factors one by one.
3. Lemma 4.2: high frequencies, and the first factor p_h in (4.7).
4. Lemma 5.2, last statement (paths that end inside the last cluster), and its use in Sections 6–8.
5. Proposition 7.1: (7.1), (7.2), and the families that are not good, case (3).
6. Section 8: the factor Φ(1)−Φ(0).
7. Section 10, Step 3, and Remark 10.1.
8. Credit: Dunlap–Gu–Ryzhik–Zeitouni for Theorem 2 with θ = 0; Boldrighini–Minlos–Pellegrinotti 2002 is known to us only through its abstract; Theorem 1.5 of [Sh26] is quoted through R2.

## Bibliography

The data were compared on 22 December 2026 with Crossref, zbMATH and arXiv. Quotations and theorem numbers checked in the originals today: Hurth–Khanin–Navarro Lameda–Nazarov (remark 2), Hurth–Khanin–Navarro Lameda (both preprints), Junk–Lacoin (both), Comets–Cosco (Conjecture 4.3.2). The others are quoted through the reports above and the sheet N215.

## Patches for `paper/continuous-factorization`

The outdated sentences (abstract, line 39; Section 1.3, line 80; Problem "Fields correlated in time", line 401) were already replaced in **version 1.3** of that paper (04:17 PT, 22 December 2026, `main.tex` md5 4b742d05d1cfae74d302b3421038d34f; exact texts in its `REVISIONS.md`). I compared the new sentences with Theorems 3 and 4 here: they are correct, and lines 39 and 80 need no further change. What is left is to cite this paper instead of the problem sheet, once it is final. Six replacements for version 1.3; each old text occurs exactly once; tested together on a copy: 12 pages, no warnings.

1. Version line.
   - Old: `\date{Version 1.3, 22 December 2026}`
   - New: `\date{Version 1.4, 22 December 2026}` (with the date of the change)
2. Note after Problem "Fields correlated in time", beginning.
   - Old: `\emph{Note added in version 1.3 (December 2026).} For small $\beta$ this has been answered \cite{N215}: the factorization holds,`
   - New: `\emph{Note added in versions 1.3 and 1.4 (December 2026).} For small $\beta$ this has been answered \cite[Theorem~3]{CNF26}: the factorization holds,`
3. The same note, near the end.
   - Old: `The proof, of which \cite{N215} describes the idea, does not use shears; it uses tilts`
   - New: `The proof does not use shears; it uses tilts`
4. Note after Problem "Beyond the $L^2$ region", beginning.
   - Old: `\emph{Note added in versions 1.2 and 1.3 (December 2026).} Below the critical value`
   - New: `\emph{Note added in versions 1.2, 1.3 and 1.4 (December 2026).} Below the critical value`
5. The same note, end.
   - Old: `then $\la|\delta^{y,t}_{x,s}|\ra\to\infty$ as $t-s\to\infty$, already for $y=x$ \cite{N215}.`
   - New: `then $\la|\delta^{y,t}_{x,s}|\ra\to\infty$ as $t-s\to\infty$, already for $y=x$ \cite[Theorem~4]{CNF26}.`
6. Bibliography: insert before `\bibitem[CNN22]{CNN22}`

```latex
\bibitem[CNF26]{CNF26}
Curated by Paata Ivanisvili, \emph{The factorization formula for Brownian polymers in random fields correlated in time}, companion preprint, 2026.

```

The other references to \cite{N215} in that paper (Poisson environment; factors on finite windows) stay.
