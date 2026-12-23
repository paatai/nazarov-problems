Curated by Paata Ivanisvili

# Hints (level 2) for part A3. No proofs.

1. *Lemma 1.* The gauge of K is convex and homogeneous of degree 1, so q = 1/ρ satisfies Δq+(n−1)q ≥ 0 on S in the sense of distributions. Test with F = ρ^aD^k ≥ 0. Use ∇D = (1−D)(∇ψ−∇φ).
2. *Proposition 2.* As in A2: the mean of Ψ = Φ+K_yy+K_ss−Zb²z is ≥ 0 by (S), Lemma 1 and Proposition 2 of A2; pointwise Ψ < 0 by (P), with s ≥ D, s² ≤ yz, 0 ≤ y ≤ A² and z ≤ B². The bound z ≤ B² is new: h(v)(v+∇ψ(v)) is a point of K.
3. *Why the certificates of A2 do not exist for n = 5.* Near the ball (ρ = h = c = 1) they need T¹ = 0. Otherwise the term y·ġᵀT¹ġ is positive where ρ = h = 1 and y > 0, and nothing in A2 compensates it there. With T¹ = 0 the matrices M_l can be positive for all l only if λ_l|ν_l| is bounded. This holds for n ≥ 6 (limit 3 for n = 6). For n = 5, λ_l|ν_l| grows like l^{1/2}, for n = 4 like l, for n = 3 like l^{3/2}. In other words: ripples of high degree and very small amplitude, with a gradient that is not small, satisfy all inequalities used in A2. Lemma 1 with k = 1 excludes them: it contains −ρ^{a−1}y where D = 0.
4. *Structure of a certificate.* Now T¹ is positive definite in every certificate. So M_l/λ_l → T¹ controls all high degrees in every dimension n ≥ 3, and K_y < 0 at the ball comes from the weights w_j.
5. *Near the ball* (c₁ = 1, c ≤ 1.004): μ₁(1) = μ₂(1) = 0, κ_j = 0, all t_j < 1. Replace (P) in a small box N around ρ = 1, D = 0, c = 1 by: there is one constant θ ≥ 0 with K_y+(K_s+θ)²/(4Zb²) < 0 and ∂_D(Φ−θD) < 0 in N (variables ρ, D, c), and the Hessian of (ρ,c) ↦ Φ|_{D=0} is negative definite in N. Then Ψ ≤ 0, with equality only for ρ = h = c = 1.
6. *Exponents.* (a₀,…,a₃) = (n−1, n+2, −(n−2), ⌊5n/2⌋): (4,7,−3,12), (6,9,−5,17), (7,10,−6,20) for n = 5, 7, 8. In Lemma 1 the pairs (a′,k′) are (1,1), (−(n−2),1), (−[1.6n],1), (1,2), (−n,2), (1,3), and (n,1) for n ≥ 7; most weights are 0.
7. *Covering.* As in A2, 7.3, with cells of size 0.003 in (v₀,w). Numbers of certificates: 150, 152, 204 for n = 5, 7, 8.
