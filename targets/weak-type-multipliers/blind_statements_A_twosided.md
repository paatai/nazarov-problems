Curated by Paata Ivanisvili

# Statements only (target: weak-type-multipliers, second part; problem N026, usual quasi-norm)

Task for the reader: prove or refute the following statements from the definitions given here.

## Definitions

* I is a dyadic interval, 𝒟(I) the set of its dyadic subintervals, J_+ and J_− the halves of J, h_J the Haar function of J with ‖h_J‖_{L²} = 1, ⟨g⟩_J = |J|^{−1}∫_J g.
* A weight is a function w > 0; w(E) = ∫_E w; [w]_{A_1(I)} = sup_{J∈𝒟(I)} ⟨w⟩_J/ess inf_J w; on ℝ the supremum is over all dyadic intervals.
* A step function on I is constant on the dyadic intervals of some fixed generation of I.
* T_ε^Iφ = Σ_{J∈𝒟(I)} ε_J(φ,h_J)h_J for φ ∈ L¹(I); on ℝ, T_εφ = Σ over all dyadic J. ‖g‖_{L^{1,∞}(w)} = sup_{λ>0} λ w{|g| > λ}.
* For 𝓔 = {−1,1} or 𝓔 = [−1,1] and Q ≥ 1, C^{(2)}_𝓔(Q) is the best constant C in: w{t ∈ I: |T_ε^Iφ(t)| ≥ λ} ≤ (C/λ)∫_I|φ|w for all dyadic I, all w with [w]_{A_1(I)} ≤ Q, all φ ∈ L¹(I,w), ε_J ∈ 𝓔, λ > 0.

## Claims

**Theorem 5.** Let w > 0 and φ be step functions on I, ε_J ∈ [−1,1], y_0 ∈ ℝ, ψ = y_0+T_ε^Iφ. For every δ > 0 there are step functions w̃ > 0 and φ̃ on I and signs ε̃_J ∈ {−1,1} such that, with ψ̃ = y_0+T_ε̃^Iφ̃:
(a) w̃ and w have the same distribution on I, ⟨φ̃⟩_I = ⟨φ⟩_I, and for every J ∈ 𝒟(I) there is J′ ∈ 𝒟(I) with ⟨w̃⟩_J = ⟨w⟩_{J′} and min_J w̃ = min_{J′}w; hence [w̃]_{A_1(I)} = [w]_{A_1(I)};
(b) ⟨|φ̃|w̃⟩_I ≤ ⟨|φ|w⟩_I+δ;
(c) w̃{|ψ̃| ≥ 1} ≥ w{|ψ| ≥ 1}−δ.

**Theorem 6.** For every Q ≥ 1: C^{(2)}_{[−1,1]}(Q) = C^{(2)}_{{−1,1}}(Q), and

sup_{[w]_{A_1}≤Q} sup_{ε_J∈[−1,1]} ‖T_ε‖_{L¹(ℝ,w)→L^{1,∞}(ℝ,w)} = sup_{[w]_{A_1}≤Q} sup_{ε_J∈{−1,1}} ‖T_ε‖_{L¹(ℝ,w)→L^{1,∞}(ℝ,w)} = C^{(2)}_{{−1,1}}(Q).

**Theorem 7.** For x ∈ ℝ⁵ with 0 < x_5 ≤ x_4 ≤ Qx_5 and x_3 > |x_1|x_5 let 𝐁^{(2)}_𝓔(x) be the supremum of |I|^{−1}w{|ψ| ≥ 1} over all step functions φ and w > 0 on I and all ε_J ∈ 𝓔 with [w]_{A_1(I)} ≤ Q, ψ = x_2+T_ε^Iφ, ⟨φ⟩_I = x_1, ⟨|φ|w⟩_I = x_3, ⟨w⟩_I = x_4, min_I w = x_5. Then 𝐁^{(2)}_{[−1,1]}(x) = 𝐁^{(2)}_{{−1,1}}(x).

## Allowed black boxes

* C^{(2)}_{[−1,1]}(Q) < ∞ (Lerner–Ombrosi–Pérez 2009); almost everywhere convergence of martingale transforms of L¹-bounded dyadic martingales (Burkholder); Fatou's lemma, uniform integrability; a midpoint convex, locally bounded function on an interval is convex.
* Standard results of the theory of viscosity solutions (Crandall–Ishii–Lions, User's guide, Bull. AMS 27 (1992)).

## Not claimed

* equality of the operator norms for one fixed weight (the weight changes from w to w̃);
* the statement of Theorem 5 with prescribed disjoint sets {ψ ≥ 1} and {ψ ≤ −1} (it is false according to computations);
* any value of the constants or any formula for the functions.
