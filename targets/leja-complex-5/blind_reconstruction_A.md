Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_A.md` (target `leja-complex-5`, N162)

Statements file: md5 5200b134581061c3194ded44f1ce4edd. Tuesday 22 December 2026, started 10:08 PT, first version 10:29 PT, final version 10:32 PT.
Opened: the statements file, the rules, the sheet N162, `paper/leja-plane/main.tex`. Nothing else in the target folder. No hints were used. The proofs were written before any search in the literature (Section 10).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Theorem A**, parts 1–4 | **VALID for all n ≥ 3**, complete proof in Sections 2–7. **For n = 2 the statement as written is false** for a trivial reason (log 2 < 1), see below |
| **Corollary B** (Jordan polygons, squares) | **VALID**, with the same correction for n = 2. Section 8 |
| Remark (a) (nodes on Γ for τ = 1) | correct, Section 8 |

**Correction (only n = 2).** For every C > 0 we have C(log 2)^C ≤ 1/(e·log(1/log 2)) < 1.004, so E_2 < 2.74 for every choice of C. But part 2 is not invariant under scaling: for K = [−100,100], τ = 1, x_0 = −100, x_1 = 100 we have |w_2′(x_0)| = 200 and ‖w_2‖_K = 10⁴. For τ ≤ 1/2 part 3 fails, too: K = [−1,1], x_0 = −1, x_1 = −1+2τ has Λ_2 = (2−τ)/τ ≥ 3. The statement is correct with "n ≥ 3", or with log(n+1) in place of log n, or with two constants, E_n = exp(C₁(log n)^{C₂}).

**What the proof gives in addition.** E_n = exp(C₁(log n)^{C₂}), where C₂ depends only on c_0 and B (not on τ, κ or diam K). The proof is self-contained: it does not use the bounds of `paper/leja-plane`, only classical potential theory.

**Route.** Let h_m = log‖w_m‖_K+m·g−log|w_m| ≥ 0 (g the Green function of Ω), and let H be the maximum of h_m, m ≤ n, at distance ≥ δ = n^{−const} from the nodes.
1. *Discrepancy.* Since 2π(Σ_{s≤i<t}δ_{x_i}−(t−s)μ) = Δ(h_s−h_t), all local discrepancies in part 4 are at most L ≤ C(H+1).
2. *Reference points.* Go down in the index j = m−1,…,0. The reference point X_j is the first point at which Brownian motion from z_0 meets the δ-discs around the nodes with index > j (or around a maximum point of |w_m|). If the point changes, it moves to the node x_j, where |w_j| is nearly maximal. This gives h_m(z_0) ≤ C+C_τ·Σ_jG_j(x_j), where G_j is the Green function with pole z_0 of the complement W_j of these discs.
3. *ℓ² bound.* G_j decreases when a disc is added, and the decrease of its Robin constant gives Σ_jG_j(x_j)² ≤ C log²n for every configuration of nodes.
4. *Locality.* In a block 2^k ≤ m−j < 2^{k+1} only the nodes in a disc D(z_0,R_k) matter that contains at most (L+1)·(log n)^C nodes of the block. The others contribute at most CH/(log n)³ per block: the 2^{k−1} nodes of the previous block, which have been met already, stop the Brownian motion.
5. Cauchy–Schwarz: H ≤ C(log n)^C(L+1)^{1/2}+H/2 ≤ C(log n)^C(H+1)^{1/2}+H/2. So H ≤ (log n)^C.

## 2. Preliminaries

Notation: d = diam Γ, ℓ = log(1/τ) ≥ 0, D(z,r) open discs, D̄(z,r) closed discs. c = cap K, V = log(1/c), U^μ(z) = ∫log(1/|z−ζ|)dμ(ζ). G_W(z,ζ) is the Green function of a domain W ⊂ ℂ̂ and ω_W(z,·) its harmonic measure. "Brownian motion" is used for harmonic measure only. C, c′ > 0 are constants that depend only on K, τ, κ; if a constant depends on less, this is said. We have to prove the claims for n ≥ n_0(K,τ,κ); for 3 ≤ n < n_0 see the end of Section 7.

**(2.1) (D) holds for all r > 0,** because μ(D(a,r)) = 1 for r > d. Hence μ(D(a,tr)) ≤ (2t)^{log₂B}μ(D(a,r)) for a ∈ Γ, r > 0, t ≥ 1. Moreover μ(D(a,r)) > 0 for a ∈ Γ and r > 0, so supp μ = Γ.

**(2.2) There is α ∈ (0,½], depending only on c_0 and B, with μ(D(a,s)) ≤ 2(s/r)^αμ(D(a,r)) for a ∈ Γ, 0 < s ≤ r ≤ 2d.** In particular μ(D(z,s)) ≤ 2(s/d)^α for all z ∈ ℂ and 0 < s ≤ d.
*Proof.* By (U) there is z ∈ Γ with c_0r/2 ≤ |z−a| ≤ r/2. Let q = c_0/4. The discs D(a,qr) and D(z,qr) are disjoint and lie in D(a,r). By (2.1), μ(D(z,qr)) ≥ ε·μ(D(z,3r/2)) ≥ ε·μ(D(a,r)) with ε = ε(c_0,B) ∈ (0,½]. So μ(D(a,qr)) ≤ (1−ε)μ(D(a,r)). Iteration gives the first claim with α = log(1/(1−ε))/log(1/q); the constant is q^{−α} = 1/(1−ε) ≤ 2, and α may be made smaller. If D(z,s) contains a point a of Γ, then D(z,s) ⊂ D(a,2s), and we take r = 2d. ∎

**(2.3) The Green function.** By (2.2) the integrals of |log|z−ζ|| over D(z,s) with respect to μ tend to 0 uniformly in z for s → 0. So U^μ is continuous on ℂ. By Frostman's theorem U^μ ≤ V, and U^μ = V on K except on a set of capacity zero, which has μ-measure zero. By continuity U^μ = V on supp μ = Γ. Put g = V−U^μ ≥ 0. It is continuous on ℂ, harmonic outside Γ, zero on Γ, and g(z) = log|z|+V+o(1) for z → ∞. So g is the Green function of Ω with pole ∞, and g = 0 on ℂ∖Ω by the maximum principle, since ∂(ℂ∖Ω) = Γ. In the sense of distributions Δg = 2πμ on ℂ.
There is A = A(K) with
(2.4) g(z) ≤ A·dist(z,K)^α if dist(z,K) ≤ d.
*Proof.* Let z ∈ Ω and s = dist(z,K) = |z−a|. Then a ∈ Γ, and g(z) = g(z)−g(a) ≤ ∫log(1+s/|a−ζ|)dμ(ζ) = ∫_0^∞μ(D(a,t))·s/(t(t+s))dt ≤ ∫_0^{2d}2(t/2d)^α·s/(t(t+s))dt+s/(2d) ≤ A·s^α. ∎

**(2.5) Bernstein–Walsh:** |p| ≤ ‖p‖_K·e^{mg} on ℂ for polynomials p of degree at most m.

**Parameters.** Put κ′ = max(κ,2/α), δ = n^{−κ₁} with κ₁ = κ′+2/α+2, and let n ≥ n_0. Then:
(2.6) m·g(z) ≤ 1 if m ≤ n and dist(z,K) ≤ 9δ.
(2.7) Let p be a polynomial of degree at most n, x ∈ K and |p(x)| ≥ τ‖p‖_K. Then |p(z)| ≥ ½|p(x)| for |z−x| ≤ 8δ.
*Proof.* (2.6) is (2.4), as ακ₁ > 2. For (2.7) let ρ₁ = n^{−2/α}. By (2.4) and (2.5), |p| ≤ e‖p‖_K at distance ≤ 2ρ₁ from K, so |p′| ≤ e‖p‖_K/ρ₁ at distance ≤ ρ₁, and 8δe/ρ₁ ≤ τ/2. ∎
By (2.7) with p = w_j, x = x_j, whose zeros include x_i for i < j:
(2.8) |x_i−x_j| > 8δ for 0 ≤ i < j ≤ n−1, and |w_j| ≥ ½|w_j(x_j)| ≥ (τ/2)‖w_j‖_K on D̄(x_j,8δ), 1 ≤ j < n.

**The two quantities.** For 0 ≤ m ≤ n let b_m = log‖w_m‖_K and
h_m(z) = b_m+m·g(z)−log|w_m(z)|. By (2.5), h_m ≥ 0 on ℂ; h_0 = 0.
**H** := max_{0≤m≤n} sup{h_m(z): z ∈ ℂ, |z−x_l| ≥ δ for all l < m}.
For 0 ≤ s < t ≤ n let N_{s,t} = Σ_{s≤i<t}δ_{x_i} (a measure).
**L** := the smallest number ≥ 0 such that for all 0 ≤ s < t ≤ n, z ∈ ℂ, r ≥ n^{−κ′}
N_{s,t}(D(z,r)) ≤ (t−s)μ(D(z,3r))+L and N_{s,t}(D(z,3r)) ≥ (t−s)μ(D(z,r))−L.

**Lemma 1.** L ≤ C₁(H+1) with an absolute constant C₁.
*Proof.* Since log|w_t|−log|w_s| = (b_t−b_s)+(t−s)g−h_t+h_s, we have 2π(N_{s,t}−(t−s)μ) = Δ(h_s−h_t). Let φ ∈ C_c^∞(D(z,3r)), 0 ≤ φ ≤ 1, φ = 1 on D(z,r), |Δφ| ≤ C/r². Then
|∫φ dN_{s,t}−(t−s)∫φ dμ| = (1/2π)|∫(h_s−h_t)Δφ dA| ≤ (C/r²)∫_{D(z,3r)}(h_s+h_t)dA.
Outside the discs D(x_l,δ) we have h_m ≤ H. In D(x_l,δ), l < m, the function −log|w_m(y)/(y−x_l)| is harmonic, and on the boundary circle it is ≤ H−b_m+log δ; so h_m(y) ≤ 1+H+log(δ/|y−x_l|) in this disc. Its integral over the disc is at most πδ²(H+2). As nδ² ≤ r², the right side is at most C(H+1). ∎

## 3. Reference points distributed by harmonic measure

**Lemma 2.** Let 1 ≤ m ≤ n, let ζ ∈ K with |w_m(ζ)| = ‖w_m‖_K, and let z_0 ∈ ℂ with dist(z_0,K) ≤ 3δ, |z_0−ζ| ≥ 2δ and |z_0−x_i| ≥ 2δ for all i < m. For −1 ≤ j ≤ m−1 let
W_j = ℂ̂∖(D̄(ζ,δ) ∪ ⋃_{j<i<m}D̄(x_i,δ)), and let G_j(x) = G_{W_j}(z_0,x).
Then
(3.1) h_m(z_0) ≤ 2+(ℓ+3)·Σ_{j=0}^{m−1}G_j(x_j),
(3.2) Σ_{j=0}^{m−1}G_j(x_j)² ≤ C(log n)².

*Proof.* By (2.8), and by (2.7) for p = w_m and x = ζ, the centres of the discs have mutual distances > 8δ. So the discs are disjoint, W_{m−1} ⊃ W_{m−2} ⊃ … ⊃ W_{−1} are domains with smooth boundaries, x_j ∈ W_j, and D(z_0,δ) ⊂ W_{−1}. Start a Brownian motion at z_0, and let X_j be the point at which it leaves W_j for the first time. For all j one and the same Brownian path is used. So X_{j−1} = X_j, unless the path meets D̄(x_j,δ) before it leaves W_j; in this case X_{j−1} ∈ ∂D(x_j,δ).

*(a) Costs.* The function y ↦ log|y−x_j|+G_{W_j}(y,x_j)−G_{W_j}(y,∞) is harmonic in W_j (the singularities at x_j and ∞ cancel) and continuous up to the boundary. Hence
(3.3) E log|X_j−x_j|−log|z_0−x_j| = G_j(x_j)−G_j(∞) ≤ G_j(x_j) (0 ≤ j < m).

*(b) Changes.* Let 1 ≤ j < m and q_j = P(X_{j−1} ≠ X_j) = ω_{W_{j−1}}(z_0,∂D(x_j,δ)). As D(x_j,3δ) ⊂ W_j, we have G_{W_j}(·,x_j) ≥ log 3 > 1 on ∂D(x_j,δ), and the maximum principle in W_{j−1} gives q_j ≤ G_j(x_j). If X_{j−1} ≠ X_j, then log|w_j(X_{j−1})| ≥ b_j−ℓ−log 2 by (2.8). Always log|w_j(X_j)| ≤ b_j+1 by (2.5) and (2.6), because X_j has distance ≤ δ from K. So
(3.4) E log|w_j(X_j)| ≤ E log|w_j(X_{j−1})|+(ℓ+2)G_j(x_j) (1 ≤ j < m).

*(c) Sum.* Since w_{j+1}(z) = (z−x_j)w_j(z), iteration of (3.4) from j = m−1 down to j = 1 gives
E log|w_m(X_{m−1})| ≤ Σ_{j<m}E log|X_j−x_j|+(ℓ+2)Σ_{1≤j<m}G_j(x_j).
Here X_{m−1} ∈ ∂D(ζ,δ), so the left side is at least b_m−log 2 by (2.7). Subtract log|w_m(z_0)| = Σ_{j<m}log|z_0−x_j| and use (3.3): b_m−log|w_m(z_0)| ≤ log 2+(ℓ+3)Σ_jG_j(x_j). With m·g(z_0) ≤ 1 this is (3.1).

*(d) The ℓ² bound.* Let γ_j = lim_{y→z_0}(G_j(y)+log|y−z_0|) and 0 ≤ j < m. The function G_j−G_{j−1} is harmonic in W_{j−1}, also at z_0; on ∂W_{j−1} it is equal to G_j on ∂D(x_j,δ) and to 0 elsewhere. So
γ_j−γ_{j−1} = ∫_{∂D(x_j,δ)}G_j dω_{W_{j−1}}(z_0,·).
In D(x_j,2δ), which does not contain z_0, G_j is positive and harmonic, so G_j ≥ G_j(x_j)/3 on ∂D(x_j,δ) by Harnack's inequality. Let Λ be the maximum of G_{W_j}(y,x_j) for |y−x_j| = δ. By the maximum principle in W_{j−1}, G_{W_j}(·,x_j) ≤ Λ·ω_{W_{j−1}}(·,∂D(x_j,δ)), so the measure of ∂D(x_j,δ) in the integral is at least G_j(x_j)/Λ. Hence γ_j−γ_{j−1} ≥ G_j(x_j)²/(3Λ). Since W_j ⊂ ℂ̂∖D̄(ζ,δ), whose Green function is log|(δ²−(y−ζ)·conj(x−ζ))/(δ(y−x))|, and diam K = d, we get Λ ≤ log((δ²+(d+1)²)/δ²) ≤ C log n. For the same reason γ_{m−1} = log(||z_0−ζ|²−δ²|/δ) ≤ log((d+1)²/δ), and γ_{−1} ≥ log δ because D(z_0,δ) ⊂ W_{−1}. Summation over j gives
Σ_jG_j(x_j)² ≤ 3 max Λ·(γ_{m−1}−γ_{−1}) ≤ C(log n)². ∎

(3.2) holds for every configuration of points with (2.8); the Leja property is used only in (3.4). With Cauchy–Schwarz it gives h_m(z_0) ≤ C√m·log n, the known bound exp(C√n·log n) for Λ_n. The gain below comes from locality.

## 4. The blocks

Fix 1 ≤ m ≤ n. For k ≥ 0 let J_k = {0 ≤ j < m: 2^k ≤ m−j < 2^{k+1}} = {s_k ≤ j < t_k}, where t_k = m−2^k+1 and s_k = max(0,m−2^{k+1}+1). If k ≥ 1 and J_k ≠ ∅, then |J_{k−1}| = 2^{k−1}, |J_k| ≤ 2|J_{k−1}| and s_{k−1} = t_k. Let
U_k = ℂ̂∖⋃_{i∈J_{k−1}}D̄(x_i,δ).
If j ∈ J_k, then all i ∈ J_{k−1} satisfy j < i < m, so W_j ⊂ U_k and G_j(x) ≤ G_{U_k}(z_0,x).

**Lemma 3.** Let k ≥ 1, J_k ≠ ∅ and let y ∈ U_k have distance ≥ δ from all x_i, i < m. Then S_k(y) := Σ_{j∈J_k}G_{U_k}(y,x_j) ≤ 6H.

*Proof.* Let X be distributed by ω_{U_k}(y,·), and for a function f put {f} = E f(X)−f(y). As in (3.3), {log|·−x_j|} = G_{U_k}(y,x_j)−G_{U_k}(y,∞) for j ∈ J_k. For i ∈ J_{k−1} we have x_i ∉ U_k, so log|·−x_i|−G_{U_k}(·,∞) is harmonic in U_k and {log|·−x_i|} = −G_{U_k}(y,∞). With λ = |J_k|/|J_{k−1}| ≤ 2 this gives
S_k(y) = {log|w_{t_k}/w_{s_k}|}−λ{log|w_{t_{k−1}}/w_{s_{k−1}}|}.
Insert log|w_t/w_s| = b_t−b_s+(t−s)g−h_t+h_s. The constants drop out, and the terms with g cancel because λ(t_{k−1}−s_{k−1}) = t_k−s_k. Since h ≥ 0,
S_k(y) = −{h_{t_k}}+{h_{s_k}}+λ{h_{t_{k−1}}}−λ{h_{s_{k−1}}} ≤ h_{t_k}(y)+E h_{s_k}(X)+λE h_{t_{k−1}}(X)+λh_{s_{k−1}}(y) ≤ (2+2λ)H.
Here X has distance ≥ δ from all nodes by (2.8), so all four values are at most H. ∎

## 5. Nodes that are dense on a scale stop the Brownian motion

**Lemma 4.** There is p_0 ∈ (0,1), depending only on c_0 and B, such that the following holds for n ≥ n_0. Let a_0 ∈ Γ, δ ≤ ρ ≤ d, η = ρ(log n)^{−2/α}, η ≥ δ, and let Y ⊂ Γ be a finite set with Y ∩ D(a,3η) ≠ ∅ for every a ∈ Γ∩D(a_0,ρ). Then a Brownian motion started at a point y with |y−a_0| ≤ 2ρ meets ⋃_{x∈Y}D̄(x,δ) before it leaves D* := D(a_0,8ρ) with probability at least p_0.

*Proof.* Let {a_i} be a maximal set of points of Γ∩D̄(a_0,ρ/2) with mutual distances ≥ 8η, choose x^{(i)} ∈ Y∩D(a_i,3η), and split Γ∩D̄(a_0,ρ/2) into disjoint Borel sets V_i ⊂ D(a_i,8η). Let M = μ(D(a_0,ρ)), m_i = μ(V_i)/M, let σ_i be the uniform probability measure on ∂D(x^{(i)},δ), and
u(z) = Σ_im_i∫G_{D*}(z,ξ)dσ_i(ξ), z ∈ D*.
*Below.* All ξ satisfy |ξ−a_0| ≤ ρ/2+3η+δ ≤ ρ. For |y−a_0| ≤ 2ρ the pseudohyperbolic distance of y and ξ in D* is at most (1/4+1/8)/(1+1/32) < e^{−1}, so G_{D*}(y,ξ) ≥ 1 and u(y) ≥ Σm_i = μ(D̄(a_0,ρ/2))/M ≥ 1/B.
*Above.* Since G_{D*}(z,ξ) ≤ log(16ρ/|z−ξ|), the i-th integral is at most log(16ρ/max(|z−x^{(i)}|,δ)). The points x^{(i)} have mutual distances ≥ 2η. Let z ∈ D* and let x^{(i₀)} be the nearest of them. For i ≠ i₀ and ξ ∈ V_i we have |z−x^{(i)}| ≥ η and |z−ξ| ≤ |z−x^{(i)}|+11η ≤ 12|z−x^{(i)}|. So
u(z) ≤ m_{i₀}log(16ρ/δ)+M^{−1}∫_{D̄(a_0,ρ/2)}log⁺(192ρ/|z−ξ|)dμ(ξ).
By (2.1) and (2.2), μ(D(z,s)∩D̄(a_0,ρ/2)) ≤ C(s/ρ)^αM for 0 < s ≤ ρ, with C = C(B). So the integral divided by M is at most C(c_0,B), and m_{i₀}log(16ρ/δ) ≤ C(η/ρ)^α·C log n ≤ C(log n)^{−1} ≤ 1 for n ≥ n_0. Hence u ≤ C₉ on D* with C₉ = C₉(c_0,B).
u is harmonic outside the circles ∂D(x^{(i)},δ) and zero on ∂D*. By the maximum principle the probability in question is at least u(y)/C₉ ≥ 1/(BC₉) =: p_0, if y lies outside the discs; otherwise it is 1. ∎

## 6. The bound for H

Let p_0 be as in Lemma 4, c₁ = log(1/(1−p_0))/log 4, C₆ = 3/c₁ and β = log₂B. Fix 1 ≤ m ≤ n and a node a_0 = x_l, l < m, and let |z_0−a_0| = 3δ. By (2.8), |z_0−x_i| ≥ 2δ for all i < m. Let ζ ∈ K with |w_m(ζ)| = ‖w_m‖_K. If |z_0−ζ| < 2δ, then h_m(z_0) ≤ log 2+1 by (2.7) and (2.6). Otherwise Lemma 2 applies. We show

**(6.1)** Σ_{j<m}G_j(x_j) ≤ C(log n)^{C₈}(L+1)^{1/2}+C·H·(log n)^{−2}, C₈ = C₈(c_0,B).

For j = m−1 (the block J_0) we have G_j(x_j) ≤ C log n by (3.2). Let k ≥ 1 with J_k ≠ ∅; there are at most log₂n such k. Put
Q = (4(log n)^{2/α})^β, r_k = inf{ρ > 0: 2^{k−1}μ(D(a_0,ρ)) ≥ (L+1)Q} (= ∞ if there is no such ρ), R_k = r_k(log n)^{C₆}.

*Near nodes.* If r_k = ∞, then 2^{k−1} < (L+1)Q and |J_k| ≤ 2(L+1)Q; we call all j ∈ J_k near. Let r_k < ∞. Then r_k ≤ d, and since ρ ↦ μ(D(a_0,ρ)) is continuous from the left, 2^{k−1}μ(D(a_0,r_k)) ≤ (L+1)Q. Since (L+1)Q ≥ 1 and 2^{k−1} ≤ n, (2.2) gives n·2(ρ/d)^α ≥ 1 for r_k < ρ ≤ d; so r_k ≥ d(2n)^{−1/α} > n^{−κ′}(log n)^{2/α} for n ≥ n_0 (recall κ′ ≥ 2/α). If R_k ≥ d, we call all j ∈ J_k near; as D(a_0,3R_k) ⊃ Γ, (2.1) gives |J_k| ≤ 2·2^{k−1}μ(D(a_0,3R_k)) ≤ 2(6(log n)^{C₆})^β(L+1)Q. If R_k < d, we choose R′ ∈ [R_k,2R_k] such that the circle |y−a_0| = R′ has distance > δ from all x_i, i < m. This is possible, because the excluded values of R′ form a set of length at most 2nδ < R_k. We call j ∈ J_k near if |x_j−a_0| < R′, and far otherwise. By the definition of L and (2.1) the number of near nodes is at most
|J_k|μ(D(a_0,3R′))+L ≤ 2·2^{k−1}(12(log n)^{C₆})^βμ(D(a_0,r_k))+L ≤ 2(12(log n)^{C₆})^β(L+1)Q+L.
So in all cases there are at most C(log n)^{C₇}(L+1) near nodes in J_k, with C₇ = (C₆+2/α)β. By the Cauchy–Schwarz inequality (in j and k) and (3.2)
Σ_kΣ_{j∈J_k near}G_j(x_j) ≤ [2 log n·C(log n)^{C₇}(L+1)]^{1/2}·C log n.

*Far nodes.* They occur only if R_k < d. Let Y = {x_i: i ∈ J_{k−1}}. Let r_k < ρ ≤ d, η = ρ(log n)^{−2/α} and a ∈ Γ∩D(a_0,ρ). Then η > n^{−κ′} ≥ δ, D(a,2ρ) ⊃ D(a_0,ρ), and by (2.1)
N_{J_{k−1}}(D(a,3η)) ≥ 2^{k−1}μ(D(a,η))−L ≥ 2^{k−1}(4ρ/η)^{−β}μ(D(a_0,ρ))−L ≥ (L+1)−L > 0.
So Lemma 4 applies to Y for each of these ρ. We use it for ρ_i = 2·4^ir_k, i = 0,1,…,i₁, where i₁ is the largest i with 8ρ_i ≤ R′ (then ρ_{i₁} < d/4). Since |z_0−a_0| ≤ 2ρ_0 and D(a_0,8ρ_i) = D(a_0,2ρ_{i+1}), the strong Markov property shows: a Brownian motion from z_0 leaves D(a_0,R′) before it meets ⋃_{i∈J_{k−1}}D̄(x_i,δ) with probability at most
(1−p_0)^{i₁+1} = (4^{i₁+1})^{−c₁} ≤ (R_k/(16r_k))^{−c₁} = 16^{c₁}(log n)^{−3}
(if no such i exists, then R′ < 16r_k and the right side is > 1). For a far node x_j the function G_{U_k}(·,x_j) is harmonic in U_k∩D(a_0,R′) and zero on ∂U_k. With Lemma 3 on the circle |y−a_0| = R′,
Σ_{j∈J_k far}G_j(x_j) ≤ Σ_{j∈J_k far}G_{U_k}(z_0,x_j) ≤ 16^{c₁}(log n)^{−3}·sup_{|y−a_0|=R′, y∈U_k}S_k(y) ≤ 6·16^{c₁}(log n)^{−3}H.
The sum over k gives (6.1), with C₈ = (C₇+3)/2. ∎

**From z_0 to H.** The function h_m is subharmonic in ℂ̂∖{x_l: l < m}: Δg ≥ 0, −log|w_m| is harmonic there, and h_m has a finite limit at ∞ and is harmonic near ∞. So for m ≥ 1 its supremum over {|z−x_l| ≥ δ for all l < m} is attained on one of the circles |z−x_l| = δ. Let |z−x_l| = δ and v = w_m/(·−x_l). By (2.8) v has no zeros in D̄(x_l,3δ), so −log|v(z)| ≤ max_{|z_0−x_l|=3δ}(−log|v(z_0)|), that is, −log|w_m(z)| ≤ log 3+max_{|z_0−x_l|=3δ}(−log|w_m(z_0)|). With (2.6): h_m(z) ≤ 1+log 3+max_{|z_0−x_l|=3δ}h_m(z_0). By (3.1) and (6.1), and by Lemma 1,
H ≤ C+C(log n)^{C₈}(L+1)^{1/2}+C(log n)^{−2}H ≤ C+C(log n)^{C₈}(H+1)^{1/2}+½H (n ≥ n_0).
Hence
**(6.2)** H ≤ C(log n)^{2C₈} and L ≤ C(log n)^{2C₈}, where C₈ depends only on c_0 and B. ∎

## 7. Proof of Theorem A

Let n ≥ n_0.
1. If z ∈ K and |z−x_j| ≥ n^{−κ} ≥ δ for all j < n, then g(z) = 0 and log|w_n(z)| = b_n−h_n(z) ≥ log‖w_n‖_K−H.
2. Let v = w_n/(·−x_k). By (2.8), log|v| is harmonic in a neighbourhood of D̄(x_k,δ). On the circle |z−x_k| = δ, log|v| = log|w_n|+log(1/δ) ≥ b_n−H. So |w_n′(x_k)| = |v(x_k)| ≥ ‖w_n‖_K·e^{−H}.
3. For z ∈ K with |z−x_k| ≥ δ we have |w_n(z)/(z−x_k)| ≤ ‖w_n‖_K/δ. By the maximum principle in D(x_k,δ), (2.5) and (2.6) the left side is ≤ e‖w_n‖_K/δ on all of K. So |L_{k,n}| ≤ (e/δ)e^{H} on K and Λ_n ≤ e·n^{1+κ₁}·e^{H}.
4. This is the definition of L with (6.2), because κ′ ≥ κ.

By (6.2) all bounds have the form exp(C₁(log n)^{C₂}) and C₁(log n)^{C₂} with C₂ = 2C₈ ≥ 3 and C₁ = C₁(K,τ,κ).

*The remaining n, 3 ≤ n < n_0.* By (2.4), (2.5) and Cauchy's estimate as in (2.7), |x_i−x_k| ≥ σ for i ≠ k < n_0 with σ = σ(K,τ,n_0) > 0. So all quantities in 1–3 are bounded by constants that depend only on K, τ, κ, n_0 (|w_n(z)| ≥ n^{−κn}, |w_n′(x_k)| ≥ σ^{n−1}, ‖w_n‖_K ≤ d^n), and in part 4 the numbers are at most n_0. As log n ≥ log 3 > 1, C(log n)^C ≥ C is as large as we want if C is large. ∎

For n = 2 the last step fails, because C(log 2)^C → 0 for C → ∞; see the correction in Section 1.

## 8. Corollary B and Remark (a)

Let Γ = ∂Ω be a Jordan polygon with the vertices v_1,…,v_N, let πθ_i ∈ (0,2π) be the angle of Ω at v_i, and ϑ_i = 1/θ_i−1 > −1/2.

**(U)** holds with c_0 = 1/2 for every continuum Γ: for a ∈ Γ the continuous function |z−a| takes on Γ all values in [0,max_Γ|z−a|], and the maximum is ≥ d/2. So it takes the value min(r,d/2) ∈ [r/2,r].

**(D).** Let Φ be the conformal map of Ω onto {|w| > 1} with Φ(∞) = ∞. It extends to a homeomorphism of the closures, and μ(E) = |Φ(E)|/2π for E ⊂ Γ. Near v_i the set Ω is a sector of angle πθ_i. The map ξ = (z−v_i)^{1/θ_i} takes this sector to a half-disc, and by the reflection principle Φ, as a function of ξ, extends analytically and injectively to a neighbourhood of 0. Hence dμ/ds is comparable to |z−v_i|^{ϑ_i} on Γ near v_i (s = arc length). In the same way (θ = 1) dμ/ds is continuous and positive on the open sides. So on Γ
(8.1) dμ/ds is comparable to ∏_i|z−v_i|^{ϑ_i}.
Let r₁ > 0 be small, a ∈ Γ, 0 < r ≤ r₁, and let v be a vertex nearest to a, with the exponent ϑ_v. The other vertices have a distance ≥ const from D(a,2r), so their factors in (8.1) are comparable to 1 there.
- If |a−v| ≥ 4r, then |z−v| is comparable to |a−v| on D(a,2r). The length of Γ∩D(a,2r) is at most 4Nr, and that of Γ∩D(a,r) is at least r. So μ(D(a,2r)) ≤ Cμ(D(a,r)).
- If |a−v| < 4r, then D(a,2r) ⊂ D(v,6r), so μ(D(a,2r)) ≤ Cr^{1+ϑ_v} by (8.1), since 1+ϑ_v > 0. For small r₁ the point a lies on a side at v, and D(a,r) contains the segment of length r of this side that starts at a and leads away from v; on its second half r/2 ≤ |z−v| ≤ 5r. So μ(D(a,r)) ≥ c′r^{1+ϑ_v}.

For r₁ < r ≤ d, μ(D(a,r)) ≥ μ(D(a,r₁)) ≥ const > 0 by the two cases. So (D) holds. The hypotheses concern only Γ, so Theorem A applies to every compact K with the outer boundary Γ, for instance to a square and to its boundary. ∎

**Remark (a), τ = 1.** K̂ = ℂ∖Ω is compact with ∂K̂ = Γ ⊂ K, so ‖w_j‖_{K̂} = ‖w_j‖_K. A point z ∈ K∖Γ is an interior point of K̂. For j ≥ 1, w_j is not constant, and |w_j(z)| < ‖w_j‖_K by the strong maximum principle. So x_j ∈ Γ for j ≥ 1. For τ = 1 and x_0 ∈ Γ Theorem A applies, and part 3 (n ≥ 3) is the last sentence of Corollary B, with C depending only on the square. ∎

## 9. Remarks and tests

1. *Where the hypotheses enter.* (U) and (D) give (2.2), hence the Hölder continuity of g and all statements about separation. (D) is used again in Lemma 4 and, essentially, in Section 6: the disc D(a_0,R_k) is larger than D(a_0,r_k) by a power of log n, and it must not have much more mass. The hypothesis x_j ∈ Γ is used in Section 6, where the discs D(a_0,ρ) are centred at a node, and Lemma 4 needs a centre on Γ. The Leja property is used in (2.8) and (3.4) only.
2. *Not trivially true.* For general point sets with (2.8) the bound (3.1) has no analogue, and even with small discrete energy ‖w_n‖_K/c^n can be as large as exp(C√(n log n)) (example of Pritsker, quoted on the sheet). By (3.2) alone one gets exp(C√n·log n).
3. *Check of the mechanism.* In an ultrametric space of the same kind one reference node suffices (the last visited node in the smallest visited ball around z_0): the costs are ≤ 0 except at changes, and there are at most C log n changes. In the plane the harmonic measure of W_j is spread over many nodes, and the ℓ² bound takes the place of this count.
4. *Constants.* C₂ = 2C₈ = C₇+3, C₇ = (C₆+2/α)log₂B, C₆ = 3·log 4/log(1/(1−p_0)). They depend only on c_0 and B. We made no attempt to optimize; polynomial growth is not proved here.
5. *Special cases.* For the circle, a segment and smooth Jordan curves (U) and (D) hold, and stronger results are known (sheet N162). For the square the theorem goes beyond the results on the sheet (exp(C√n·log n)).

**Numerical check** (`code_blind_A/check_inequalities.py`, floating point, not used in the proofs). Leja sequences (τ = 1) on the boundary of a square, n ≤ 200, δ = 10⁻⁹, harmonic measure of the discs by the capacitance matrix. In all 12 runs h_n(z_0) ≤ Σ_jp_j ≤ Σ_jG_j(x_j), where p_j is the exact cost in (3.3); the first inequality is nearly sharp (for instance 19.90 ≤ 20.42). The ℓ² bound of (d) holds, and the identity in the proof of Lemma 3 holds to 9 digits.
For τ = 0.5, 0.1, 0.01 (`check_tau.py`, random τ-Leja sequences with nodes near the threshold, n = 150) h_n(z_0) ≤ Σ_jp_j+log(1/τ)Σ_jq_j holds in all 18 runs. The second term is needed: h_n(z_0) > Σ_jp_j in 7 of the 12 runs with τ ≤ 0.1.
A second script (`lebesgue_square.py`) gives Λ_n for the boundary of the square, for three starting points and n ≤ 800: for example Λ_100 ≈ 28, Λ_400 ≈ 71, Λ_800 ≈ 94 (start in the midpoint of a side), and Λ_n ≤ n in all cases computed. This is far below the bound of Theorem A and suggests polynomial growth.

## 10. Literature (searched after Sections 2–9 were written, from 10:29 PT)

- *General K ⊂ ℂ.* R. Taylor and V. Totik (IMA J. Numer. Anal. 30 (2010)) and V. Totik (J. Approx. Theory 287 (2023)): Λ_n^{1/n} → 1. V. Andrievskii (arXiv:1612.00519) and arXiv:1709.06630 (Theorems 3.7 and 3.9) treat quasiconformal arcs and curves, again with Λ_n^{1/n} → 1. No rate is stated in these results.
- *Real line.* V. Andrievskii and F. Nazarov (arXiv:2111.04607), C. Pouchol (arXiv:2607.01836): polynomial growth. Both use an estimate for points of ℝ.
- *Distribution of Leja points.* I. E. Pritsker (Ark. Mat. 49 (2011)), for Hölder continuous g: errors of order √n·log n for log|w_n| and (n·log n)^{1/2} for smooth test functions (as quoted in `paper/leja-plane`). I found no local discrepancy bound with a power of log n for general K.
- *Point to check.* The automatic summary of one search attributed a bound exp(C(log n)^α) for polygons to the paper of 2010. Its abstract, and its theorem as quoted in arXiv:1111.6418 (Theorem 8), arXiv:1612.00519 and arXiv:1709.06630, contain no rate, so I take this for an error of the summary. I had no access to the full text of the papers of 2010 and 2023.

So Theorem A and Corollary B are new as far as this short search can tell. No result from a copy of this repository appeared or was opened.

## 11. Files

`code_blind_A/check_inequalities.py`, `check_inequalities.txt`: floating-point check of (3.1)–(3.3) and of the identity in Lemma 3 on the boundary of a square. `code_blind_A/check_tau.py`, `check_tau.txt`: the same for τ < 1, with the costs of the changes. `code_blind_A/lebesgue_square.py`, `lebesgue_square.txt`: values of Λ_n. Evidence only; the proofs use no computation.
