Curated by Paata Ivanisvili

# Level 2: key lemmas for S4, S3, S2 in the order of use. Statements only, no proofs.

## For S4 (dyadic model, leaves with masses r_ℓ)

Notation: X_ℓ(P) = Σ_iμ_P^iv_ℓ^i, y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P), δ_S = f_S−f_{Ŝ}; then Vf(ℓ) = Σ_{S⊇Q(ℓ)}δ_Sy^S_ℓ. Fix the coordinate g_ℓ = v_ℓ^1 ≠ 0, a_ℓ = |g_ℓ|²r_ℓ, a(S) = Σ_{ℓ⊂S}a_ℓ, β_S = Σ_{ℓ⊂S}r_ℓy^S_ℓḡ_ℓ. Induction on D; D = 0 is Carleson's embedding theorem.

**L1.** ρ_P := |μ_P^1|(a(P)/σ(P))^{1/2} satisfies Σ_{P⊆S}a(P)ρ_P ≤ C a(S) for all S.
**L2 (sparse stopping).** Let T run through the cubes obtained by stopping when Σρ_P along the path exceeds a large constant. Then Σ_{T⊆S₀}a(T) ≤ 2a(S₀), and between two stops f ↦ g_ℓΣ_Pf_Pμ_P^1 is bounded from L²(σ) to ℓ²(r).
**L3.** After removal of this part the operator between two stops is of the same type with D−1 coordinates. Hence |Σ_{S⊊S₀}δ_Sβ_S| ≤ C‖f‖_{L²(σ)}a(S₀)^{1/2} for all S₀, f.
**L4 (T1).** If |β_S|² ≤ σ(S)a(S) and the inequality in L3 holds, then |Σ_Sδ_Sβ_Sφ_S| ≤ C‖f‖_{L²(σ)}‖φ‖_{ℓ²(a)}, φ_S the a-means of φ.
**L5 (change of base).** With n_S = β_S/a(S), the operator f ↦ Σ_Sδ_S(y^S_ℓ−g_ℓn_S) is unitarily equivalent to an operator of the same type with D−1 coordinates; its leaves are the pairs (S₁, part c of S₁) with the masses a(c) and the vectors ⟨v/g⟩_c−⟨v/g⟩_{S₁} (means with respect to a).

## For S3 (p = 2)

**L6.** One may replace T by T̃ whose kernel vanishes for x = t, |x−y| < ℓ_t/2 (t a common point mass, σ_tw_t = KA₂ℓ_t^{2n}); the difference is bounded by A₂ alone, and T̃, T̃* satisfy the tests on cubes R and on R∖{t}.
**L7 (far part).** Let J be good, P_k(J) ⊃ J the cube of side 2^{−k}, d_kf the martingale differences. Then f ↦ {Δ_JT̃(1_{P_k(J)^c}d_kf)}_J has norm ≤ CA₂^{1/2}2^{−(j−k)/2} (ℓ(J) ~ 2^{−j}). What remains is Σ_{S⊇Q(J)}δ_SΔ_JT̃1_S, an operator Vf(ℓ) = Σδ_Sy^S_ℓ, whose increments y^P_ℓ−y^{P[Q]}_ℓ are Δ_J applied to F = T(1_{P∖P[Q]}).
**L8 (class).** Let v_ℓ be the functional q ↦ ∫qh_J dw on polynomials of degree ≤ N, modulo monomials of low degree. The increments are v_ℓ(Taylor polynomial of F at the centre of Q(ℓ)) if Q(ℓ) is not too close to P∖P[Q], plus a remainder with Σ_{ℓ⊂S,d(ℓ,P)=i}|X^r_ℓ(P)|² ≤ C2^{−2N₁i}(σ(P)/ℓ(P)ⁿ)²w(S), N₁ > N. This form is stable under L2, L3, L5, where now one monomial (in the order of the degree) is removed in each step.
**L9 (base case, all v_ℓ = 0).** Call S heavy if σ(S)/ℓ(S)ⁿ ≥ 2^{−Bd(S,P)}σ(P)/ℓ(P)ⁿ for all P ⊋ S. If S is light with last heavy ancestor at distance j, then σ(S)w(S) ≤ C2^{−j}A₂ℓ(S)^{2n}. Consequence: V is bounded if n < B < N₁.
**L10.** Off-diagonal A₂: (w×σ){x ≠ y ∈ R} ≤ CA₂ℓ(R)^{2n}.

## For S2 (all p; let p > 2, r = (p/2)′)

**L11.** If ⟨α⟩_S⟨1/α⟩_S ≤ A₀ on the nodes of a dyadic tree with an arbitrary measure σ, then Σ‖D_Sf‖²_{L²(ασ)} ≈ ‖f‖²_{L²(ασ)}, and Carleson's embedding theorem holds with σ-averages in L²(ασ), constants C(A₀).
**L12.** For v₀ ∈ L^r(w) and countably many nested families there is v ≥ v₀, ‖v‖_r ≤ C‖v₀‖_r, with v ≥ c⟨v^s⟩_S^{1/s} on every set S of the families (1 < s < r).
**L13.** If finitely many quadratic inequalities L^p(σ) → L^p(w) and L^{p′}(w) → L^{p′}(σ) hold and ‖v‖_{L^r(w)} ≤ 1, there is u₀, ‖u₀‖_{L^r(σ)} ≤ 2, such that for every u ≥ u₀ all of them hold in the L² form with the weights u, v, respectively 1/v, 1/u.
**L14.** With u, v from L12, L13 (first v, then u) the pair (u^{−1}σ, vw) satisfies A₂ off the diagonal, and L7-L9 hold for T: L²(uσ) → L²(vw) with averages with respect to σ and w.
**L15.** The bad parts of f and g have small L^p, L^{p′} norms in the mean over the grids.
