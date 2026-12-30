Curated by Paata Ivanisvili

# N053 (AD-regular measures and the kernel z̄/z²): statements for a blind reconstruction

Level 1: definitions, quoted facts, and the theorem to be proved or refuted. No idea of a proof is given here.
Do not open: `targets/ad-regular-zbar-4/`, `targets/ad-regular-zbar-3/`, `catalog/recheck/sweep_2026_12_29_older/` (in particular `N053_selfcontained.md`, `notes_O.md`, `report.md`), any file `n053_*audit*`. The published sheet `problems/N053-*/problem.tex` and `targets/ad-regular-zbar-kernel-3/` (the proofs of (F), (G), (I), (J)) may be read; they are older and do not contain the theorem.

## Definitions

∂ = ∂_z, ∂̄ = ∂_{z̄}, K(z) = z̄/z². A measure ν on ℂ is AD-regular (constant C_0) if C_0^{−1}r ≤ ν(B(x,r)) ≤ C_0 r for all x ∈ supp ν, 0 < r ≤ diam supp ν (all r > 0 if the support is unbounded). For ν AD-regular with unbounded support put
C_ν(z) = ∫[1/(z−w) + 1_{|w|>1}/w] dν(w), u_ν(z) = ∫[K(z−w) + 1_{|w|>1}K(w)] dν(w)
(absolutely convergent for almost all z and locally uniformly off supp ν). As distributions ∂̄C_ν = πν, ∂̄u_ν = −∂C_ν.
ν *has constant densities of all orders* if there are numbers λ, γ_1, γ_2, … such that with u = u_ν − λ, C = C_ν, γ(t) = Σ_{m≥1} γ_m t^m
(0.1) ∂̄(t u e^{tC}) + ∂(e^{tC}) = t γ(t) ∂̄(e^{tC})
as formal power series in t whose coefficients are distributions on ℂ. The numbers λ, γ_m are determined by ν.

## Facts that may be used (from the sheet N053; audited and reconstructed earlier)

(F) Let μ be AD-regular and let T_K be bounded on L²(μ). If μ is not uniformly rectifiable, then μ has a blow-up limit (weak limit of A ↦ s_i^{−1}μ(x_i+s_iA), x_i ∈ supp μ, s_i/diam supp μ → 0) that has constant densities of all orders and whose support is not contained in a line. Blow-up limits of AD-regular measures are AD-regular with unbounded support.
(G) Let ν be AD-regular with unbounded support and with constant densities of all orders. Then the power series γ converges near 0 and extends to a meromorphic function in ℂ. If this function has a pole, then ν is a constant multiple of length on a line.
(I) Let ν be as in (G). If some weak limit of measures A ↦ r_i^{−1}ν(x_i+r_iA), x_i ∈ supp ν, r_i > 0, is a multiple of length on a line, then ν is a multiple of length on a line. This is so if some rectifiable curve meets supp ν in a set of positive length.
(J) If in (G) γ has no pole, then γ is a non-constant entire function of exponential type.
(L) For length of density D on a line of direction e^{iα}: tγ(t) = e^{−2iα}(s cot s − 1), s = πDe^{−iα}t.
(U) If ν is as in (G), then |u| ≤ A off supp ν, where A depends only on the AD-constant.
Consequence of (0.1): off supp ν the function −u−z̄C′ is holomorphic, and for closed curves b off supp ν one has the exact law ∫_b e^{tC}(t u dz − dz̄) = t γ(t) ∫_b e^{tC} dz for all t ∈ ℂ where γ is defined.

## To prove or to refute

**Theorem Y.** Let ν be AD-regular with unbounded support and with constant densities of all orders. Then γ is not an entire function.

**Corollary 1.** Let μ be AD-regular of dimension 1 in ℂ and let T_K, K(z) = z̄/z², be bounded on L²(μ). Then μ is uniformly rectifiable. In particular there is no AD-regular μ with purely unrectifiable support for which T_K is bounded on L²(μ) (this answers the question of the source: no).

**Corollary 2.** The only AD-regular measures with unbounded support that have constant densities of all orders are the constant multiples of length on a line.

## What we expect from the reader

1. A proof of Theorem Y from these data alone, or a refutation, or a precise description of how far you came. All classical theorems may be used (state them).
2. If you are stuck: write what you tried and ask the coordinator for level 2 (statements of the key lemmas without proofs).
3. A verdict for each statement: PROVED (level), NOT PROVED, FALSE.
