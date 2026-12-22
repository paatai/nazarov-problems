Curated by Paata Ivanisvili

# AUDIT — target `level-count-clt` (N225, Question 2; 22 December 2026, PT)

## Object
The random plane wave g with covariance J₀(|x−y|) (called F on the sheet), Ω ⊂ ℝ² bounded, convex and open. N(R,ℓ) is the number of components of {g = ℓ} (LS), or of {g ≥ ℓ} (ES), contained in RΩ; ν(ℓ) is their mean number per unit area. Theorem 1:
- (a) ν is C¹ on ℝ∖{0}.
- (b) N − EN = c(ℓ)∫_{RΩ}(g² − 1) + o(R^{3/2}) in L², with c(ℓ) = −½ℓν′(ℓ) for ℓ ≠ 0 and c(0) = 0.
- (c) For ℓ ≠ 0: Var N/R³ → (ℓ²ν′(ℓ)²/2π)∬_{Ω×Ω}dxdy/|x−y|, which is (8/3)ℓ²ν′(ℓ)² for the unit disc. For ℓ = 0: Var N = o(R³).
- (d) Asymptotic normality if ℓν′(ℓ) ≠ 0; for several levels a joint limit with one normal variable.

Question 2 of the source asks for the asymptotics of the variance for the zero set. The other results on N225 for the plane wave have their own records: `targets/plane-wave-variance/AUDIT.md` (concentration at the nodal level), `targets/plane-wave-level/AUDIT.md` (concentration at every level), `targets/nodal-variance-lower/AUDIT.md` (lower bounds at the nodal level).

## What is settled and what is open
- *Settled:* the exact asymptotics of the variance and a central limit theorem at every level ℓ ≠ 0 with ν′(ℓ) ≠ 0. By Proposition 2.20 of Beliaev–McAuley–Muirhead (Electron. J. Probab. 25 (2020)) these levels include (−∞,0) ∪ (0,0.87] ∪ [1,∞) for ES and |ℓ| ≥ 1 for LS.
- *Open:* the order of the variance at the exceptional levels, that is, at ℓ = 0 and at the zeros of ν′. There only o(R³) is proved. At the nodal level the lower bound is cR/log R (`targets/nodal-variance-lower/`). It is not known whether there are finitely many exceptional levels.

## Files
- `constructor_A.md`: md5 fc31c18348da9b2bc235ded221273866 (the audited version); now 9bcde39cb443b0583628294a72e984c2 with Section 13, *Errata after the audit* (E1–E8: credits and wording).
- `audit_hostile_A.md`: md5 a38d650b2f03fc0ac52ef24217ed78bc (01:55 PT).
- `blind_statements_A.md` (statements only): md5 ea1e1c4914cdf7cf06f7399ca6d69a85. `blind_reconstruction_A.md`: md5 cfc43fd8b7fce4cee268decb19c5d100 (02:10 PT). `blind_hints_A.md` was prepared, but by the report it was not opened.
- `code_A/`, `code_audit_A/`, `code_blind_A/`: numerics, evidence only.

## Verdicts
| Claim | Hostile audit A | Blind reconstruction A (level 1) |
|---|---|---|
| (a) | VALID | VALID, from the theorem of Muirhead, Rivera and Vanneuville |
| (b), ℓ ≠ 0 | VALID | VALID (own proof) |
| (b), ℓ = 0 | VALID | VALID (own proof) |
| (c) | VALID | VALID |
| (d) | VALID | VALID |

The two proofs of (b) are different. The constructor splits the level curves by their length up to √R, shows that each part depends on about as many Fourier–Bessel modes, and expands in Wiener chaoses; the coefficient comes from scaling. The reconstruction writes the variance as 2∫E‖DP_sN‖²ds, where DP_sN is given by a signed measure on the critical points at height ℓ at which the count jumps; the restriction estimate for the circle gives Var N ≤ CR³ at every level, and only the first chaos of the density of this measure has spectral mass on the circle. It gives the constant in a second form, c(ℓ) = ½ℓp(ℓ), p(ℓ) = density per unit area and height of these critical points, each counted with the change of N when the critical value increases through ℓ; p = −ν′ off 0.

## Third reading (recorder)
The reconstruction was read completely: correct. The identity behind its constant, E[Ψ_s(0)g(0)] = e^{−2s}ℓp(ℓ), was also checked numerically (ES, ℓ = 1.5, s = 0.3: 0.012397 ± 0.000017 against 0.012394). The simulations of the three parts agree: at ℓ = 0.5, 1.5, 2 the slope of the regression of N on ∫(g² − 1) is −½ℓν′(ℓ) within the errors, and at ℓ = 0 it is 0 within the errors.

## Fixes
F1–F6 of the audit concern credits and wording. All are applied: errata E1–E6 at the end of `constructor_A.md`, and the text of the sheet. The reconstruction asks for no correction. *Added while recording:* the level 0.87 is included in the range for ES (E7); the second form of the constant (E8). On the sheet the bounds R^{10/3+γ} in items (2) and (6) are marked as superseded.

## Known and new
- Known, not found stated: (a). It follows from Theorem 2.11 of Beliaev–McAuley–Muirhead (2020) and Theorem 1.3 of Muirhead–Rivera–Vanneuville (Ann. Probab. 51 (2023)).
- Known: the lower bound cR³ under a condition on the derivative of ν (Beliaev–McAuley–Muirhead, Probab. Math. Phys. 3 (2022)); the formula for the variance of the count in a box in terms of pairs of pivotal critical points (the same authors, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025), Theorem 2) and the formula for ν′ (2020 paper, Theorem 2.10); the dominance of the second chaos for local functionals (for the Euler characteristic: Di Bernardino–Shevchenko–Todino, arXiv:2406.01725). Precedents for non-local functionals: McAuley–Muirhead (arXiv:2501.14707, Theorem 1.4; lattice Gaussian free field) and Gass–Marinucci–Peccati–Pistolato–Stecconi (arXiv:2512.17076, Corollary 2.20; spherical harmonics of unit norm).
- New as far as we can tell: (b), (c), (d). They prove Conjecture 2.22 of the 2022 paper for the plane wave, with the exceptional set {0} ∪ {ν′ = 0}, except that this set is not shown to be finite, and with a constant that depends on the shape of the domain. They answer Question 2.24 there (yes) and, off the exceptional set, Question 2.25 (yes).

## Not recorded on the sheet
A remark of the audit (end of its Section 3): the exceptional set contains a non-zero level for both counts. For ES, ν′ changes its sign between 0.87 and 1; for LS one uses in addition ν(0) < ν(1) (Beliaev–McAuley–Muirhead, Probab. Theory Related Fields 178 (2020), Proposition 1.15). It has been read by its author only and stays off the sheet until a further reader has confirmed it.

## Recorded
Sheet N225 (stays partial; literature status PARTIALLY SOLVED), 22 December 2026, 02:21 PT.
