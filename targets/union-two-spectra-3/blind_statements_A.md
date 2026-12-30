Curated by Paata Ivanisvili

# Statements for a blind reconstruction, target union-two-spectra-3 (problem N132), 29 December 2026
Definitions, hypotheses and conclusions only. Main statements: S1, S2, S3. Then S6, S7. The others are shorter.

## Notation
𝕋 = ℝ/ℤ with normalized Lebesgue measure μ; e_k(x) = e^{2πikx}; f̂(k) = ∫f e_{−k}dμ; ‖·‖ is the norm of L²(𝕋).
For Λ ⊂ ℤ: R(Λ) = sup_{r≠0} #{(λ,λ′) ∈ Λ² : λ−λ′ = r}; L²_Λ = {f ∈ L²(𝕋) : f̂ = 0 outside Λ}; P_Λ is the orthogonal projection onto L²_Λ; for measurable
E ⊂ 𝕋 with μ(E) > 0, C(E,Λ) is the best constant in ‖f‖² ≤ C∫_E|f|²dμ for all f ∈ L²_Λ.
For Λ_1, Λ_2 ⊂ ℤ and k ∈ ℤ: M(k) = #{(a,b) ∈ Λ_1×Λ_2 : a−b = k}.
Facts that may be used: (K1) Nazarov 1993: C(E,Λ) is bounded by a function of R(Λ) and μ(E). (K2) If Λ is contained in a union of J sets with R ≤ R, then C(E,Λ) ≤ 2 for
μ(𝕋∖E) ≤ 1/(4J²(1+R)). (K3) `paper/zygmund-union-large-sets`, Theorem 1.1 and its proof.

## S1
For all J, R ∈ ℕ and D ∈ {0,1,2,…} there is a function G: (0,1] → [1,∞) such that the following holds. Let Λ ⊂ ℤ be contained in a union of J sets Γ_ν with R(Γ_ν) ≤ R, and let
Λ = Λ^(1) ∪ … ∪ Λ^(J) be a disjoint union such that for all 1 ≤ i ≤ j ≤ J the integers k < 0 which have more than R representations k = λ′−λ with λ ∈ Λ^(i), λ′ ∈ Λ^(j) lie in
at most D of the intervals (−2^{s+1},−2^s], s = 0,1,2,…. Then C(E,Λ) ≤ G(μ(E)) for every measurable E ⊂ 𝕋 with μ(E) > 0.
In particular, for R(Λ_1), R(Λ_2) ≤ R and all E with μ(E) > 0:
(a) if {k ≥ 1 : M(−k) > R} meets at most D of the intervals [2^s,2^{s+1}), then C(E,Λ_1∪Λ_2) is bounded by a function of R, D, μ(E);
(b) if Λ_1 ⊂ ℕ and Λ_2 ⊂ −ℕ, then C(E,Λ_1∪Λ_2) is bounded by a function of R and μ(E);
(c) if 0 < δ ≤ 1 ≤ L and all k ≠ 0 with M(k) > R satisfy δL ≤ |k| ≤ L, then C(E,Λ_1∪Λ_2) is bounded by a function of R, δ, μ(E);
(d) let Λ_1∩Λ_2 = ∅, J ≥ 2, and let 𝒮 be a set of at most D integers s ≥ 0. Suppose that there is no sequence λ_0 < λ_1 < … < λ_J in Λ_1∪Λ_2 in which any two consecutive elements form
a pair (a,b) ∈ Λ_1×Λ_2 with M(a−b) > R and |a−b| ∉ ⋃_{s∈𝒮}[2^s,2^{s+1}). Then C(E,Λ_1∪Λ_2) is bounded by a function of J, R, D, μ(E).

## S2
Let R ∈ ℕ and m > 1/3. There is H < ∞, depending only on R and m, such that C(E,Λ_1∪Λ_2) ≤ H for all measurable E with μ(E) ≥ m and all Λ_1, Λ_2 ⊂ ℤ with
R(Λ_1), R(Λ_2) ≤ R and min{M(k),M(−k)} ≤ R for all k ≥ 1. (The last condition holds if a+a′ = b+b′ has no solution with a,a′ ∈ Λ_1, b,b′ ∈ Λ_2.)

## S3
Let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint, R(Λ_1), R(Λ_2) ≤ R ≤ N, let γ_1,…,γ_N ∈ L²_{Λ_1∪Λ_2} be orthonormal, E ⊂ 𝕋 measurable and N^{−1}Σ_i∫_E|γ_i|²dμ ≤ ε.
Put g = N^{−1}Σ_iP_{Λ_1}γ_i·conj(P_{Λ_2}γ_i). Then, with an absolute constant A,
μ(E) ≤ 1/3 + (8/9)Re∫g²dμ + A(ε^{1/2}+(R/N)^{1/2}).

## S4
In the situation of S3 let m = μ(E) ≤ 1/2 and η² = 1−2m+2ε+4(R/N)^{1/2}. For t ∈ 𝕋 let s(t) = μ{x : exactly one of x, x+t lies in E} and let A_t be the N×N matrix with
entries ⟨(P_{Λ_1}γ_i)(·+t),P_{Λ_1}γ_j⟩. Then min{s(t),1−s(t)}·N^{−1}‖A_t‖_{S_1} ≤ η+(R/N)^{1/2} for all t ∈ 𝕋 (‖·‖_{S_1} is the trace norm).

## S5
For disjoint finite Λ_1, Λ_2 ⊂ ℤ a state is a positive semidefinite matrix ρ = (ρ(a,b))_{a,b∈Λ_1∪Λ_2} with trace 1, ‖ρ‖ is its operator norm, and
D_k(ρ) = Σ_{a∈Λ_1,b∈Λ_2,a−b=k}ρ(a,b). (ARITH_R): for every ε > 0 there is η > 0 such that Σ_{k:|D_k(ρ)|≤η}|D_k(ρ)|² ≤ ε for all disjoint finite Λ_1, Λ_2 with
R(Λ_1), R(Λ_2) ≤ R and all states ρ with ‖ρ‖ ≤ η.
If (ARITH_R) holds, then C(E,Λ_1∪Λ_2) is bounded by a function of R and μ(E) for all Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ R and all E with μ(E) > 0.

## S6
(a) For every η > 0 there are disjoint finite Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ 1 and a state ρ with ‖ρ‖ ≤ η, max_k|D_k(ρ)| ≤ η and Σ_k|D_k(ρ)|² ≥ 1/33. So (ARITH_R) is false.
(b) For every M ∈ ℕ there are a trigonometric polynomial Φ: 𝕋 → [0,1] with |Φ̂(r)| ≤ 1/M for all r ≠ 0, and disjoint finite Λ_1, Λ_2 ⊂ ℤ with R(Λ_1), R(Λ_2) ≤ 1, such that the matrix
(Φ̂(b−a))_{a∈Λ_1,b∈Λ_2} has at least M singular values ≥ 1/140.

## S7
Let Γ be a torsion-free abelian group, K ⊂ Γ finite, |K| ≥ 2, and V_i, U_i ⊂ Γ (1 ≤ i ≤ N) finite with |V_i| = |U_i| = |K|^{1/2} such that (1) for each i the map
V_i×U_i → K, (v,u) ↦ v−u, is a bijection; (2) for i ≠ j every d ∈ Γ has at most one representation d = v−v′ with v ∈ V_i, v′ ∈ V_j and at most one representation
d = u−u′ with u ∈ U_i, u′ ∈ U_j. Then N ≤ 2. In the group F_p³, p an odd prime, there are such families with N = p−1.

## S8
Let Λ_1, Λ_2 ⊂ ℤ be finite and disjoint, R(Λ_1), R(Λ_2) ≤ R, let ρ be a state with ‖ρ‖ ≤ 1/N, ρ_a = ρ(a,a), and for m: Λ_1 → ℂ let D^m_k = Σ_{a∈Λ_1,b∈Λ_2,a−b=k}m(a)ρ(a,b). There is
a self-adjoint operator K on ℓ²(Λ_1), depending only on ρ, with Hilbert–Schmidt norm ≤ R such that |Σ_k|D^m_k|² − ⟨Kx,x⟩| ≤ ‖m‖²_∞/N for all m, where x(a) = ρ_a^{1/2}m(a).

## S9
For m ∈ (0,1) let (P_m) be the statement: there are δ ∈ (0,1) and N_0 such that Re∫_Eg dμ ≥ −(1−δ)m/2 for all disjoint finite Λ_1, Λ_2 with R(Λ_1), R(Λ_2) ≤ R, all N ≥ N_0, all orthonormal
γ_1,…,γ_N ∈ L²_{Λ_1∪Λ_2} and all E with μ(E) = m, with g as in S3. Then (P_m) for all m ∈ (0,1) is equivalent to: C(E,Λ_1∪Λ_2) is bounded by a function of R and μ(E) for all
Λ_1, Λ_2 with R(Λ_1), R(Λ_2) ≤ R and all E with μ(E) > 0.

## S10
For every m ∈ (0,1) there is c(m) > 0 such that for all R ∈ ℕ and δ ∈ (0,1] there are N_0 ∈ ℕ and ε_0 > 0 with the following property. In the situation of S3 let L ≥ 1 be such that M(k) ≤ R for all
k < −L, and let N ≥ N_0, μ(E) ≥ m and ε ≤ ε_0. Then Σ_{−δL<k<0}|ĝ(k)|² ≥ c(m).
