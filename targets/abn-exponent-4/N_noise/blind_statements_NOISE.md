Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction (line D, short pieces in any number)

## Definitions

e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. A finite union is a finite union of disjoint bounded closed intervals of positive length (its components). The hull of a set is the smallest interval that contains it. S, Σ denote finite unions, |·| is Lebesgue measure.

For x ∈ S we write A_x(S,Σ) ≤ B if for every ε > 0 there is C with |F(x)|² ≤ C e^{2πt(B+ε)} ∫_{ℝ∖S}|F|² for all t ≥ 1 and all F ∈ PW_{tΣ}; uniformly on a set of points x, if C does not depend on x. For η ∈ Σ, A_η(Σ,S) is the same with exchanged roles of the two sets; equivalently: |f^(tη)|² ≤ C e^{2πt(B+ε)} ∫_{ℝ∖tΣ}|f^|² for all f ∈ L²(S), t ≥ 1.
A(S,Σ) = limsup_{t→∞} (2πt)^{−1} log(1/δ(S,tΣ)), δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}. For a finite union K: A*(K) = sup{A(S,K) : |S| = 1}, A*_+(K) = lim_{h→0+} A*(K+[−h,h]).

For a finite union G let u_G be the function that is harmonic and positive in ℂ∖(ℝ∖G), 0 on ℝ∖G, and equal to |Im z|+O(1) at ∞ (Martin function).

β is a universal bound for a union K of components of Σ if A_η(Σ,S) ≤ β|S| uniformly for η ∈ K, for every finite union S. (κ,β) is an admissible pair of Σ if A_x(S,Σ) ≤ κu_S(x)+β|S| uniformly for x ∈ S, for every finite union S.

Known facts that may be used: Nazarov's inequality δ(S,tΣ) ≥ c e^{−Ct} with constants depending on S, Σ; u_G ≤ |G|/2; standard potential theory. For Statement 2 also the exact transplantation theorem: if J is an interval, |J| = |S|, κ : ℝ → [0,∞] is nonincreasing on (−∞,0) and nondecreasing on (0,∞), and |g^(0)|² ≤ C ∫|g^|²κ for all g ∈ L²(J), then |f^(0)|² ≤ C ∫|f^|²κ for all f ∈ L²(S). The Cauchy process on ℝ, started at ξ in an interval B, leaves B at a random point X_τ (exit distribution = harmonic measure of ℂ∖(ℝ∖B) at ξ).

## Setting

Σ = K_1∪…∪K_P, P ≥ 2, the K_i are unions of components of Σ with disjoint hulls; h_1 = |hull K_1|, σ_i = |hull K_i| for i ≥ 2, M = max_{i≥2} σ_i ≤ h_1; D_{ij} is the distance of the hulls of K_i and K_j, X = min_{j≥2} D_{1j}, V = ((X+h_1)/(X+M))^{1/2}.

## Statement 1

Let 0 < τ ≤ M and ρ = max{ τ/X, max_{i≠j, i,j≥2} min{σ_i,σ_j,τ}/D_{ij} }. Then ν = (1/2)V(τ+ρM) is a universal bound for the union of all K_i, i ≥ 2, with σ_i ≤ τ.

## Statement 2

Let B = (β_1,β_2) be the hull of K_1, ξ ∈ K_1, and let ω_R(y), ω_L(y) be the probabilities that the Cauchy process started at ξ leaves B at a point of (β_2,β_2+y), respectively of (β_1−y,β_1). For i ≥ 2 let r_i be the distance of B from the farther end point of the hull of K_i. For 0 ≤ s < M let r_R(s) (r_L(s)) be the largest r_i of the K_i on the right (left) of B with σ_i > s (0 if there is none), h(m) = ∫_0^m [ω_R(r_R(s))+ω_L(r_L(s))]ds, and ρ_h = max{ h(M)/X, max_{i≠j, i,j≥2} h(min{σ_i,σ_j})/D_{ij} }. Then for every finite union S
 A_ξ(Σ,S) ≤ |S|·[ u_B(ξ) + (1/2)V(h(M)+ρ_h M) ].
