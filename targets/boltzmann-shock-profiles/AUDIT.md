Curated by Paata Ivanisvili

# AUDIT — target `boltzmann-shock-profiles` (N183: shock profiles at every Mach number; 22 December 2026, PT)

## Files

| file | md5 |
|---|---|
| `constructor_A.md`, audited version (04:00 PT) | b511e44d9949eb1b91339e7752fcdb05 |
| `constructor_A.md`, with the section "Errata after the audit" | 64828a200904bbf791d64a00c727ae0e |
| `audit_hostile_A.md` | 7ea836831363eebb466f2b888bb5d39f |
| `blind_statements_A.md` | 3a7bcda908002a5618bc4d324437f3c7 |
| `blind_hints_A.md` (not opened by the blind reconstruction, not needed) | 7668552b281d73a9af1a2b5c9223177f |
| `blind_reconstruction_A.md` | c8678e6638b5522f4fbabbc526375a02 |

`code_A/`, `code_audit_A/`, `code_blind_A/` are evidence only; no proof uses a computation. `SKETCH.md` contains the first plan.

## Claims

- **Theorem 1 (BGK model).** The equation ξ∂_x f = ν(ρ,u,T)(M[f] − f) on ℝ × ℝ^d, d ≥ 1, ν > 0 continuous, has for every Mach number > 1 a positive shock profile between the two Maxwellians with the same fluxes; Gaussian bounds; entropy flux nonincreasing; ρ ≥ ρ_−u_−/a, 0 < u ≤ a, T ≤ a²/4 with a = u_− + T_−/u_−; f ∈ C^∞ if ν is constant.
- **Theorem 2 (finite systems).** ξ_k f_k′ = N_k(f), quasi-positive, with conserved fluxes in a bounded polytope and a Lyapunov function: every hyperbolic rest point is joined to another rest point.
- **Theorem 3.** Discrete velocities with BGK term: shock profile for every admissible flux J with exactly two Maxwellians, one of them nondegenerate.
- **Theorem 4.** The same for the discrete Boltzmann equation, if no boundary equilibrium with flux J has an entropy flux between those of the two Maxwellians (condition (E)); a sufficient condition for (E) for all J outside finitely many hyperplanes.

## Checks

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A (bc-2f4ea7e2) | 04:00–04:55 | Theorems 1–4 VALID, every step derived again; six fixes F1–F6, text only |
| Blind reconstruction A, level 1: statements only (bc-fa77bd0e) | 03:59–04:45 | Theorems 1–4 VALID, own complete proofs, no correction |
| Reading of the second proof by the recorder (= author of the hostile audit), after his verdict was saved | 04:56–05:02 | no gap |

**The two proofs of Theorem 1.** Both pass from finite systems (Theorem 2) to continuous velocities, and both use the maximum principle for the transverse temperature. The bound for the density is different.
1. `constructor_A.md`: discrete Gaussians with exact moments. The flux of energy relative to the mean velocity is ≥ c_0 > 0, so ρT ≥ c and M ≤ Cρ^{3/2}. If R = sup ρ is large, then ρ ≥ cR on an interval of length cR^{−1/2}, and the entropy production per particle at some point there is ≤ CR^{−1/2}. So the gas is close to a cold Maxwellian at this point, which cannot carry the energy flux.
2. `blind_reconstruction_A.md`: ξ is replaced by ξ + σ sgn ξ. The identity ∫ξ f log f = ∫ξMℓ(f/M) + α·J shows that ∫_Y (1/T) dx ≤ C(√L + |Y|L) for every set Y, L = log(2 + sup ρT^{−1/2}). Near a point where ρT^{−1/2} is almost maximal there is a cold set of length ≥ c√T. Together this bounds sup ρT^{−1/2}.

**Fixes.** F1–F6 are listed in "Errata after the audit" at the end of `constructor_A.md` (F7, the credit for Vasseur 2001, was found later and stands only here and on the sheet): the proof of Theorem 1(b) (direct computation for f instead of the reduced entropy), one hypothesis in the last sentence of Theorem 3, two words in the header, credit for models with few velocities, wording for the sheet, N integer. No step of a proof changes. The sheet uses the corrected wording.

## Known and new

*Known:* weak shocks for the Boltzmann equation (Caflisch–Nicolaenko 1982, Liu–Yu 2004, Métivier–Zumbrun 2009, Pogan–Zumbrun 2018, and others), for general discrete velocity models (Bose–Illner–Ukai 1998, Bernhoff–Bobylev 2007) and for the BGK model of gas dynamics (Cuesta–Hittmeir–Schmeiser 2009, Section 4). Every amplitude: some models with few velocities (Broadwell 1964, Gatignol 1975, Caflisch 1979), kinetic models of scalar conservation laws (Golse 1998, Cuesta–Schmeiser 2007), and one system: a time-discrete kinetic scheme for isentropic gas dynamics with γ = 3 (Vasseur, SIAM J. Numer. Anal. 38 (2001) 1886–1901; found by the search in `literature_A2.md`, abstract and introduction read by the recorder; also there: bounded problems, compactness, solutions without entropy production are constant). The review of Cuesta, Hittmeir and Schmeiser says: "For systems of nonlinear conservation laws only results for small amplitude shock waves are available." Takahashi and Sakurai (2009) write that the existence problem is open for the Boltzmann equation and that "even for any approximated equation, e.g., BGK model, no satisfactory answer has obtained". Conley index for a kinetic model with four velocities: Kaźmierczak–Piechór 2000, 2002.
*New as far as we can tell:* Theorem 1 for strong shocks; Theorems 3 and 4 for general models at every amplitude. Theorem 2: the index argument is standard; the computation of the exit set by visibility from the point (g_k/ξ_k) was not found. Searches: Section 5 of the audit, Section 10 of the blind reconstruction.

## Relation to N183, and what stays open

The sheet asks for the *Boltzmann* equation (hard spheres, hard cutoff potentials) at every Mach number, and for the structure of the profiles. Part A does **not** answer this. Recorded as partial progress, because the BGK model has the same conservation laws, Maxwellians, jump conditions and an H-theorem, and because Theorem 4 contains finite models with the Boltzmann collision term. The words "for the BGK model" must not be dropped in short descriptions.

Open: existence for the Boltzmann collision operator with continuous velocities (missing: bounds for the transverse energy and for the density of slow particles in terms of the fluxes and the entropy production); uniqueness, monotonicity and stability of the BGK profiles; collision frequencies that depend on v; necessity of (E).

## Scope of this record

This record covers `constructor_A.md` only. The later reports `constructor_A2.md` (hard spheres), `constructor_A3.md` (hard cut-off potentials) and `constructor_A4.md` (strong convergence) claim the theorem for the Boltzmann equation itself. They have their own checks and are not covered here. If they are recorded, the sentences "remains open" on the sheet N183 and in the index entry have to be changed.

## Record

Recorded on the sheet N183 on 22 December 2026, 05:49 PT: literature status unchanged (STILL OPEN), progress of the project partial (before: none).
