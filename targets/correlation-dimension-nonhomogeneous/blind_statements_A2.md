Curated by Paata Ivanisvili

# Statements for the blind reconstruction of the second part (level 1): hypotheses and conclusions only

Allowed reading: this file, `blind_statements_A.md` and your own `blind_reconstruction_A.md` in this folder, and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder, the folder `paper/`, the sheet `problems/N188*`, `PROGRESS.md`, git history, and keyword searches of the repository.

## Setting
As in `blind_statements_A.md`. (Φ,p) and (Ψ,p′) are strongly separated systems on ℝ with maps f_i(x) = λ_ix+t_i (i ∈ I) and g_j(y) = λ′_jy+t′_j (j ∈ J), 0 < λ_i, λ′_j < 1, at least two maps each, weights p_i, p′_j > 0; μ, μ′ are the self-similar measures, E, E′ the attractors, ν_λ = μ ∗ S_λμ′ (λ ≠ 0).
For q > 1 let τ, τ′ be defined by Σp_i^qλ_i^{−τ} = 1, Σp′_j^qλ′_j^{−τ′} = 1; then D_q(μ) = τ/(q−1), D_q(μ′) = τ′/(q−1). *Tilted weights:* P_i = p_i^qλ_i^{−τ}, P′_j = p′_j^qλ′_j^{−τ′} (probability vectors). For a word u = i_1…i_n write f_u = f_{i_1}∘…∘f_{i_n}, λ_u = λ_{i_1}⋯λ_{i_n}.
A *resonant pair* is a pair (u,v) of non-empty words of Φ and Ψ with λ_u = λ′_v; R is the set of all of them. An *exact relation* is (n,m) ∈ ℕ_0^I × ℕ_0^J, (n,m) ≠ 0, with Πλ_i^{n_i} = Πλ′_j^{m_j}.
**(D) Doubled resonance:** there are (u_1,v_1), (u_2,v_2) ∈ R with λ_{u_1} = λ_{u_2}, u_1 ≠ u_2, v_1 ≠ v_2. For such pairs put λ_* = (f_{u_1}(0)−f_{u_2}(0))/(g_{v_2}(0)−g_{v_1}(0)).
"The L^q identity at λ" means D_q(ν_λ) = min(D_q(μ)+D_q(μ′), 1).

## Claims
**Theorem A.** Let p_i = λ_i^s, p′_j = λ′_j^{s′} (s = dim E, s′ = dim E′), s+s′ ≤ 1, and let (D) hold with common ratio ρ = λ_{u_1}. Put ν = ν_{λ_*} (this number is well defined and not 0). Then D_q(μ)+D_q(μ′) = s+s′ for all q, but
(i) D_q^+(ν) ≤ s+s′ − [log(2+2^q) − (s+s′)log(1/ρ)]/((q−1)log(1/ρ)), which is < s+s′ whenever 2+2^q > ρ^{−(s+s′)}; so the L^q identity fails for all large q;
(ii) for the Frostman exponent dim_∞ν = liminf_{r→0} log sup_xν(B(x,r))/log r one has dim_∞ν ≤ s+s′ − log 2/log(1/ρ), while dim_∞μ = s, dim_∞μ′ = s′;
(iii) the bounds in (i), (ii) also hold for ν_λ, λ = λ_*λ_w/λ′_{w′} (all words w, w′). If some log λ_i/log λ′_j is irrational, these λ are dense in λ_*·(0,∞), and the bound (i) holds for D_q^−(ν_λ) for all λ in a dense G_δ subset of λ_*·(0,∞).

**Theorem B.** Let q > 1 and let ω, ω′ be independent sequences of letters with laws P, P′. Let ψ(q) be the probability that ω and ω′ have non-empty prefixes u, v with λ_u = λ′_v. If ψ(q) = 1 and (D) holds, then D_q^+(ν_{λ_*}) < D_q(μ)+D_q(μ′); so the L^q identity fails at λ_* if D_q(μ)+D_q(μ′) ≤ 1.

**Proposition C.** Suppose there is an exact relation. Then (D) fails if and only if there is a letter i_0 of Φ such that n_i = 0 for all i ≠ i_0 in every exact relation (n,m), or a letter j_0 of Ψ with the analogous property.

**Corollary D (commensurable ratios).** If all log λ_i, log λ′_j are rational multiples of one number, then for every q ∈ (1,∞) and all weights, D_q^+(ν_{λ_*}) < D_q(μ)+D_q(μ′) for a λ_* ≠ 0 that depends only on the maps.

**Corollary D′.** Let Ψ be homogeneous with ratio c, and λ_i = cθ^{k_i}, k_i ∈ ℤ, log θ/log c ∉ ℚ, with k_i > 0 for some i and k_i < 0 for some i. Then for every q ∈ (1,∞) there are weights p such that D_q^+(ν_{λ_*}) < D_q(μ)+D_q(μ′) for all p′.

**Theorem E (planar analogue).** Let 0 < λ < 1/3, γ ∈ ℝ, γ/π ∉ ℚ, t ∈ ℝ²∖{0}, R_γ the rotation by γ, and let μ be the planar self-similar measure of f_1(z) = λR_γz, f_2(z) = λR_{−γ}z+t with weights ½, ½. The system is strongly separated, and D_q(μ) = s := log 2/log(1/λ) < 1 for all q > 1. For a unit vector e let Π_e(z) = ⟨z,e⟩. For every q > 1 and e_0 orthogonal to (λR_γ−1)t,

    D_q^+(Π_{e_0}μ) ≤ s − log(1/z_q)/((q−1)log(1/λ)) < s,

where z_q ∈ (0,1) solves 1−(1−z²)^{1/2}+¼(2^q−2)z² = 1. The same bound holds for the directions R_{kγ}e_0, k ∈ ℤ, and for D_q^− for a dense G_δ set of directions.

**Theorem E′ (general form).** Let μ be a planar self-similar measure with strongly separated maps f_i(z) = λ_iR_{k_iγ}z+t_i, k_i ∈ ℤ, γ/π ∉ ℚ, with k_i > 0 for some i and k_i < 0 for some i, and weights p_i. Let q > 1, τ = (q−1)D_q(μ), P_i = p_i^qλ_i^{−τ}. If ΣP_ik_i = 0, then D_q^+(Π_eμ) < D_q(μ) for a dense set of unit vectors e. For every q > 1 there are weights with ΣP_ik_i = 0.

**Proposition F (q = 2, no exact relations).** Let β = max(log 1/λ_i, log 1/λ′_j) and 𝒞_ν(r) = ∫ν(B(x,r))dν(x). Suppose that for every ε > 0 there is L_0(ε) such that for all L ≥ L_0(ε)

    sup_{t∈[1,e^β]}𝒞_{ν_t}(e^{−L}) ≤ e^{εL}∫_1^{e^β}𝒞_{ν_t}(e^{−L})dt/t,

and that the same holds with S_{−1}μ′ in place of μ′. Then D(ν_λ) = min(D(μ)+D(μ′), 1) for all λ ≠ 0.

## What to deliver
Complete proofs or refutations of all statements, in your own way. The most important ones are Theorems E, E′, B and Corollary D.
