Curated by Paata Ivanisvili

# STATUS — paper/projection-body-fixed-points-3d

**Status: draft 1, before the paper audits.** 22 December 2026, 03:02 PT.

- Title: "Fixed points of the projection body operator in dimension three that are not strictly convex". 13 pages, `amsart`, 17 references. Problem N108.
- Target: `targets/projection-body-fixed-points-3d` (hostile audit and blind reconstruction positive, recorded 22 December 2026, 02:51 PT).
- `main.tex` md5 f765c2996bba25dd42f6912ba1ac4d44; `main.pdf` md5 ff66c16f0882b961b2608a5e1b0d6325.
- Compilation: three runs of pdflatex; no errors, warnings, undefined references, overfull boxes. No computation is used in the paper, so there is no `code/`.
- The result is not in `paper/projection-body-fixed-points` (version 4, 41 pages, final; cited as [Iv1]) and not in `paper/busemann-petty-revolution` (final; cited as [Iv2]). A separate short paper was chosen because the new proof uses nothing from [Iv1].

## Sources (md5)
C = `constructor_A.md`: audited version b3102e54ab2de36213786b4329c0e18b, with errata 62de1462aa3b837be863fee351dd3071. B = `blind_reconstruction_A.md`: 2da8a04fa1310c116f0ec6da7093cb07. H = `audit_hostile_A.md`: ba2d876fccac17c3f6092512b1ca7789.

## Statements, checks, printed proofs
"Checked twice": hostile audit of the constructor's proof, and an independent proof in the blind reconstruction, which the recorder recomputed completely.

| Paper | Statement checked | Printed proof |
|---|---|---|
| Theorem 1 | twice | B: Lemmas 2.1–2.3, 3.1, 3.2, Proposition 3.3, Lemmas 4.1, 6.2, Proposition 6.1, supports and smoothness; C: strict convexity by faces in Lemma 7.1 |
| Corollary 2, Lemma 8.1 | twice | the same proof in C and B |
| Theorem 3 | twice | B (identity with the conditional mutual information, also in H; case of equality without the Sylvester–Gallai theorem) |
| Proposition 4 | twice | C (polar decomposition; B has another proof with geometric means of matrices) |
| Corollary 5 | twice; uses Theorem 3 of [Iv2] | B |
| "Every prism satisfies Π²K = 8\|K\|K" (Section 2.2) | C, B; the constant is also Saroglou's | short computation, tested numerically |
| Remark 5.1 (infinite entropy) | B; recomputed by the recorder | one line |
| Remark 5.2 (cone-volume measure for arbitrary weights) | H, tested on 400 random zonotopes; no second reader | reference to the proof of Lemma 2.2 |
| Remark 5.3 (rational points and lines), remark on polytopes in Section 6 | B; recomputed by the recorder | one line each |
| Last paragraph of Section 8 (prisms satisfy (ii) with n = 2) | C, H | one line |

## Deviations from the reports
1. Names: the values 0, 1, 2 are called types, as in B; the two random triangles are introduced before the types. The cone-volume measures m, m' are normalised explicitly, D = 6|ΠK| = 6c|K|.
2. Section 6: in B the order of the steps is the same; the choice of a line through X is written k(X).
3. The weighted double count of C (its Section 4) is not used. It is an independent proof of Proposition 3.3.

## What a referee should check first
1. Lemma 3.1, the two cases in which x ∨ y is not an atom: the measures λ_E, and that all exceptional sets are null sets.
2. Proposition 3.3: from "equality almost surely" to "M is concentrated on a line and one point".
3. Lemma 6.2: the constants do not depend on n; the sets 𝓕 and G and the number δ are chosen before n; Step 4, the three disjoint events and the gain on U'; Step 5, in which only the first half of Step 4 is used in the dual form.
4. Section 5.2, necessity: (5.4) and its three applications.
5. Lemma 2.3, the body K_{s,t}.

## Literature
Opened: [Sar15], [SZ17], [MSY25] (Section 9.2), [CFLXX26] (introduction), arXiv version of [FNRZ11] (the quotation; the page number 2631 of the journal version is taken from the sheet N108), [AIM] (Problem 1.44), abstracts of [LT26] and [Iva18], introduction of [OMS21]. Not seen: [Wei71] (cited through [SZ17]), [dBE48] (statement as in the standard references), [Sch87] (through [Sar15], [OMS21] and [Sch14]).
Data checked in Crossref or DataCite: [BLYZ13], [CFLXX26], [FNRZ11], [Iva18], [LT26], [MSY25], [OMS21], [Sar15], [Sch87], [SZ17], [Wei71]; [CT06] (publisher's DOI). Theorem numbers of [Sch14] are avoided except for the pages 570–571, which are quoted as in [MSY25].

## Numerical tests by the writer (evidence, not in the paper)
Constants D = 6|ΠK| = 6c|K|, Φ(N) = c²M and c = 8|K| for a random oblique prism; the inequality of Lemma 3.2 by an enumeration of 1142 cases; Proposition 4 step by step for 200 random oblique prisms (errors below 10⁻⁹); Theorem 3 and formula (5.3) for 400 random configurations.

## Open points
Whether every strictly convex solution in ℝ³ is an ellipsoid; dimension d ≥ 4.
