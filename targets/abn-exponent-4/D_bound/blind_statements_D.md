Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction (line D, bound for the short clusters)

## Definitions

e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. A finite union is a finite union of disjoint bounded closed intervals of positive length (its components). The hull of a set is the smallest interval that contains it. S, Σ denote finite unions, |·| is Lebesgue measure.

For x ∈ S we write A_x(S,Σ) ≤ B if for every ε > 0 there is C with |F(x)|² ≤ C e^{2πt(B+ε)} ∫_{ℝ∖S}|F|² for all t ≥ 1 and all F ∈ PW_{tΣ}; uniformly on a set of points x, if C does not depend on x. For η ∈ Σ, A_η(Σ,S) is the same with exchanged roles of the two sets; equivalently: |f^(tη)|² ≤ C e^{2πt(B+ε)} ∫_{ℝ∖tΣ}|f^|² for all f ∈ L²(S), t ≥ 1.
A(S,Σ) = limsup_{t→∞} (2πt)^{−1} log(1/δ(S,tΣ)), δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}. For a finite union K: A*(K) = sup{A(S,K) : |S| = 1}, A*_+(K) = lim_{h→0+} A*(K+[−h,h]).

For a finite union G let u_G be the function that is harmonic and positive in ℂ∖(ℝ∖G), 0 on ℝ∖G, and equal to |Im z|+O(1) at ∞ (Martin function).

β is a universal bound for a union K of components of Σ if A_η(Σ,S) ≤ β|S| uniformly for η ∈ K, for every finite union S. (κ,β) is an admissible pair of Σ if A_x(S,Σ) ≤ κu_S(x)+β|S| uniformly for x ∈ S, for every finite union S.

Known facts that may be used: Nazarov's inequality δ(S,tΣ) ≥ c e^{−Ct} with constants depending on S, Σ; u_G ≤ |G|/2; standard potential theory; and (only for part (d)): for a finite union K and ε > 0 there is C(K,ε) with ‖G‖² ≤ C(K,ε) exp((2πA*_+(K)+ε)|Z|t) ∫_{ℝ∖Z}|G|² for all G ∈ PW_{tK}, all measurable Z of finite measure, t > 0.

## Setting

Σ = K_1∪…∪K_P, P ≥ 2, the K_i are unions of components of Σ with disjoint hulls; h_1 = |hull K_1|, σ_i = |hull K_i| for i ≥ 2, M = max_{i≥2} σ_i ≤ h_1. Distances of clusters are distances of their hulls. For 0 ≤ τ < M: A(τ) = {i ≥ 2 : σ_i > τ}, X(τ) = the smallest distance of K_1 from the K_i, i ∈ A(τ), g(τ) = min{X(τ), the smallest distance of two of the K_i, i ∈ A(τ)}, V(τ) = ((X(τ)+h_1)/(X(τ)+M))^{1/2}.

## Statement 1

For every finite union S and every τ_* ∈ [0,M]:
(a) for i ≥ 2: A_η(Σ,S) ≤ |S|·(1/2)∫_0^{σ_i} V(τ)(g(τ)+M)/(g(τ)+τ) dτ uniformly for η ∈ K_i;
(b) A_η(Σ,S) ≤ β(τ_*)|S| uniformly for η ∈ K_2∪…∪K_P, where β(τ_*) = (1/2)∫_0^{τ_*} V(τ)(g(τ)+M)/(g(τ)+τ) dτ + V(τ_*)·((g(τ_*)+M)/π)·log cot( π(g(τ_*)+τ_*)/(4(g(τ_*)+M)) ), the second term being 0 for τ_* = M;
(c) A_x(S,Σ) ≤ (h_1−M)u_S(x)+β(τ_*)|S| uniformly for x ∈ S;
(d) A_η(Σ,S) ≤ A*_+(K_i)·V(0)(g(0)+M)/g(0)·|S| uniformly for η ∈ K_i, i = 1,…,P.

## Statement 2 (special case)

If the clusters have mutual distances ≥ g > 0 and hulls of lengths h_1 ≥ h_2 ≥ …, then with E = ((g+h_1)(g+h_2))^{1/2} and B = (E/π) log cot(πg/(4(g+h_2))): B is a universal bound for K_2∪…∪K_P, and A(S,Σ) ≤ (B+(h_1−h_2)/2)|S| for every finite union S.

## Statement 3

Let Σ_b be a union of components of Σ, Σ_b ≠ Σ, and b a universal bound for Σ_b as part of Σ. If β is a universal bound for a union K of components of Σ∖Σ_b (as part of Σ∖Σ_b), then b+β is a universal bound for K as part of Σ. If (κ,β) is an admissible pair of Σ∖Σ_b, then (κ,b+β) is an admissible pair of Σ.
