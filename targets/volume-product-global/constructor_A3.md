Curated by Paata Ivanisvili

# One inequality for all convex bodies that contains the fifth and the eighth Busemann–Petty problem (n ≥ n₀)

**Target:** volume-product-global (N112, N113). **Constructor pass A, third file.** Tuesday 22 December 2026. Continues `constructor_A.md` ([A]) and `constructor_A2.md` ([A2]) of this folder.

**STATUS: PROVED (to be audited)** for n ≥ n₀, n₀ an absolute constant that is not computed. For *every* origin-symmetric convex body K ⊂ ℝⁿ the Santaló deficit of M = (IK)° is at most C(log n)⁵/n times the deficit in Minkowski's inequality for the pair (K,M). Both problems follow in a few lines, because for a solution the second deficit is 0 (Problem 5) or at most the first one (Problem 8). The question (inequality (X_θ)) was put by the coordinator. **Not claimed:** anything for a specific dimension; for n = 3 the inequality with constant 1 is false (coordinator, second-order expansion).

---

# 1. Claims

> **Notation.** |·| volume, κ_n = |Bⁿ|. For an origin-symmetric convex body K ⊂ ℝⁿ let IK be its intersection body (ρ_{IK}(u) = |K∩u^⊥|), and for convex bodies K, L
>  D(L) = −log(|L||L°|/κ_n²) ≥ 0 (L = −L), δ(K,L) = log( V₁(K,L)ⁿ / (|K|^{n−1}|L|) ) ≥ 0,
> V₁(K,L) = (1/n)∫h_LdS_K the mixed volume. (Blaschke–Santaló and Minkowski inequalities.)
>
> **Theorem 4.** There are absolute constants C, n₀ such that for n ≥ n₀ and every origin-symmetric convex body K ⊂ ℝⁿ, with M = (IK)°,
>  D(M) ≤ (C(log n)⁵/n)·δ(K,M), with equality only for ellipsoids.
>
> **Corollary 5.** Let n ≥ n₀ and let K ⊂ ℝⁿ be an origin-symmetric convex body. (a) If h_K(u)|K∩u^⊥| does not depend on u, then K is an ellipsoid. (b) If S_K has the density c|K∩u^⊥|^{n+1} with respect to the Lebesgue measure on the sphere, then K is an ellipsoid. (c) If C₁ ≤ h_K(u)|K∩u^⊥| ≤ C₂ for all u, then D((IK)°) ≤ C(log n)⁵·log(C₂/C₁).

*Order of magnitude.* If K is a small perturbation of the ball by a harmonic of degree 4, then D(M)/δ(K,M) → 9(2n+8)/((3n+9)(n+4)²) ~ 6/n². So the best factor in Theorem 4 is between c/n² and C(log n)⁵/n.

*Proof of Corollary 5 from Theorem 4.* Both deficits are invariant under linear maps of K (then M goes to a linear image). Let n be so large that C(log n)⁵/n < 1.
(a) K is a multiple of M, so δ(K,M) = 0; by Theorem 4 D(M) = 0, M is an ellipsoid, and so is K.
(b) In the proof of [A2, Lemma 6] put V₁(K,M)ⁿ = |K|^{n−1}|M|e^{δ(K,M)} instead of Minkowski's inequality. The result is the identity
 D(K)+δ(K,M)+n log E_μe^w+log E_μe^{−nw} = D(M), E_μw = 0,
with non-negative terms. So δ(K,M) ≤ D(M) ≤ (C(log n)⁵/n)δ(K,M). Hence δ(K,M) = 0 = D(M), M is an ellipsoid and K is a multiple of M.
(c) h_M = 1/A_K, so C₁h_M ≤ h_K ≤ C₂h_M. Hence V₁(K,M) ≤ C₁^{−1}|K|, |M| ≥ C₂^{−n}|K|, and δ(K,M) ≤ n log(C₂/C₁). ∎

| Item | Content | Tag |
|---|---|---|
| Lemma 9 | quantitative transport proof of Minkowski's inequality | [proved], uses Klartag's theorem and Caffarelli's regularity theorem |
| Section 4 | D(M) ≤ n^{−3/2}δ+n^{−Q} if δ ≤ c/log n | [proved] |
| Section 5 | D(M) ≤ C(log n/n)δ if δ ≤ n^{−Q} | [proved] |
| Theorem 4, Corollary 5 | | [proved] |

---

# 2. Conventions, and what is used from [A]

E is the mean over S = S^{n−1} with the uniform probability σ, or the expectation of random vectors. X is uniform in K, Λ = E|X|^{−1}. H_k, ‖·‖, E_k = k(k+n−2), λ_k, R as in [A]; a_k := E_kλ_k². r = ρ_K^{n−1}/Eρ_K^{n−1}, G = Rr, S = E|∇G|² = Σ_{k≥4}a_k‖r_k‖². For M we take the multiple with h_M = 1/G; ψ = log h_M, φ = log ρ_M, d = ψ−φ, b = Ed; D(M) ≤ nb. M′ = λM is the multiple with |M′| = |K|, Y is uniform in M′, Λ′ = E|Y|^{−1}, r_M = ρ_M^{n−1}/Eρ_M^{n−1}. δ := δ(K,M) = δ(K,M′).

*Reductions.* D(M) and δ(K,M) are invariant under linear maps of K and continuous in K (Hausdorff metric). So it is enough to prove the inequality for bodies K with C^∞ boundary of positive curvature, in the position of [A, Lemma 1]. The statement on equality follows: if D(M) = θδ with θ = 2C(log n)⁵/n, then by the inequality with C also D(M) ≤ (θ/2)δ, so δ = D(M) = 0, M is an ellipsoid and K is a multiple of M.

From [A], for n ≥ n₁: (2.5) moments: E|⟨X,u⟩|^p ≤ C_p, E|X|^{−k} ≤ C_kn^{−k/2}, cn^{−1/2} ≤ Λ ≤ Cn^{−1/2}, c ≤ E⟨X,u⟩² ≤ C; (Q0) E[r q] = Λ^{−1}E[q(X/|X|)|X|^{−1}] for functions q on S; r_2 = 0; c ≤ G ≤ C; (Q1) a_k ≤ C_kn^{1−k} and a_k ≤ a_4 ≤ Cn^{−3} for even k ≥ 4; (Q2) b ≤ CnS and b ≤ C_{k₀}(S+(nS)²+n^{1−k₀/4}); (Q3) Σ_{k≥k₀}a_k‖r_k‖² ≤ C_{k₀}n^{1−k₀/2}; (Q4) S ≤ C(log n)²n^{−2}, nb ≤ C(log n)⁴/n.
Further facts: h_K(u) ≥ (E⟨X,u⟩²)^{1/2} ≥ c, so K ⊃ c₁B; K ⊂ CnB (a convex body with covariance ≤ C lies in a ball of radius Cn); |K|^{1/n} ≤ C.

(KLS) Klartag's theorem: for locally Lipschitz f with median 0, E|f(X)| ≤ C(log n)^{1/2}E|∇f(X)|; and Var f(X) ≤ C log n·E|∇f(X)|². Consequently E|f−Ef|^p ≤ C_p(log n)^{p/2}E|∇f|^p for p ≥ 2.

---

# 3. Minkowski's inequality by transport, with a remainder

**Lemma 9.** *Let K be as above, and let N be an origin-symmetric convex body with C^∞ boundary of positive curvature, |N| = |K|, N ⊂ CnB, δ_N := δ(K,N) ≤ 1. Let T: K → N be the Brenier map between the uniform measures, and Z = T(X)−X. Then T(X) is uniform in N, and*
 (a) E|Z| ≤ C(δ_Nlog n)^{1/2}; (b) E|Z|² ≤ Cn²δ_N;
 (c) *for even g ∈ C²(ℝⁿ):* |Eg(T(X))−Eg(X)| ≤ C(δ_Nlog n)^{1/2}(E|∇g(X)|²)^{1/2}+Cn³δ_N·sup_{CnB}‖∇²g‖.

*Proof.* T = ∇Θ, Θ convex. By Caffarelli's theorem T is a C¹ diffeomorphism of the closed bodies, DT is symmetric and positive definite, det DT = 1. T is odd, because x ↦ −T(−x) is also the Brenier map. By the divergence theorem ∫_K div T = ∫_{∂K}⟨T,ν⟩ ≤ ∫h_NdS_K = nV₁(K,N) = n|K|e^{δ_N/n}. Let μ_i be the eigenvalues of DT(X). As Σlog μ_i = 0 and μ−1−log μ ≥ (√μ−1)²,
 E 𝒴 ≤ E Σ(μ_i−1−log μ_i) = E(tr DT−n) ≤ n(e^{δ_N/n}−1) ≤ 2δ_N, 𝒴 := Σ_i(√μ_i−1)². (3.1)
Let W₁ = (DT−Id)1_{𝒴≤1}, W₂ = (DT−Id)1_{𝒴>1}; so DZ = W₁+W₂. As μ_i−1 = (√μ_i−1)(√μ_i+1): ‖W₁‖² ≤ 9𝒴, ‖W₂‖ ≤ 𝒴^{1/2}(2+𝒴^{1/2}) ≤ 3𝒴 (Hilbert–Schmidt norms). So
 E‖W₁‖² ≤ 18δ_N, E‖W₂‖ ≤ 6δ_N. (3.2)
(a) For θ ∈ S the function ⟨Z,θ⟩ is odd, so it has median 0, and by (KLS) E|⟨Z,θ⟩| ≤ C(log n)^{1/2}E|DZ θ|. Average over θ ∈ S: the mean of |⟨z,θ⟩| is ≥ c|z|n^{−1/2}, the mean of |Aθ| is ≤ ‖A‖n^{−1/2}. So E|Z| ≤ C(log n)^{1/2}E‖DZ‖ ≤ C(log n)^{1/2}(δ_N^{1/2}+δ_N).
(b) The function Z_i|Z_i| is odd, and its gradient is 2|Z_i|∇Z_i. By (KLS) EZ_i² ≤ C(log n)^{1/2}E|Z_i||∇Z_i|. Sum over i, use |Z| ≤ Cn and Σ_i|∇Z_i| ≤ n^{1/2}‖DZ‖ on {𝒴 > 1}: E|Z|² ≤ C(log n)^{1/2}[(E|Z|²)^{1/2}(E‖W₁‖²)^{1/2}+n^{3/2}E‖W₂‖], so E|Z|² ≤ C(log n)δ_N+C(log n)^{1/2}n^{3/2}δ_N ≤ Cn²δ_N.
(c) By Taylor's formula |E[g(T(X))−g(X)−⟨∇g(X),Z⟩]| ≤ ½E|Z|²·sup_{CnB}‖∇²g‖. The components v_i = ∂_ig are odd, so Ev_i(X) = 0. Let F_i be the solution with mean 0 of −ΔF_i = v_i in K, ∂F_i/∂ν = 0 on ∂K. Then E v_iZ_i = E⟨∇F_i,∇Z_i⟩ (no boundary term), and
 |E⟨∇g(X),Z⟩| = |E⟨∇F,DZ⟩| ≤ (E‖∇F‖²)^{1/2}(E‖W₁‖²)^{1/2}+sup_K‖∇F‖·E‖W₂‖.
By the Poincaré inequality E|∇F_i|² = Ev_iF_i ≤ C(log n)Ev_i². For the supremum: F_i = ∫_0^∞P_tv_idt, P_t the heat semigroup of K with Neumann boundary conditions. For a convex domain of diameter 𝒟 and a function v with Lipschitz constant ℓ, P_tv has the Lipschitz constant ≤ (π/2)ℓe^{−π²t/𝒟²} (Andrews and Clutterbuck: a modulus of continuity ω₀(s) = ½ℓ𝒟 sin(πs/𝒟) ≥ ℓs, 0 ≤ s ≤ 𝒟/2, evolves by the one-dimensional heat equation; or reflection coupling). So |∇F_i| ≤ ℓ𝒟²/(2π) ≤ Cn²sup‖∇²g‖ and ‖∇F‖ ≤ Cn^{5/2}sup‖∇²g‖. Now use (3.2) and (b). ∎

*Approximation.* M′ need not be smooth. There are N_j → M′ as in Lemma 9, and δ(K,N_j) → δ. So, if δ < 1 and M′ ⊂ CnB: for every Lipschitz function f, |Ef(X)−Ef(Y)| ≤ C Lip(f)(δ log n)^{1/2}; and if δ > 0, (c) holds with Y and δ in place of T(X) and δ_N, up to an additive error that is as small as we like, uniformly for g in a compact subset of C²(CnB) (choose j large). If δ = 0, then K = M′ by the equality case of Minkowski's inequality.

---

# 4. The range δ ≤ c/log n

**Proposition 10.** *Let Q ≥ 1. There are c(Q) > 0, n(Q) such that for n ≥ n(Q) and δ ≤ c(Q)/log n:* nb ≤ n^{−3/2}δ+n^{−Q}, *and* S ≤ n^{−Q/2} *if δ ≤ n^{−Q}.*

*Proof.* Fix ε₁ = 1/100, integers Q′, q, k₀ that are large depending on Q. Constants may depend on them.

**4.1. M′.** M is between two balls with a bounded quotient of the radii, and |M′|^{1/n} = |K|^{1/n} ≤ C, so M′ ⊂ C√nB. As E|Y| ≥ E|X|−C(δ log n)^{1/2} ≥ c√n, also M′ ⊃ c√nB. By the Blaschke–Santaló inequality for M, exactly as in [A, (6.2)],
 E|e^{n(φ−Eψ)}−1| ≤ C(nb)^{1/2}. (4.1)
So Y/|Y| has a distribution that is close to σ in total variation, |M′△B′| ≤ C(nb)^{1/2}|K| for the ball B′ with |B′| = |K|, and the median of |⟨Y,u⟩| is ≤ C; by Borell's lemma E|⟨Y,u⟩|^p ≤ C_p. Since P(|Y| ≤ a√n) ≤ (Ca)ⁿ, also E|Y|^{−k} ≤ C_kn^{−k/2}. So [A, Section 6, Step 2] can be applied to M′: for even 4 ≤ k < k₀
 ‖(r_M)_k‖ ≤ C(nb)^{(1−1/q)/2}. (4.2)

**4.2. Harmonic polynomials.** Let q ∈ H_k, ‖q‖ = 1, 4 ≤ k < k₀, |x|^kq(x/|x|) = 𝒯(x,…,x), 𝒯 a symmetric k-tensor with traces 0. As in [A, Lemma 4], ‖𝒯‖² = E|N|^{2k}/k! ≤ Cn^k (N Gaussian). For 0 ≤ j ≤ k let N_j(x) = n^{−k/2}‖𝒯(x,…,x,·,…,·)‖ with j free arguments. N_k ≤ C is a constant, |∇N_j| ≤ kN_{j+1}, and N_j² is a polynomial. For a Gaussian vector E N_j(N)² ≤ C, hence E_σN_j(√nw)² ≤ C; so by (4.1) P(N_j(Y) > A) ≤ CA^{−2}+C(nb)^{1/2}.
*For a suitable constant A: P(N_j(X) > A) ≤ 1/16 for all j; so by (CW) E N_j(X)^p ≤ C_p for all p.* Induction from j = k downwards: let χ: [0,∞) → [0,1] be smooth, χ = 1 on [0,1], χ = 0 on [2,∞), and f_j = min(N_j,2A)∏_{i>j}χ(N_i/(2A)). On the support N_i ≤ 4A for i > j, so Lip(f_j) ≤ CA. By Section 3 E f_j(X) ≤ E f_j(Y)+CA(δ log n)^{1/2} ≤ C, so P(f_j(X) ≥ A) ≤ C/A, and P(N_j(X) > A) ≤ C/A+Σ_{i>j}P(N_i(X) > 2A). With A large (depending on k₀) and c(Q) small this proves the claim.

**4.3.** Let g(x) = Λ^{−1}|x|^{−1}q(x/|x|) = Λ^{−1}|x|^{−k−1}𝒯(x,…,x). By (Q0) E g(X) = E[r q], and E g(Y) = (Λ′/Λ)E[r_Mq], Λ′/Λ ≤ C. Let B₁ = n^{ε₁} and ĝ = g·χ₁(|x|/√n)∏_{j<k}χ(N_j/B₁), χ₁ a smooth function that is 1 on [a,1/a] and 0 outside [a/2,2/a]. Then Lip(ĝ) ≤ CB₁². And P(ĝ(X) ≠ g(X))+P(ĝ(Y) ≠ g(Y)) ≤ n^{−3Q′} by 4.2, the moment bounds for N_j(Y) (from (4.1) and (CW)), and E||X|²−E|X|²|^p ≤ C_p(n log n)^{p/2}. As E g(X)²+E g(Y)² ≤ C,
 |E g(X)−E g(Y)| ≤ CB₁²(δ log n)^{1/2}+n^{−Q′}, so ‖r_k‖ ≤ n^{3ε₁}δ^{1/2}+C(nb)^{(1−1/q)/2}+n^{−Q′}. (4.3)

**4.4.** By (Q1), (Q3) and (4.3), S ≤ Cn^{−3}[n^{6ε₁}δ+(nb)^{1−1/q}+n^{−2Q′}]+Cn^{1−k₀/2}. By (Q2) and (Q4), nb ≤ C(nS+n³S²+n^{2−k₀/4}) ≤ C(log n)²nS+Cn^{2−k₀/4}. With Q′, k₀ large
 nb ≤ n^{−2+7ε₁}δ+C(log n)²n^{−2}(nb)^{1−1/q}+n^{−2Q}.
Take q = 2Q. If nb ≥ n^{−2Q}, then (nb)^{−1/q} ≤ n, and the middle term is ≤ ½nb. So nb ≤ 2n^{−2+7ε₁}δ+3n^{−2Q} in all cases, which gives the first claim. If δ ≤ n^{−Q}, then nb ≤ n^{−Q}·2, and the inequality for S gives S ≤ n^{−Q/2}. ∎

---

# 5. The range δ ≤ n^{−Q}

**Proposition 11.** *There are absolute constants Q, C, n₀ such that for n ≥ n₀ and δ ≤ n^{−Q}:* S ≤ Cn^{−3}(log n)δ, *hence* D(M) ≤ nb ≤ Cn²S ≤ C(log n/n)δ.

*Proof.* The second part follows from (Q2). Q is a large absolute constant; c₁ > 0 is such that c₁B ⊂ K∩M′. By Proposition 10, nb ≤ 2n^{−Q} and S ≤ n^{−Q/2}. If S ≤ n^{−3}δ there is nothing to prove, so **we assume δ < n³S**.

**5.1. All central sections are almost equal:** |G−1| ≤ ε₂ := n^{−Q/25} on S.
Let B′ be the ball with |B′| = |K|, Y′ uniform in B′. By 4.1 the total variation distance of Y and Y′ is ≤ C(nb)^{1/2} ≤ n^{−Q/3}. For u ∈ S let f and f′ be the densities of ⟨X,u⟩ and ⟨Y′,u⟩; f′(0) ∈ [c,C], |f′(τ)−f′(0)| ≤ Cτ², f is even and non-increasing on [0,∞), and f^{1/(n−1)} is concave on [−h_K(u),h_K(u)], h_K(u) ≥ c. Let t = n^{−Q/15}, s = t². With a function of ⟨x,u⟩ that has the Lipschitz constant 1/s and Section 3,
 P(|⟨Y′,u⟩| ≤ t−s)−e ≤ P(|⟨X,u⟩| ≤ t) ≤ P(|⟨Y′,u⟩| ≤ t+s)+e, e ≤ Cs^{−1}n^{−Q/3} = Ct^{−2}n^{−Q/3} = Ct³,
since C(δ log n)^{1/2} ≤ n^{−Q/3}. So P(|⟨X,u⟩| ≤ t) = 2tf′(0)(1+O(t)). Now 2t·f(0) ≥ P(|⟨X,u⟩| ≤ t), and f(τ) ≥ f(0)(1−τ/h_K(u))^{n−1} ≥ f(0)(1−Cnτ) for τ ≤ t gives P(|⟨X,u⟩| ≤ t) ≥ 2t·f(0)(1−Cnt). Hence f(0) = f′(0)(1+O(nt)) for all u, and A_K(u) = |K|f(0), G = A_K/EA_K. ∎(5.1)
Consequently |ψ| ≤ 2ε₂ on S; min ρ_M = min h_M, max ρ_M = max h_M, so |φ| ≤ 2ε₂, 0 ≤ d ≤ 4ε₂; M′ is a ball up to the factor 1+O(ε₂).

**5.2. The part of S that belongs to M.** Let r̃ = ρ_{M′}^{n−1}/Eρ_K^{n−1} and u = r−r̃ (from now on u is this function). r̃ is a constant ≤ C times e^{(n−1)φ}, nε₂ ≤ 1, and ψ is even; so Var r̃ ≤ Cn²E(φ−Eψ)² ≤ Cn²(Var ψ+E d²) ≤ Cn²(S/n+ε₂b) ≤ Cn²(S/n+ε₂nS) ≤ CnS, by (Q2). Hence Σ_{k≥4}a_k‖r̃_k‖² ≤ a_4·CnS ≤ Cn^{−2}S, and by the triangle inequality for the seminorm (Σ_{k≥4}a_k‖·_k‖²)^{1/2}
 S ≤ 2U, U := Σ_{k≥4}a_k‖u_k‖². (5.2)
If δ = 0, then K = M′, u = 0, so S = 0 and we are done. Let δ > 0.

**5.3. K and M′ are close in volume:** |K△M′| ≤ 2nδ^{1/4}|K|, and E|u| ≤ Cnδ^{1/4}.
By Section 3 with f = dist(·,M′), E dist(X,M′) ≤ ϖ₀ := C(δ log n)^{1/2}. For ϖ = (ϖ₀/√n)^{1/2}: |K∖M′|/|K| ≤ P(dist(X,M′) > ϖ)+|(M′+ϖB)∖M′|/|M′| ≤ ϖ₀/ϖ+(1+Cϖ/√n)ⁿ−1 ≤ Cn^{1/4}ϖ₀^{1/2} ≤ nδ^{1/4}, as M′ ⊃ c√nB. And |M′∖K| = |K∖M′|. Moreover |x^{n−1}−y^{n−1}| ≤ |xⁿ−yⁿ|/max(x,y) and ρ_{M′} ≥ c√n, so E|u| ≤ |K△M′|/(c√nκ_nEρ_K^{n−1}) ≤ C|K△M′|/|K|, because |K| = κ_nEρ_Kⁿ and Eρ_Kⁿ/Eρ_K^{n−1} = n/((n−1)Λ) ≤ C√n.

**5.4. The high degrees.** Let k₁ = max(n⁴, S^{−4/n}). *Σ_{k>k₁}a_k‖u_k‖² ≤ n^{−10}S.*
For k ≥ n, 1/|λ_k| = Γ((n−1+k)/2)Γ(½)/(Γ((n−1)/2)Γ((k+1)/2)) ≥ (k/(Cn))^{(n−2)/2}, so a_k ≤ Ck²(Cn/k)^{n−2}, a decreasing function of k for k ≥ n⁴. And |u| ≤ r+C ≤ nⁿ, since ρ_K ≤ Cn and Eρ_K^{n−1} ≥ (c√n)^{n−1} (by 5.3 ρ_K ≥ c√n on a set of measure ≥ ½). So by 5.3 and δ < n³S the sum is ≤ sup_{k≥k₁}a_k·Eu² ≤ Ck₁²(Cn/k₁)^{n−2}·nⁿ·Cn²S^{1/4}.
If S ≥ n^{−n}, then k₁ = n⁴, and this is ≤ Cⁿn^{−2n+16}S^{1/4} ≤ n^{−10}S, as S^{3/4} ≥ n^{−3n/4}. If S < n^{−n}, then k₁ = S^{−4/n} ≥ n⁴, so n ≤ k₁^{1/4}, (Cn/k₁)^{n−2} ≤ CⁿS^{3−6/n}, and the bound is ≤ Cⁿn^{n+2}S^{13/4−14/n} ≤ n^{−10}S, because S^{9/4−14/n} ≤ n^{−2.2n}.

**5.5. The other degrees.** Let 𝒬 be the set of all q = Σq_k, q_k ∈ H_k, k even, 4 ≤ k ≤ k₁, Σ‖q_k‖²/a_k ≤ 1. Then Σ_{4≤k≤k₁}a_k‖u_k‖² = sup_{q∈𝒬}(E uq)². *For q ∈ 𝒬:*
 (i) E|∇q|²+Eq² ≤ Cn^{−2}. For E|∇q|² = ΣE_k‖q_k‖² ≤ max E_ka_k, and E_ka_k = E_k²λ_k² is largest for k = 4 (n ≥ 12), where it is ≤ Cn^{−2}.
 (ii) sup_S(|q|+|∇q|+|∇²q|) ≤ k₁^C. By the rotation invariance (addition theorem) sup|∇^jq_k|² ≤ C dim(H_k)E_k^j‖q_k‖² for j = 0, 1, 2, so the supremum is ≤ C(Σ_{k≤k₁}dim(H_k)a_kE_k²)^{1/2}; and dim(H_k)λ_k² ≤ C(1+k/n), because the quotient of two consecutive values (k → k+2) is (k+1)(k+n−2)(2k+n+2)/((n+k−1)(k+2)(2k+n−2)) ≤ 1+4/(2k+n−2).
Let g(x) = Λ^{−1}q(x/|x|)η(|x|), η smooth, η(s) = 1/s for s ≥ c₁, η(s) = 0 for s ≤ c₁/2. g is even, g ∈ C². As c₁B ⊂ K∩M′ and Eq = 0, ∫_0^{ρ}η(s)s^{n−1}ds = ρ^{n−1}/(n−1)+const for ρ ≥ c₁ gives
 E g(X)−E g(Y) = (nκ_n/(Λ|K|))·E[q(ρ_K^{n−1}−ρ_{M′}^{n−1})]/(n−1) = E[q u]. (5.3)
 (iii) *E|∇g(X)|² ≤ Cn^{−3}.* |∇g(x)|² ≤ Cn(|∇q|²+q²)(x/|x|)·|x|^{−4}1_{|x|≥c₁/2}. The part with |x| < a√n is at most Cn(nκ_n/|K|)∫_0^{a√n}s^{n−1}ds·E(|∇q|²+q²) ≤ Cn(a√n)ⁿκ_n|K|^{−1}n^{−2} ≤ e^{−n}, if a is a small absolute constant. The part with |x| ≥ a√n is ≤ Cn^{−1}E[r_*(|∇q|²+q²)], r_* = ρ_Kⁿ/Eρ_Kⁿ. By 5.1 ρ_{M′}ⁿ/Eρ_Kⁿ ≤ 2, so r_* ≤ 4+2(r_*−2)₊1_{r_*>4} and E(r_*−2)₊ ≤ |K△M′|/|K|. With (i), (ii), 5.3 and δ < n³S this part is ≤ Cn^{−3}+Cδ^{1/4}k₁^C ≤ Cn^{−3}, since δ^{1/4}k₁^C ≤ nS^{1/4}(n^{4C}+S^{−4C/n}) ≤ n^{4C+1}S^{1/5} ≤ n^{−3} for S ≤ n^{−Q/2}, Q large.
 (iv) sup‖∇²g‖ ≤ k₁^C.
By Lemma 9(c) (𝒬 is compact in C²; the additive error is taken ≤ δ^{1/2}n^{−3/2}) and (5.3), with δ < n³S,
 |E[qu]| ≤ C(δ log n)^{1/2}n^{−3/2}+Cn³δk₁^C ≤ C(δ log n)^{1/2}n^{−3/2},
because δ^{1/2}n⁵k₁^C ≤ n^{6.5}S^{1/2}(n^{4C}+S^{−4C/n}) ≤ 1. So Σ_{4≤k≤k₁}a_k‖u_k‖² ≤ Cn^{−3}(log n)δ.

**5.6.** By (5.2), 5.4 and 5.5, S ≤ 2U ≤ Cn^{−3}(log n)δ+2n^{−10}S, so S ≤ Cn^{−3}(log n)δ. ∎

---

# 6. End of the proof of Theorem 4

Let Q be the constant of Proposition 11, and let n be large. *(1)* δ ≥ c(Q+1)/log n: by (Q4) D(M) ≤ nb ≤ C(log n)⁴/n ≤ C((log n)⁵/n)δ. *(2)* n^{−Q} ≤ δ ≤ c(Q+1)/log n: by Proposition 10 with Q+1, D(M) ≤ n^{−3/2}δ+n^{−Q−1} ≤ (2/n)δ. *(3)* δ ≤ n^{−Q}: Proposition 11. The statement about equality was proved in Section 2. ∎

---

# 7. Remarks

1. *What is used about K.* Only convexity and symmetry. The two problems enter only in Corollary 5.
2. *Why the factor is small.* D(M) is quadratic in G−1, and G = Rr contains the harmonics of r with the factors |λ_k| ≤ 3/(n²−1). δ(K,M) controls all harmonics of r−r̃ of bounded degree, with the constant C log n (this is where Klartag's theorem is used in Sections 4, 5).
3. *Exponent.* In the range (2) the proof gives D(M) ≤ n^{−2+ε}δ+n^{−Q}; in the range (3) the crude inequality b ≤ CnS loses a factor n. With the better error C(log n)²/n in [A, Theorem 2] the exponent 5 in Theorem 4 becomes 3.
4. *Small n.* For n = 3 the inequality D(M) ≤ δ(K,M) is false near the ball (degree 6; coordinator). For n ≥ 4 it is true to second order. The proof here gives nothing for small n.
5. *Conjecture S,* D(IK) ≤ D(K), is not contained in Theorem 4. It would follow for large n from a lower bound D(K) ≥ cn^{−a}‖r_k‖², a < 1, for 4 ≤ k < k₀, in place of δ(K,M).

# 8. Literature and credit

The transport proof of Minkowski's inequality is due to Gromov and McCann; quantitative versions: Figalli, Maggi and Pratelli (2010), and for convex bodies with the Poincaré constant Eldan and Klartag, Kolesnikov and Milman, Klartag and Lehec. The remainder (3.1) is standard; the estimate (c) of Lemma 9, linear in δ_N^{1/2} with a remainder of order δ_N, was made for this proof. Used: L. Caffarelli, *Boundary regularity of maps with convex potentials II*, Ann. of Math. 144 (1996), 453–496; B. Andrews and J. Clutterbuck, *Sharp modulus of continuity for parabolic equations on manifolds and lower bounds for the first eigenvalue*, Anal. PDE 6 (2013), 1013–1024. Inequality (X_θ) and the remark that it contains both problems are due to the coordinator. No separate literature search was made for Theorem 4; see [A, Section 8]. Verdict: NEW AS FAR AS WE CAN TELL.

# 9. What an auditor should attack hardest

1. Lemma 9: (3.1), (3.2), and in (c) the supremum bound for ∇F (Neumann heat semigroup in a convex domain). 2. Section 4.2: the induction, that is, that closeness of X and Y in the sense of Lipschitz functions carries over the bounds for all derivatives of harmonic polynomials. 3. 5.4: the two cases for k₁, and |u| ≤ nⁿ. 4. 5.5 (iii): the measure of the directions where ρ_K is large, and all places where δ < n³S is used. 5. (5.2). 6. The approximation of M′ by smooth bodies.

# 10. Proposed sheet text (LaTeX), for N112 (reference from N113)

```latex
\item[(xiii)] \emph{One inequality for all bodies.} For origin-symmetric convex bodies let $D(L)=-\log(|L||L^\circ|/\kappa_n^2)$ and
$\delta(K,L)=\log\bigl(V_1(K,L)^n/(|K|^{n-1}|L|)\bigr)$; both are non-negative by the inequalities of Blaschke--Santal\'o and Minkowski. \emph{There are absolute constants $C,n_0$ such that
for $n\ge n_0$ and every origin-symmetric convex body $K\subset\R^n$, with $M=(IK)^\circ$,
\[ D(M)\le\frac{C(\log n)^5}n\,\delta(K,M), \] with equality only for ellipsoids.} This contains the positive answers to Problems~5 and~8 for $n\ge n_0$: a solution of Problem~5 is a multiple of
$M$, so $\delta(K,M)=0$; for a solution of Problem~8 one has $\delta(K,M)\le D(M)$. It also gives stability for Problem~5: if $C_1\le h_K(u)|K\cap u^\perp|\le C_2$ for all $u$,
then $D(M)\le C(\log n)^5\log(C_2/C_1)$. The proof combines the argument of item (xii) with a quantitative form of the transport proof of Minkowski's inequality.
```

---

# Errata after the audit (22 December 2026, 12:40 PT; appended by the recorder)

The text above is the audited version (md5 c8d513d7bf719ca0458b77bfa40eb6f7); it was not changed. The hostile audit (`audit_hostile_A3.md`) and the blind reconstruction (`blind_reconstruction_A3.md`, level 1) confirm Theorem 4 and Corollary 5.

1. *Lemma 9(c), one sentence is missing.* The functions v_i = ∂_ig do not satisfy the Neumann condition, so the theorem of Andrews and Clutterbuck, which is for smooth solutions with this condition, cannot be started at t = 0. Add: "On a convex domain the Neumann heat semigroup satisfies |∇P_tv| ≤ P_t|∇v|; so P_εv_i has a Lipschitz constant ≤ ℓ, and the theorem is applied from the time ε on. Then let ε → 0." The bound for ∇F_i is unchanged.
2. *Stronger form.* The blind reconstruction proves D(M) ≤ n^(−1−1/40)·δ(K,M) for n ≥ n₀, and D(M) ≤ (log n)^C(δ/n²+δ²/n) for δ ≤ 1. Its proof does not need Lemma 9(c): the second moment of the displacement is truncated.
3. *Section 7, item 3.* Correct: with erratum E1 of `constructor_A.md` the exponent 5 becomes 3. By item 2 this is no longer of interest.
4. *Section 7, item 5* is a heuristic remark, not a result.
5. *Section 8, literature.* Add: Y.-D. Liu, G. Xiong, K.-W. Yang, Adv. Math. 492 (2026), 110886 (stability of Minkowski's first inequality); R. Eldan, B. Klartag, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 13 (2014), 975–1007. Three preprints of October 2026 state that the Poincaré constants of isotropic log-concave measures are bounded by an absolute constant: arXiv:2610.01447, 2610.05474, 2610.07728 (unrefereed; automated assistance disclosed by the authors; not checked here). If this is correct, every power of log n in [A], [A2] and here can be replaced by a constant.
6. *Section 10.* The sheet N112 has another text: the theorem with the consequences and their proofs, and an outline of the proof of the blind reconstruction. It is a subsection of its own, not an item (xiii).
