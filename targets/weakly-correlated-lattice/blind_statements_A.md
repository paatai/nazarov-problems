Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `weakly-correlated-lattice`, problem(s) N073)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N073-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/weakly-correlated-lattice/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/weakly-correlated-lattice/blind_reconstruction_A.md` and code in `targets/weakly-correlated-lattice/code_blind_A/`.

## Setting
Λ = √π(ℤ+iℤ). F(z) = Σ_{n≥0}ζ_nz^n/√(n!), ζ_n i.i.d. standard complex Gaussian (the Gaussian entire function, GEF); 𝒵 is its zero set. For a field ξ = (ξ_λ)_{λ∈Λ} of complex random variables and A ⊂ Λ put ξ_A = (ξ_λ)_{λ∈A}; P_{ξ_A} is its law; dist(A,B) is the Euclidean distance; ‖P−P′‖_TV = sup_Θ|P(Θ)−P′(Θ)|. *Labels:* an i.i.d. family X = (X_λ)_{λ∈Λ}
of random elements of a Polish space 𝒳; (θ_λX)_μ = X_{λ+μ}. All constants C, c, c_1 > 0 are absolute. The question on the sheet is whether 𝒵 is a weakly correlated perturbation of the lattice.

## Claims
**P1 (main claim).** There are i.i.d. labels X = (X_λ)_{λ∈Λ} and a measurable Ψ : 𝒳^Λ → ℂ such that the field ξ_λ = Ψ(θ_λX), λ ∈ Λ, has the following properties.
(a) Almost surely λ ↦ λ+ξ_λ is a bijection of Λ onto the zero set of a Gaussian entire function F (which is itself a function of X). In particular ξ is invariant in law under the shifts of Λ and {λ+ξ_λ} has the law of 𝒵.
(b) P{|ξ_λ| > R} ≤ Ce^{−cR⁴} for all R ≥ 0. (A weaker tail, e.g. e^{−cR⁴/log R}, is already useful.)
(c) For every r ≥ 1 there is a measurable function Ψ_r of (X_μ)_{|μ|≤r} such that ξ^{(r)}_λ = Ψ_r(θ_λX) satisfies P{|ξ_λ−ξ^{(r)}_λ| > e^{−cr²}} ≤ Ce^{−cr^{4/5}}. (Any rate exp(−cr^a) with a > 0 is already useful.)
**P2 (decay of covariances).** Let ξ be a field as in P1. (i) If A, B ⊂ Λ are finite and non-empty, d = dist(A,B) ≥ 1, and φ : ℂ^A → [−1,1], ψ : ℂ^B → [−1,1] are 1-Lipschitz for the sup norms, then |cov(φ(ξ_A),ψ(ξ_B))| ≤ C(|A|+|B|)e^{−cd^{4/5}}. (ii) For λ ≠ μ: |𝔼ξ_λξ̄_μ−𝔼ξ_λ·𝔼ξ̄_μ|+|𝔼ξ_λξ_μ−𝔼ξ_λ·𝔼ξ_μ| ≤ Ce^{−c|λ−μ|^{4/5}}.
**P3 (mixing in total variation).** The field in P1 can be chosen such that in addition: if A, B ⊂ Λ are finite and non-empty, d = dist(A,B) ≥ 1 and |A|+|B| ≤ max(2,c_1d), then ‖P_{(ξ_A,ξ_B)}−P_{ξ_A}⊗P_{ξ_B}‖_TV ≤ C(|A|+|B|)e^{−cd^{4/5}}. So the covariance bound holds for all Borel φ, ψ with values in [−1,1].
**P4 (does it answer the question, and is it new?).** Read the question in the source (Nazarov–Sodin, *Random complex zeroes and random nodal lines*, ICM 2010, Sections 1.4.2 and 2.1) and in Sodin–Tsirelson II, and say whether P1–P3 answer it, fully or in part. Check whether the claims are in print or follow from known results (Sodin–Tsirelson II 2006; Nazarov–Sodin–Volberg 2007, 2008;
Chatterjee–Peled–Peres–Romik; Holroyd–Pemantle–Peres–Schramm; Timár; matchings and allocations with finitary codings; Dereudre–Flimmel–Huesmann–Leblé; Lachièze-Rey–Yogeshwaran; Butez–Dallaporta–García-Zelada; hyperuniformity and optimal transport to the lattice; 2023–2026 preprints).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
