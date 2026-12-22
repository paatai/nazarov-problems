Curated by Paata Ivanisvili

# STATUS — paper/nodal-count-variance-lower

**Status: draft 1, before the paper audits** (22 December 2026, 03:27 PT).

- Title: "Lower bounds for the variance of the number of nodal components of Gaussian fields". 20 pages, `amsart`.
- Target: `targets/nodal-variance-lower`, parts D, E, F, G (problems N096, N225, N088). All results are recorded as VERIFIED in its `AUDIT.md` (hostile audit and blind reconstruction, or an independent second proof, for each part).

| File | md5 |
|---|---|
| `main.tex` | d226b42da80ddc5e5eb450777a8ee399 |
| `main.pdf` | 5faf948389b5772a855e6e0ed9da1bb0 |
| `code/density.py` | 2076221994b075073c8d94f02957ec09 |
| `code/density.txt` | 24d620ee2cec2c5762989d015d2e7f88 |

Compilation: three runs of `pdflatex`; no warnings, no undefined references, no overfull boxes. Auxiliary files removed.

## Statements and their sources

| Paper | Target | Proof used here |
|---|---|---|
| Theorem 1, Var N(f_n) ≥ cn | part E, Theorem G | Section 6, case (B) |
| Theorem 2, random plane wave, ≥ cR | part E, Theorem G′ | Section 6, case (P) |
| Theorem 3, regular and symmetric regular ensembles, ≥ cL²/(1+Q_L) | part G, Theorem I | Section 6, cases (A), (B) |
| Theorem 4, non-singular spectral measure, ≥ cR^d | part F, Theorem H | Section 4 |
| Corollary 5, σ² > 0 (Question 1 of Beliaev–McAuley–Muirhead 2025) | Corollary H1 | Section 1 |
| Theorem 6, non-isotropic plane waves, ≥ cR³ | part D, Theorem D and addition A1 of the audit | Section 7 |
| Theorem 7, isotropic wave, conditional | part D, Theorem E | Section 7 |

Source reports (md5): `constructor_A4.md` fec1cba40f0c972cd85db62d7dd8f383, `constructor_A5.md` 8cdffc291e66365c5fb512289183b631, `constructor_A6.md` 9c156b87093b5e411728e4cdbdb99a17, `constructor_A7.md` 52cbcc8c99c247337b3eee6e2cf74cae, `blind_reconstruction_B.md` 176d087260ad7e3db07623c79e461834, `blind_reconstruction_D.md` 0924385bccceadf9cadd6f8794d7ec06, `blind_reconstruction_F.md` 0edaf4e367c1d6c382db6a4e1129138b, `blind_reconstruction_G.md` f6e477ee5c46f783dfee028fd8d916a5, `audit_hostile_D.md` 8fe1d642679864b1faf9662ec47280fb, `audit_hostile_E.md` bf93e94ba85342861dbdc0429ed9d08a, `audit_hostile_F.md` 5b0618e73078bade9f4280dbd9033389, `second_reading_C2_extension.md` 256212bfc48f04b3b9a6cc61f94303ca.

## Deviations from the reports

1. *One inequality for all cases.* Theorems 1–4 are deduced from Proposition 3.2 (fixed function h, positive operator B), which is Proposition 2 of `blind_reconstruction_F.md`. Changes: the bound for the sum of ⟨Bv_p, v_p⟩ by Jensen's inequality; no auxiliary noise on the path; the antipodal symmetry is built in (map ι, factor m₀); the loops are oriented such that in all cases a component is born when the critical value increases; the averaging over h is stated once (Proposition 3.3). The operator of the constructor files is not used.
2. *C² instead of C³ sample paths in Theorem 4.* The extension is Section 7 of `audit_hostile_F.md`, checked in `second_reading_C2_extension.md` (VALID). In the paper it is proved in Lemma 2.2 (Step 3) and Lemma 2.3 (Sard's theorem). It fits Sodin's Theorem 1, whose moment condition gives exactly C² paths.
3. *Lemma 2.2* treats all dimensions, level and excursion sets, balls, cubes and the sphere at once; the structure of the zero set near a saddle of a C² function (Lemma 5.2) is that of Lemma 1 of `blind_reconstruction_B.md`.
4. *Not in the reports:* Remark 6.1 (isotropic planar fields with decaying covariance; the proof of case (P) uses nothing else); the shorter proof of inf ν = 0 is that of `blind_reconstruction_D.md`.
5. *Left out:* Theorem F of part D (contained in Theorem 4), the small components, the older bound with the logarithm.

All fixes demanded by the audits D (F1–F5), E (F1–F7) and F (F1–F5) are in the text: credits to Kurlberg–Wigman, to Beliaev–McAuley–Muirhead (second law, count along a path) with Chatterjee's lemma, to Nazarov–Sodin (additive terms) and to Hirsch–Lachièze-Rey; bounded distance for arbitrary correlations; asymptotics only for cubes; Theorem 7 marked as conditional.

## Points that a referee should check first

1. Lemma 2.2: Step 1 (components that touch the boundary of a cube), Step 3 (reduction to the quadratic model for C² functions), (ii) (loops).
2. Proposition 3.2: (3.3); Step 5 (5c), where no error of order α without the factor ε may appear, because α is a constant in Theorem 4.
3. Proposition 3.3: order of the choices λ, β₀, M₀. In Theorem 4 β = α, in Theorem 8 β = ε₀.
4. Lemma 6.4: uniformity over the local limits; Lemma 6.5: the sign at the antipodal point.
5. Lemma 7.5: the error of the Fourier truncation.

## To be synchronized

- The companion paper on upper bounds (`paper/nodal-count-variance-upper`, exponent 5/2) is quoted with its present title and as "Theorem 1.1"; check both when it is finished.
- The numbers in Section 1.5 (2) are Monte Carlo values (`code/`), marked as evidence.
