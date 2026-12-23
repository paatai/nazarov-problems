Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-lower`, parts A to G (N225, N096, N094, N088; 21–22 December 2026, PT)

**Subject.** Lower bounds for the variance of the number of nodal components of the random spherical harmonic f_n of degree n, of the random plane wave F, of stationary Gaussian fields in every dimension, and of isotropic Gaussian ensembles on the sphere.

| Part | Result | Status |
|---|---|---|
| F | **every stationary Gaussian field on ℝ^d, d ≥ 2, with C³ paths and a non-singular spectral measure: Var N ≥ c R^d at every level (Theorem H); so σ² > 0 in Theorem 3 of Beliaev–McAuley–Muirhead 2025, which answers their Question 1 (Corollary H1)** | VERIFIED, 22 December 2026 |
| G | **every regular ensemble (f_L) on the sphere of radius L: Var N(f_L) ≥ c L²/(1+Q_L), Q_L = ∫K_L(x₀,y)²dy (Theorem I)** | VERIFIED, 22 December 2026 |
| E | **Var N(f_n) ≥ c n; Var N(R;F) ≥ c R** | VERIFIED, 22 December 2026 |
| D | non-isotropic plane waves F_a: Var N(R;F_a) ≥ c R³ for some a; isotropic wave: ≥ c R² under an open hypothesis; planar fields with a regular spectral density: ≥ c R² at every level | VERIFIED, 22 December 2026 |
| B | Var N(f_n) ≥ c n/log n; Var N(R;F) ≥ c R/log R | VERIFIED, 22 December 2026; superseded by part E |
| C | for fixed ρ > 2j: c n² ≤ Var N_ρ(f_n) ≤ C n² log n; Var N_ρ(R;F) ≥ c R² (components of diameter ≤ ρ/n, resp. ≤ ρ) | VERIFIED, 22 December 2026 |
| A | conditional lower bound through one zonal shift | VERIFIED, 21 December 2026 |

---

# Part F — every field whose spectral measure has an absolutely continuous part (N225, Question 2)

## Verdict (22 December 2026, 03:06 PT): VERIFIED — partial result on N225; complete answer to Question 1 of Beliaev–McAuley–Muirhead (2025)
Let d ≥ 2, and let F be a centred stationary Gaussian field on ℝ^d with C³ paths and spectral measure μ. N_LS(R) and N_ES(R) are the numbers of components of {F = ℓ} and of {F ≥ ℓ} contained in the cube or ball D_R of size R.
1. **Theorem H.** If μ is not singular with respect to Lebesgue measure, then for every ℓ and for both counts there are c > 0 and R₀ with Var N(R) ≥ c R^d for all R ≥ R₀.
2. **Corollary H1.** If moreover the covariance is integrable, then the constant σ² in Var N(R) = σ²R^d + o(R^d) (cubes; D. Beliaev, M. McAuley, S. Muirhead, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745, Theorem 3) is positive, for every ℓ and for both counts. This is their Question 1 ("Is the constant σ² ≥ 0 in Theorem 3 strictly positive in general?") for every field in that theorem.

No values of c and R₀ are given; they depend on ℓ. Nothing is claimed for singular spectral measures (plane waves), and nothing about the exact order when the covariance is not integrable.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A6.md` | 2cd8557c177cca934d4543257a30d527 (audited); 9c156b87093b5e411728e4cdbdb99a17 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_F.md` | 5b0618e73078bade9f4280dbd9033389 | hostile audit, final version |
| `blind_statements_F.md`, `blind_reconstruction_F.md` | 21eb3ed59b6911883d241b1cc0c85780, 0edaf4e367c1d6c382db6a4e1129138b | blind reconstruction, level 1 |

`code_A6/`, `code_audit_F/`, `code_blind_F/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit F** (22 December, 02:02–02:47 PT). All lemmas, Theorem H and Corollary H1 VALID; no gap. Fixes F1–F5 concern wording and credit. The hypotheses of Theorem 3 and the text of Question 1 were compared with arXiv:2303.07823v2. Tests: the inequalities for the change of the law on 300 point sets; the rules for the jumps of the count at 285 single events along random paths in squares, discs and cubes (also at edges and corners); the variance in growing squares for a field with ∫K = 0 and for a field with atoms.
- **Blind reconstruction F** (level 1, statements only; 22 December, 02:21 PT). Theorem H and Corollary H1 VALID with a complete proof of its own; no hypothesis has to be changed. The structure is the same (a piece of the field with a square integrable covariance, local maxima close to the level, comparison with a second law, Kac–Rice count along a path). Different: the second law is given by a positive operator B = D⁻¹CD⁻¹, which is damped in the directions of the other nearly critical points and is controlled by trace inequalities; only maxima below the level are used; one inequality for a fixed background (Proposition 2 there) serves parts E, F and G.
- **Third reading** by the recorder, who is the author of the audit and opened the reconstruction only after his report was final: `blind_reconstruction_F.md` read line by line, 02:54 PT: no gap. In both proofs the constants are chosen in a correct order (small δ after the constants of the gain and of the errors; there: first λ, then α).

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | items (3) and (8) of the sheet N225 are contained in Theorem H only if the paths are C³ | on the sheet N225; errata |
| F2 | Question 2 is about balls: asymptotics only in cubes, lower bound in balls | on the sheet N225; errata |
| F3 | credit: the scheme of a second law is due to Beliaev–McAuley–Muirhead 2022, with Chatterjee's lemma; Hirsch–Lachièze-Rey 2026 | on the sheets N225, N096, N094; errata |
| F4 | the χ²-distance is bounded by construction, not because the covariance is square integrable; ±2τ for variances, ±τ for standard deviations | on the sheet N225; errata |
| F5 | sentences on the sheets that became outdated | changed on N225, N096, N094 |

## Known and new
- *Known:* positivity of σ² for F = q∗W with |∂^αq| ≤ c|x|^(−β), β > 9d, and ∫q > 0 (Beliaev–McAuley–Muirhead, Ann. Probab. 52 (2024), Theorem 1.3); for very fast decay, ∫q ≠ 0, at levels with a percolation assumption (C. Hirsch, R. Lachièze-Rey, Ann. Appl. Probab. 36 (2026), Theorem 5); in the plane for ∫K ≠ 0 at levels where the mean density has a non-zero derivative (Beliaev–McAuley–Muirhead, Probab. Math. Phys. 3 (2022)). In this collection: items (3), (4), (8), (15) of the sheet N225. M. McAuley (arXiv:2601.04002v2, February 2026) refers to the first three for sufficient conditions.
- *New as far as we can tell:* Theorem H, Corollary H1, the idea to resample only a piece of the field with a bounded spectral density, and the count with signs for a constant δ. Searches of the audit, 22 December 2026 (all works that cite the papers above in Semantic Scholar, arXiv lists of seven authors, web), and of the reconstruction: no earlier proof found.

## On the sheets
N225: Theorem B; the older special cases (3), (4), (8), (15) are shortened. N094: one remark in "Previous results".

## Fields with C² paths
Section 7 of `audit_hostile_F.md` proves Theorem H for fields with C² paths (proposition of the auditor). Second reading (`second_reading_C2_extension.md`, 03:07–03:09 PT, after this record): VALID. In this form the theorem contains items (3) and (8) of the sheet N225 completely. It is proved in this form in the paper `nodal-count-variance-lower`, which passed two paper audits; the sheet states it for C³ paths and refers to the paper.

## What stays open
The order of the variance when the covariance is not integrable, in general; the asymptotics in balls; fields with a singular spectral measure.

---

# Part G — regular ensembles on the sphere (N096 goal (b); N094)

## Verdict (22 December 2026, 03:06 PT): VERIFIED — partial results on N096 and N094
(f_L) is a regular ensemble in the sense of F. Nazarov and M. Sodin (J. Math. Phys. 61 (2020), 123302): isometry-invariant Gaussian functions on the sphere of radius L, 𝔼f_L² = 1, covariance K_L(x,y) = k_L(d(x,y)) bounded in C^(3+ν,3+ν) uniformly in L, |k_L(d)| ≤ C₀(1+d)^(−γ), γ > 0. Q_L = ∫K_L(x₀,y)²dy, and N(f_L) is the number of components of {f_L = 0}.
**Theorem I.** There are c > 0 and L₀ with Var N(f_L) ≥ c L²/(1+Q_L) for all L ≥ L₀. So Var N(f_L) ≥ c L^(2γ) for γ < 1, ≥ c L²/log L for γ = 1, ≥ c L² for γ > 1. The same holds if f_L(−x) = ±f_L(x) and |k_L(d)| ≤ C₀(1+min(d,πL−d))^(−γ).

For spherical harmonics (γ = ½, Q_L of order n) this is Theorem G of part E. Not claimed: optimality, upper bounds, other levels, values of c and L₀.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A7.md` | c0f4d687f03090871bb2ba1853310fc5 (audited); 52cbcc8c99c247337b3eee6e2cf74cae (now) | uses Lemmas 4.1, 5.1, 6.1, 6.2 of `constructor_A5.md`; since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_F.md`, Section 3 | 5b0618e73078bade9f4280dbd9033389 | hostile audit |
| `blind_statements_G.md`, `blind_reconstruction_G.md` | dcf69b4cbc6eaae49cc2517856cd4594, f6e477ee5c46f783dfee028fd8d916a5 | blind reconstruction, level 1 |

## Checks
- **Hostile audit** (22 December, 02:06–02:47 PT). Lemmas 2.1, 3.1, 3.2 and Theorem I VALID in both cases, also the four lemmas of `constructor_A5.md`, whose proofs do not use the equation Δu = −u. The definition of a regular ensemble was compared with the source. Fixes: F3, F5 of part F.
- **Blind reconstruction G** (level 1, statements only; 22 December, 02:22 PT). Theorem I VALID with a complete proof of its own (Proposition 2 of `blind_reconstruction_F.md`, saddles with a loop, compactness for the local limits). Its author had read an earlier version of the statements, without the case of antipodal symmetry. His Sections 1–4 prove the case of the definition above; Section 6 adds the changes for the antipodal symmetry, written for spherical harmonics.
- **Third reading** by the recorder, who is the author of the audit and opened the reconstruction only after his report was final: read line by line, 02:54 PT: no gap. The changes of Section 6 there are valid for every ensemble with antipodal symmetry: the local limits and the one-point bounds are the same; the two-point bound holds for points at distance ≥ r from each other and from the antipodes of each other, because f_L(−y) = ±f_L(y) and k_L is small when both distances are large; one point of each pair ±p is used, and the changes of the count at x and −x are equal. So this case has two proofs, too.

## Known and new
- *Known:* Var N(f_L) ≥ L^σ with an unquantified σ > 0, the notion of a regular ensemble, the role of the near-critical saddles and the compactness argument (Nazarov–Sodin 2020).
- *New as far as we can tell:* the explicit bound. Searches as in part F.

## On the sheets
N096: Theorem 4 (with two sentences on Q_L that are checked in the errata of `constructor_A7.md`). N094: item (10).

## What stays open
The true order of the variance for regular ensembles with unbounded Q_L.

---

# Part E — all components, the linear lower bound (N096 goal (b); N225, Question 2)

## Verdict (22 December 2026, 02:41 PT): VERIFIED — partial results on N096 and N225
N(f_n) is the number of components of {f_n = 0} on 𝕊²; N(R;F) is the number of components of {F = 0} contained in the disc of radius R, F the random plane wave with covariance J₀(|x−y|).
1. **Theorem G.** There are c > 0 and n₀ with Var N(f_n) ≥ c n for all n ≥ n₀; the same for the number of nodal domains.
2. **Theorem G′.** There are c > 0 and R₀ with Var N(R;F) ≥ c R for all R ≥ R₀.

Before: n^σ with a small unquantified σ (Nazarov–Sodin 2020), and c n/log n (part B). So goal (b) of N096 holds for spherical harmonics with σ = 1. No values of c, n₀, R₀ are given.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A5.md` | e6388307ba8e09618153bb1ac33b9f7d (audited); 8cdffc291e66365c5fb512289183b631 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_E.md` | bf93e94ba85342861dbdc0429ed9d08a | hostile audit |
| `blind_statements_E.md` | 484be72a334f3aabc6e2bd998b772dba | statements |
| `blind_reconstruction_G.md`, Section 6, with `blind_reconstruction_F.md`, Section 3 | f6e477ee5c46f783dfee028fd8d916a5, 0edaf4e367c1d6c382db6a4e1129138b | independent proof (see below) |
| `blind_reconstruction_E.md` | 032ad683482672e763ef406f06e52605 | blind reconstruction, level 1; finished at 03:56 PT, after the verdict (see below) |

`code_A5/`, `code_audit_E/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit E** (22 December, 01:51–02:42 PT; verdict 02:26 PT). All lemmas, all steps and both theorems VALID; no gap. Fixes F1–F7 concern credit and wording; the auditor has checked the errata. Tests: the count along straight paths of random plane waves agrees with the sign rules of Lemma 5.1 at all 435 events of 14 paths; all inequalities of Lemma 6.2 hold for hostile point sets; an end-to-end test on the sphere for n = 30 confirms signs and factors.
- **Independent proof** (22 December, 02:22 PT): Section 6 of `blind_reconstruction_G.md`, with Proposition 2 of `blind_reconstruction_F.md`. Its author worked on the statements of parts F and G and found the two bounds as a by-product. He states that they are not contained in the statements given to him. (The present version of `blind_statements_G.md`, saved at 02:06 PT, does contain the bound for spherical harmonics, as an example; he had read the file at 02:03 PT, and his text quotes only the case without antipodal symmetry.) In any case he had seen no proof, so the level is 1 (statements only) or better. Same powers. The structure is the same (resampling at about c n saddles with a small loop, comparison with a second law, Kac–Rice count of all other changes). Different: the second law is given by a positive operator that depends on the first field and is controlled by trace inequalities; only saddles with critical values of one sign are used.
- **Third reading** by the recorder: `constructor_A5.md` read completely; `blind_reconstruction_F.md`, Section 3 (Proposition 2), and `blind_reconstruction_G.md`, Sections 1–4 and 6, read line by line, 02:41 PT: no gap. The constants are chosen in a correct order in both proofs.
- **Blind reconstruction E** (level 1, from `blind_statements_E.md` alone; all proofs on file 03:19 PT, final 03:56 PT, so after the verdict, which rests on the audit and on the independent proof above). Theorems G and G′ VALID, no correction. It is a third proof, and a different one: no second law is used. Var N ≥ (𝔼[NT])²/𝔼T² with an explicit variable T, the integral over a disc of a function of a finite jet of the field. A Kac–Rice formula writes 𝔼[NT] as a sum over the saddles at level 0; the terms from saddles with a small loop have one sign, and the variance of the contribution of all distant points is only O(εn), ε = δ/n. Its own search (arXiv, web) found no linear lower bound at level 0. Nobody else has read this proof line by line. Numerical checks: `code_blind_E/`.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1, F2 | comparison with a second law, and the count of the changes along a path by the Kac–Rice formula: Beliaev–McAuley–Muirhead 2022, §2.3 and §4, with a lemma of Chatterjee and the total variation distance | on the sheets N096, N225; errata |
| F3 | the χ²-distance is bounded for arbitrary correlations | on the sheets N096, N225; errata |
| F4 | variances change by ±2τ, standard deviations by ±τ | on the sheets N096, N225; errata |
| F5 | σ = 1 only for spherical harmonics | on the sheet N096; errata |
| F6 | source of the numerical value 0.12 n² | errata |
| F7 | Nazarov–Sodin have additive terms at a positive proportion of their saddles, too; new are loops of bounded size | on the sheets N096, N225; errata |

The sentences with the older bounds were changed on N096, N225, N088 and N094.

## Known and new
- *Known:* as in part B; the scheme of a second law and the count along a path (D. Beliaev, M. McAuley, S. Muirhead, Probab. Math. Phys. 3 (2022), 105–144; bounds for the random plane wave at levels ℓ ≠ 0).
- *New as far as we can tell:* the order n (and R), the local construction, and the second law that depends on the first field. Searches of the audit, 22 December 2026, 01:55–02:26 PT (arXiv, works citing the two papers above, web): no explicit exponent at level 0 found. OpenAlex did not answer.

## What stays open
The order of Var N(f_n) (conjecture: n^(2+o(1)); bounds now c n and C n³, the upper one from `targets/nodal-variance-cubic/`) and of Var N(R;F) at the nodal level (bounds now c R and o(R³), the upper one from `targets/level-count-clt/`); every lower bound n^σ with σ > 1. (General regular ensembles: part G. Added at 03:06 PT: the upper bounds are now C n^(5/2) and C R^(5/2), `targets/nodal-variance-cubic/AUDIT.md`.)

---

# Part D — the spectral measure as a parameter (N225, Question 2)

## Verdict (22 December 2026, 02:41 PT): VERIFIED — partial results on N225; for the isotropic plane wave conditional
For a smooth positive function a on the unit circle with a(−ξ) = a(ξ) let F_a be the stationary Gaussian field in the plane with the spectral measure a dθ/2π, and ν(a) = lim 𝔼N(R;F_a)/(πR²). F_1 is the random plane wave.
1. **Theorem D.** (i) inf ν(a) = 0 < ν(1) (known, see below). (ii) If ν(a₀) ≠ ν(b), then Var N(R;F_a) ≥ c R³ for large R, for a = (1−s)a₀ + sb and all s in a set of positive measure. More precisely, the bound holds for every a for which liminf_(τ→0+) τ⁻¹|ν(a+τb) − ν(a)| > 0 with some smooth b.
2. **Theorem E.** R²|ν(1+εb) − ν(1)| ≤ CR + C exp(CRε²)(Var N(R;F_1))^(1/2) for R ≥ R₀, 0 < ε ≤ ε₀. *Conditional consequence:* if liminf_(ε→0+) ε⁻²|ν(1+εb) − ν(1)| > 0 for one b, then Var N(R;F_1) ≥ c R². **This hypothesis is open**; numerical experiments support it.
3. **Theorem F.** Let the spectral measure of a stationary Gaussian field in the plane have a density ρ, let ξ·∇√ρ be a function, and ∫(1+|ξ|¹⁰)(ρ + (ξ·∇√ρ)²)dξ < ∞. Then for every ℓ the number of components of {F = ℓ}, and of {F ≥ ℓ}, in the disc of radius R has variance ≥ c R² for large R.

By Theorem D (ii) the assumptions of Theorem 1 of Sodin's lecture notes do not imply a variance of volume order at the nodal level. Not claimed: a value of s in Theorem D, or that every non-constant a gives the order R³.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A4.md` | 829282203fb0a0a31396692008af3cd4 (audited); fec1cba40f0c972cd85db62d7dd8f383 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_D.md` | 8fe1d642679864b1faf9662ec47280fb | hostile audit |
| `blind_statements_D.md`, `blind_reconstruction_D.md` | eef652b3bfe18769de4be60e0825f05a, 0924385bccceadf9cadd6f8794d7ec06 | blind reconstruction, level 1 |

`code_A4/`, `code_audit_D/`, `code_blind_D/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit D** (22 December, 01:40–02:17 PT). All lemmas and Theorems D, E, F VALID; no gap. Fixes F1–F5 concern credit and wording. Additions: the criterion with the lower derivative in Theorem D (A1), excursion sets in Theorem F (A2), the upper bound C R^(7/2) for the fields F_a in squares (A3, from Beliaev–McAuley–Muirhead 2025, Theorem 4).
- **Blind reconstruction D** (level 1, statements only; 22 December, 01:40–01:53 PT). Theorems D, E, F VALID with complete proofs of its own; no correction. The structure is the same (χ²-distance of two Gaussian laws, fields driven by the same white noise, Kac–Rice count along the segment between them). Different: a self-contained proof of part (i); the interpolation is made non-degenerate by an auxiliary noise; the smaller factor (exp(CRε²)−1)^(1/2) in Theorem E; a sufficient condition for Theorem F (for instance a Schwartz covariance function).
- **Third reading** by the recorder, who is the author of the audit and opened the reconstruction only after the verdict: read completely, no gap. A1 follows from its Lemma 5 in the same way. The case {F ≥ ℓ} of Theorem F (A2) is also contained in Theorem H of part F, for which `blind_reconstruction_F.md` has a complete proof.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | Theorem D (i) is known: P. Kurlberg, I. Wigman, Adv. Math. 330 (2018), 516–552, Theorem 1.3 and Lemma 3.5 | on the sheet N225; errata |
| F2 | the method of Beliaev–McAuley–Muirhead (2022) was misattributed | on the sheet N225; errata |
| F3, F4 | two sentences in remarks | errata |
| F5 | hypothesis of Theorem F completed in the sheet text; Theorem E marked as conditional | on the sheet N225; errata |

## Known and new
- *Known:* Theorem D (i) and the continuity of ν (Kurlberg–Wigman 2018); the strategy "change a parameter on which the mean count depends, and bound the distance of the two laws" with the level as the parameter (Beliaev–McAuley–Muirhead 2022, Theorems 2.7 and 2.15).
- *New as far as we can tell:* Theorem D (ii), Theorem E, and Theorem F in this generality. For white-noise fields with decaying kernels the order R² was known before (items (3) and (8) of the sheet N225 and the credits there).

## Worth on the sheets
N225: items (13)–(15). N096: one conditional sentence that refers to item (14). N088: nothing.

## What stays open
The hypothesis of Theorem E; the order of the variance for the fields F_a in Theorem D (between R³ and, for squares, R^(7/2)); radial jumps of the spectral density in Theorem F (covered by part F).

---

# Part B — all components (N096 goal (b); N225, Question 2)

*Superseded by part E, which has the same statements without the logarithm. The record below is unchanged.*

## Verdict (22 December 2026, 01:47 PT): VERIFIED — partial results on N096 and N225
N(f_n) is the number of components of {f_n = 0} on 𝕊²; N(R;F) is the number of components of {F = 0} contained in the disc of radius R.
1. **Theorem B.** There are c > 0 and n₀ with Var N(f_n) ≥ c n/log n for all n ≥ n₀; the same for the number of nodal domains, N(f_n)+1 almost surely.
2. **Theorem B′.** There are c > 0 and R₀ with Var N(R;F) ≥ c R/log R for all R ≥ R₀.

Before: n^σ with a small unquantified σ (Nazarov–Sodin 2020). So goal (b) of N096 holds for spherical harmonics with every σ < 1. No values of c, n₀, R₀ are given.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A2.md` | 6299a3b94f34f7e184f2835462605bd4 (audited); bc5c3ed3ce20906b1a6f6c184272d60a (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_B.md` | 12c04136bf794a5969771dd9b37362dd | hostile audit |
| `blind_statements_B.md`, `blind_reconstruction_B.md` | 0dbb823c823983f13b666f1965604e17, 176d087260ad7e3db07623c79e461834 | blind reconstruction, level 1 |

`code_audit_B/`, `code_blind_B/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit B** (21 December, 23:15 PT – 22 December, 01:22 PT). All lemmas and both theorems VALID; no error found. Fixes F1–F6 concern credit and wording. Test on random spherical harmonics of degree 24, 25, 40, 61: the number of components computed from the signs at the near-critical saddles agrees with an independent count in 155 of 155 cases.
- **Blind reconstruction B** (level 1, statements only; 21 December, 23:40 PT – 22 December, 01:20 PT). Both theorems VALID with a complete proof of its own and exactly the same powers. The structure is the same (resampling, signs at low saddles, saddles with a small loop). Different: the lemma on Gaussian vectors (projections, and the Hermite coefficients of order 2 and 3), and an event of positive probability instead of one of probability close to 1.
- **Third reading** by the recorder, who is the author of the audit and opened the reconstruction only after the verdict: Sections 1–6 of the reconstruction read, no gap. The constants are chosen in a correct order in both proofs.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | the additive term at a saddle where a nodal line returns to itself is due to Nazarov–Sodin 2020, §§12.6–12.8, 14.3.3 | on the sheets N096, N225; errata |
| F2 | goal (b) only for spherical harmonics, not for general regular ensembles | on the sheet N096; errata |
| F3 | exponents σ ≥ 1 stay open, not only σ > 1 | on the sheet N096; errata |
| F4, F5 | wording of the proposed sheet text | on the sheets N096, N225; errata |
| F6 | sentences on N096, N088, N225, N094 that became outdated | changed on the four sheets |

## Known and new
- *Known:* the resampling, the reduction to the signs at near-critical saddles, the additive terms, and the bound n^σ with a small unquantified σ for regular ensembles on the sphere and for spherical harmonics (F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302, arXiv:2006.07730). D. Beliaev, M. McAuley, S. Muirhead (Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), §1) expect that this extends to discs.
- *New as far as we can tell:* the explicit exponent, the local construction of a positive proportion of additive saddles, and the treatment of the correlated values, which needs no separation of the saddles. Searches of the audit and of the reconstruction, 21–22 December 2026 (arXiv, works citing the papers above, full texts of 2025–2026, web): no explicit exponent at level 0 found. OpenAlex did not answer; the citing works come from Semantic Scholar.

## What stays open
At the time of this record: the order of Var N(f_n) (conjecture: n^(2+o(1)); bounds c n/log n and C_γ n^(10/3+γ)) and of Var N(R;F) at the nodal level; every lower bound n^σ with σ ≥ 1; general regular ensembles. See part E for the present state.

---

# Part C — components of bounded diameter (N096; N225, Question 2; N088)

## Verdict (22 December 2026, 01:47 PT): VERIFIED — partial results on N096 and N225
Let j = 2.404… be the first positive zero of J₀ and let ρ > 2j be fixed. N_ρ(f_n) is the number of components of {f_n = 0} of diameter ≤ ρ/n; N_ρ(R;F) is the number of components of {F = 0} of diameter ≤ ρ contained in the disc of radius R. All constants depend on ρ.
1. **Theorem C.** c n² ≤ Var N_ρ(f_n) ≤ C n² log n for all n ≥ n₀.
2. **Theorem C′.** Var N_ρ(R;F) ≥ c R² for all R ≥ R₀.

(For ρ < 2j there are no such components, on the sphere for large n.) Nothing follows for Var N(f_n).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A3.md` | 7c4bcf536e76d9cc27965a18b9317c82 (audited); 5c04a82c1b337dc30760e0eaa81f7244 (now) | proves the upper bound with (log n)⁵; since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_C.md` | 3c49ad8c1da81c1aa3c33c7264dc3e2a | hostile audit |
| `blind_statements_C.md`, `blind_reconstruction_C.md` | 8b3549a4107c1951c097b0e847fdf929, cc5a6d2002f0501f62feefbde6dc527e | blind reconstruction, level 1 |
| `second_reading_proposition_M.md` | 2eaf2f9ee0511b19492ded5ce641f614 | second reading of Proposition M of the audit |

`code_audit_C/`, `code_blind_B/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit C** (22 December, 00:15–01:22 PT). All lemmas and both theorems VALID; no error found. Fixes G1–G6 concern wording and one table. Exact test of the mechanism: for the nodal length and for the number of critical points the generating function of the proof gives the known leading constants of the variance, 1/32 and 1/(27π²).
- **Blind reconstruction C** (level 1, statements only; finished 22 December, 01:20 PT). Both theorems VALID with complete proofs of its own. The lower bound is proved in a different way (test against an integral of fifth Hermite polynomials over the places where the local count jumps). The upper bound is better than the statement: C n² log n instead of C n² (log n)⁵.
- **The upper bound C n² log n** has two independent proofs: Section 4 of `blind_reconstruction_C.md`, and parts (a), (b) of Proposition M in Section 3 of `audit_hostile_C.md`. The recorder, who is the author of the second one, has checked the first one line by line (Lemmas 1–4 and Section 4), 22 December, 01:41–01:44 PT: no gap.
- **Third reading** by the recorder (as in part B): Sections 1–7 of the reconstruction read, no gap.

Section 3 of `audit_hostile_C.md` also contains the limit of Var N_ρ(f_n)/(n² log n) and the bounds of order R² log R for the plane wave (Proposition M, parts (c) and (d)). They were proved by the auditor and confirmed by one second reader (`second_reading_proposition_M.md`, 01:46–01:47 PT: VALID, one sentence on the order of the limits to be added). They have had no blind reconstruction and are not on the sheets. The lead at the end of that section is not proved.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| G1 | normalization of the constant v_q in the proposed text | on the sheets N096, N225; errata |
| G2 | no claim that the small components follow the Bogomolny–Schmit prediction | on the sheets N096, N088, N225; errata |
| G3, G4 | a constant for k = 0; 2ε instead of ε | errata |
| G5 | values in a numerical table | errata; no numbers on the sheets |
| G6 | one more reference | errata |

## Known and new
- *Known:* the spectral formula for the variance of a chaos component of a local functional and its use for positivity (L. Gass, arXiv:2501.07356, Theorems 1.1 and 1.4, for functions of finitely many derivatives at a point, with the remark that the results extend to local functionals); the vanishing of the components of order 1 and 2 (Gass, Marinucci, Peccati, Pistolato, Stecconi, arXiv:2512.17076); the exact order n² log n for the nodal length and the number of critical points (Wigman 2010; Cammarota–Wigman 2017). The upper bound follows the standard method for local functionals.
- *New as far as we can tell:* Theorems C and C′, and both arguments for the lower bound.

## What stays open
Whether the factor log n in Theorem C is needed (added 22 December, 02:40 PT: Var N_ρ(f_n) = 576 b_ρ² n² log n + O(n²) is proved in `targets/nodal-small-components-clt/`, so it is needed exactly when b_ρ ≠ 0; since 03:03 PT this is proved there for ρ slightly larger than 2j, Proposition N, and open for other ρ; see the `AUDIT.md` of that folder); uniformity in ρ; the number of the components of diameter much larger than 1/n, and with it Var N(f_n).

---

# Part A — a conditional lower bound (N096, N088; record of 21 December 2026, PT)

**Subject.** Lower bounds for the variance of the number N(f_n) of nodal components of the random spherical harmonic f_n of degree n (N096, goal (b); N088 (a)). Part A is `constructor_A.md`.

### Verdict (21 December 2026, 22:47 PT): VERIFIED as an inequality with a conditional consequence — N096 stays PARTIAL (upper bound), N088 stays without progress
Let P_n be the Legendre polynomial, Z_s = sP_n(⟨·,e⟩), D_F(w) = 𝔼F(f_n+w) − 𝔼F(f_n).
1. **Theorem 1.** For every square integrable functional F that is invariant under rotations and under multiplication by every real constant c ≠ 0 (c = −1 included), and every harmonic w ≠ 0 of degree n ≥ 1: Var F(f_n) ≥ D_F(w)² / ∫_{SO(3)}(cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩²)dg.
2. **Theorem 2.** Var F(f_n) ≥ n²D_F(Z_s)²/(C s⁸e^{s²} log n) for all n ≥ 2 and all s > 0, C absolute; for fixed s the denominator in Theorem 1 is (s⁸/16π²)(log n)/n² + O_s(n^{−2}).
3. **Corollary 3 (conditional).** With D_n(s) = 𝔼N(f_n+Z_s) − 𝔼N(f_n): (i) if |D_n(s)| ≥ n^{−ε} for some s with 0 < s² ≤ ε log n, then Var N(f_n) ≥ n^{2−4ε} (n ≥ n(ε)); (ii) if |D_n(s)| ≥ c log n for a fixed s, then Var N(f_n) ≥ c′n² log n.

**The hypotheses of Corollary 3 are open.** No unconditional lower bound for Var N(f_n) follows from part A. (When part A was recorded, the best one was n^σ with a small unquantified σ, Nazarov–Sodin 2020; since 22 December 2026 see part E.) Numbers for small n (D_20(4) ≈ −1.6) decide nothing for large n.

### Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | ec43f563a9c4ebbf84c6d77e02f50cb8 (audited); 48288524ae9dddfc1676c59e3b1ed7dd (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | dd562afd07c4d0a66a34388fb40a8d19 | hostile audit |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | 2a96b40f64de9ca8922410de8c98befd, 41a55cd0914124fc09a137ea4eadaa12 | blind reconstruction, level 1 |

`code_audit_A/`, `code_blind_A/`: quadratures and Monte Carlo; no proof depends on them.

### Checks
- **Hostile audit A** (21:47–22:31 PT). Lemma 3.1, Theorems 1, 2 and Proposition 5.1 VALID; Corollary 3 VALID as a conditional statement. Fixes G1–G6 concern credit and presentation. The constant in Theorem 1 is sharp: for F = ∫H₄(f_n) the inequality becomes an equality as s → 0. For zonal shifts the audit gives a shorter form, D_F(Z_s) = Cov(F, (4π)^{−1}∫e^{sf_n(x)−s²/2}dx); the proof on the sheet N096 uses it.
- **Blind reconstruction A** (level 1, statements only; 21:47–22:28 PT). Theorems 1, 2 and Corollary 3 VALID with own complete proofs; no correction; C = 1/6 is enough. It also shows that both invariances of F are needed, that for the nodal length the bound is asymptotically an equality, and that the conditional rate n² log n is the true rate for the number of critical points.
- **Third reading** by the recorder, who is the author of the audit and had not seen the reconstruction before the verdict: Sections 1–6 of the reconstruction read, no gap. The proof printed on the sheet N096 contains every step (Cameron–Martin formula, vanishing of the orders 1, 2, 3, variance of each order, Bernstein's inequality, Cauchy–Schwarz).
- **Second look at the printed proof** (22:56–23:08 PT, by the author of the reconstruction; `../semi-one-sided-2/second_look_printed_proofs.md`, md5 5f12d933ac49a0539cf97e583d5987be): inequality and printed proof on N096 CORRECT and complete, remark on N088 CORRECT. Two corrections of wording on N096, C5 (quantifier of ε) and C6 (the general sentence needs invariance under c = −1 as well, with a counterexample otherwise), applied at 23:15 PT.

### Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| G1 | the group-averaged Chapman–Robbins inequality is known; vanishing of the orders 1 and 2 is known also for component counts | on the sheet N096, errata |
| G2 | the method of Beliaev–McAuley–Muirhead (2022) was misattributed | errata |
| G3 | measurability of N and N ≤ n² | on the sheet N096, errata |
| G4 | three decimals; one ambiguous phrase | errata |
| G5 | the hypothesis is only sufficient and is open | on both sheets, errata |
| G6 | erratum to Wigman's paper (constant 1/32, not 65/32) | on both sheets, errata |

`blind_reconstruction_A.md`, Section 7, also quotes the constant 1/32 with the paper of 2010 only; there too the erratum (Comm. Math. Phys. 309 (2012), 293–294) belongs to the reference.

### Known and new
- *Known:* the Chapman–Robbins inequality for orbits of a compact group (E. Abbe, J. M. Pereira, A. Singer, IEEE ISIT 2018, 561–565, arXiv:1801.04366, Theorem III.2; also arXiv:1710.02793v3, Theorem III.5); the vanishing of the chaoses of order 1 and 2 for functionals with the two invariances, Betti numbers of the nodal set included (L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, arXiv:2512.17076, Corollaries 2.18–2.20); ∫₋₁¹P_n⁴ ~ (3/π²)(log n)/n².
- *New as far as we can tell, low technical novelty:* the combination of the two, the evaluation for zonal shifts, and the use for N(f_n).

### Worth on the sheets
- N096: a conditional remark ("Remark: a sufficient condition for the lower half of the conjecture"), with proof. The label of the sheet does not change.
- N088: a conditional remark that refers to N096. "No progress yet" is unchanged.
- N225 (plane wave): nothing. The argument needs an irreducible action of a compact group.
No paper of its own.

### What stays open
The size of D_n(s) for large n, in particular whether it is non-zero.
