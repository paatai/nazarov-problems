Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-lower`, parts A, B and C (N096, N225, N088; 21–22 December 2026, PT)

**Subject.** Lower bounds for the variance of the number of nodal components of the random spherical harmonic f_n of degree n and of the random plane wave F.

| Part | Result | Status |
|---|---|---|
| B | Var N(f_n) ≥ c n/log n; Var N(R;F) ≥ c R/log R | VERIFIED, 22 December 2026 |
| C | for fixed ρ > 2j: c n² ≤ Var N_ρ(f_n) ≤ C n² log n; Var N_ρ(R;F) ≥ c R² (components of diameter ≤ ρ/n, resp. ≤ ρ) | VERIFIED, 22 December 2026 |
| A | conditional lower bound through one zonal shift | VERIFIED, 21 December 2026 |

Later parts of the target, if any, are not covered by this record.

---

# Part B — all components (N096 goal (b); N225, Question 2)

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
The order of Var N(f_n) (conjecture: n^(2+o(1)); bounds now c n/log n and C_γ n^(10/3+γ)) and of Var N(R;F) at the nodal level; every lower bound n^σ with σ ≥ 1; general regular ensembles.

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
Whether the factor log n in Theorem C is needed (added 22 December, 02:40 PT: Var N_ρ(f_n) = 576 b_ρ² n² log n + O(n²) is proved in `targets/nodal-small-components-clt/`, so it is needed exactly when b_ρ ≠ 0, which is not proved there; see the `AUDIT.md` of that folder); uniformity in ρ; the number of the components of diameter much larger than 1/n, and with it Var N(f_n).

---

# Part A — a conditional lower bound (N096, N088; record of 21 December 2026, PT)

**Subject.** Lower bounds for the variance of the number N(f_n) of nodal components of the random spherical harmonic f_n of degree n (N096, goal (b); N088 (a)). Part A is `constructor_A.md`.

### Verdict (21 December 2026, 22:47 PT): VERIFIED as an inequality with a conditional consequence — N096 stays PARTIAL (upper bound), N088 stays without progress
Let P_n be the Legendre polynomial, Z_s = sP_n(⟨·,e⟩), D_F(w) = 𝔼F(f_n+w) − 𝔼F(f_n).
1. **Theorem 1.** For every square integrable functional F that is invariant under rotations and under multiplication by every real constant c ≠ 0 (c = −1 included), and every harmonic w ≠ 0 of degree n ≥ 1: Var F(f_n) ≥ D_F(w)² / ∫_{SO(3)}(cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩²)dg.
2. **Theorem 2.** Var F(f_n) ≥ n²D_F(Z_s)²/(C s⁸e^{s²} log n) for all n ≥ 2 and all s > 0, C absolute; for fixed s the denominator in Theorem 1 is (s⁸/16π²)(log n)/n² + O_s(n^{−2}).
3. **Corollary 3 (conditional).** With D_n(s) = 𝔼N(f_n+Z_s) − 𝔼N(f_n): (i) if |D_n(s)| ≥ n^{−ε} for some s with 0 < s² ≤ ε log n, then Var N(f_n) ≥ n^{2−4ε} (n ≥ n(ε)); (ii) if |D_n(s)| ≥ c log n for a fixed s, then Var N(f_n) ≥ c′n² log n.

**The hypotheses of Corollary 3 are open.** No unconditional lower bound for Var N(f_n) follows from part A. (When part A was recorded, the best one was n^σ with a small unquantified σ, Nazarov–Sodin 2020; since 22 December 2026 see part B.) Numbers for small n (D_20(4) ≈ −1.6) decide nothing for large n.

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
