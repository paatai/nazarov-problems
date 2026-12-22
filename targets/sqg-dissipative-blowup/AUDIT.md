Curated by Paata Ivanisvili

# AUDIT — target `sqg-dissipative-blowup` (N164; 22 December 2026, PT)

**Question.** A. Kiselev, F. Nazarov, A. Volberg (Invent. Math. 167 (2007)) and two later papers: for fixed 0 < α < ½ and smooth data, is every solution of θ_t + u·∇θ + (−Δ)^αθ = 0, u = ∇^⊥(−Δ)^{−1/2}θ, global and smooth, or does some solution blow up in finite time?

## Verdict (22 December 2026, 06:17 PT): VERIFIED — partial result, for the equation **with a force**
- **Theorem 1.** There are α₀, ϵ ∈ (0,¼) such that for all α ∈ (0,α₀) and κ > 0 there are T ≤ 1, θ ∈ C^∞([0,T)×𝕋²) and f ∈ C^∞([0,T)×𝕋²) ∩ C([0,T];C^{1,ϵ}(𝕋²)) with sup_t‖f(t)‖_{C^{1,ϵ}} ≤ κ, θ_t + u·∇θ + (−Δ)^αθ = f and ∫₀^T‖∇θ‖_∞dt = ∞. Without the bound by κ one can take θ(0,·) = 0.
- The elementary proof gives α₀ = 1/3200000 and ϵ = 1/400000.
- **Lemma R** (standard). If all smooth mean-zero data have global smooth solutions without a force, then the H^m norms on [0,T] are bounded uniformly on balls of H^m, m ≥ 3.

**The question itself (f = 0) stays open for every α ∈ (0,½).** The literature status stays STILL OPEN; the status of the project changes from "no progress" to **partial**.

**No dependence on unrefereed work.** The proof in `blind_reconstruction_A.md` is self-contained. Only the first proof (`constructor_A.md`) uses Sections 6–8 of L. Silvestre, *Formation of singularities for the surface quasi-geostrophic equation* (preliminary version of 14 December 2026, unrefereed; read twice in full in this project, no gap: `catalog/recheck/deep_check_N169_A.md`, `deep_check_N169_B.md`).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 1a6d7beb1b6d848bdeefe7ffc2c4d623 (audited), 7f40fc9ad66a68f1a74d3aa1a2e946b8 (now) | first proof (strips); since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 09f4f30e6fa8ba581b21d2d1276404f1 | hostile audit of the first proof |
| `blind_statements_A.md` | afd57ce3cc98366bdff839ce6f517315 | statements given to the reconstruction |
| `blind_reconstruction_A.md` | a1c41e131605c8e8ecc35d8043ad1392 | blind reconstruction, level 1: second proof (packets), elementary |
| `roadmap_A.md`, `KILLTESTS.md` | 1d208deb319b45a3f27070682dba216f, 2f84675d934547f215bef38bafa4ebdc | intermediate statements of the first proof; heuristic reasons why the method does not give f = 0 |

`code_audit_A/`, `code_blind_A/`: numerical tests; no proof uses them.

## Checks
- **Hostile audit A** (04:36–05:01 PT). Theorem 1 and Lemma R with the first proof: VALID, given Sections 6–8 of the manuscript. Five fixes, all in the proposed text for the sheet.
- **Blind reconstruction A** (level 1, from the statements alone; first version 05:41 PT, final 06:05 PT). Theorem 1, its addition and Lemma R: VALID, with a different and elementary proof. No correction of the statements.
- **Third reading of the reconstruction** (06:10–06:15 PT) by the recorder, who is the author of the hostile audit and opened it after his own verdict was final. Read line by line: **correct, no gap.** Recomputed: Lemmas 1 and 2; the equation (3.5) in the moving frame, the slope bound, the growth in (iv), the bound for Φ in (v); all exponents of Section 5 (the largest is −7β/40, needed −β/10); the cancellation of the cross terms; the lower bound for ∇θ; the addition; Lemma R. Own numerical tests of (2.1), of the cancellation for localized packets, and of (3.5) agree.

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Building block | thin strip with a slowly growing wave near the end of the unstable band | packet of a plane wave with a weak orthogonal wave of the same wave number |
| Hyperbolic point at the origin | from the wave of the strip (Sections 6–8 of the manuscript) | from the weak wave, which is supplied by the force |
| Role of the force | inserts the strips late and absorbs the errors | inserts the packets at a low wave number, keeps the weak wave in place, absorbs the errors |
| α₀ | positive, not estimated, extremely small | 1/3200000 |

## Fixes
F1–F5 of the audit, one further credit (Córdoba and Martínez-Zoroa 2023) and the independence of the manuscript are listed as errata at the end of `constructor_A.md` and respected on the sheet.

## Known and new
- **New as far as we can tell:** Theorem 1. No earlier construction of a singularity for the SQG equation itself with a force was found, with or without dissipation (two independent searches of 22 December 2026).
- **Known:** the scheme with infinitely many layers and a force that stays in C^{1,ε}: 3D Euler equations (Córdoba, Martínez-Zoroa, arXiv:2309.08495); hypodissipative Navier–Stokes equations (Córdoba, Martínez-Zoroa, Zheng, Arch. Ration. Mech. Anal. 250 (2026), 38). Forced generalized SQG equations with a more singular velocity and no dissipation (arXiv:2608.17192), whose authors explain why a hyperbolic flow or a shear flow alone seems not to be enough for SQG. One strip with a slowly growing wave (Silvestre 2026). Forced critical SQG, α = ½: global regularity for forces in L^∞∩H¹ that do not depend on time (Constantin, Tarfulea, Vicol 2015).
- Lemma R is a standard compactness argument.

## Open
(1) The question without a force, for every α ∈ (0,½). (2) The theorem with a force for α that are not extremely small. (3) Forces that are smooth up to the time T.

## Not on the sheet
9.3 of `constructor_A.md`: without dissipation the strips give blow-up with a force in C^{1,ϵ} and compact support for the inviscid equation in the plane. Checked in the hostile audit, not covered by the reconstruction.

## Recorded
22 December 2026, 06:17 PT: sheet N164, index entry `/tmp/coord/yaml/N164.yaml`, `/tmp/coord/log/N164.md`, `/tmp/coord/progress/N164.md`, `catalog/openness/F_operators_pde.md` (one line).
