Curated by Paata Ivanisvili

# STATUS of paper/nodal-four-arms

Status: DRAFT, paper audit pending

- **Title:** Zero saddles with four arms and the variance of the number of nodal components of random spherical harmonics. Version 1.0, 30 December 2026, 00:17 PT, 25 pages, 18 references. main.tex md5 5483fa18cd59c2b026953c3d69a704dc.
- **Problems:** N096 (Theorems 5, 6 of the sheet), N225 (item (11)); Theorem 1.1 is also used for N091, item (8).
- **Checks of the source text:** hostile audit VALID; blind reconstruction complete on 30 December 2026, 00:34 PT, level 2 (statements of the lemmas given, all proofs own): Theorems 1 to 3 PROVED, (Q4) quoted. The paper itself has not been audited.
- **Sources:** `targets/nodal-variance-power/constructor.md` 36e687e9b7b96684889c6b1d3a728729 with `errata.md`; `audit_hostile.md` d6fc4f04a739c6e93eb700982ad8fa3d (all six remarks are built in); `blind_reconstruction.md` da0c99f0d15e623e6060c812fa075683.

## What is new
1. Theorem 1.1: a zero saddle has four arms to the distance r with probability at most C r^(-a), for f_n uniformly in n and for the random plane wave. B. Chen (December 2026, not refereed) proved that this probability tends to 0 for the plane wave, without a rate; his method is used and credited.
2. Theorem 1.2: Var N(f_n) >= c n^(1+kappa), Var N(R;F) >= c R^(1+kappa) with some kappa > 0 (before: order n and R).
3. Theorem 1.3: Var N(f_n) >= c n^(2-eps) / max_L L pi_4(L).
4. Proposition 8.2: an exact identity for the covariance of N(f_n) with a test functional.

## Deviations from the audited text
- Order of the material: Palm law and quoted facts first; the plane follows from the sphere (Theorem 1.1) or in a separate section (Theorem 1.2).
- The letters are changed (for example e for the small number C_3 gamma M^2). Some estimates have other exponents of log R. No statement is stronger than in the source, except that Lemma 9.2 is stated for f_n and F together.
- The size of a and kappa is not discussed beyond "not explicit"; a = c_0/10 with c_0 from (Q4).

## Points that a paper auditor should attack
1. (Q4), the quotation of Theorem 8 of `paper/nodal-domains-bounded`, and Lemma 3.4, which transfers it to f_n uniformly in n and turns it into the bound E k <= C R^(1-c_0) for the boundary clusters.
2. Lemmas 2.3 to 2.6: non-degenerate covariances for close critical points and for pairs under the Palm law, uniformly in n; antipodal points.
3. Lemma 4.1: the exploration of the clusters under a law of signs that is not a product; the count k <= 1 + (number of arcs).
4. Lemma 5.1 and (5.3): the set T of tangencies, the jump terms, compact support in W.
5. (F3), (F4) and Section 6.3 (c): the weight with the exponent -1/3 and the inequality for (m')^2 W.
6. Section 6.4 (d): the sum over up to four critical points.
7. Section 7.2: the bad events under the Palm law, in particular (U3), Case 2 (change from the Palm law to a count of pairs).
8. Lemma 8.1 and Proposition 8.2: signs, the pair +-x for even and odd n, the case in which all branches end at -x.
9. Lemmas 9.3 and 9.4: correlations under E_x, and the step from f to its low angular modes.
10. Section 10: the sum over the scales and the last scale.
11. Section 11: strands that touch the boundary, tangencies.

## Build
Three runs of `pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes above 5 pt. The proofs use no computation. References checked at the source or its abstract page.
