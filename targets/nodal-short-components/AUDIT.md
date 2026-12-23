Curated by Paata Ivanisvili

# AUDIT — target `nodal-short-components` (N088: nodal components of almost minimal length; 22 December 2026, PT)

**Subject.** The number of nodal components of the random spherical harmonic f_n whose length is close to the minimal length 2πj/n (j = 2.404… the first positive zero of J₀): the constant in the asymptotics of the variance is negative, so the variance has the exact order n² log n and the central limit theorem holds without a condition.

## Verdict (22 December 2026, 04:44 PT): VERIFIED — partial result on N088 (the status of N088 does not change)
For η > 0 let χ_η be 1 on [0, 2πj+η/2], 0 on [2πj+η, ∞) and linear in between, N_η(f_n) = Σ_γ χ_η(√(n(n+1)) |γ|) over the components γ of {f_n = 0}, |γ| the length; h_n = n(n+1)∫(f_n⁴ − 6f_n² + 3)dσ; ν_η(T) the mean per unit area of Σ_γ χ_η(|γ|) over the components of {g(y) + T cos(y₁+φ) = 0}, g the random plane wave, φ a uniform phase.

    10|**Theorem 1** (in the form that is recorded).
(a) b_η = (8/3) lim_{T→0} T⁻⁴(ν_η(T) − ν_η(0)) exists for every η > 0. There is η₀ > 0 with b_η < 0 for 0 < η ≤ η₀, and b_η = −(1/24 + o(1)) (log(1/η)/log log(1/η))² ν_η(0) as η ↓ 0.
(b) For every η > 0 and n ≥ 2: N_η(f_n) = 𝔼N_η(f_n) + b_ηh_n + R_n with 𝔼R_n² ≤ C_ηn², and |Var N_η(f_n) − 576 b_η² n² log n| ≤ C_ηn².
(c) If b_η ≠ 0, in particular for 0 < η ≤ η₀: the normalized N_η(f_n) is asymptotically normal (Wasserstein distance ≤ C_η/√(log n) for n ≥ n₁(η)), and its correlation with h_n tends to sgn b_η.

**Not proved:** b_η ≠ 0 for all η > 0 (simulations: b_η < 0 for all tested η between 10⁻⁴ and 2). η₀ is not explicit. **Nothing follows for the number N(f_n) of all components.**

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | c7d085e3a0695a366acfe4201561f8f4 (audited); bae025fcded153c18490d9cfcfe48c39 (now) | since the audit only Section 12, "Errata after the audit", was added |
    20|| `audit_hostile_A.md` | c4eb204b8616f92978a51adf352a9eb0 | hostile audit |
| `blind_statements_A.md`, `blind_hints_A.md` | 80b337dc31c1cb8df4f7189b2fcbbf72, 5019dd5b36d2367024b8821e390eb1bd | the hints were not opened by the reconstructor |
| `blind_reconstruction_A.md` | e3e6fcb5c22514e372a9fd02df3daae6 | blind reconstruction, level 1; final, 05:44 PT. The record was made with the version of 04:26 PT, complete proofs (md5 fe514475db2881f99d7c2ae1d5344d9e); after that only numerical tests and wording changed |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests; no proof depends on them. Quoted: `targets/nodal-small-components-clt/constructor_A.md` (Theorem 1 there is verified, see its `AUDIT.md`); the reconstruction does not use it.

## Checks
| Statement | Hostile audit A (final version 04:21 PT) | Blind reconstruction A, level 1 (03:44–04:26 PT) |
|---|---|---|
| (a) existence of b_η | VALID | VALID, for every η > 0 (ν_η is an entire function of T) |
    30|| (a) b_η < 0, b_η ≤ −c(log(1/η)/log log(1/η))² ν_η(0) | VALID; the proof gives the two-sided asymptotics (A1) | VALID, with the two-sided asymptotics (10.3): the same constant 1/24 |
| (b) decomposition, 𝔼R_n² ≤ C_ηn² | VALID | VALID, for every η > 0 |
| (b) variance | VALID | VALID; the deduction "in particular" needs 𝔼[h_nR_n] = O_η(n²), proved there (5.6) |
| (c) | VALID | VALID |

- **No gap was found.** Fixes: one correction of statements about earlier work (F1), wording and constants (E1–E5), and the remark of the reconstruction on "in particular" in (b). All are in Section 12 of `constructor_A.md`; none is needed for validity.
- **The two proofs** were found independently. *Common:* the index formula at the critical points (the indices inside a short component add up to 1), the Kac–Rice formula, the length as a positive quadratic form in the Fourier–Bessel modes k ≥ 2, the frozen modes up to K(η) ∼ ½ log(1/η)/log log(1/η). *Different:* the reconstruction proves (b), (c) from the beginning, with frames, a two-point expansion of P_n and conditional expectations at the truncation log r, and a short proof of the central limit theorem for h_n by the fourth moment theorem; it proves that ν_η is an entire function of T; the closeness to a circle comes from a comparison with a torsion function (error √η in place of η^{1/4}); a second critical point inside a component is excluded by a separate probability estimate; the exact formula for the model is 9b_η/ν_η(0) = mean of ¾Σ_{k≥1}(p_k² − 4p_k + 2) + (3/2)Σ_{k<l, k≡l (2)} q_kq_l with p_k = |a_k|², q₀ = a₀² − 1, q_k = 2(p_k − 1), equivalent to Proposition 6.3 of the constructor; the modes near the threshold are treated by monotonicity instead of scaling.
- **The sign was derived three times:** by the constructor, by the reconstruction, and by the auditor before he read the proof (values for exactly K frozen modes: 3b/ν = −3, −2.5, −10, −9.5, −21 for K = 2, …, 6).
- **Third reading** by the recorder, who is the author of the audit and opened the reconstruction only after the verdict was saved: read completely, no gap.
    40|- **Numerics** (evidence only). Direct counts of components of g + T cos(y₁+φ) in the plane, without critical points or modes: audit (area 2.35·10⁷; T = 0.5, 0.7, 1; η = 0.3 to 1.5) and reconstruction (grid; T = 0.7, 1; η = 0.5, 1, 2): ν_η(T) < ν_η(0) in all cases, in agreement with the Kac–Rice formula and with the absolute density. b_η/ν_η(0) ≈ −1.5, −1.8, −2.8, −3.8, −6.9 for η = 1, 0.5, 0.1, 0.01, 10⁻⁴ (true length). On the sphere, n = 50: the regression slope of N_η on h_n agrees with the prediction.

## Fixes
| Fix | Content | Status |
|---|---|---|
| F1 | the diameter version near the threshold is known (Proposition N of `targets/nodal-small-components-clt`); "first unconditional statement" is outdated | sheet N088 (both propositions); errata 1 |
| A1 | two-sided asymptotics of b_η | sheet N088; errata 2 |
| — | "Hence" / "in particular" in (b) | on the sheet the variance is a separate statement (iii); errata 3 |
| E1–E5 | Wick powers in Proposition 4.4; constants in Lemmas 4.3, 5.3 and Proposition 6.2 | errata 5–8 |

    50|## Known and new
- *Known:* variance and central limit theorem for h_n (D. Marinucci, I. Wigman, Comm. Math. Phys. 327 (2014)); that a geometric functional is asymptotically a multiple of h_n, for the nodal length (Marinucci, Rossi, Wigman 2020) and the number of critical points (Cammarota, Marinucci 2022); a law of large numbers for the areas of the nodal domains, with the limit law starting at πj², and a remark on the lengths of the components (D. Beliaev, I. Wigman, Probab. Theory Related Fields 172 (2018), Theorem 1.1 and Section 6). This project, recorded at 03:02 PT: the analogue for the diameter near the threshold (Proposition N of `targets/nodal-small-components-clt`), whose second check contains the case of the length as a sketch, with the same constant.
- *New as far as we can tell:* Theorem 1; the formula for the fourth-order response of a count of nodal components through critical points with indices; the exact formula for the quadratic model. Independent searches in the audit (Section 6), in the reconstruction (Section 12) and by the constructor found nothing of this kind.

## What stays open
(a) and (b) of N088 for the number of all components; b_η ≠ 0 for every η > 0; the analogue for the enclosed area (only sketched in the second check of Proposition N).

## Record (22 December 2026, 04:44 PT)
Sheet N088 (Proposition 2, ideas of its proof, head line, credit, what remains open, audit records, one reference); `catalog/openness/C2_nodal.md`, block P040-Q2 / P067-Q16; `targets/nodal-small-components-clt/AUDIT.md` (one dated line); `/tmp/coord/yaml/N088.yaml`, `/tmp/coord/log/N088.md`, `/tmp/coord/progress/N088.md`.
