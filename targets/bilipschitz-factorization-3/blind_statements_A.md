Curated by Paata Ivanisvili

# Blind statements A (N082, third folder): setting and claims only

This file contains definitions and statements, no proofs and no hints. Task for a reader: prove or refute each statement independently.

## 0. Background

F. Nazarov, L. Polterovich, M. Sodin (Amer. J. Math. 127 (2005), §7.1) ask: for any solution F to ΔF + qF = 0 in the disc with small smooth potential q there exist a harmonic function U, a positive function φ and a quasiconformal homeomorphism h of the disc such that F = φ·(U∘h); can h be chosen C¹-smooth (or Lipschitz) with controlled differential, ‖dh‖, ‖dh^{-1}‖ ≤ C(‖q‖)?

## 1. Notation

- 𝔻 = {|z| < 1}, D(z,s) and D̄(z,s) are open and closed discs, dA is area measure. All functions F, ψ, q, Q, e, ρ are real, μ and V are complex. ∂_z = ½(∂_x − i∂_y), ∂_{z̄} = ½(∂_x + i∂_y).
- "F solves ΔF + QF = 0 in 𝔻" with Q ∈ L^∞(𝔻) means F ∈ W^{2,2}_loc(𝔻) and the equation holds a.e. For such F put f := 2∂_zF = F_x − iF_y.
- For 0 < α < 1: ‖u‖_{C^α(𝔻̄)} = sup|u| + sup_{z≠z'}|u(z) − u(z')||z − z'|^{-α}, ‖u‖_{C^{1,α}(𝔻̄)} = sup|u| + ‖Du‖_{C^α(𝔻̄)}.
- For μ ∈ L^∞(𝔻):
 𝒞μ(z) = (1/π)∫_𝔻 μ(ζ)/(z−ζ) dA(ζ),
 V_0(z) = 𝒞μ(z) − (z³/π)∫_𝔻 conj(μ(ζ))/(1 − conj(ζ)z) dA(ζ),
 𝒱μ(z) = V_0(z) − V_0(0) + conj(V_0(0))·z².
 (So V = 𝒱μ satisfies ∂_{z̄}V = μ in 𝔻, V(0) = 0, Re(z̄V(z)) = 0 for |z| = 1.)
- L_F(ψ,μ) := Δ(ψF) + QψF + 4Re ∂_z(μf), in the sense of distributions in 𝔻.

## 2. Theorem 1 (main theorem)

There are absolute constants ε_0 > 0, α ∈ (0,1), C_0 < ∞ with the following property. Let q ∈ L^∞(𝔻) be real, ‖q‖ := sup|q| ≤ ε_0, and let F ≢ 0 be a real solution of ΔF + qF = 0 in 𝔻 (no bound for F near the circle is assumed). Then there are

1. a harmonic function U: 𝔻 → ℝ,
2. a homeomorphism h of the closed disc onto itself with h(𝔻) = 𝔻, h(0) = 0, ‖h − id‖_{C^{1,α}(𝔻̄)} ≤ C_0‖q‖ ≤ ½,
3. a function φ with ‖φ − 1‖_{C^α(𝔻̄)} ≤ C_0‖q‖ ≤ ½,

such that F = φ·(U∘h) in 𝔻. In particular h is a C¹-diffeomorphism of the closed disc with ‖dh‖, ‖dh^{-1}‖ ≤ 1 + 2C_0‖q‖.

(φ depends on F and is not claimed to solve any equation.)

## 3. Theorem 2 (linear theorem)

There are absolute constants ε_1 > 0, α ∈ (0,1), C_2 < ∞ with the following property. Let Q ∈ L^∞(𝔻), |Q| ≤ ε_1, let F ≢ 0 be a solution of ΔF + QF = 0 in 𝔻, and let e ∈ L^∞(𝔻) be real. Then there are a real function ψ and a complex function μ in C^α(𝔻̄), both 0 on the circle, such that

 L_F(ψ,μ) = eF in the sense of distributions in 𝔻,
 ‖ψ‖_{C^α(𝔻̄)} + ‖μ‖_{C^α(𝔻̄)} + ‖∂_z𝒱μ‖_{C^α(𝔻̄)} ≤ C_2‖e‖_∞.

The constants do not depend on F.

## 4. The one-step lemma

Let |Q| ≤ ε_1, F ≢ 0 a solution of ΔF + QF = 0 in 𝔻, P := {z ∈ 𝔻: F(z) ≠ 0}.

*Plateau radius.* For z ∈ P let
 s(z) := sup{ s ∈ (0,(1−|z|)/4] : |F(w) − F(z)| ≤ ½|F(z)| for all w ∈ D(z,s) }.

*Sources.* Let K_0 ≥ 1 be a constant. A source is a triple (x,m,ρ) with x ∈ P, m ≥ 0 and a real function ρ ∈ L^∞(𝔻) such that
 supp ρ ⊂ D̄(x,s(x)/4), ‖ρ‖_{L^1} ≤ m, ‖ρ‖_∞ ≤ K_0·m/s(x)².
Its strength is e := m/|F(x)|.

*Weight.* For x ∈ P, z ∈ ℂ let Φ_x(z) := ( s(x)/(s(x) + |z−x|) )^{1/8}.

**Lemma (one step).** There are absolute constants ε_1 > 0, K_0 ≥ 1, C_1 < ∞, c_8 > 0 such that for |Q| ≤ ε_1, for every solution F ≢ 0 and for every source (x,m,ρ) of strength e there are finitely many sources (x_i,m_i,ρ_i) with strengths e_i (their number is bounded by an absolute constant), a real function ψ and a complex function μ, both with compact support in 𝔻, such that

 (a) L_F(ψ,μ) = ρ − Σ_iρ_i in the sense of distributions in 𝔻;
 (b) Σ_ie_iΦ_{x_i}(z) ≤ ¾·e·Φ_x(z) for all z ∈ ℂ;
 (c) |ψ| + |μ| + |∂_z𝒱μ| ≤ C_1·e·Φ_x in 𝔻;
 (d) s(x_i) ≥ c_8s(x) for all i, the supports of ψ and μ have distance ≥ c_8s(x) from the circle, and each of the functions X = ψ, μ, ∂_z𝒱μ satisfies |X(z) − X(z')| ≤ C_1·e·Φ_x(z)·(|z−z'|/s(x))^{1/4} for z, z' ∈ 𝔻 with |z−z'| ≤ s(x).

## 5. One step of the path (from exact solutions to exact solutions)

There are absolute constants ε_2 > 0, α ∈ (0,1), C < ∞ with the following property. Let 0 < λ ≤ ε_2, 0 ≤ s < 1, let E be a real Lipschitz function in 𝔻 with |E| ≤ λ and Lipschitz constant ≤ Λ', and let G ≢ 0 solve ΔG + (1−s)E·G = 0 in 𝔻, |G| ≤ M. For every γ ∈ (0,1) there is τ_0 > 0, depending only on γ, M, Λ', such that for 0 < τ ≤ min(τ_0,1−s) there are a vector field V ∈ C^∞(𝔻̄), tangential on the circle, V(0) = 0, a function ψ ∈ C_c^∞(𝔻), and a solution G' of ΔG' + (1−s−τ)(E∘g_τ)·G' = 0 in 𝔻 with

 ‖ψ‖_{C^α(𝔻̄)} + ‖∂_zV‖_{C^α(𝔻̄)} + ‖∂_{z̄}V‖_{C^α(𝔻̄)} ≤ Cλ, |G' − ϕ·(G∘g_τ)| ≤ γτ in 𝔻,

where g_t is the flow of V (∂_tg_t = V(g_t), g_0 = id) and ϕ = exp∫_0^τ ψ(g_t)dt.

## 6. A statement that is claimed to be false

For harmonic H in 𝔻 let S_H = |H| + (1−|z|)|∇H|. Claim: there is no constant C such that for all harmonic H, Ψ in 𝔻 and all 0 < s < ½
 S_H(0)·S_Ψ(0) ≤ C·∫_{|z|=1−s} S_H·S_Ψ·s^{-1}|dz|.
