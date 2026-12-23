Curated by Paata Ivanisvili

# Statements only (target: weak-type-multipliers; problem N026)

Task for the reader: prove or refute the following statements from the definitions given here.

## Definitions

* I is a dyadic interval, 𝒟(I) the set of its dyadic subintervals, J_+ and J_− the two halves of J, h_J the Haar function of J with ‖h_J‖_{L²} = 1 (constant on J_+ and on J_−, mean zero, supported on J), ⟨g⟩_J = |J|^{−1}∫_J g.
* A weight is a function w > 0; w(E) = ∫_E w; [w]_{A_1(I)} = sup_{J∈𝒟(I)} ⟨w⟩_J / ess inf_J w. On ℝ the supremum is over all dyadic intervals of ℝ.
* A step function on I is a function that is constant on the dyadic intervals of some fixed generation of I.
* For φ ∈ L¹(I) and numbers ε_J: T_ε^Iφ = Σ_{J∈𝒟(I)} ε_J(φ,h_J)h_J (the mean of φ is not included). On ℝ: T_εφ = Σ over all dyadic J.
* For 𝓔 = {−1,1} or 𝓔 = [−1,1] and Q ≥ 1, C_𝓔(Q) is the best constant C in

  w{t ∈ I: T_ε^Iφ(t) ≥ λ} ≤ (C/λ)∫_I|φ|w  for all dyadic I, all w with [w]_{A_1(I)} ≤ Q, all φ ∈ L¹(I,w), all choices ε_J ∈ 𝓔 and all λ > 0.  (1)

  C^ℝ_𝓔(Q) is the best constant in the same inequality on ℝ (w with [w]_{A_1} ≤ Q on ℝ, φ ∈ L¹(ℝ,w), {t ∈ ℝ: T_εφ(t) ≥ λ}). C^{(2)}_𝓔(Q) is the best constant in (1) with {|T_ε^Iφ| ≥ λ} instead of {T_ε^Iφ ≥ λ}.

## Claims

**Theorem 1.** Let w > 0 and φ be step functions on I, ε_J ∈ [−1,1], y_0 ∈ ℝ, ψ = y_0+T_ε^Iφ. For every δ > 0 there are step functions w̃ > 0 and φ̃ on I and signs ε̃_J ∈ {−1,1} such that, with ψ̃ = y_0+T_ε̃^Iφ̃:
(a) w̃ and w have the same distribution on I, ⟨φ̃⟩_I = ⟨φ⟩_I, and for every J ∈ 𝒟(I) there is J′ ∈ 𝒟(I) with ⟨w̃⟩_J = ⟨w⟩_{J′} and min_J w̃ = min_{J′} w; hence [w̃]_{A_1(I)} = [w]_{A_1(I)};
(b) ⟨|φ̃|w̃⟩_I ≤ ⟨|φ|w⟩_I+δ;
(c) w̃{ψ̃ ≥ 1} ≥ w{ψ ≥ 1}−δ.

**Theorem 2.** For every Q ≥ 1: C_{[−1,1]}(Q) = C_{{−1,1}}(Q) = C^ℝ_{[−1,1]}(Q) = C^ℝ_{{−1,1}}(Q).

**Theorem 3.** For x ∈ ℝ⁵ with 0 < x_5 ≤ x_4 ≤ Qx_5 and x_3 > |x_1|x_5 let 𝐁_𝓔(x) be the supremum of |I|^{−1}w{ψ ≥ 0} over all step functions φ and w > 0 on I and all ε_J ∈ 𝓔 such that [w]_{A_1(I)} ≤ Q, ψ = x_2+T_ε^Iφ, ⟨φ⟩_I = x_1, ⟨|φ|w⟩_I = x_3, ⟨w⟩_I = x_4, min_I w = x_5. Then 𝐁_{[−1,1]}(x) = 𝐁_{{−1,1}}(x).

**Corollary 4.** C^{(2)}_{[−1,1]}(Q) ≤ 2C_{{−1,1}}(Q) ≤ 2C^{(2)}_{{−1,1}}(Q).

## Allowed black boxes

* C_{[−1,1]}(Q) < ∞ for every Q (Lerner–Ombrosi–Pérez 2009).
* Martingale transforms with bounded multipliers of L¹-bounded dyadic martingales converge almost everywhere (Burkholder).
* A midpoint convex function on an interval that is locally bounded above is convex (Bernstein–Doetsch). Fatou's lemma, uniform integrability.

## Not claimed

* C^{(2)}_{[−1,1]}(Q) = C^{(2)}_{{−1,1}}(Q) (two-sided level sets): open;
* equality of the operator norms for one fixed weight w (in Theorem 1 the weight changes from w to w̃);
* any value or formula for the constants or for 𝐁_𝓔.
