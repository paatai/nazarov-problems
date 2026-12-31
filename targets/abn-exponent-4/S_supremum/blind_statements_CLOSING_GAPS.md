Curated by Paata Ivanisvili

# N131, blind statements: closing gaps; reflection with filling

Definitions: T finite union of bounded closed intervals; u_T continuous on ℂ, harmonic in ℂ∖(ℝ∖int T), 0 on ℝ∖int T, positive on int T, u_T(z) = |Im z|+O(1); m(T) = max u_T. A_x(T,T′) ≤ B: for every ε there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖T}|F|² for t ≥ 1 and all F ∈ L²(ℝ) with F^ = 0 off tT′ (f^(ξ) = ∫f(x)e^{−2πixξ}dx); A(T,T′) ≤ B: this holds uniformly for x ∈ T. |T| = |T′| = 1 in Lemma E. T is good if A(T,T′) ≤ ½ for every finite union T′ of measure 1. β_i is a universal bound for the component K_i of T if A_y(T,T′) ≤ β_i for y ∈ K_i and all T′. E_xφ(X_τ), exit from [a,b]: the bounded harmonic function in ℂ∖(ℝ∖(a,b)) with boundary values φ, at x.

**Lemma G.** Let T = I_1∪…∪I_m (in this order), and let T″ arise from T by translations of the I_i that keep the order and do not increase any gap (gaps may become 0). φ : T → T″ the corresponding map. Then u_T(x) ≤ u_{T″}(φ(x)) for x ∈ T; so m(T) ≤ m(T″).

**Lemma E.** For a finite union S with a component [a,b], l = b−a, let e_R, e_L be the reaches of S beyond b and below a, and g_R, g_L the distances from [a,b] to the neighbouring components. (W1) e_R+½e_L ≤ ½l, e_L+½e_R ≤ ½l; (W2) 3e_R ≤ l+2g_R if e_R > 0, 3e_L ≤ l+2g_L if e_L > 0.
(a) If S′ ⊃ T is a finite union with (W1), (W2) for one of its components, then A(T,T′) ≤ m(S′) for every T′.
(b) Let T = T_0∪K, K a union of components K_i, S′ ⊃ T_0 a finite union that does not meet K and satisfies (W1), (W2) for its component [a,b], e_* = max{e_R,e_L} for S′. Let L ≥ 0 be a nonincreasing step function on [0,∞) with bounded support, constant on [0,e_*], L(s) ≥ β_i for all s ≤ max_{K_i}dist(·,[a,b]), β_i ≤ ½. If max_{x∈[a,b]}[u_{S′}(x)+E_xL(dist(X_τ,[a,b]))] ≤ ½ (exit from [a,b]), then T is good.
