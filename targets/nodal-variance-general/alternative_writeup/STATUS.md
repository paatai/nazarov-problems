Curated by Paata Ivanisvili

# STATUS — targets/nodal-variance-general/alternative_writeup

Status: alternative write-up, not audited, superseded by paper/nodal-variance-manifolds

- **Title:** The variance of the number of nodal components of Gaussian ensembles on closed manifolds. **Pages:** 21, `amsart`, 25 references. **Date:** 22 December 2026, 06:45 PT.
- **Problem:** N094 (Nazarov–Sodin 2016, §1.5.2). **Target:** `targets/nodal-variance-general`, part N094 of its `AUDIT.md` (VERIFIED, 06:03 PT: hostile audits A and B, blind reconstructions A and B).
- **Compilation:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no warnings, no undefined references, no overfull boxes; auxiliary files removed.

| File | md5 |
|---|---|
| `main.tex` | 2fbd1162373a42dde7386742dcd940e6 |
| `main.pdf` | 59446182a4e9d193828bcc18da405e0e (changes with every build) |

## Statements and their sources

| Paper | Sheet N094 | Source | Proof used in the paper |
|---|---|---|---|
| Theorem 1, Corollary 2 | Theorem 1 | [I] Theorem 1; [II] Theorem 7 | Section 2: derivative of the smoothed count by the Kac–Rice formula, duality, two-point bound (as in blind reconstruction A, V1) |
| Theorem 3 | Theorem 2 | [I] Theorem 2 | Sections 3–6, **new arrangement, see below** |
| Theorem 4 | Theorem 3 | [I] Corollaries 4–6 | Section 8 (shorter check of the hypotheses, as in blind reconstruction A, V4) |
| Theorem 5 | Theorem 4 (second alternative in (a), (b), (c)) | [II] Theorem 6 | Section 9: blind reconstruction B, Section 5 |
| Theorem 6 | Proposition 7 | [I] Theorem 3 | Section 7: blind reconstruction A3, Section 6, for the level 0 |

[I] = `constructor_A_v2.md` a669ca68f35bb29618e18213a7849272, [II] = `constructor_A2_v2.md` 3c749f2fffb6e7e61de3b84506330d9f; `audit_hostile_A.md` a3e73e9cb8da5eccdec99930dc1b8f6b, `audit_hostile_B.md` 234470947bd4f8c87cd987ac5ffdaf0e, `audit_hostile_A3.md` 57f72ef8d62ea3fb3e2b46753eea8dec, `blind_reconstruction_A.md` 2e5414af2ddbeccab709b71cc8275842, `blind_reconstruction_B.md` a0e78c0d7089e7984031dbd125b8f34f, `blind_reconstruction_A3.md` c418184f169e92fea6c7f8a2eb378a7b, `AUDIT.md` f7d67770e0132938ccc3eb281c2db17e.

## What goes beyond the two checks (complete proofs in the paper; nobody but the writer has read them)

1. **(H6) is weaker than the hypothesis (S3)(ii) of [I].** (H6) asks only that the integral of K_L² over the pairs of distant points is o(L^m); (S3)(ii) is a uniform bound over all points and separated sets, and it implies (H6). So Theorem 3 contains the verified theorem. (H6) is easier to check: in the examples (c), (d) it is one application of Weyl's law, or of Parseval's formula.
2. **Limit of the variance** (Proposition 4.6): for fixed t the function Ψ_L(t) is treated directly; the covariance matrix of the local functionals has a bounded norm by the Gaussian Poincaré inequality (idea of blind reconstruction A, V2.2). No smooth truncation of the kernel is needed.
3. **Central limit theorem** (Proposition 5.1): the variance of the Stein factor is bounded by one more application of the Poincaré inequality. This replaces the four-fold integrals in [I, Section 10]. It does not use (H6): the central limit theorem, normalised by the standard deviation, holds whenever Var N(f_L) ≥ cL^m.
4. **Positivity** (Proposition 6.1): new argument with the spectral measure of the stationary functional θ; the plane wave with a large amplitude is that of blind reconstruction A, V5.

## Not in the paper

- The lower bound Var N ≥ c/∬K_L² and the two-sided bounds for spectral windows, spherical harmonics in all dimensions and arithmetic random waves (sheet N094, Theorems 5 and 6; [II] Theorem 8, Corollaries 9–11). They have a different proof and would make the paper about ten pages longer.
- The first alternative of Theorem 4(a) of the sheet (kernels in C^{2m+3,2m+3} without (H2)).
- For stationary fields that σ²(F) is the limiting variance in cubes in general (Theorem C of N225). The paper has only Remark 4.5 on integrable covariances, which is not used.
- Nothing from `constructor_A4.md` (under check) is claimed.

## Points that a referee should check first

1. Section 5: the bound for the gradient of Γ̃, with ‖K_L‖ ≤ CB_L on L².
2. Section 6, Steps 1 and 2: that a vanishing ψ(s;F) makes the smoothed count invariant under shifts with spectrum in O.
3. Section 4.4, Lemma 4.4, and the comparison with Lemma 4.2 in Proposition 4.6 (order of the limits: L, then b, then ε).
4. Lemma 3.1: that one short arm determines the change of the global count, also for m = 2 and for coverings.
5. Section 7: Lemma 7.2 and part (2) of the contradiction.
6. Section 8.2: the normalisation of the metric; Section 8.3: the functional calculus (8.1), quoted from Zworski's book by section only.

## Credit

The representation of the gradient of the smoothed count as an integral over critical points at the level, with a restriction estimate for its norm, was found before in `targets/level-count-clt/blind_reconstruction_A.md` for the random plane wave. This is an internal file and cannot be cited in the paper.
