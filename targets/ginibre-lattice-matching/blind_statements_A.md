Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `ginibre-lattice-matching`; problem N063, part (iii), Ginibre process)

You are a BLIND RECONSTRUCTOR at level 1: you get the claimed conclusions only. Prove or refute them independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; `/tmp/work/supp/RULES_SUPP.md`; the sheets `problems/N063-*/problem.tex` and `problems/N073-*/problem.tex`; the verified report `targets/weakly-correlated-lattice/constructor_A.md` (it passed a hostile audit and a blind reconstruction; you may use its statements and proofs as far as they apply); the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/ginibre-lattice-matching/`; every other folder under `targets/`; `paper/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/ginibre-lattice-matching/blind_reconstruction_A.md` and code in `targets/ginibre-lattice-matching/code_blind_A/`.

## Setting
Λ = √π ℤ² ⊂ ℂ. 𝒢 is the infinite Ginibre process: the determinantal point process on ℂ with kernel K(z,w) = π^{−1} exp(z w̄ − |z|²/2 − |w|²/2) with respect to Lebesgue measure m; its intensity is 1/π and it is invariant in law under translations. For a function ψ with compact support put X_ψ = Σ_{a∈𝒢} ψ(a).

## Claims
**G1 (main claim).** There is a random field (ξ_λ)_{λ∈Λ} of complex numbers, invariant in law under the shifts of Λ, such that almost surely λ ↦ λ+ξ_λ is a bijection of Λ onto a point set with the law of 𝒢, and P{|ξ_λ| > R} ≤ C e^{−cR⁴} for all R ≥ 0, with absolute constants C, c > 0.
**G2 (corollary).** There is a transportation T of (1/π)m to 𝒢 (every point of 𝒢 receives a set of area π) with sup_z P{|T(z)−z| > R} ≤ C e^{−cR⁴}, R ≥ 1. The exponent R⁴ is optimal in G1 and G2 (hole probability of 𝒢).
**G3 (tool; optional).** Let ℓ > 0 and let ψ be a real C² function supported in a disc of radius ℓ with |ψ| ≤ 1 and ℓ²|Δψ| ≤ 1. Then P{|X_ψ − E X_ψ| ≥ s} ≤ C e^{−cs²} for all s ≥ 0, with absolute constants.

The field is not claimed to be a function of 𝒢, and nothing is claimed about correlations.

## What to deliver
For each claim VALID (with your own complete proof of everything that is not proved in the allowed report), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (precise missing step). G1 has priority. State every imported theorem with its exact hypotheses, and check them.
