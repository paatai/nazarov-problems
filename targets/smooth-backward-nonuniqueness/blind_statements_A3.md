Curated by Paata Ivanisvili

# Statements for the blind reconstruction of the third part (level 1): hypotheses and conclusions only

Allowed reading: this file, `blind_statements_A.md`, `blind_statements_A2.md` and `blind_reconstruction_A.md` in this folder (the last one is an independent, checked proof of Theorems 1–3; you may use it and its lemmas), `targets/ROLES.md`, and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder (in particular `constructor_A*.md`, `explicit_example.md`, `audit_*`, `AUDIT.md`, `SKETCH.md`, all folders `code_*`), the folders `targets/backward-uniqueness*`, `targets/smooth-backward-uniqueness`, `targets/nonsmooth-decay`, the folder `paper/`, the sheets `problems/N180*`, `N181*`, `N182*`, `PROGRESS.md`, `STATE.md`, git history, and keyword searches of the repository.

## Setting
Equation (1.1) is (Ax)′ = −x + G(x) for t > 0 in a separable real Hilbert space H, with A bounded and self-adjoint; condition (1.2) is: G ∈ C^∞(H;H), G(0) = 0, sup_x‖DG(x)‖ ≤ 1/4, sup_x‖D^kG(x)‖ < ∞ for every k ≥ 1.
A *weight sequence* is a sequence M = (M_l)_{l≥0} of positive numbers with M_0 = 1 such that M_l/l! is log-convex. In all claims except (d) and (e) M is a weight sequence with Σ_{l≥1}M_{l−1}/M_l < ∞ (for instance M_l = (l!)^s with s > 1).
𝕋 = ℝ/2πℤ. For 0 < κ < 1 let b(x) = 1/(1 + iκ sin x), x ∈ 𝕋, and (b∂_x)²u = b·(b·u_x)_x.

## Claims

**(a) Theorem 14 (one scalar parabolic equation, for every class that is not quasi-analytic).** Let 0 < κ < 1, let M be as above, m_0 ∈ ℕ and ε > 0. There are t_* > 0, a function q ∈ C^∞(ℝ×𝕋; ℂ) with

    q(t,x) = 0 for |t| ≥ t_*,     |∂_t^m∂_x^n q(t,x)| ≤ ε for all (t,x) and m + n ≤ m_0,

and a function u ∈ C^∞([0,∞)×𝕋; ℂ) such that

    u_t = (b∂_x)²u + q(t,x)u   on [0,∞)×𝕋,
    u(t,x) ≠ 0   for all x ∈ 𝕋 and 0 ≤ t < t_*,        u(t,x) = 0   for all x ∈ 𝕋 and t ≥ t_*.

Moreover, for every n ≥ 0 there is a constant C_n with |∂_t^m∂_x^n q(t,x)| ≤ C_n^{m+1}M_m for all m ≥ 0 and all (t,x).

(If only u(t,·) ≢ 0 for 0 ≤ t < t_* can be shown instead of u(t,x) ≠ 0 for all x, say so; the rest of the claim is then still wanted.)

**(b) Corollary 15 (forms on the circle).** Let κ, M, q, u, t_* be as in (a), V = H¹(𝕋;ℂ), H = L²(𝕋;ℂ), T = t_*, and

    a(t;v,ψ) = ∫_𝕋 ( b² v_x ψ̄_x + b b′ v_x ψ̄ − q(t,·) v ψ̄ ) dx     (v, ψ ∈ V, 0 ≤ t ≤ T).

Then t ↦ a(t;·,·) is of class C{M} on [0,T] in the norm of bounded sesquilinear forms on V (that is, ‖∂_t^l a(t;·,·)‖ ≤ C^{l+1}M_l for some C and all l ≥ 0); there are λ ∈ ℝ and α > 0 with Re a(t;v,v) + λ|v|_H² ≥ α‖v‖_V² for all v ∈ V, 0 ≤ t ≤ T;
and u ∈ L²(0,T;V), u′ ∈ L²(0,T;H), (u′(t),ψ)_H + a(t;u(t),ψ) = 0 for all ψ ∈ V and all t ∈ [0,T], u(T) = 0, but u ≠ 0. Moreover |a(t;v,ψ) + (v,ψ)_H − ⟨v,ψ⟩_V| ≤ (3κ + sup|q|)‖v‖_V‖ψ‖_V.

**(c) Addition 16 (G can vanish near the origin).** Let 0 < γ ≤ 1/4 and M as above. There are a compact, injective, positive self-adjoint operator A on ℓ² and a map G ∈ C^∞(ℓ²;ℓ²) with sup_x‖DG(x)‖ ≤ γ, ‖D^lG(x)‖ ≤ C^{l+1}M_l for some C and all x ∈ ℓ², l ≥ 1, and G(x) = 0 for all x in a neighbourhood of 0,
for which (1.1) has two bounded C^∞ solutions on [0,∞) that agree for t ≥ t_* and differ at every t ∈ [0,t_*), for some t_* > 0.

**(d) Addition 17 (one G, arbitrarily small solutions).** There are a compact, injective, positive self-adjoint operator A on ℓ² and one map G satisfying (1.2), with D^mG(0) = 0 for all m ≥ 0, such that for every ε > 0 the equation (1.1) has two different C^∞ solutions x_1, x_2 on [0,∞) with sup_{t≥0}|x_i(t)| ≤ ε (i = 1,2) that agree for all sufficiently large t.

**(e) Examples 18 (for Theorems 6 and 7 of `blind_statements_A2.md`).**
(e1) Backward uniqueness for (1.1) holds for every G with (1.2) if A = diag(ϱ^{−n})_{n≥1} with ϱ > 1, if A = diag(e^{−n^p})_{n≥1} with p ≥ 1, and if A = ⊕_{n≥1}2^{−n}I_{ℝⁿ}.
(e2) For every γ ∈ (0,1/4] backward uniqueness fails for some G with (1.2) and sup‖DG‖ ≤ γ if A = diag(e^{−n^p})_{n≥1} with 0 < p < 1, and if A is any bounded self-adjoint operator whose spectrum contains an interval (0,η), η > 0.

## What to deliver
Complete proofs or refutations, in this order of priority: (a), (b), (c), (d), (e). For (b)–(e) you may use (a) and Theorems 1–3, 5–7 and 9 of the two older statement files as given. If a statement is wrong or needs a hypothesis, say exactly which.
