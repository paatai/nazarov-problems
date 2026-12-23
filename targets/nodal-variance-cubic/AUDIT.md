Curated by Paata Ivanisvili

# AUDIT — target `nodal-variance-cubic` (N096, N225 Question 2, N088; 22 December 2026, PT)

## Object
f_n is the random spherical harmonic of degree n on S² (covariance P_n), N(f_n) the number of components of {f_n = 0}; g is the random plane wave (covariance J₀(|x−y|)), N(R) the number of components of {g = 0} contained in the disc of radius R. For 1 ≤ L ≤ n/40, m_n(L) is the L² norm of the number of components of {f_n = 0} contained in a fixed disc of radius 4L/n with diameter in [L/(4n), 4L/n]; always m_n(L) ≤ CL.

**Recorded statements**
- **Theorem 1.** Var N(f_n) ≤ C n^{5/2} for all n ≥ 1, C absolute.
- **Theorem 2 (reduction).** If m_n(L) ≤ A L^a for 1 ≤ L ≤ n/40, with a ∈ [0,1], A ≥ 1, then for n ≥ 40: Var N(f_n) ≤ C_a A² n^{3/2+a} for a > 1/2, ≤ C A² n² (log n)³ for a = 1/2, ≤ C_a A² n² log n for a < 1/2. So the upper half n^{2+o(1)} of the conjecture would follow from m_n(L) ≤ L^{1/2+o(1)}.
- **Theorem 3.** Var N(R) ≤ C R^{5/2} for all R ≥ 1 (nodal level), and Var N(R) = o(R^{5/2}).
- **Complement.** The exponent 5/2 in Theorems 1 and 3 can be lowered to 5/2 − c with an absolute c > 0, which is not explicit: in the plane by Theorem 2 of `targets/nodal-large-components/`, on the sphere by (7.3) of its `blind_reconstruction_A.md`, the same statement for arcs on the sphere with spans up to κ₀n wavelengths. (Theorem 1 of that target would not be enough: it counts the large components on the whole sphere, and here a bound for one disc is needed.)

**Earlier statements of this target, now contained in these:** Theorems A, B, C of `constructor_A.md` (C n³; C R³ and o(R³); reduction with n^{2+a}), and C n^{8/3} (V3 of `targets/nodal-large-components/lead_variance.md`).

## What is settled and what is open
- *Settled:* nothing in the questions themselves; the bounds. With `targets/nodal-variance-lower/AUDIT.md`: c n ≤ Var N(f_n) ≤ C n^{5/2} and c R ≤ Var N(R) ≤ C R^{5/2} for large n, R.
- *Open:* the order (conjecturally n^{2+o(1)} and R^{2+o(1)}), every explicit exponent below 5/2, the asymptotics b n² (N088). At L ≈ √n the proof uses only the trivial bound m_n(L) ≤ CL; for general functionals of CL modes the estimate of the correlations is sharp (exact computation), so more information on the components of size L is needed.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 462c9e57a3b615ca1e9f723850774ad1 (audited); fa2e4d29c29f57fd793d3e44d8055570 (now) | since the audit only the section "Errata after the audit" was added |
| `audit_hostile_A.md` | 45a236deaf99a15b3ca3624d71f030fb | hostile audit of Theorems A, B, C (02:11 PT); its Theorem D (3 − c) is contained in the complement above |
| `blind_statements_A.md` | 484b58c992f6d0d50b0e121a333154b9 | statements A, B, C |
| `blind_reconstruction_A.md` | 22cf6547ecb694fee401d64e7dc01a5c | blind reconstruction of A, B, C, level 1 (01:58 PT) |
| `blind_reconstruction_B.md` | e2ffa37b7e76f8848977a6c3e9383912 | from the statement "Var N(f_n) ≤ C n^{8/3}" alone; proves Theorems 1–3 (02:43 PT) |
| `audit_hostile_B.md` | 3243825911486f096fdbfae95e0e8b86 | audit of Theorems 1–3 in `blind_reconstruction_B.md` |
| `../nodal-large-components/lead_variance.md` | 3552d88138d15edde0dda1b37d649452 | V3, C n^{8/3}; also C R³ and C n³ at every level, and the asymptotics at ℓ ≠ 0 |
| `../nodal-large-components/audit_lead_variance.md` | f00c9075fd81d52524abc2871afbf1d6 | audit of the lead; Section 2 is a second proof of Theorems 1–3 and of the complement ("Theorem E") |
| `../nodal-large-components/second_check_theorem_E.md` | 9ac212819dfde4e755924262de4be88e | audit of Theorem E |

`code_audit_A/`, `code_audit_B/`, `code_blind_A/`, `../nodal-large-components/code_audit_lead/`: numerical tests, not used in any proof.

## Verdicts
| Statement | Checks |
|---|---|
| Theorems A, B, C (n³, o(R³), 2 + a) | hostile audit A: VALID; blind reconstruction A: VALID |
| C n^{8/3} (V3) | `audit_lead_variance.md`: VALID; `blind_reconstruction_B.md`: VALID, with two other proofs |
| Theorems 1, 2, 3 | proof 1 (`blind_reconstruction_B.md`): audited in `audit_hostile_B.md`, VALID; proof 2 (Theorem E (a), (b), (d)): audited in `../nodal-large-components/second_check_theorem_E.md`, VALID |
| Complement (5/2 − c) | Theorem E (c): VALID, given (7.3) of `../nodal-large-components/blind_reconstruction_A.md` on the sphere (proved there, read a second time by the recorder of that target) and Theorem 2 of that target in the plane |

The two proofs of Theorems 1–3 were found at the same time and independently: `blind_reconstruction_B.md` was final at 02:43 PT, the first complete version of `audit_lead_variance.md` is from 02:45 PT, and neither author had seen the other text. Each was then audited by the author of the other one.

**The proofs.** Common to all: the components are split by their diameter L = 1, 2, 4, …; the number of those of size L is the integral of a local functional that depends, up to exponentially small errors, on CL angular modes; the chaoses of order 1, 2, 3 vanish by invariance (in the plane the second one is small, O(RL)). Different: the estimate for two such functionals at distance D in the chaoses of order q ≥ 4.
| Version | Correlation at distance D | Bound |
|---|---|---|
| `constructor_A.md`, `blind_reconstruction_A.md` | min(1, CL²/D)² | n³ |
| `lead_variance.md` | the same for small L; for large L the average over the rotation group, (2M+1)/(2n+1) | n^{8/3} |
| `blind_reconstruction_B.md` | two factors give min(1, CL²/D), a third one is treated by a one-particle operator (mass of one mode in a disc) | n^{5/2} |
| `audit_lead_variance.md`, Section 2 | invariance under rotations and polar decomposition give min(1, CL²/D)·min(1, CL/D); the modes are estimated by recurrences | n^{5/2} |

## Tests
The best constant in the key estimate for the fourth chaos was computed exactly by both authors, independently (sphere, n = 25 to 320): it is of the order M³n^{-2}(1 + log⁺(n/M²)) for M ≤ √n, with quotients that agree. Simulations: Var N(f_n)/n² ≈ 0.12 for n ≤ 80; for the plane wave the effective exponent of Var N(R) between R = 80 and R = 400 is 2.19 ± 0.05.

## Fixes
F1–F4 of `audit_hostile_A.md` (wording and credit) are listed as errata at the end of `constructor_A.md` and applied on the sheets. `audit_hostile_B.md` requires no fix. `second_check_theorem_E.md` requires none; its remark 3 (which form of the N091 result is used on the sphere) is applied on the sheets and in this file.

## Known and new
- Known before: n^{4−2/15} (Nazarov–Sodin, Amer. J. Math. 131 (2009)); R^{7/2} for the plane wave at every level (Beliaev–McAuley–Muirhead, Ann. Inst. H. Poincaré Probab. Stat. 61 (2025), Corollary 2). In this collection n^{7/2}, then n^{10/3+γ} (these come with a covariance formula and with exponential concentration).
- Credits: the vanishing of the second chaos for invariant functionals of spherical harmonics (Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076, Corollaries 2.18–2.20); the chaos expansion of a component count with a cancellation at the symmetric level (McAuley–Muirhead, arXiv:2501.14707, lattice Gaussian free field).
- New as far as we can tell: Theorems 1–3, the splitting by size, and the estimate of the correlations. Searches of 22 December 2026: `audit_hostile_A.md`, Section 4; `blind_reconstruction_A.md`, `blind_reconstruction_B.md`, Section 9.

## Recorded
Sheets N096 (Theorem 3 and the reduction), N225 (item (16)), N088, N094 and N087 (the bound is quoted), 22 December 2026, 02:59 PT. All stay partial.
Outdated statements in earlier papers (not changed): the notes added in version 1.1 (22 December 2026) quote C n³ as the best upper bound; it is now C n^{5/2}: `paper/nodal-concentration/main.tex`, ll. 61, 123, 687; `paper/nodal-variance/main.tex`, ll. 48, 101.
