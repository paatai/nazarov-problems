Curated by Paata Ivanisvili

# Sketch 2 — the full question of N187 (working notes, 21/22 December 2026, Pacific time)

Status of this file: ideas and plan; the proofs go to `constructor_A2.md`.

## Plan that seems to solve the version with a general inner product, for ALL frequency sets

Goal (GIP): for every finite multiset Ξ of N reals there is an inner product ⟨·,·⟩_* on H(Ξ) with
C^{-1}‖v‖²_{L²(I)} ≤ ⟨v,v⟩_* ≤ C‖v‖²_{L²(3I)} and a ⟨·,·⟩_*-orthonormal basis bounded by C on I.

1. Potential theory (obstacle problem). P(ζ)=∏(ζ−ξ), Ψ=c|Im ζ| − log|P|, s* = largest subharmonic minorant of Ψ,
   V = Ψ − s* ≥ 0. Ω = {t∈ℝ: V(t)>0}. Then:
   - Riesz measure of s* is σ with 0≤σ≤(c/π)dt, σ=0 on Ω, total deficit = N, so |Ω| ≤ πN/c;
   - at every β∈ℝ∖Ω: V(β+iy) ≤ c|y|.
   So every point outside Ω is a perfect place to split the frequency set, and |Ω| ≤ CN.
2. Entire function Θ = P·E, zeros of E = atomization of σ+(c/π)dt. |Θ| ≤ Ce^{2c|y|} (bounded on ℝ),
   |Θ(β+iy)| ≥ c'e^{c|y|} above β∉Ω (away from the atoms).
3. Multipliers m_i = 1 on Ξ_i, = 0 on the other groups (with multiplicity), type 2c, Σ|m_i|² ≤ C on ℝ:
   m = χ − Θ·(Cauchy transform of ∂̄χ/Θ), χ a cut-off depending on Re ζ, moving in the gap.
4. With kernels supported in [−2c,2c]: Σ‖v_i‖²_{L²(I')} ≤ C‖v‖²_{L²(3I)} and ‖Σv_i‖²_{L²(I)} ≤ CΣ‖v_i‖²_{L²(I')}
   (both from Plancherel and Σ|m_i|² ≤ C). So ⟨v,v⟩_* = Σ‖v_i‖²_{L²(I')} is admissible.
5. Each group: n_i points in an interval of length L_i, Σ L_i ≤ CN. Theorem 1 of part A (Bessel constant C(1+L_i/n_i),
   and C_1(B)² ≤ C·B) gives a basis with sup² ≤ C(1+L_i/n_i). The average of sup² over all N functions is
   ≤ (C/N)Σ(n_i+L_i) ≤ C. Theorem 2 of part A (absorption) finishes.

## The version with a weight (bounded change of density)

Two groups at any distance: Theorem 1 applied to the pair (v_1,v_2) of components in L²(3I). Many groups: not clear yet.
