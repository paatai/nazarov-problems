Curated by Paata Ivanisvili

# Blind reconstruction G — the variance of the number of nodal components for regular Gaussian ensembles on the sphere

Level 1 (statements only). Tuesday 22 December 2026, Pacific time. My own reports of the same folder are quoted as [B], [D] and [F]. Reading record: [F], Section 0. The main tool is Proposition 2 of [F].

## 0. Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem I: Var N(f_L) ≥ cL²/(1+Q_L), and the three special cases | **VALID** | complete proof |

No hypothesis has to be changed.

**By-product (Section 6).** The same proof removes the logarithm in Theorems B and B′ of part B: **Var N(f_n) ≥ c n for random spherical harmonics and Var N(R;F_1) ≥ cR for the isotropic random plane wave.** This is stronger than what is claimed in `blind_statements_B.md` and than what I proved in [B].

**Route.** f_L = h+αg with independent copies h/(1−α²)^{1/2}, g of f_L and α = ε₀/(1+Q_L). As in [B] we use the saddles p of h with height in [α/2,α] that carry a small nodal loop: the sign of f_L at such a saddle changes N by exactly 1, whatever the rest of the nodal set does. Then Proposition 2 of [F] gives Var(N|h) ≥ c·(number of these saddles) ~ αL². It needs only that the expected sum of the squares of the correlations is at most α²L²Q_L ≤ ε₀·αL². The local properties of f_L are obtained uniformly in L by compactness: every limit field is isotropic, and its spectral measure charges a circle neighbourhood {s₀ ≤ |ξ| ≤ s₁}.

## 1. Setting

𝕏 = S²(L), d = d_L, exp_x are normal coordinates, D(x,r) geodesic discs. C, c > 0 depend only on C₀, γ, ν and the bounds in condition (1). L is always large. The covariant Hessian is written ∇²f = ½Δf·I+(A B; B −A) in orthonormal frames. Let 𝖧 be the Gaussian Hilbert space of f_L, f_L(x) = ζ(v_x), ⟨v_x,v_y⟩ = K_L(x,y). By condition (1) x ↦ v_x is a C³ map with |∂^jv_x| ≤ C for j ≤ 3. Let Q = Q_L.

**Limits.** *Let L_j → ∞. After passing to a subsequence K_{L_j}(exp_{x}u,exp_{x}v) → k_∞(|u−v|) together with the derivatives of order ≤ 3 in u and in v, uniformly on compact subsets of ℝ²×ℝ², for all x.* This follows from condition (1) and the theorem of Arzelà and Ascoli (cover a large disc by discs of radius 1); the limit does not depend on x, and it is a function of |u−v| because K_L(x,y) = k_L(d_L(x,y)) and the metric converges to the Euclidean one. So k_∞(|·|) is the covariance of a stationary isotropic field F_∞ on ℝ², and
(1.1) k_∞(0) = 1, |k_∞(r)| ≤ C₀(1+r)^{−γ}, ∫|ξ|⁶dμ_∞ ≤ C,
where μ_∞ is its spectral measure, a rotation invariant probability measure.

**Lemma 1.** There are 0 < s₀ < s₁ < ∞, depending only on the constants, such that μ_∞{s₀ ≤ |ξ| ≤ s₁} ≥ ½ for every such limit. So the support of μ_∞ contains a circle {|ξ| = s} with s ∈ [s₀,s₁].

*Proof.* For σ > 0
e^{−1/2}μ_∞{|ξ| ≤ σ} ≤ ∫e^{−|ξ|²/(2σ²)}dμ_∞ = (σ²/2π)∫k_∞(|x|)e^{−σ²|x|²/2}dx ≤ C₀(σ²/2π)∫(1+|x|)^{−γ}e^{−σ²|x|²/2}dx → 0 as σ → 0,
at a rate that depends only on C₀, γ. So μ_∞{|ξ| ≤ s₀} ≤ ¼ for a suitable s₀. By (1.1) μ_∞{|ξ| ≥ s₁} ≤ C/s₁² ≤ ¼ for a suitable s₁. ∎

**Lemma 2 (nondegeneracy).** (a) For L ≥ L₀ the covariance matrix of (f_L, ∇f_L, A, B)(x) is at least c·I. (b) For every r > 0 there are c(r) > 0, L₀(r) such that for L ≥ L₀(r) and d(x,y) ≥ r the covariance matrix of (f_L(x),∇f_L(x),f_L(y),∇f_L(y)) is at least c(r)I.

*Proof.* Suppose that (a) is false. Then there are L_j → ∞ such that the smallest eigenvalues tend to 0, and a limit field F_∞ for which a nontrivial combination c+b·∇+a₁A+a₂B vanishes at 0 almost surely. Its variance is ∫|c+i b·ξ−½a₁(ξ₁²−ξ₂²)−a₂ξ₁ξ₂|²dμ_∞. So this polynomial vanishes on the support of μ_∞, in particular on a circle |ξ| = s > 0. Its restriction to the circle is a trigonometric polynomial with the independent terms of order 0, 1, 2. So c = 0, b = 0, a₁ = a₂ = 0, a contradiction.
Suppose that (b) is false. Then there are L_j → ∞ and x_j, y_j with d(x_j,y_j) ≥ r for which the smallest eigenvalues tend to 0. If d(x_j,y_j) has a bounded subsequence, we get a limit field and two points 0 ≠ y ∈ ℝ² such that a nontrivial combination of F_∞(0), ∇F_∞(0), F_∞(y), ∇F_∞(y) vanishes. As in the proof of [B], Lemma 4 (applied to the circle |ξ| = s in the support of μ_∞) all coefficients are 0. If d(x_j,y_j) → ∞, then K_{L_j} tends to 0 uniformly on D(x_j,1)×D(y_j,1) by condition (2); since the derivatives of order ≤ 3 are bounded there, the derivatives of order ≤ 1 in both variables tend to 0 too. So the limit matrix consists of two diagonal blocks, which are nondegenerate by (a). Again a contradiction. ∎

The density and moment bounds (h1) and (h3) of [F], Section 4, follow as there, with (A,B) and Δf in place of the full Hessian: for d(x,y) ≥ r the vector (f_L(x),∇f_L(x),f_L(y),∇f_L(y)) has a density at most C(r), and the conditional moments of ∇²f_L(x), ∇²f_L(y) are at most C(r,k)(1+|z|)^k. The norms |f_L|_{C³(D(x,r))} have Gaussian tails, uniformly in L and x (Fernique's theorem; condition (1) bounds the modulus of continuity of the third derivatives in the mean square), also under the conditional law given f_L(x) = a, ∇f_L(x) = 0, |a| ≤ 1.

## 2. Saddles with a loop

Let u\* and δ_\* be as in [B], Lemma 5: u\* is a finite sum of plane waves with |k| = 1, u\*(0) = 0, ∇u\*(0) = 0, |det∇²u\*(0)| ≥ ¾, and every H ∈ C²(D̄₁₀) with ‖H−u\*‖_{C²(D̄₁₀)} ≤ δ_\*, ∇H(0) = 0 has the properties (i) and (ii) there. The arc in (ii) goes around a cell in which u\* > 0; the two consecutive zeros on |z| = s that it joins are those next to the part of this circle in this cell, where H > 0.

Let α = ε₀/(1+Q) with 0 < ε₀ ≤ α₀ ≤ 1 (constants), h = (1−α²)^{1/2}f', where f', g are independent copies of f_L. Then h+αg has the law of f_L. For x ∈ 𝕏 let 𝓜_x be the event that |h|_{C³(D(x,11/s₀))} ≤ C₂ and that for some s ∈ [s₀,s₁] and O ∈ O(2)
‖h∘exp_x(O(·)/s)−u\*‖_{C²(D̄₁₀)} < δ_\*/4.

**Lemma 3.** There are C₂, α₀, L₀ and c > 0 such that ℙ(𝓜_x | h(x) = a, ∇h(x) = 0) ≥ c for all x, L ≥ L₀, |a| ≤ α₀, α ≤ α₀.

*Proof.* Because of the uniform Gaussian tails it is enough to find a lower bound for the probability of the second property alone (then take C₂ large). Suppose that there is none, for a given α₀. Then there are L_j → ∞, α_j, a_j ∈ [−α₀,α₀] for which these probabilities tend to 0. Pass to a limit field F_∞ and to limits α, a. The conditional law of h∘exp_x converges in C² on compact sets to the law of a k_∞(|·|)+(1−α²)^{1/2}F⁰, where F⁰ is F_∞ conditioned on F_∞(0) = 0, ∇F_∞(0) = 0. Let {|ξ| = s} be a circle in the support of μ_∞ with s ∈ [s₀,s₁]. The function u\*(s·) is a finite sum of plane waves with frequencies in this circle, so it is a C²-limit, on compact sets, of elements of the Cameron–Martin space of F_∞. These can be chosen with value and gradient 0 at 0 (subtract small multiples of k_∞(|·|) and of its first derivatives). So u\*(s·) lies in the support of the law of F⁰. If α₀ is small (depending only on δ_\*, s₁ and the bounds for k_∞ and u\*), then |a|‖k_∞(|·|/s)‖_{C²}+α₀²‖u\*‖_{C²} < δ_\*/8. Hence the limit law gives a positive probability to the open set in question, a contradiction. ∎

We fix this α₀. On 𝓜_p, if ∇h(p) = 0, we have |det∇²h(p)| ≥ c and |∇³h| ≤ C₂ near p. So there is r₁ > 0 (a constant) such that ∇h is injective on D(p,2r₁) and |det∇²h| ≥ c there. By [B], Lemma 5(i) there is no critical point q ≠ p of h with d(p,q) ≤ 9/s₁ and |h(q)| ≤ δ_\*. We take r₁ ≤ 2/s₁ and α₀ ≤ δ_\*.

Let J be the set of all critical points p of h with h(p)/α ∈ [½,1] for which 𝓜_p holds. Two different points of J have a distance at least 9/s₁ ≥ 4r₁.

**Lemma 4.** For ℓ = 0 the set J satisfies (J1) and (J2) of [F], Section 3, with τ = −1, ϱ₀ = 11/s₀ and constants C₂, r₁, δ₂ that do not depend on L, α, h.

*Proof.* (J1): θ_p = −h(p)/α ∈ [−1,−½]; the rest was shown above.
(J2): Let f_u, 0 ≤ u ≤ 1, satisfy |f_u−h|_{C²(D(p,ϱ₀))} ≤ δ₂, let f_{u₁}(x) = 0, ∇f_{u₁}(x) = 0, x ∈ D(p,r₁), ∂_uf_{u₁}(x) ≠ 0. Then |∇h(x)| ≤ δ₂, so d(x,p) ≤ Cδ₂. If s and O belong to p, then H(z) = f_{u₁}(exp_x(O'z/s)), with the frame at x transported from p, satisfies ‖H−u\*‖_{C²(D̄₁₀)} ≤ δ_\*/4+C(1+C₂)δ₂ ≤ δ_\*/2 for small δ₂. As H(0) = 0 and ∇H(0) = 0, [B], Lemma 5(ii) applies for every radius: x is a nondegenerate saddle, and for every small disc V around x an arc of {f_{u₁} = 0} outside V, contained in D(x,8/s), joins two consecutive ones of the four zeros on ∂V, between which f_{u₁} > 0. This remains true for f_u with u near u₁ (the arc consists of regular points, and the zeros on ∂V are transversal). Let v(u) be the critical value of f_u in V. By [B], Lemma 1(c), for v(u) < 0 the zero set of f_u in V joins these two zeros, and for v(u) > 0 it does not. By the argument of [B], Lemma 3, the number of closed nodal curves is N'+1{v(u) < 0} with a number N' that does not depend on the sign of v(u), for u near u₁. Since v'(u₁) = ∂_uf_{u₁}(x), we get Δ_e = −sign ∂_uf_{u₁}(x). ∎

(G1) and (G2) of [F], Section 3, hold for g by Lemma 2(a): given g(x), ∇g(x) and Δg(x) the vector (A,B) is nondegenerate, and det(M₀+∇²g) is a nonconstant polynomial in A, B.

## 3. Estimates for h

**Lemma 5.** There are c₃, c₄ > 0 and C₄, independent of L, ε₀, λ, such that for L ≥ L₀(ε₀):
(a) 𝔼|J| ≥ 2c₃αL², ℙ(|J| ≥ c₃αL²) ≥ 4c₄, and αL² → ∞ as L → ∞;
(b) 𝔼 α∫_𝕏φ dx ≤ C₄αL²;
(c) 𝔼Σ_{p∈J}e_p ≤ C₄(1+λ)α²QL² ≤ C₄(1+λ)ε₀·αL².

*Proof.* The proof is that of [F], Lemma 3, with |𝕏| = 4πL² and G = K_L. For (a): h(x) and ∇h(x) are independent, so by the Kac–Rice formula and Lemma 3 the density of J is at least ∫_{α/2}^{α}𝔼[|det∇²h(x)|1_{𝓜_x} | h(x) = a, ∇h(x) = 0]p_{h(x)}(a)p_{∇h(x)}(0)da ≥ cα. Two points of J have a distance at least 4r₁, so by Lemma 2(b) the density of the pairs is at most Cα², and 𝔼|J|² ≤ C(αL²+α²L⁴). By condition (2), since the area of {y : d(x₀,y) ≤ r} is at most πr²,
(3.1) Q_L ≤ 2πC₀²∫_0^{πL}(1+r)^{−2γ}r dr ≤ C L^{2−2γ} (γ < 1), C log(2+L) (γ = 1), C (γ > 1).
So αL² = ε₀L²/(1+Q_L) → ∞, and the Paley–Zygmund inequality gives (a). (b) is as in [F]. For (c) one uses ∫_𝕏K_L(p,x)²dx = Q for both parts of e_p, and that the points x ∈ U have a distance at least r₁ from p. ∎

## 4. Proof of Theorem I

Let 𝓗 be the event that |J| ≥ c₃αL², α∫_𝕏φ ≤ C₅αL² and Σ_{p∈J}e_p ≤ |J|, with C₅ = C₄/c₄. By Lemma 5 ℙ(𝓗) ≥ 4c₄−c₄−C₄(1+λ)ε₀/c₃. Choose λ with C₃(C₅/(c₃λ))^{1/2} ≤ 1/800 and then ε₀ ≤ α₀ with C₃ε₀ ≤ 1/800 and C₄(1+λ)ε₀/c₃ ≤ c₄. These choices do not depend on L. On 𝓗 Proposition 2 of [F] (with Σ = ∅) gives, for L ≥ L₀,
6(Var(N(f_L) | h))^{1/2} ≥ |J|^{1/2}(1/200−1/800−C₃|J|^{−1/2}−1/800) ≥ |J|^{1/2}/800.
Hence Var N(f_L) ≥ 2c₄·c·c₃αL² = c'L²/(1+Q_L). The special cases follow from (3.1): L²/(1+CL^{2−2γ}) ≥ cL^{2γ} for γ < 1, L²/(1+C log(2+L)) ≥ cL²/log L for γ = 1, and cL² for γ > 1. ∎

## 5. Remarks

**What is used of the hypotheses.** Condition (2) is used for Q_L < ∞ with αL² → ∞, for the behaviour at large distances in Lemma 2(b), and to exclude that the spectral measure of a limit field is concentrated at 0. The proof does not use the decay in another way. In particular it uses no bound for the maximum of g over the sphere; such a bound would cost a logarithm.

**Degenerate limits.** The limit fields may satisfy ΔF_∞ = −s²F_∞ (spectral measure on one circle; k_∞(r) = J₀(sr) with γ = ½). Then there are no local extrema with a value close to 0. This is why saddles with loops are used and not local maxima as in [F].

**Points to check first.** Lemma 3 (uniformity by compactness), Lemma 4 (sign of Δ_e), and Proposition 2 of [F].

## 6. By-product: spherical harmonics and plane waves without the logarithm

**Theorem B⁺.** *There are c > 0, n₀, R₀ such that Var N(f_n) ≥ c n for n ≥ n₀, where f_n is the random spherical harmonic of degree n, and Var N(R;F_1) ≥ cR for R ≥ R₀, where F_1 is the random plane wave with covariance J₀(|x−y|).*

*Proof for the plane wave.* 𝕏 = D_R, G(x,y) = J₀(|x−y|), 𝖧 and v_x as in [D], Section 4 (a = 1). We have sup_p∫_{D_R}G(x,p)²dx ≤ Q := C R, because J₀(r)² ≤ C/r. Let α = ε₀/R and h = (1−α²)^{1/2}F', with independent copies F', g of F_1. (G1), (G2) hold by [B], Lemma 7(b). In place of Lemmas 2 and 3 we use [B], Lemma 7 and Lemma 8(6) and their proofs: the matrix of (h(x),∇h(x),h(y),∇h(y)) is at least c(r)I for |x−y| ≥ r (Lemma 4 of [B] and compactness for bounded |x−y|, decay for large |x−y|), and 𝓜_p, defined with s = 1, has a conditional probability at least c. J consists of the points p with |p| ≤ R−12. Lemma 4 holds with s = 1. The estimates (a), (b), (c) of Lemma 5 hold with R² in place of L², since α²QR² ≤ Cε₀·αR² and αR² = ε₀R → ∞, and 𝔼α∫_Σφ_Σ ≤ CαR as in [F], Lemma 3(b). So Proposition 2 of [F] gives Var N(R;F_1) ≥ cαR² = c'R as in Section 4.

*Proof for spherical harmonics.* 𝕏 is the sphere of radius κ = (n(n+1))^{1/2} as in [B], Section 1, and G(x,y) = P_n(cos(d(x,y)/κ)), so Q = ∫G(x₀,y)²dy = 4πκ²/(2n+1) ≤ Cn. Let α = ε₀/n. All fields satisfy u(−x) = (−1)ⁿu(x), so v_{−x} = (−1)ⁿv_x, and the nodal sets are symmetric. The two-point estimates hold for d_±(x,y) ≥ r ([B], Lemma 7(c), (e) and [B], Lemma 4). Let J contain exactly one point of each pair {p,−p} such that p or −p is a critical point q of h with h(q)/α ∈ [½,1] and 𝓜_q; we choose for p this point q. Replace U by 𝕏∖⋃_{p∈J}(D(p,r₁)∪D(−p,r₁)). In the proof of Proposition 2 of [F] only the following changes. The operators 𝖢, 𝖠, B and (3.3) are the same. The crossings e = (x,u) occur in pairs (x,u), (−x,u); if they are at ±x near ±p, p ∈ J, then the change of N at both places is the same, by the symmetry of the nodal set. So the contribution of p ∈ J is twice that in Step 5. The estimate in Step 4 is unchanged, because every single crossing changes N by at most 1. So Proposition 2 holds. The pairs p ≠ p' in J have d_±(p,p') ≥ 4r₁, and Lemma 5 holds with κ² in place of L²: α²Qκ² ≤ Cε₀·ακ², ακ² ≥ ε₀n → ∞. We get Var N(f_n) ≥ cακ² ≥ c'n. ∎

*Status.* Theorem B⁺ is not contained in the statements files. It has been proved here only, and it needs its own check.

*Remark.* In [B] the low saddles with heights up to Cα(log n)^{1/2} were all controlled by conditioning on the values of g there, which costs the factor log n. Here the saddles with larger heights enter with the weight exp(−c(height/α)²), and nothing is conditioned. The number 2n+1 of degrees of freedom still limits the method to order n.

## 7. Literature

See [F], Section 8.
