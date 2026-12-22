Curated by Paata Ivanisvili

# Statements for a blind reconstruction, target union-two-spectra-2 (problem N132), 22 December 2026
Definitions, hypotheses and conclusions only.

## Notation
𝕋 = ℝ/ℤ with normalized Lebesgue measure μ; e(x) = e^{2πix}; ‖·‖ is the norm of L²(𝕋); spec f is the set of frequencies of f.
For Λ ⊂ ℤ: R(Λ) = sup_{r≠0} #{(λ,λ′) ∈ Λ² : λ−λ′ = r}; for measurable E ⊂ 𝕋 with μ(E) > 0, C(E,Λ) is the best constant in
‖f‖² ≤ C∫_E|f|²dμ for all f ∈ L²(𝕋) with spec f ⊂ Λ.
For d, D ∈ ℕ and a sequence N = (N_1 < N_2 < …) of positive integers,
Σ_{d,D}(N) = {Σ_jk_jN_j : k_j ∈ ℤ, |k_j| ≤ D for all j, at most d of the numbers k_j are nonzero}.

## S1
Let Γ = (V,𝓔) be a finite graph without 4-cycles and A = 2|𝓔|/|V|. Let r_v (v ∈ V) be positive integers which, listed in increasing order,
grow by a factor ≥ 10 at each step. Put Λ_2 = {r_v : v ∈ V}, Λ_1 = {r_u + r_v : uv ∈ 𝓔}, Λ = Λ_1 ∪ Λ_2. Then Λ_1 ∩ Λ_2 = ∅, R(Λ_1) ≤ 1, R(Λ_2) ≤ 1, and:
(a) if Λ = ⊔_αC_α with R(C_α) ≤ R′ for all α, and every r ≠ 0 has at most K representations r = λ−λ′ with λ ∈ C_α, λ′ ∈ C_β, α ≠ β, then A ≤ R′ + 2K;
(b) for every map φ: Λ_2 → Λ_1 there is r ≠ 0 with at least A−1 pairs (λ,λ′) ∈ Λ_1×Λ_2, λ−λ′ = r, φ(λ′) ≠ λ; for every map φ: Λ_1 → Λ_2 there is
r ≠ 0 with at least A/2 pairs (λ,λ′) ∈ Λ_1×Λ_2, λ−λ′ = r, φ(λ) ≠ λ′;
(c) if Λ ⊂ ⋃_{j≤J}(G+s_j), then all but at most J² vertices of Γ have degree ≤ J²R(G).

## S2
For all d, D ∈ ℕ there are C, c > 0, depending only on d and D, such that for every n and every function f(z) = Σ_{k∈𝒦}c_kz^k on 𝕋ⁿ, where 𝒦 ⊂ ℤⁿ is
finite, |k_j| ≤ D for all j and every k ∈ 𝒦 has at most d nonzero coordinates, and Σ|c_k|² = 1:
P(|f| ≤ ε) ≤ Cε^c for all 0 < ε ≤ 1 (P is the Haar probability measure of 𝕋ⁿ).

## S3
For all d, D ∈ ℕ and m ∈ (0,1] there are Q ∈ ℕ and F < ∞, depending only on d, D, m, such that C(E,Λ) ≤ F whenever N_{j+1} ≥ QN_j for all j,
s ∈ ℤ, Λ ⊂ s + Σ_{d,D}(N) and μ(E) ≥ m. (No hypothesis on R(Λ).)

## S4
Let N_{j+1} ≥ (2D+2)N_j for all j and log(N_{j+1}/N_j)/j^d → ∞. Then for every m ∈ (0,1] there is F(m) < ∞, depending on N, d, D and m only, such that
C(E,Λ) ≤ F(m) for all s ∈ ℤ, all Λ ⊂ s + Σ_{d,D}(N) and all E with μ(E) ≥ m.

## S5
There are Λ_1, Λ_2 ⊂ ℕ with R(Λ_1) = R(Λ_2) = 1 and Λ_2 lacunary such that:
(i) for all R′, K, J: Λ_1 ∪ Λ_2 has no partition with the properties in S1(a); for every map φ: Λ_2 → Λ_1 and for every map φ: Λ_1 → Λ_2 the number of pairs in
S1(b) exceeds K for some r; Λ_1 ∪ Λ_2 is not contained in J translates of a set G with R(G) ≤ R′;
(ii) sup{C(E,Λ_1 ∪ Λ_2) : μ(E) ≥ m} < ∞ for every m > 0.

## S6
Let n, d ∈ ℕ and p ∈ (0,1]. There is c_0 > 0, depending only on n, d, p, such that ∫_E|f|²dP ≥ c_0‖f‖² for every r, every a ∈ {0,…,n−1}^r, every f on 𝕋^r whose
frequencies lie in {0,…,n−1}^r and differ from a in at most d coordinates, and every measurable E ⊂ 𝕋^r with P(E) ≥ p.

## S7
Let N_{j+1} ≥ (2D+2)N_j and log(N_{j+1}/N_j) ≥ κ_0j^{d+κ} for all j ≥ 1, with κ_0, κ > 0. There are C, c > 0, depending only on d, D, κ_0, κ, such that for
all s ∈ ℤ and all f with spec f ⊂ s + Σ_{d,D}(N) and ‖f‖ = 1:
(i) μ{|f| ≤ e^{−t}} ≤ C exp(−c t^{κ/(d+κ)}) for all t ≥ 0;
(ii) C(E,Λ) ≤ (2/μ(E))exp(C log^{(d+κ)/κ}(C/μ(E))) for every Λ ⊂ s + Σ_{d,D}(N) and every E with μ(E) > 0 (with a possibly larger C);
(iii) sup_f∫log^p(1+1/|f|)dμ < ∞ for every p > 0, the supremum over the functions f above.
S5 holds with the following addition to (ii): for every κ > 0 there is C_κ with C(E,Λ_1 ∪ Λ_2) ≤ (2/μ(E))exp(C_κlog^{1+2/κ}(C_κ/μ(E))) for all E
with μ(E) > 0.
