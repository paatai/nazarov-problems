Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `landis-split-potentials`, problem(s) N097, N098)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N097-*/problem.tex`, `problems/N098-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/landis-split-potentials/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/landis-split-potentials/blind_reconstruction_A.md` and code in `targets/landis-split-potentials/code_blind_A/`.

## Setting
n ≥ 2, x = (x_1,x′) ∈ ℝ×ℝ^{n−1}. All functions may be complex-valued unless "real" is said. Solutions are weak solutions in H¹_loc.

## Claims
**P1 (whole space, decay in one direction, sharp constant; main claim).** Let V_1 ∈ L^∞(ℝ), V_2 ∈ L^∞(ℝ^{n−1}), p ≥ 0, c ∈ ℂ, and |V_1(t)−c| ≤ p for a.e. t. Let Δu+(V_1(x_1)+V_2(x′))u = 0 in ℝ^n and |u(x)| ≤ C_0e^{−κ|x_1|} for all x, with some C_0 < ∞ and some κ > √(2p). Then u ≡ 0. (Nothing is assumed about decay in x′.)
*Optimality:* for all n ≥ 2, p > 0 and 0 < κ < √(2p) there are real bounded V_1, V_2 with |V_1| ≤ p and a real solution u ≢ 0 with |u(x)| ≤ Ce^{−κ|x_1|−|x′|}.
**P2.** Let |V| ≤ k² a.e. in ℝ^n, k > 0, Δu+Vu = 0 in ℝ^n and |u(x)| ≤ Ce^{−κ|x|}. Then u ≡ 0 in each of the following cases: (a) V(x) = V_1(x_1)+V_2(x′) with bounded complex-valued V_1, V_2, and κ > √2·k; (b) V(x) = Σ_{j=1}^nV_j(x_j) with bounded real V_j, and κ > k√(2/n).
**P3 (potentials that split only in a half-space).** Let R_0 ∈ ℝ, Ω ⊃ {x_1 > R_0} a connected open set, V ∈ L^∞(Ω) with V(x) = V_1(x_1)+V_2(x′) for a.e. x with x_1 > R_0, where V_1 ∈ L^∞(R_0,∞), V_2 ∈ L^∞(ℝ^{n−1}). Let Δu+Vu = 0 in Ω, and assume one of: (i) V_2 is real, and for every κ > 0 there is C_κ with
‖u(x_1,·)‖_{L²(ℝ^{n−1})} ≤ C_κe^{−κx_1} for x_1 > R_0; (ii) V_2 is complex, and there are C, c, ε > 0 with ‖u(x_1,·)‖_{L²(ℝ^{n−1})} ≤ C exp(−c|x_1|^{1+ε}) for x_1 > R_0. Then u ≡ 0 in Ω. (V_1 may be complex in both cases.)
**P4.** There are W ∈ L^∞(ℝ²;ℂ) and u ≢ 0 on ℝ⁴ = ℝ²_y×ℝ²_z with Δu+(W(y)+W(z))u = 0 and |u(x)| ≤ C exp(−c|x|^{4/3}).
**P5 (literature).** Apart from the case V = V_1(x_1) and an announcement for sums of real one-variable potentials (S. M. Sitnik, 2023, in Russian), P1–P3 are not in print. Check this, in particular against Agmon–Nirenberg (1963, 1967), Agmon's work on unique continuation for abstract equations, work on Landis' conjecture (Kenig–Silvestre–Wang; Davey; Bourgain–Kenig;
Logunov–Malinnikova–Nadirashvili–Nazarov; Rossi; Sirakov–Souplet; Arapostathis–Biswas–Ganguly; Fernández-Bertolin–Roncal–Rüland; Das–Pinchover) and "Landis conjecture" for separable or partially periodic potentials.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
