Curated by Paata Ivanisvili

# N131, line D: statements for a blind reader (exceptional set with at most #S components; contents by mass)

**Definitions.** PW_G, δ(S,Σ), A(S,Σ), "A_η(Σ,S) ≤ B uniformly", u_S, X_S, P[φ], clusters, 𝓕(t;S,Σ), F_i as in blind_statements_BOUND.md; μ_δ(c), d(S) as in blind_statements_DEFECT.md. #S = number of components. Σ = K_1∪…∪K_P, P ≥ 2, clusters with disjoint hulls; h_1 = length of the hull of K_1 ≥ M = max_{i≥2}(length of the hull of K_i) > 0; g = smallest distance of two of the clusters, X ≥ g = smallest distance of K_1 from the others; Δ = h_1−M, V = ((X+h_1)/(X+M))^{1/2}, δ = d(S),
 E_δ(y) = min{∫_0^{g+M}min{y, μ_δ(1+2(a+X−g)/Δ)}da, V(g+M)}, ζ = the largest y with gy ≤ E_δ(y) (so ζ ≤ V(g+M)/g).

**Facts that may be used** (proved in BOUND_FINAL_D.md, DEFECT_FINAL_D.md). K_ϱ∗φ(x) = mean value of P[φ] over {|z−x| < ϱ}, λ = 4ϱ/3. For small r > 0 and F ∈ 𝓕(t;S,Σ) let b_i = (log|F_i|−εt)^+, w = max_{i≥2}b_i, α = max_ib_i; w̄ = w off S_{2r}, w̄ = E_xw(X_τ)+πMtu_{S_{2r}} on S_{2r} (S_a = S+(−a,a)). Then w̄ is continuous, vanishes for large |x|, w ≤ w̄, and for small ϱ (independent of F and t): (1) K_ϱ∗w̄−w̄ ≥ −Mλt on ℝ; (2) if x ∉ S_{3r}, α(x) > 0: K_ϱ∗w̄(x)−w̄(x) ≥ −λt·max{(1+κ)½Δ(X_{S_{2r}}(x)−1)−X, −g}−C, κ → 0 for ϱ → 0. (3) |S|+|{x ∉ S : X_S(x) ≥ c}| ≤ μ_δ(c)|S| for c > 1. (4) s|S|+∫_{ℝ∖S}min{s,½Δ(X_S−1)}dx ≤ (s(s+Δ))^{1/2}|S|. (5) The transfer lemma (Lemma 5 of BOUND): uniform bounds log|F_i| ≤ πt(β+o(1)) on ℝ for F ∈ 𝓕(t;S,Σ), stable under small thickenings of S and Σ, give A_η(Σ,S) ≤ β uniformly on K_i.

**Theorem 1.** For every η > 0 there is an open set Z ⊃ S with: (a) Z is a finite union of bounded open intervals, each of which contains a component of S; (b) |Z| ≤ (ζ+η)|S|; (c) for every ε > 0 there are C, t_0 with |F_i| ≤ Ce^{εt} on ℝ∖Z for all i, t ≥ t_0, F ∈ 𝓕(t;S,Σ).

**Corollary 2.** Let i be fixed and A(K,Z) ≤ ½|K||Z| for all finite unions K, Z with #K ≤ #K_i, #Z ≤ #S. Then A_η(Σ,S) ≤ ½|K_i|ζ|S| uniformly for η ∈ K_i.

**Corollary 3.** Let A(S,T) ≤ ½|S||T| for all pairs with #S+#T < N, and let #S+#T = N. For every grouping of S into P ≥ 2 clusters K_i with disjoint hulls: A_y(S,T) ≤ ½|K_i|((1+h_1/g)(1+h_2/g))^{1/2}|T| uniformly for y ∈ K_i (h_1 ≥ h_2 the two largest hulls); the factor may be replaced by ζ with δ = d(T).
Curated by Paata Ivanisvili

# N131, line D: statements for a blind reader (gaps of a minimal pair)

**Definitions.** Finite unions S, T of disjoint bounded closed intervals; # = number of components; hull = smallest interval that contains the set; A(S,T), "A_x(S,T) ≤ B uniformly", u_T (Martin function) as in blind_statements_BOUND.md; A(S,T) = A(T,S), and A(S,T) ≤ B follows from uniform bounds A_x(S,T) ≤ B on S that are stable under S → S+[−h,h], h → 0. A *minimal pair* is a pair with A(S,T) > ½|S||T| such that A(S′,T′) ≤ ½|S′||T′| for all pairs with #S′+#T′ < #S+#T.

**Facts that may be used.**
(1) (MASS_CONTENTS, Corollary 3) For a minimal pair, S = S_−∪S_+ with disjoint hulls of lengths h_1 ≥ h_2 at distance g: A_y(S,T) ≤ ½|S_±|((1+h_1/g)(1+h_2/g))^{1/2}|T| uniformly on S_±.
(2) (removal of a part of T) P = {ξ ∈ T : u_T(ξ) ≥ v}: A_x(S,T) ≤ |hull S|v+max{0,A_x(S,P)}. P meets every component of T in at most one interval.
(3) (MULTIPLIER, Theorem 1 with part (b) of its proof) Let L ⊂ [m−c,m+c], [m−c,m+c]∩R = ∅, S = R∪L, A_y(S,P) ≤ β on L, b > c, J = ∫_c^b((b²−s²)/(s²−c²))^{1/2}ds, γ = β/J, ψ(x) = γ∫_{|x−m|}^b((b²−s²)/(s²−c²))^{1/2}ds (0 for |x−m| ≥ b). Then A_x(S,P) ≤ A_x(R,P+[−ε,ε])+ψ(x) for x ∈ R, ε > γ/2.
(4) (SHARP_THICKENING) |P+[−γ/2,γ/2]| ≤ |T|v/(v−γ/4) for v > γ/4.
(5) J ≥ b(log(4b/c)−1.001) for c ≤ b/100.

**Theorem 1.** Let (S,T) be a minimal pair, (a,b) a gap of S, g = b−a, S = S_−∪S_+ the parts of S on both sides, h_1 the larger one of the two hull lengths, L the part with the smaller measure, ϑ = |L|/|hull L|. Then g < h_1·(4+½log^+(1/(100ϑ))). The same holds for T.
Curated by Paata Ivanisvili

# N131, line D: statements for a blind reader (structure of minimal pairs, reduction to one inequality for one set)

**Definitions.** As in blind_statements_MASS_CONTENTS.md and blind_statements_GEOMETRIC_REDUCTION.md. A *minimal pair* (S,T): A(S,T) > ½|S||T|, and A(S′,T′) ≤ ½|S′||T′| whenever #S′+#T′ < #S+#T.

**Facts that may be used.** (1) MASS_CONTENTS, Theorem 1 (exceptional set Z with at most #T components, |Z| ≤ (ζ+η)|T|) and Corollary 3 (contents of clusters ≤ ½|K_i|ζ|T|). (2) Removal: if A_y(S,T) ≤ b on a union W of components of S and A(S∖W,T) ≤ B, then A(S,T) ≤ b+B. (3) Theorem 1δ of DEFECT; J⁺⁺ or J\*; formula (1.1) of CLUSTER_GAPS. (4) The proof of Theorem 1 of GEOMETRIC_REDUCTION.

**Lemma 1 (nested contents).** S grouped into clusters K_1,…,K_P (P ≥ 2), ζ the number of MASS_CONTENTS for this grouping, C a union of components of K_i. If A_y(K_i,Z) ≤ c|Z| uniformly on C for all Z with #Z ≤ #T, then A_y(S,T) ≤ cζ|T| uniformly on C.

**Proposition 1′ (tail sums).** (S,T) a minimal pair, S grouped into clusters with mutual distances ≥ g, two largest hulls h_1 ≥ h_2, ζ = ((1+h_1/g)(1+h_2/g))^{1/2}, masses m_1 ≥ … ≥ m_P. Then Σ_{i≥j}m_i < ζm_j for all j; hence Σ_{i≥j}m_i ≤ |S|(1−1/ζ)^{j−1}.
