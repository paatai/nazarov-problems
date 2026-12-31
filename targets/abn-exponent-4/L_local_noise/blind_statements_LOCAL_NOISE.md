Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction (line E, noise bound that does not depend on the number of clusters)

## Definitions

e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. A finite union is a finite union of disjoint bounded closed intervals of positive length (its components). The hull of a set is the smallest interval that contains it. S, Σ denote finite unions, |·| is Lebesgue measure.

For x ∈ S we write A_x(S,Σ) ≤ B if for every ε > 0 there is C with |F(x)|² ≤ C e^{2πt(B+ε)} ∫_{ℝ∖S}|F|² for all t ≥ 1 and all F ∈ PW_{tΣ}; uniformly on a set of points x, if C does not depend on x. For η ∈ Σ, A_η(Σ,S) is the same with exchanged roles of the two sets; equivalently: |f^(tη)|² ≤ C e^{2πt(B+ε)} ∫_{ℝ∖tΣ}|f^|² for all f ∈ L²(S), t ≥ 1.

For a finite union G let u_G be the function that is harmonic and positive in ℂ∖(ℝ∖G), 0 on ℝ∖G, and equal to |Im z|+O(1) at ∞ (Martin function).

β is a universal bound for a union K of components of Σ if A_η(Σ,S) ≤ β|S| uniformly for η ∈ K, for every finite union S. (κ,β) is an admissible pair of Σ if A_x(S,Σ) ≤ κu_S(x)+β|S| uniformly for x ∈ S, for every finite union S.

Known facts that may be used: Nazarov's inequality ∫_{ℝ∖S}|F|² ≥ c e^{−Ct}∫|F|² for F ∈ PW_{tΣ}, with constants depending on S, Σ; u_G ≤ |G|/2; standard potential theory; the statements 1 and 2 of one_set_D/blind_statements_BOUND.md.

## Setting

Σ = K_1∪…∪K_P, P ≥ 2, the K_i are unions of components of Σ with disjoint hulls; dist(K_i,K_j) is the distance of the hulls; σ_i is the length of the hull of K_i; the numbering is such that h := σ_1 ≥ M := σ_2 ≥ σ_3 ≥ … ≥ σ_P. For j ≥ 2 let d_j = min_{i<j} dist(K_i,K_j).

## Statement 1

Let r = max_{j≥2} σ_j/d_j and β = (1/2)(M(1+r)(M+rh))^{1/2}. Then β is a universal bound for K_2∪…∪K_P, and (h−M,β) is an admissible pair of Σ.

## Statement 2

Let g > 0, c ≥ 0, 2 ≤ q ≤ P, cg ≤ M; d_j ≥ g for 2 ≤ j ≤ q, and σ_j ≤ c·min{d_j,g} for q < j ≤ P. Then the conclusion of Statement 1 holds with β = (1/2)((g+M)(g+h))^{1/2}·[log(1+M/g)+c−log(1+c)].
