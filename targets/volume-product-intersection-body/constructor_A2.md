Curated by Paata Ivanisvili

# N112 and N113, second file: the volume product inequality |IK||(IK)°| ≥ |K||K°| holds near ellipsoids, with the sharp contraction factor

**Target:** volume-product-intersection-body (N112 = fifth, N113 = eighth Busemann–Petty problem). **Constructor pass A, second file.** 22 December 2026, 10:40 PT. The main result of this pass, a complete answer to Problem 8 in ℝ³, is in `constructor_A.md`; the present file is independent of it.

**STATUS: PARTIAL (complete proof of a local theorem; the global conjecture stays open).** Conjecture S of our papers says |IK||(IK)°| ≥ |K||K°| for every origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3, with equality only for ellipsoids; it would settle Problems 5 and 8. Proved here: Conjecture S is true in a Banach–Mazur neighbourhood of the ellipsoids, in the stronger form that the operator I multiplies the Santaló deficit by at most c, for every c > (3/(n+1))², and this number is best possible. No smoothness of K is assumed. One inequality then gives the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin for *both* problems, together with a stability estimate for both, and it shows that Conjecture S is equivalent to a uniform contraction of the Santaló deficit. **Not claimed:** Conjecture S for all bodies, or any global statement on Problem 5. The size of the neighbourhood is not computed.

## Claims

Notation. n ≥ 3; B is the Euclidean unit ball of ℝⁿ, κ_m the volume of the unit ball of ℝ^m, |·| volume, S = S^{n−1}. A *body* is an origin-symmetric convex body K ⊂ ℝⁿ; h_K is its support function, ρ_K its radial function, K° its polar body, A_K(u) = |K∩u^⊥| (u ∈ S) its section function, S_K its surface area measure on S. The intersection body IK is the star body with ρ_{IK}(u) = A_K(u) on S; it is a body (Busemann). d_BM(K,B) is the infimum of the t ≥ 1 for which there is an ellipsoid 𝓔 centred at 0 with 𝓔 ⊂ K ⊂ t𝓔. The *Santaló deficit* of K is

𝒟(K) = log( κ_n² / (|K||K°|) ).

It is GL(n)-invariant, 𝒟(K) ≥ 0, and 𝒟(K) = 0 if and only if K is an ellipsoid (Blaschke–Santaló inequality with its equality case).

> **Theorem 1.** Let n ≥ 3 and c > (3/(n+1))². There is δ = δ(n,c) > 0 such that every origin-symmetric convex body K ⊂ ℝⁿ with d_BM(K,B) ≤ 1+δ satisfies
>
> 𝒟(IK) ≤ c·𝒟(K).
>
> In particular (take c < 1) |IK||(IK)°| ≥ |K||K°| for these K, with equality only for ellipsoids. The number (3/(n+1))² is best possible: for every c < (3/(n+1))² and every δ > 0 there is a body K with d_BM(K,B) ≤ 1+δ and 𝒟(IK) > c·𝒟(K).
>
> **Corollary 2 (both problems, with stability).** Let c ∈ ((3/(n+1))²,1), let δ = δ(n,c) be as in Theorem 1, let d_BM(K,B) ≤ 1+δ, and let 0 < C₁ ≤ C₂. Suppose that
> (i) C₁ ≤ h_K(u)A_K(u) ≤ C₂ for all u ∈ S, or
> (ii) S_K has a density f_K with respect to the Lebesgue measure of S and C₁A_K^{n+1} ≤ f_K ≤ C₂A_K^{n+1} almost everywhere.
> Then 𝒟(K) ≤ (n/(1−c))·log(C₂/C₁). In particular (C₁ = C₂) every solution of Problem 5 or of Problem 8 with d_BM(K,B) ≤ 1+δ is an ellipsoid.
>
> **Corollary 3 (iteration).** For every c > (3/(n+1))² there is δ' > 0 such that d_BM(K,B) ≤ 1+δ' implies 𝒟(I^mK) ≤ c^m𝒟(K) for all m ≥ 1.
>
> **Corollary 4 (Conjecture S is a uniform contraction).** For fixed n ≥ 3 the following are equivalent: (a) |IK||(IK)°| ≥ |K||K°| for all origin-symmetric convex K ⊂ ℝⁿ, with equality only for ellipsoids; (b) there is c_n < 1 with 𝒟(IK) ≤ c_n𝒟(K) for all origin-symmetric convex K ⊂ ℝⁿ.

For n = 2 the body IK is 2K turned by a right angle and 𝒟(IK) = 𝒟(K) for every K; this agrees with 3/(n+1) = 1.

## Claim ledger

| item | status |
|---|---|
| Theorem 1, inequality and equality case | [proved], Section 1–6 |
| Theorem 1, sharpness of (3/(n+1))² | [proved], Section 7 |
| Corollaries 2, 3, 4 | [proved], Section 8; the chain for Problem 8 is item (ii) of the sheet N113, its stable form is new here |
| Conjecture S for all bodies; Problem 5; Problem 8 for n ≥ 4 | open (Problem 8 for n = 3 is proved in `constructor_A.md`, without Conjecture S) |
| Section 9 (what fails globally, near-solutions, searches) | [numerical], floating point, not used in the proofs |

---

## 1. Conventions and elementary facts

σ is the rotation-invariant probability measure on S; Ef = ∫f dσ, Var f = E(f−Ef)², ‖f‖² = Ef². ∇ is the gradient on S (tangent vectors of S are vectors of ℝⁿ). R f(u) is the mean of f over S∩u^⊥. H_k is the space of spherical harmonics of degree k, f_k the projection of f to H_k, E_k = k(k+n−2); for f ∈ H¹(S), ‖∇f‖² = ΣE_k‖f_k‖². For a body K put

φ_K = log ρ_K, ψ_K = log h_K on S, e(K) = E(ψ_K − φ_K).

Always ψ_K ≥ φ_K, so e(K) ≥ 0. By polar coordinates |K| = κ_nEρ_K^n and |K°| = κ_nEh_K^{−n}, so

𝒟(K) = −log E e^{nφ_K} − log E e^{−nψ_K}. (1.1)

Put K* = κ_{n−1}^{−1}IK. Then φ_{K*} = log R[e^{(n−1)φ_K}], and 𝒟(K*) = 𝒟(IK), because 𝒟 is invariant under dilations. For T ∈ GL(n), I(TK) = |det T|·T^{−T}(IK); so 𝒟(I(TK)) = 𝒟(IK). A body K is called **ε-round** if |φ_K| ≤ ε, that is e^{−ε}B ⊂ K ⊂ e^εB. Then also |ψ_K| ≤ ε, and K* is (n−1)ε-round. *We always assume 0 < ε ≤ 1/10 for the roundness of the bodies to which Lemmas 1–3 are applied.*

**Lemma 1.** Let K be ε-round.
(a) If X ∈ ∂K has an outer unit normal u and α is the angle between X and u, then α < π/2 and tan²α ≤ 5ε; so α ≤ (5ε)^{1/2}.
(b) φ = φ_K is Lipschitz. If φ is differentiable at w, X = ρ_K(w)w, and u is an outer unit normal at X, then |∇φ(w)| = tan α. So |∇φ|² ≤ 5ε almost everywhere, and φ has the Lipschitz constant (5ε)^{1/2} ≤ 0.71 for the distance on S.
(c) Let γ be a unit speed great circle arc of length < π and η = φ∘γ. For almost all s₁ < s₂: η'(s₂) − η'(s₁) ≤ (1+5ε)(s₂−s₁).
(d) If Y₁,Y₂ ∈ ∂K and x_i = Y_i/|Y_i|, then e^{−ε}|x₁−x₂| ≤ |Y₁−Y₂| ≤ 3|x₁−x₂|.

*Proof.* (a) cos α = ⟨X,u⟩/|X| = h_K(u)/|X| ≥ e^{−2ε}, so tan²α ≤ e^{4ε}−1 ≤ 5ε for 0 ≤ ε ≤ 1/10 (the function e^{4ε}−1 is convex, is 0 at 0 and is 0.4918… < 0.5 at 1/10). (b) φ = −log‖·‖_K is Lipschitz. For w' near w, ρ_K(w') ≤ h_K(u)/⟨w',u⟩ with equality at w' = w. So φ(w') + log⟨w',u⟩ has a local maximum at w, and ∇φ(w) = −(u − ⟨u,w⟩w)/⟨u,w⟩ has the length tan α. (c) y = e^{−η} is the restriction to a unit circle of the convex, positively homogeneous function ‖·‖_K (restricted to a plane); hence y''+y ≥ 0 in the sense of distributions, y' has bounded variation, and η'' = −y''/y + (y'/y)² ≤ 1 + (η')² as measures; by (b) (η')² ≤ 5ε. (d) The radial projection to the ball e^{−ε}B is a contraction and maps Y_i to e^{−ε}x_i; this is the left inequality. By (b), |Y₁−Y₂| ≤ |ρ_K(x₁)−ρ_K(x₂)| + e^ε|x₁−x₂| ≤ e^ε(0.71·π/2 + 1)|x₁−x₂| ≤ 3|x₁−x₂|. ∎

If F: S₀ → S is a Borel map on a set S₀ ⊂ S of full measure and |F(u₁)−F(u₂)| ≥ q|u₁−u₂|, then F is injective, F^{−1} is Lipschitz with the constant 1/q, and

∫_{S₀}G(F(u))dσ(u) ≤ q^{−(n−1)}∫_S G dσ for every Borel function G ≥ 0. (1.2)

## 2. A lower bound for e(K)

**Lemma 2.** If K is ε-round, ε ≤ 1/10, then e(K) ≥ 7^{−n}‖∇φ_K‖².

*Proof.* Let S₀ be the set of w ∈ S at which φ = φ_K is differentiable; it has full measure. For w ∈ S₀ let X = ρ_K(w)w, let u = u(w) be the outer unit normal at X (it is unique and continuous on S₀), α the angle between X and u, and

Y = ½(X+u), Θ(w) = Y/|Y|.

*The value at x = Θ(w).* We have h_K(x) ≥ ⟨X,x⟩ and ρ_K(x) ≤ h_K(u)/⟨x,u⟩ = ⟨X,u⟩/⟨x,u⟩. With q = ⟨X,u⟩ this gives

h_K(x)/ρ_K(x) ≥ ⟨X,Y⟩⟨Y,u⟩/(q|Y|²) = (|X|²+q)(q+1)/(q(|X|²+2q+1)) = 1 + (|X|²−q²)/(4q|Y|²) = 1 + q tan²α/(4|Y|²).

As q ≥ e^{−ε} ≥ 0.9 and |Y| ≤ ½(1+e^ε) ≤ 1.06, the last term is at least tan²α/6. Since tan²α ≤ ½, log(1+tan²α/6) ≥ tan²α/7. By Lemma 1(b), ψ_K(Θ(w)) − φ_K(Θ(w)) ≥ |∇φ(w)|²/7.

*Θ is expanding up to a constant.* Let w₁,w₂ ∈ S₀. As ⟨X₁−X₂,u₁−u₂⟩ ≥ 0, |Y₁−Y₂|² ≥ ¼|X₁−X₂|². The point Y lies on the boundary of M = ½(K+B), because ⟨Y,u⟩ = ½(h_K(u)+1) = h_M(u); and M is ε-round. So Lemma 1(d), used for M and for K, gives |Θ(w₁)−Θ(w₂)| ≥ ⅓|Y₁−Y₂| ≥ (1/6)|X₁−X₂| ≥ (1/6)e^{−ε}|w₁−w₂| ≥ (1/7)|w₁−w₂|.

By (1.2) with G = ψ_K−φ_K ≥ 0: e(K) ≥ 7^{−(n−1)}∫G(Θ(w))dσ(w) ≥ 7^{−n}‖∇φ‖². ∎

## 3. An upper bound for e(L)

Let L be an ε-round body, a = φ_L, b = ψ_L. The function h_L is differentiable at almost every u ∈ S; then X(u) = ∇h_L(u) is the only point of L with ⟨X,u⟩ = h_L(u), and X is continuous on the set of these u. For s ∈ [0,1) let

x_s(u) = ((1−s)u+sX(u))/|(1−s)u+sX(u)|.

**Lemma 3.** Let L be ε-round, ε ≤ 1/10. (a) For each s ∈ [0,1), ∫G(x_s(u))dσ(u) ≤ (3/(1−s))^{n−1}∫G dσ for all Borel G ≥ 0; and |x_s(u)−u| ≤ (5ε)^{1/2}. (b) For every θ ∈ (0,1/4) and almost every u,

b(u) − a(u) ≤ (e^{4ε}/(2(1−3θ)(1−θ)))·∫_0^{1−θ/2}|∇a(x_s(u))|²ds. (3.1)

*Proof.* (a) Let y_s(u) = (1−s)u+sX(u). By monotonicity ⟨u₁−u₂,X(u₁)−X(u₂)⟩ ≥ 0, so |y_s(u₁)−y_s(u₂)| ≥ (1−s)|u₁−u₂|. The point y_s(u) is on the boundary of the ε-round body (1−s)B+sL (it has the outer normal u), so by Lemma 1(d) |x_s(u₁)−x_s(u₂)| ≥ ((1−s)/3)|u₁−u₂|, and (1.2) applies. The point x_s(u) lies on the great circle arc from u to w = X/|X|, whose length α satisfies α ≤ (5ε)^{1/2} by Lemma 1(a).

(b) By (a) and Fubini's theorem, for almost every u the function a is differentiable at x_s(u) for almost every s ∈ [0,1). Fix such a u. If α = 0, then b(u) = log⟨X,u⟩ = log|X| = a(u) and there is nothing to prove. Let α > 0, let z_τ be the point of the arc from u to w at the angle τα from u, and let η'(τ) be the derivative of a along the arc (with unit speed) at z_τ. As log|X| = a(w),

b(u) − a(u) = log⟨X,u⟩ − a(u) = a(w) − a(u) + log cos α ≤ α∫_0^1η'(τ)dτ − α²/2.

By Lemma 1(c), η'(τ) ≤ η'(τ') + (1+5ε)α for almost all τ' < 1−θ < τ. Averaging over τ' ∈ [0,1−θ] and integrating over τ ∈ [1−θ,1] we get ∫_0^1η' ≤ Z + θ(1+5ε)α with Z = (1−θ)^{−1}∫_0^{1−θ}η'(τ)dτ. As 1+5ε ≤ 3/2,

b(u) − a(u) ≤ αZ − ½(1−3θ)α² ≤ Z²/(2(1−3θ)), Z² ≤ (1−θ)^{−1}∫_0^{1−θ}|∇a(z_τ)|²dτ.

It remains to change the variable. Let ϑ(s) be the angle between u and y_s; then z_τ = x_s for τ = ϑ(s)/α. We have ϑ'(s) = |X|sin α/|y_s|², and e^{−ε} ≤ ⟨y_s,u⟩ ≤ |y_s| ≤ e^ε. So the largest and the smallest value of ϑ' have a quotient ≤ e^{4ε}, and as ϑ(0) = 0, ϑ(1) = α, we get e^{−4ε}α ≤ ϑ' ≤ e^{4ε}α. Hence dτ ≤ e^{4ε}ds, and τ ≤ 1−θ implies θα ≤ α−ϑ(s) ≤ e^{4ε}α(1−s), that is 1−s ≥ e^{−4ε}θ ≥ θ/2. ∎

## 4. The linear operator and the expansion of the deficit

**4.1.** By the Funk–Hecke formula R acts on H_k, k even, as the multiplication by λ_k = (−1)^{k/2}·1·3···(k−1)/((n−1)(n+1)···(n+k−3)). Put M = (n−1)R and m_k = (n−1)λ_k. So m_2 = −1, m_4 = 3/(n+1), |m_{k+2}/m_k| = (k+1)/(n+k−1) < 1, and m_k → 0 as k → ∞, because Σ(n−2)/(n+k−1) = ∞. Consequently

|m_k| ≤ 3/(n+1) for all even k ≥ 4, and R, M are compact operators on the space of even functions in H¹(S); moreover ‖∇Rf‖ ≤ ‖∇f‖. (4.1)

**4.2.** For a function X with |X| ≤ s ≤ 1 on S: |log E e^X − EX − ½Var X| ≤ C s Var X with an absolute constant C. (With X̃ = X−EX, |X̃| ≤ 2s, and 1+t+½t²e^{−|t|} ≤ e^t ≤ 1+t+½t²e^{|t|}, E e^{X̃} = 1+½(1+O(s))Var X; take the logarithm.) By (1.1), for ε-round K with nε ≤ 1,

|𝒟(K) − n e(K) + (n²/2)(Var φ_K + Var ψ_K)| ≤ C_nε(Var φ_K + Var ψ_K). (4.2)

As 0 ≤ ψ_K−φ_K ≤ 2ε, E(ψ_K−φ_K)² ≤ 2εe(K), hence

|(Var ψ_K)^{1/2} − (Var φ_K)^{1/2}| ≤ (2εe(K))^{1/2}. (4.3)

## 5. The position

**Lemma 4.** Let K_j be bodies with d_BM(K_j,B) → 1. There are T_j ∈ GL(n) such that the functions φ_j = φ_{T_jK_j} tend to 0 uniformly on S, Eφ_j = 0, and (φ_j)_2 = 0.

*Proof.* Let K be a body and G_K(A) = ∫log‖Au‖_Kdσ(u), A ∈ SL(n). Let r > 0 be such that ‖x‖_K ≥ r|x| for all x, let e' be a unit vector with |A^Te'| = ‖A‖ (operator norm), and e = A^Te'/‖A‖. Then |Au| ≥ |⟨Au,e'⟩| = ‖A‖|⟨u,e⟩|, so G_K(A) ≥ log r + log‖A‖ + ∫log|⟨u,e⟩|dσ, and the last integral is a finite constant. So G_K has a minimum on SL(n), at A₀ say. Let K' = A₀^{−1}K. Then G_{K'} has its minimum at the identity. For a matrix N with trace 0, the substitution v = e^{tN}u/|e^{tN}u|, dσ(u) = |e^{−tN}v|^{−n}dσ(v), gives

G_{K'}(e^{tN}) = −∫φ_{K'}(v)|e^{−tN}v|^{−n}dσ(v) + ∫log|e^{tN}u|dσ(u).

The derivative at t = 0 is −n∫φ_{K'}(v)⟨Nv,v⟩dσ(v) + tr N/n, so ∫φ_{K'}⟨Nv,v⟩dσ = 0 for all N with trace 0, i.e. (φ_{K'})_2 = 0. This does not change if K' is multiplied by a constant, and so we can also have Eφ = 0. Let K'_j be the bodies obtained in this way from K_j. There are ellipsoids 𝓔_j = μ_jS_jB, μ_j > 0, S_j positive definite with det S_j = 1, such that 𝓔_j ⊂ K'_j ⊂ (1+δ_j)𝓔_j, δ_j → 0. From G_{K'_j}(I) ≤ G_{K'_j}(S_j) and |S_j^{−1}x| ≥ μ_j‖x‖_{K'_j} ≥ (1+δ_j)^{−1}|S_j^{−1}x|,

∫log|S_j^{−1}u|dσ(u) ≤ log(1+δ_j) → 0.

The function S ↦ ∫log|S^{−1}u|dσ is continuous on the positive definite matrices of determinant 1, tends to ∞ at infinity, is ≥ 0 by Jensen's inequality and ∫|S^{−1}u|^{−n}dσ(u) = det S = 1, and vanishes only for S = I. So S_j → I. Then φ_{K'_j} − log μ_j → 0 uniformly, and Eφ_{K'_j} = 0 gives μ_j → 1. ∎

## 6. Proof of the inequality in Theorem 1

It is enough to treat (3/(n+1))² < c < 1. Suppose that no δ exists. Then there are bodies K_j with d_BM(K_j,B) → 1 and

𝒟(IK_j) > c𝒟(K_j). (6.1)

K_j is not an ellipsoid (otherwise both sides are 0). Both sides are GL(n)-invariant, so by Lemma 4 we may assume that K_j is ε_j-round, ε_j → 0, and that φ_j = φ_{K_j} satisfies Eφ_j = 0, (φ_j)_2 = 0. Let N_j = ‖∇φ_j‖². It is positive, since φ_j is not constant, and N_j ≤ 5ε_j → 0. Put f_j = φ_j/N_j^{1/2}. Then ‖∇f_j‖ = 1 and Ef_j = 0, so (f_j) is bounded in H¹(S). We pass to a subsequence such that f_j → f weakly in H¹(S) and strongly in L²(S). f is even, f_0 = 0, f_2 = 0. For g ∈ H¹(S) let

Q(g) = ‖∇g‖² − 2n‖g‖² = Σ_k(E_k−2n)‖g_k‖².

As E_k−2n ≥ E_4−2n = 2n+8 > 0 for k ≥ 4, Q(f) ≥ 0 with equality only for f = 0, and by (4.1) Q(Mf) ≤ (3/(n+1))²Q(f). Let K_j* = κ_{n−1}^{−1}I(K_j), a_j = φ_{K_j*} = log R[e^{(n−1)φ_j}], b_j = ψ_{K_j*}. The body K_j* is ε'_j-round with ε'_j = (n−1)ε_j.

**Step 1: a_j/N_j^{1/2} → Mf in H¹(S), strongly.** Let F_j = (e^{(n−1)φ_j}−1)/N_j^{1/2}. Then |F_j−(n−1)f_j| ≤ C_nε_j|f_j| and |∇F_j−(n−1)∇f_j| ≤ C_nε_j|∇f_j|. By (4.1) RF_j − Mf_j → 0 in H¹(S), and Mf_j → Mf in H¹(S), because M is compact. Since a_j = log(1+N_j^{1/2}RF_j) and |N_j^{1/2}RF_j| ≤ C_nε_j, the claim follows.

**Step 2: limsup e(K_j*)/N_j ≤ ½‖∇Mf‖².** Fix θ ∈ (0,1/4), and let x_s^j be the maps of Lemma 3 for L = K_j*. Put G_j = ∇a_j/N_j^{1/2} and G = ∇Mf; so G_j → G in L²(S;ℝⁿ). For s ≤ 1−θ/2 Lemma 3(a) gives ‖F∘x_s^j‖ ≤ (6/θ)^{(n−1)/2}‖F‖ for F ∈ L². Given η > 0 choose a continuous map G^c: S → ℝⁿ with ‖G−G^c‖ ≤ η. Then ‖G_j∘x_s^j − G^c∘x_s^j‖ ≤ (6/θ)^{(n−1)/2}(‖G_j−G‖+η), and G^c∘x_s^j → G^c uniformly in u and s, since |x_s^j(u)−u| ≤ (5ε'_j)^{1/2}. So limsup_j sup_{s≤1−θ/2}|‖G_j∘x_s^j‖−‖G‖| ≤ ((6/θ)^{(n−1)/2}+1)η, for every η > 0; hence the limit is 0. Integrating (3.1) over u we get

limsup_j e(K_j*)/N_j ≤ ‖∇Mf‖²/(2(1−3θ)(1−θ)).

Let θ → 0.

**Step 3: limsup 𝒟(IK_j)/N_j ≤ (n/2)Q(Mf).** By Step 1 Var a_j/N_j → ‖Mf‖² (note E(Mf) = 0), and by (4.3) for K_j* and Step 2 Var b_j/N_j → ‖Mf‖². Now use (4.2) for K_j* and Step 2: limsup 𝒟(K_j*)/N_j ≤ (n/2)‖∇Mf‖² − (n²/2)·2‖Mf‖².

**Step 4: liminf 𝒟(K_j)/N_j ≥ (n/2)Q(f).** From (4.3), Var ψ_j ≤ (1+ε_j^{1/2})Var φ_j + 4ε_j^{1/2}e(K_j), so (4.2) gives

𝒟(K_j) ≥ n(1−C_nε_j^{1/2})e(K_j) − n²(1+C_nε_j^{1/2})Var φ_j. (6.2)

Here Var φ_j/N_j → ‖f‖². It remains to show liminf e(K_j)/N_j ≥ ½‖∇f‖². Let g ∈ C^∞(S), r_j = N_j^{1/2}, and T_j(w) = exp_w(r_j∇g(w)). For large j this is a diffeomorphism of S, and the image of σ under T_j has the density 1 − r_jΔg + O(r_j²), uniformly. As ψ_j(w) ≥ φ_j(w')+log⟨w,w'⟩ for all w' with ⟨w,w'⟩ > 0,

e(K_j) ≥ E(φ_j∘T_j − φ_j) + E log cos(r_j|∇g|) = −r_jE(φ_jΔg) + O(r_j²)E|φ_j| − ½r_j²‖∇g‖² + O(r_j⁴).

Divide by N_j = r_j² and use φ_j = r_jf_j: liminf e(K_j)/N_j ≥ −E(fΔg) − ½‖∇g‖² = E⟨∇f,∇g⟩ − ½‖∇g‖². As C^∞(S) is dense in H¹(S), the supremum over g is ½‖∇f‖².

**Step 5: conclusion.** If f ≠ 0, then Q(f) > 0, and Steps 3 and 4 give 𝒟(K_j) > 0 for large j and

limsup 𝒟(IK_j)/𝒟(K_j) ≤ Q(Mf)/Q(f) ≤ (3/(n+1))² < c,

which contradicts (6.1). If f = 0, then limsup 𝒟(IK_j)/N_j ≤ 0 by Step 3, while (6.2), Var φ_j/N_j → 0 and Lemma 2 give liminf 𝒟(K_j)/N_j ≥ n7^{−n} > 0; this contradicts (6.1) too. ∎

*The case of equality.* If c < 1, d_BM(K,B) ≤ 1+δ and |IK||(IK)°| ≤ |K||K°|, then 𝒟(K) ≤ 𝒟(IK) ≤ c𝒟(K), so 𝒟(K) = 0 and K is an ellipsoid.

## 7. Sharpness

Let Y ≠ 0 be a spherical harmonic of degree 4 and let K_t be the star body with φ_{K_t} = tY. For small |t| it is convex, because ‖·‖_{K_t} is C²-close to |·| on S. For φ ∈ C²(S) the function ψ of the body with radial function e^{tφ} is tφ+½t²|∇φ|²+O(t³), uniformly. (In sup_{w'}[tφ(w')+log⟨w,w'⟩] only w' = exp_w(v) with |v| = O(t) matter, and there the bracket is tφ(w)+t⟨∇φ(w),v⟩−½|v|²+O(t³).) So by (4.2) 𝒟(K_t) = (n/2)t²Q(Y)+O(t³) = (n/2)(2n+8)t²‖Y‖²+O(t³). Further φ_{K_t*} = log R[e^{(n−1)tY}] = tMY+O(t²), where the error is t² times a function that is bounded in C². The same expansion gives 𝒟(IK_t) = (n/2)t²Q(MY)+O(t³) = (3/(n+1))²(n/2)(2n+8)t²‖Y‖²+O(t³). [The O(t²) part t²χ of φ_{K_t*} enters 𝒟 only in the order t³: replacing tMY by tMY+t²χ changes Var and E|∇·|² by O(t³), and 𝒟 = n·½E|∇φ|²−n²Var φ+O(t³) for φ = O(t) in C².] So 𝒟(IK_t)/𝒟(K_t) → (3/(n+1))². ∎

## 8. Proofs of the corollaries

**Corollary 2.** It is enough to show, for every body K with (i) or (ii),

𝒟(K) − 𝒟(IK) = log( |IK||(IK)°| / (|K||K°|) ) ≤ n log(C₂/C₁); (8.1)

then (1−c)𝒟(K) ≤ 𝒟(K)−𝒟(IK) ≤ n log(C₂/C₁) by Theorem 1.

(i) says C₁K° ⊂ IK ⊂ C₂K°, since ρ_{K°} = 1/h_K. So |IK| ≤ C₂ⁿ|K°| and |(IK)°| ≤ C₁^{−n}|K|. This is (8.1).

(ii) Let L = IK, so ρ_L = A_K on S. By (ii) ∫_Sρ_L^{n+1}h_Kdu ≤ C₁^{−1}∫h_KdS_K = n|K|/C₁. By Hölder's inequality (with the exponents (n+1)/n and n+1) ∫ρ_L^n du = ∫(ρ_L^{n+1}h_K)^{n/(n+1)}h_K^{−n/(n+1)}du ≤ (∫ρ_L^{n+1}h_Kdu)^{n/(n+1)}(∫h_K^{−n}du)^{1/(n+1)}, that is n|L| ≤ (n|K|/C₁)^{n/(n+1)}(n|K°|)^{1/(n+1)}, or

C₁ⁿ|L|^{n+1} ≤ |K|ⁿ|K°|. (8.2)

By Minkowski's first inequality and h_{L°} = 1/ρ_L on S, |K|^{(n−1)/n}|L°|^{1/n} ≤ (1/n)∫h_{L°}dS_K ≤ (C₂/n)∫ρ_L^n du = C₂|L|, that is |K|^{n−1}|L°| ≤ C₂ⁿ|L|ⁿ. Multiply by (8.2): C₁ⁿ|L|^{n+1}|K|^{n−1}|L°| ≤ C₂ⁿ|L|ⁿ|K|ⁿ|K°|, that is C₁ⁿ|L||L°| ≤ C₂ⁿ|K||K°|. This is (8.1). ∎

**Corollary 3.** We may assume c < 1. Let δ = δ(n,c). The set of bodies K with B ⊂ K ⊂ √nB and d_BM(K,B) ≥ 1+δ is compact in the Hausdorff metric, and 𝒟 is continuous and positive on it; by John's theorem every body has a linear image in {B ⊂ K ⊂ √nB}. So there is η > 0 such that 𝒟(K) ≤ η implies d_BM(K,B) ≤ 1+δ. Choose δ' ≤ δ such that d_BM(K,B) ≤ 1+δ' implies 𝒟(K) ≤ η (possible since 𝒟(K) ≤ n log d_BM(K,B): if 𝓔 ⊂ K ⊂ t𝓔, then |K||K°| ≥ |𝓔||(t𝓔)°| = t^{−n}κ_n²). By induction 𝒟(I^mK) ≤ c^m𝒟(K) ≤ η, so Theorem 1 can be applied to I^mK. ∎

**Corollary 4.** (b) ⇒ (a) is clear: 𝒟(IK) ≤ c_n𝒟(K) ≤ 𝒟(K), and equality in (a) gives 𝒟(K) = 0. (a) ⇒ (b): fix c = ½(1+(3/(n+1))²) and δ = δ(n,c). On the compact set {B ⊂ K ⊂ √nB, d_BM(K,B) ≥ 1+δ} the quotient 𝒟(IK)/𝒟(K) is continuous (K ↦ IK is continuous in the Hausdorff metric on this set, because A_K depends uniformly continuously on ρ_K), and it is < 1 by (a); so its maximum c' is < 1. Take c_n = max(c,c') and use the GL(n)-invariance. ∎

## 9. What stays open, and what was learned about the global problem

Everything in this section is [numerical] (floating point) unless marked otherwise; nothing of it is used above.

**9.1. The three routes of the task.**
1. *Steiner symmetrization, shadow systems.* The quotient |IK||(IK)°|/(|K||K°|) can increase in a single direction (octahedron, direction (1,2,3): 1.199 → 1.211; `catalog/recheck/reverse_audit_2.md`). The route was dropped at once, as the task says.
2. *Solutions only.* See 9.3.
3. *Bifurcation.* [proved, from known results] No family of solutions of Problem 5 can leave a body of revolution, or a body invariant under O(p)×O(q): such a solution is an ellipsoid (sheet N112, item (viii)), and an ellipsoid has a Banach–Mazur neighbourhood without other solutions (Alfonseca–Nazarov–Ryabogin–Yaskin; Corollary 2). In particular the linearized operator at a long ellipsoid of revolution has no kernel besides the tangent space of the GL(n)-orbit, since it is conjugate to the one at the ball. The mechanism of N115 gives two bodies with the *same* function h·A, not a constant one. A substitute is the family h_K(ξ)^p = c∫_K|⟨x,ξ⟩|^pdx, which is Problem 5 for p → −1 and has a bifurcation from the ball at p = −n/2 (all degrees k ≡ 2 mod 4 at once). In ℝ³ the branches with icosahedral symmetry lose convexity at p ≈ −1.42 and those with cubic symmetry go to p < −3/2 (`code_A/branch.py`); so they do not reach p = −1. From 40 random convex starts in each of the icosahedral and the cubic class the Levenberg–Marquardt method for Problem 5 always went to the ball (`code_A/search_p5.py`, output `search_p5.txt`).

**9.2. Numerical size of the contraction in ℝ³.** The local constant is 9/16 = 0.5625. In the class of bodies with cubic or icosahedral symmetry (300 random smooth bodies, 19 balls cut by planes; `code_A/energy_test.py`, `code_A/cut_ball_energy.py`, outputs with the ending .txt) the quotient 𝒟(IK)/𝒟(K) was always ≤ 0.58; for bodies of revolution (cylinder, double cone, l_p meridians, 60 polygonal meridians; `code_A/deficit_revolution.py`) it was ≤ 0.55. A maximization in the cubic class (`code_A/deficit_ratio.py`, 9 coefficients) gave 0.588 for a uniformly convex body with 𝒟(K) = 0.031, and about 0.64 at the boundary of the convex bodies (this last value is not reliable to two digits). So Conjecture S seems to hold with more than 30 % to spare, and the best constant in Corollary 4 for n = 3 is larger than the local value 9/16.

**9.3. Scalar inequalities that would settle Problem 5 but are false.** Let φ = log ρ_K, ψ = log h_K, a = log R[ρ_K²] in ℝ³; Problem 5 says ψ+a = const.
- Cov(φ,ψ+a) > 0 when φ has no part of degree 2: *false*. For the ball cut by the 12 planes ⟨x,v⟩ = cos 24° (v: the vertices of an icosahedron) Cov(φ,ψ+a) = −0.15·Var φ (`code_A/cut_ball.py`).
- ‖∇a‖ ≤ ‖∇ψ‖ in the same position: *false*. For the ball cut by the 6 planes x_i = ±cos 45° the quotient ‖∇a‖²/‖∇ψ‖² is 1.40.
- e(IK) ≤ e(K): true in all tests in this position (quotient ≤ 0.61), but false for some bodies in strongly stretched positions; it is not GL(n)-invariant. By (4.2) it is the principal part of Theorem 1.
- *Near-solutions.* For the ball cut by the 12 planes at the distance cos 28° the function ψ+a has the standard deviation 0.20 times that of φ. So there are bodies, at a Banach–Mazur distance of about 1.13 from the ball, that solve Problem 5 up to a relative error of 20 %. A proof for all bodies cannot lose more than that; every perturbative estimate that I tried loses more.

**9.4. The smallest missing statement.** For Problem 5 in ℝ³ it is enough to prove 𝒟(IK) < 𝒟(K) for the bodies K that are not ellipsoids and satisfy d_BM(K,B) ≤ 1.3 (sheet N112, item (x)(c)). Theorem 1 gives this in an uncomputed neighbourhood of the ellipsoids.

## 10. Literature

*Read or checked:* the sheets N112 and N113; Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021), 107920 (statement of the local theorem); Milman–Shabelman–Yehudayoff, Invent. Math. 241 (2025) (I²K = cK); our paper on Problem 5 (Proposition D: formal second-order expansion of the volume product; Conjecture S; the remark that the expansion does not give a local theorem). *Searched on 22 December 2026:* ten arXiv queries (volume product and intersection body, fifth and eighth Busemann–Petty problems, stability of the intersection body operator, fixed points of centroid and intersection operators) and web searches. Related: S. Spektor, arXiv:2607.09412 (linearization of I at the ball, contraction 3/(n+1)+o(1) of the non-ellipsoidal part in L²); a Zenodo deposit of 4 December 2026, DOI 10.5281/zenodo.24842078 (L² stability for Problem 5 near the ball; says that global rigidity is open); C. Reuter, arXiv:2312.10574 (local fixed points of L_p-centroid operators); Fish–Nazarov–Ryabogin–Zvavitch, Adv. Math. 226 (2011) (the ball is a local attractor of I).

*Verdicts.* Theorem 1: NEW AS FAR AS WE CAN TELL (the second-order formula was known to us as a formal computation, Proposition D; what is new is the inequality in a neighbourhood in the C⁰ sense and the sharp factor). Corollary 2 with C₁ = C₂: KNOWN (the cited local theorem, for both problems); the proof from one inequality and the stability in terms of 𝒟: NEW AS FAR AS WE CAN TELL (for Problem 5 compare the Zenodo deposit). The case C₁ = C₂ of (8.1) for Problem 8 is on the sheet N113. Corollary 3: the convergence is known (Fish et al.), the rate for 𝒟 is new as far as we can tell. Corollary 4: NEW AS FAR AS WE CAN TELL, a short consequence.

## 11. Steps that an auditor should attack

1. Lemma 3(b): the use of semiconcavity on the last part of the arc, and the change from τ to s. The factor (1−s)^{−(n−1)} in Lemma 3(a) is not integrable at s = 1; this is why the last part has to be treated separately.
2. Section 6, Step 2: the convergence of ‖G_j∘x_s^j‖ for maps x_s^j that depend on j and are only measurable.
3. Section 6, Steps 4 and 5: the case f = 0, where all of the energy of φ_j is in high degrees; Lemma 2 is needed exactly here.
4. Lemma 2: the identity for h_K(x)/ρ_K(x) and the expansion property of Θ.
5. Lemma 4: that the critical position of a nearly round body is nearly round.
6. (4.2): the constants depend on n only, and the bodies K_j* are (n−1)ε_j-round.

## 12. Proposed sheet text

For the section "Our progress" of N112 (and a reference to it on N113):

```latex
\item[(xi)] \emph{The volume product inequality near ellipsoids.} For an origin-symmetric convex body $K\subset\R^n$ let
$\mathcal D(K)=\log\big(\kappa_n^2/(|K||K^\circ|)\big)\ge0$ be its Santal\'o deficit. \emph{Let $n\ge3$ and $c>\big(\frac3{n+1}\big)^2$. There is $\delta>0$ such that
$\mathcal D(IK)\le c\,\mathcal D(K)$ whenever the Banach--Mazur distance of $K$ and the ball is at most $1+\delta$; the constant $\big(\frac3{n+1}\big)^2$ is best
possible.} So the inequality of item (iii), $|IK||(IK)^\circ|\ge|K||K^\circ|$ with equality only for ellipsoids, is true near ellipsoids; no smoothness is assumed. Consequences:
(a) one inequality gives the local theorem of \cite{ANRY21} for Problems~5 and~8, with stability: if $K$ is in this neighbourhood ($c<1$) and
$C_1\le h_KA_K\le C_2$, or $C_1A_K^{n+1}\le f_K\le C_2A_K^{n+1}$, then $\mathcal D(K)\le\frac n{1-c}\log\frac{C_2}{C_1}$; (b) the inequality of item (iii) for all
bodies is equivalent to $\mathcal D(IK)\le c_n\mathcal D(K)$ for all bodies with some $c_n<1$.

\emph{Idea of the proof.} Put $\varphi=\log\varrho_K$, $\psi=\log h_K$, $e(K)=\int(\psi-\varphi)\,d\sigma$; near the ball
$\mathcal D(K)=n\,e(K)-\frac{n^2}2(\mathrm{Var}\,\varphi+\mathrm{Var}\,\psi)(1+o(1))$. If the claim fails, there are $K_j$ converging to the ball, in the position in which $\varphi_j$ has no
harmonic part of degree $2$. Let $f$ be the weak limit in $H^1$ of $f_j=\varphi_j/\|\nabla\varphi_j\|$. Convexity gives $e(K_j)\ge7^{-n}\|\nabla\varphi_j\|^2$, and in the limit
$e(K_j)/\|\nabla\varphi_j\|^2\ge\frac12\|\nabla f\|^2-o(1)$. The logarithm of the radial function of $IK_j$, divided by $\|\nabla\varphi_j\|$, converges \emph{strongly} in $H^1$ to
$(n-1)\mathcal Rf$, because $\mathcal R$ is compact on $H^1$ for $n\ge3$; a one-sided estimate for the transport from normals to boundary points then gives
$e(IK_j)/\|\nabla\varphi_j\|^2\le\frac12\|\nabla(n-1)\mathcal Rf\|^2+o(1)$. Since $(n-1)\mathcal R$ has the eigenvalues $\pm\frac{3\cdots(k-1)}{(n+1)\cdots(n+k-3)}$, at most $\frac3{n+1}$ in
absolute value for $k\ge4$, the claim follows by comparing the two sides degree by degree.
```

## Errata after the audit (22 December 2026)

The text above is the audited version (md5 58138fb0e6dc28a7a577471375d93e12); it was not changed. Hostile audit A2 (`audit_hostile_A2.md`) found no error in the proofs. Corrections of wording, credits and remarks (F1–F4 of the audit):

1. *(F1)* "The sharp contraction factor (3/(n+1))²" in the title and in the STATUS paragraph means: 𝒟(IK) ≤ c𝒟(K) near ellipsoids for every c > (3/(n+1))², and for no c < (3/(n+1))². For c = (3/(n+1))² itself it is false, too: exact computation for all n ≥ 3 in `blind_reconstruction_A2.md`, Section 10, and independently for 3 ≤ n ≤ 40 in the audit, Section 4.
2. *(F2)* Section 9.1, item 3: delete the sentence that begins with "In ℝ³ the branches with icosahedral symmetry"; the number −1.42 is not reproducible. Section 9.2: "for bodies of revolution … it was ≤ 0.55" holds in the listed sample only; there are smooth uniformly convex bodies of revolution in ℝ³ with quotients between 0.59 and 0.60.
3. *(F3)* Section 12 (proposed sheet text) is replaced by the text on the sheet N112, item (xi): 𝓡 is normalized by 𝓡1 = 1, the bodies are κ_{n−1}^{−1}IK_j, and consequence (b) needs the equality case of the conjecture.
4. *(F4, credits)* A stability estimate in L² for Problem 5 near the ball is implicit in Lemma 3 of Alfonseca, Nazarov, Ryabogin and Yaskin. An estimate for bodies near the ball in C² is in the deposit of F. D. S. de Melo (DOI 10.5281/zenodo.24842078, Theorem 10.3). The bound 3/(n+1) for the linearization, the position without harmonics of degree 2 and the convergence of I^mK near the ball are in Fish, Nazarov, Ryabogin and Zvavitch (Adv. Math. 226 (2011), Section 2). S. Spektor (arXiv:2607.09412, Corollary 1.5) proves the rate 3/(n+1)+o(1) in neighbourhoods in H^s, s > (n−1)/2, not in L². For C₁ = C₂ inequality (8.1) for Problem 8 is known in substance (Lutwak 1986, Ivaki 2020).
