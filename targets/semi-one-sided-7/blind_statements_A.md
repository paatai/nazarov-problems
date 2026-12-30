Curated by Paata Ivanisvili

# Statements for the blind reconstruction (N134, target `semi-one-sided-7`)

Prove or refute each statement. Nothing else about the proof is given here.

## Setting

T = R/2πZ with the normalized Lebesgue measure |·| (so |T| = 1); integrals over T are with respect to it; f^(k) = ∫_T f(x) e^{−ikx} dx. log⁺t = max(log t, 0). H²(D) is the Hardy space of the unit disc, identified with its boundary values on T; h^(k) are the Taylor coefficients of h.

A result that may be used without proof (Nazarov 1993, Theorem 1.4, Turán's lemma on the circle for measurable sets): for a trigonometric polynomial p(x) = Σ_{j=1}^m c_j e^{i k_j x} with integer frequencies and every measurable E ⊂ T, |E| > 0: Σ_j|c_j| ≤ (C_T/|E|)^{m−1} sup_E|p| with an absolute constant C_T (you may use it in this form).

## Claims

**Theorem A.** There is an absolute constant C_A with the following property. Let K be a finite set of positive integers, n = #K, and let f ∈ L²(T) satisfy f^(−k) = 0 for all integers k ≥ 1, k ∉ K. Then

  |f^(−k)| ≤ exp( C_A (n + ∫_T log⁺|f|) ) for all integers k ≥ 0.

(The point: the constant does not depend on the size or on the position of the elements of K.)

**Corollary B.** Let h ∈ H²(D), ‖h‖₂ ≤ 1, let N ≥ 0 be an integer such that at most n of the coefficients h^(k), 0 ≤ k < N, are nonzero, let F ⊂ T be measurable, |F| ≥ 1 − β, and ∫_F|h|² ≤ ρ², 0 < ρ ≤ 1. Then |h^(N)| ≤ e^{C_A(n+1)} ρ^{1−C_Aβ}.

**Theorem C.** Let f ∈ L²(R), f^(ξ) = ∫ f(x)e^{−2πiξx}dx, and for a, b > 0 let
α_f(a) = inf{ ∫_{R∖E}|f|² : |E| ≤ a }, β_f(b) = inf{ ∫_{R_−∖Σ}|f^|² : Σ ⊂ R_−, |Σ| ≤ b }.
If liminf_{a,b→∞} e^{Cab}(α_f(a) + β_f(b)) = 0 for some C > 128C_A², then f = 0. (It is enough to prove this with some absolute constant in place of 128C_A².)

Consequence to be checked: Theorem 2.4 of F. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type* (1993) holds with e^{Cab} in place of e^{97ab log ab}, C an absolute constant. (That theorem: if Φ majorizes the distribution of |f| on R, Ψ majorizes the distribution of |f^| on R_−, and liminf_{a,b→∞} e^{97ab log ab}(∫_a^∞Φ² + ∫_b^∞Ψ²) = 0, then f = 0.)

**Corollary D.** For a finite positive measure μ on T let δ_μ = exp(−2Σ_{q≥1}μ^(q)z^q), and for a finite set K of positive integers let cost_μ(K) = min{ ‖v‖₂ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for k ∈ K }. Then cost_μ(K) ≤ exp( C_A(#K + μ(T) + 1) ) for all μ and K.

**Corollary E.** Let f ∈ L²(T) vanish on a set of measure at least 1 − β, C_Aβ < 1, let q_1 < q_2 < … be the integers q ≥ 1 with f^(−q) ≠ 0, and suppose that there are infinitely many of them. Let τ_l² = Σ_{i>l}|f^(−q_i)|². Then liminf_{l→∞} e^{γl}τ_l > 0 for γ = C_A/(1 − C_Aβ).
