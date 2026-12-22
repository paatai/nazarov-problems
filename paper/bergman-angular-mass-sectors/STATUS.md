Curated by Paata Ivanisvili

# STATUS — paper/bergman-angular-mass-sectors

**Status: draft 1, before the paper audits.** Monday 21 December 2026, 22:53 PT

- Title: "The Marshall–Smith inequality for Bergman functions without univalence". 8 pages, `amsart`.
- Target: `targets/bergman-angular-mass-2` (problem N062; question of Marshall–Smith 1999, repeated by Nazarov–Sodin 2004).
- Results: Theorem 1 (every ε ∈ (0,π), every holomorphic f with f(0) = 0), Theorem 2 (weights and powers, sharp condition p(2−2ε/π) < 2+β; failure already for univalent f), Corollary 3 (the arguments of an extremal dilatation not of the form k|φ|/φ are dense; conjecture of Ortel and Smith). All three are covered by the hostile audit A and the blind reconstruction A, both with the verdict VALID for every claim.

| File | md5 |
|---|---|
| `main.tex` | c1936a1077a01b877520b88c93a67100 |
| `main.pdf` (8 pages) | 28e4111916fb61016811cd8ad7097484 |

**Change at 23:16 PT** (first version: `main.tex` 4b7cba2fa516d0d57c72c6ca3aa6f630, `main.pdf` be11dfe63d741ecc0079246839d91ba6). Only the first paragraph of Section 1.3 changed, as demanded by the final version of audit A (edd5490932bb33e0bff244b0d92f856d): for univalent functions the case 0 < p ≤ 1 was known for all β ≥ 0 (Pérez-González–Ramos Fernández 2009, Theorem 1.2; checked in the source), and their general problem of 2004, p. 18, is mentioned. No statement and no proof changed.

Sources used: `constructor_A.md` 98323cd9d5dea122d06702be29531e0d; `constructor_A2.md` 881eda470691f54600fbd6818f74dd96; `audit_hostile_A.md` (second version, 22:40 PT) 6002b9a2938938a476e0b5e691a0476b; `blind_reconstruction_A.md` 435de9d77d2e1f5eb9f029ea15719d59.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull boxes. Auxiliary files removed.

## Deviations from the two verified proofs
1. **Section 3 (mass near the circle).** The structure is that of the blind reconstruction (local inequality for functions that nearly omit the sector, then an average over all points and scales). The average is done in the half-plane with the affine maps w ↦ x+yw, where it is an exact change of variables (Lemma 3.1). It replaces Lemmas 1 and 2 of the blind reconstruction and the count of bad boxes in the constructor's report. *This form of the step was not seen by the two checkers.*
2. **Lemma 2.2** compares means over a circle |z| = r with |G(0)|, not integrals over an annulus. The proof (normal families) is the same.
3. **Lemma 2.1** is proved with the Schwarz formula and Minkowski's inequality (the independent proof given in audit A), for all q at once, instead of Kolmogorov's inequality or subordination.
4. **Section 5** is the constructor's proof of part (b), in polar coordinates at the point 1/r.
5. **Section 6, Case 1** uses Fatou's lemma as in the blind reconstruction.

## Not covered by the two checks
- **Remark 4.1** (inequality in a half-plane without normalization, and the function −(1−iw)^{−α} for q > 2+β). Complete proof in the text; to be checked by the paper audits. Nothing else depends on it.

## Corrections of audit A that are included
Credit to Pérez-González and Ramos Fernández (2004) for part (b), p ≥ 1; the known univalent cases of (a) and the two open questions of their paper of 2009 (both answered); Krushkal's correct reference; the bar in the form k f̄/|f| (written k|φ|/φ); different letters for the density constant (C_3) and the dilatation (κ); only the necessity half of the Hamilton–Krushkal–Reich–Strebel theorem is needed for the corollary.

## Points to check first
1. Lemma 2.2: C_2 does not depend on r; the negative exponent −(1+β)+σ.
2. Proposition 3.2: the averaged inequality (3.3), the lower bound of its left side on the half circle cos θ ≤ 0, the order of choice r → γ → η.
3. Section 5: implication (5.1), and Step 5 at the threshold q = 2+β.
4. Quotations and page numbers (Marshall–Smith p. 94, 95; Ortel–Smith p. 499; Pérez-González–Ramos Fernández 2009, p. 234; Nazarov–Sodin, Section 1): checked by me in the sources, except that the papers of Hamilton, Krushkal, Reich–Strebel and Huang were not opened and are cited after Marshall–Smith and the audit.

Numerical sanity checks (not mentioned in the paper): the averaging identity behind (3.3) to 5·10^{−6} for two sets of parameters; (5.1) and (5.2) on 4908 random points of the sector, no violation.
