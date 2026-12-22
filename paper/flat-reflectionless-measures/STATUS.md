Curated by Paata Ivanisvili

# STATUS — paper/flat-reflectionless-measures

**Status: draft 1, before the paper audits** (22 December 2026, 00:50 PT). The results (Theorems 1, 3, 4 and Proposition 4.1) are verified: `targets/constant-potential-flat/AUDIT.md`, verdict of 22 December 2026, 00:03 PT.

- Title: "Ahlfors–David regular reflectionless measures of codimension one are flat". 15 pages, `amsart`.
- Target: `targets/constant-potential-flat` (problems N051 and N052(b)).
- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no overfull or underfull boxes. Auxiliary files removed. The paper does not depend on a computation.

## Files

| File | md5 |
|---|---|
| `main.tex` | 5d2149ab82bd61e9a1d5584308251f6f |
| `main.pdf` | 62a1b55268f5e1ab6a44c3dcdaf53ddd |
| source: `targets/constant-potential-flat/constructor_A.md` | 1a49dee919d4feaf073ec4914068af4d |
| source: `targets/constant-potential-flat/audit_hostile_A.md` | b788d3655260a7b3d028cd628df54658 |
| source: `targets/constant-potential-flat/blind_reconstruction_A.md` | 71f21cd24cbeeb1fb0df4247ee0e3d44 |

## Correspondence

| Paper | Sources |
|---|---|
| Theorem 1 (codimension one) | constructor Theorem 1; proof of the blind reconstruction, Sections 4 and 5 (subharmonic extension of the squared gradient, exit scale) |
| Corollary 2 (Nazarov–Tolsa–Volberg) | Jaye–Nazarov 2019, Proposition 3.1 (source checked), and Theorem 1 |
| Theorem 3 (one flat blow-down, every codimension) | constructor Theorem 2; proof of the blind reconstruction, Sections 1 and 2 |
| Theorem 4 (infimum on the support) | constructor Theorem 3; proof of the blind reconstruction, Section 6 (frequency function) |
| Proposition 4.1 (potential) | Proposition 4; proof of the blind reconstruction, Section 3 |

## Deviations from the sources

1. Lemma 3.1 is stated for two arbitrary planes in one ball (the sources compare optimal planes at two consecutive scales). It is used in this form in Lemma 5.1(c).
2. Lemma 3.4 has the factor 1/2 on [r/4, r]; Corollary 3.5(i) then holds with the constant 1.
3. Section 8.3 contains one statement that is in neither check: an AD-regular reflectionless measure whose support lies in an affine (n+1)-plane is flat. It follows from Theorem 1 in three lines (complete proof in the text). It is also Theorem A of `constructor_A2.md`, which is not audited.
4. The credits required by the audit (F2, F3) are in Section 1.3; the wording F1 is respected ("in a weak and renormalized sense").
5. Left out: the results of `constructor_A2.md` on higher codimension (not yet checked), and the first proof of the end of Theorem 1.

## Points that a referee should check first

1. Lemma 3.4: strong convergence of the normalized heights, the equation for the limit, and that only tests with mean value zero are used.
2. Lemma 5.1(d)–(g): no holes in the graph; u is constant on the graph; the two boundary measures agree at every point of the graph.
3. Lemma 5.2: the hole near every point, the sum over dyadic scales, and that the complement of S is connected.
4. Section 6, Step 2: the constants of Lemma 5.1 do not depend on j, and the points y_j' tend to 0 inside a fixed ball.
5. Proposition 4.1: the vector A and the second equation in (1.4).
6. Section 1.3: credits (preprint on higher codimension, Tavares–Terracini, Rodiac, Vihtilä, Chen–Liu–Liu).
