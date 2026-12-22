Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-lower`, part A (N096, N088; 21 December 2026, PT)

**Subject.** Lower bounds for the variance of the number N(f_n) of nodal components of the random spherical harmonic f_n of degree n (N096, goal (b); N088 (a)). Part A is `constructor_A.md`. Later parts of the target, if any, are not covered by this record.

## Verdict (21 December 2026, 22:47 PT): VERIFIED as an inequality with a conditional consequence — N096 stays PARTIAL (upper bound), N088 stays without progress
Let P_n be the Legendre polynomial, Z_s = sP_n(⟨·,e⟩), D_F(w) = 𝔼F(f_n+w) − 𝔼F(f_n).
1. **Theorem 1.** For every square integrable functional F that is invariant under rotations and under multiplication by every real constant c ≠ 0 (c = −1 included), and every harmonic w ≠ 0 of degree n ≥ 1: Var F(f_n) ≥ D_F(w)² / ∫_{SO(3)}(cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩²)dg.
2. **Theorem 2.** Var F(f_n) ≥ n²D_F(Z_s)²/(C s⁸e^{s²} log n) for all n ≥ 2 and all s > 0, C absolute; for fixed s the denominator in Theorem 1 is (s⁸/16π²)(log n)/n² + O_s(n^{−2}).
3. **Corollary 3 (conditional).** With D_n(s) = 𝔼N(f_n+Z_s) − 𝔼N(f_n): (i) if |D_n(s)| ≥ n^{−ε} for some s with 0 < s² ≤ ε log n, then Var N(f_n) ≥ n^{2−4ε} (n ≥ n(ε)); (ii) if |D_n(s)| ≥ c log n for a fixed s, then Var N(f_n) ≥ c′n² log n.

**The hypotheses of Corollary 3 are open.** No unconditional lower bound for Var N(f_n) follows; the best one is still n^σ with a small unquantified σ (Nazarov–Sodin 2020). Numbers for small n (D_20(4) ≈ −1.6) decide nothing for large n.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | ec43f563a9c4ebbf84c6d77e02f50cb8 (audited); 48288524ae9dddfc1676c59e3b1ed7dd (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | dd562afd07c4d0a66a34388fb40a8d19 | hostile audit |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | 2a96b40f64de9ca8922410de8c98befd, 41a55cd0914124fc09a137ea4eadaa12 | blind reconstruction, level 1 |

`code_audit_A/`, `code_blind_A/`: quadratures and Monte Carlo; no proof depends on them.

## Checks
- **Hostile audit A** (21:47–22:31 PT). Lemma 3.1, Theorems 1, 2 and Proposition 5.1 VALID; Corollary 3 VALID as a conditional statement. Fixes G1–G6 concern credit and presentation. The constant in Theorem 1 is sharp: for F = ∫H₄(f_n) the inequality becomes an equality as s → 0. For zonal shifts the audit gives a shorter form, D_F(Z_s) = Cov(F, (4π)^{−1}∫e^{sf_n(x)−s²/2}dx); the proof on the sheet N096 uses it.
- **Blind reconstruction A** (level 1, statements only; 21:47–22:28 PT). Theorems 1, 2 and Corollary 3 VALID with own complete proofs; no correction; C = 1/6 is enough. It also shows that both invariances of F are needed, that for the nodal length the bound is asymptotically an equality, and that the conditional rate n² log n is the true rate for the number of critical points.
- **Third reading** by the recorder, who is the author of the audit and had not seen the reconstruction before the verdict: Sections 1–6 of the reconstruction read, no gap. The proof printed on the sheet N096 contains every step (Cameron–Martin formula, vanishing of the orders 1, 2, 3, variance of each order, Bernstein's inequality, Cauchy–Schwarz).
- **Second look at the printed proof** (22:56–23:08 PT, by the author of the reconstruction; `../semi-one-sided-2/second_look_printed_proofs.md`, md5 5f12d933ac49a0539cf97e583d5987be): inequality and printed proof on N096 CORRECT and complete, remark on N088 CORRECT. Two corrections of wording on N096, C5 (quantifier of ε) and C6 (the general sentence needs invariance under c = −1 as well, with a counterexample otherwise), applied at 23:15 PT.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| G1 | the group-averaged Chapman–Robbins inequality is known; vanishing of the orders 1 and 2 is known also for component counts | on the sheet N096, errata |
| G2 | the method of Beliaev–McAuley–Muirhead (2022) was misattributed | errata |
| G3 | measurability of N and N ≤ n² | on the sheet N096, errata |
| G4 | three decimals; one ambiguous phrase | errata |
| G5 | the hypothesis is only sufficient and is open | on both sheets, errata |
| G6 | erratum to Wigman's paper (constant 1/32, not 65/32) | on both sheets, errata |

`blind_reconstruction_A.md`, Section 7, also quotes the constant 1/32 with the paper of 2010 only; there too the erratum (Comm. Math. Phys. 309 (2012), 293–294) belongs to the reference.

## Known and new
- *Known:* the Chapman–Robbins inequality for orbits of a compact group (E. Abbe, J. M. Pereira, A. Singer, IEEE ISIT 2018, 561–565, arXiv:1801.04366, Theorem III.2; also arXiv:1710.02793v3, Theorem III.5); the vanishing of the chaoses of order 1 and 2 for functionals with the two invariances, Betti numbers of the nodal set included (L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, arXiv:2512.17076, Corollaries 2.18–2.20); ∫₋₁¹P_n⁴ ~ (3/π²)(log n)/n².
- *New as far as we can tell, low technical novelty:* the combination of the two, the evaluation for zonal shifts, and the use for N(f_n).

## Worth on the sheets
- N096: a conditional remark ("Remark: a sufficient condition for the lower half of the conjecture"), with proof. The label of the sheet does not change.
- N088: a conditional remark that refers to N096. "No progress yet" is unchanged.
- N225 (plane wave): nothing. The argument needs an irreducible action of a compact group.
No paper of its own.

## What stays open
The size of D_n(s) for large n, in particular whether it is non-zero; every quantitative unconditional lower bound for Var N(f_n).
