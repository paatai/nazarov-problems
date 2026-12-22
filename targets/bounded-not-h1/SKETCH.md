Curated by Paata Ivanisvili

# N180: bounded decaying solutions that are not in H^1 (coordinator's sketch, unverified)

Source question (N180): F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022), Section 5: construct L^∞ decaying solutions of d/dt(Ax) = −x + G(x) that are not small in H^1, that is, backward extensions of the H^1 stable manifold of
Pogan–Zumbrun. Motivating case: G(x) = B(x,x). The sheet has results only for Lipschitz G.

## Mechanism: work in H^s with 1/2 < s < 1
1. The Fourier multiplier (iωA + I)^{−1} is a contraction on every Ḣ^s(ℝ; H) (it is bounded by 1 pointwise in ω), but it is not bounded on L^∞. For s > 1/2 the space H^s is an algebra inside L^∞. So the fixed-point argument of Pogan–Zumbrun for H^1 works
   word for word in H^s(0,∞), 1/2 < s < 1.
2. Half-line: x = e^{−tA_+^{−1}}κ + [T_A(E g)]|_{(0,∞)}, g = G(x), E a bounded linear extension operator (the minimal-norm extension in the Hilbert space H^s has norm 1 and commutes with operators acting in H), T_A = (A d/dt + I)^{−1} on ℝ.
   A better normalization for the trace: extend g by the constant g(0) for t < 0. Then x_+(0) − g_+(0) = κ exactly, because T_A applied to the constant g(0) is g(0), and T_A(g − g(0)) (extended by zero) vanishes in the + part at t = 0.
3. e^{−tA_+^{−1}}κ ∈ H^s(0,∞) if and only if κ ∈ Ran A_+^{s−1/2} (spectral theorem: ∫|ξ|^{2s}… ~ ∫ λ^{1−2s} dμ_κ(λ)). For x ∈ H^1 one gets g ∈ H^1, T_A(g − g(0)) ∈ H^1 near 0, so x ∈ H^1 if and only if κ ∈ Ran A_+^{1/2}.
4. If σ(A) accumulates at 0 from the right, Ran A_+^{1/2} is a proper subset of Ran A_+^{s−1/2}. Take κ small in the graph norm of Ran A_+^{s−1/2} and outside Ran A_+^{1/2}.
5. G(x) = B(x,x): contraction in a small ball, since ‖B(x,y)‖_{H^s} ≤ C‖x‖_{H^s}‖y‖_{H^s}. General G with DG(0) = L, ‖L‖ < 1: the linear part must be absorbed. With the extension by the constant g(0) the norm of the extension of g − g(0) by zero on
   Ḣ^s tends to 1 as s → 1 (exactly 1 for s = 1; for s < 1 use the fractional Hardy inequality), so for s close to 1 the linear part is a contraction. Alternatively treat A d/dt + I − L as a whole (its symbol satisfies a Mikhlin condition in operator norm).
6. Behaviour at infinity: exponential weights, as in Pogan–Zumbrun, or apply Theorem 1.3 of Nazarov–Zumbrun (small L^∞ solutions decay exponentially; check that its proof needs only the hypotheses made here).
7. Converse when A_+ has closed range: x is smooth for t > 0; d/dt⟨Ax′,x′⟩ = −2|x′|² + 2⟨DG(x)x′,x′⟩, integrate over (t_1,∞), and ⟨A_+x_+′,x_+′⟩(t_1) = |A_+^{−1/2}(−x + G(x))_+|²(t_1) ≤ C‖x‖²_∞.

## Remarks to be checked
- The solution must be shown to satisfy (1.1) in the weak sense of the source and to be smooth for t > 0 (Theorem 1.3 of the source).
- State clearly in which sense x extends the H^1 manifold backwards: x(t_0 + ·) lies on that manifold for t_0 large (and is in H^1 for every t_0 > 0), but ‖x‖_{H^1(t_0,∞)} → ∞ as t_0 → 0.
- For A ≥ 0 a stronger statement may hold: every small h ∈ H_+ is the "initial value" of a bounded solution (weighted Hölder spaces C^α_α of maximal regularity for analytic semigroups, no condition h ∈ Ran A^ε). For indefinite A the same operator loses a factor
  sqrt(log(1/t)) in general. Optional, after the main theorems are complete.
