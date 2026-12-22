Curated by Paata Ivanisvili

# N108, d = 3: the missing case. Parallelepipeds are isolated among the solutions of Π²K = cK

Constructor report 2, 22 December 2026 (PT). Continues `constructor_A.md` (Theorem 1: prisms over a base that is not a parallelogram). The method is different and is self-contained up to the quoted facts in Section 0. Tests: `code_A/euler_field.py`.

## 0. Claims and quoted facts

**Theorem 2.** There is ε > 0 such that every convex body K ⊂ R³ with Π²K = cK, c > 0, whose Banach–Mazur distance to the cube is less than 1+ε, is a prism.

**Theorem 3 (with Theorem 1).** There are absolute constants ε₀, δ₀ > 0 such that for every solution K ⊂ R³ that is not a prism
(i) the Banach–Mazur distance of K to every prism is at least 1+ε₀; (ii) c ≤ (8−δ₀)|K|.

**Corollary (with the ninth pass).** Modulo GL(3) the set 𝒮 of all solutions that are neither ellipsoids nor prisms is compact (possibly empty). So ellipsoids and prisms are isolated from everything else.

**Proposition 4 (path).** Let K be a solution, but not a prism, and let K be close to a cube. Then P(K) = |ΠK||K|^{−2} changes to first order along an explicit path through K (Section 4). As P is stationary at every solution, there is no such K.

Not claimed: that 𝒮 is empty; explicit constants.

Quoted: (Q1) every solution is an origin-symmetric zonoid; (Q2) if a solution is not a prism, S_K and S_{ΠK} vanish on all great circles (`targets/projection-body-fixed-points-3d`, eighth pass); (Q3) c ≤ 8|K|, equality only for prisms (Saroglou, arXiv:1409.4347, Theorem 1.2); (Q4) ellipsoids are isolated (ninth pass; only for the corollary).

## 1. A formula for 8|K|²−|ΠK| and the variation identity

[a b c] is the determinant. K is a zonoid with even generating measure N, h_K(x) = ∫|x·v|dN(v). A positively homogeneous even function of degree 1 can be integrated against N, and N may be replaced by any measure on R³∖0 that gives the same integrals. For q ∈ R⁴ with Σq_i = 0 let m(q) = min|q_i| if two q_i are positive and two are negative, m(q) = 0 otherwise; 2m(q) = Σ|q_i|−Σ_{k=2}^4|q₁+q_k|. For v₁,…,v₆ put

(1.1) q₁ = [v₂v₃v₄][v₁v₅v₆], q₂ = −[v₁v₃v₄][v₂v₅v₆], q₃ = [v₁v₂v₄][v₃v₅v₆], q₄ = −[v₁v₂v₃][v₄v₅v₆], W(N) = ∫⁶m(q)dN⁶.

**Lemma 1.** 8|K|²−|ΠK| = (64/9)W(N) for every zonoid K ⊂ R³.
*Proof.* By (1.3) of `constructor_A.md`, 8|K|h_K(x)−h_{Π²K}(x) = (16/3)∫⁴m(x·z₁,…,x·z₄)dN⁴ with z₁ = [v₂v₃v₄]v₁, z₂ = −[v₁v₃v₄]v₂, z₃ = [v₁v₂v₄]v₃, z₄ = −[v₁v₂v₃]v₄. Integrate over ⅓S_K(x). S_K is 4 times the image of N² under (v₅,v₆) ↦ v₅×v₆, ⅓∫h_KdS_K = |K|, and ⅓∫h_{Π²K}dS_K = V(K,K,Π²K) = V(ΠK,ΠK,ΠK) = |ΠK|. ∎

Let now Π²K = cK, K not a prism, θ = 8|K|−c > 0. Then |ΠK| = V(K,K,Π²K) = c|K|, so

(1.2) W(N) = (9/64)|K|θ, and ∫⁴m(x·z₁,…,x·z₄)dN⁴ = (3/16)θh_K(x) for all x.

Let ξ be a bounded Borel vector field, ξ(λv) = λξ(v) for λ ∈ R, and let ρ be a bounded even Borel function, homogeneous of degree 0. For small |t| let N_t be given by ∫ΦdN_t = ∫Φ(v+tξ(v))(1+tρ(v))dN(v), K_t its zonoid. A dot denotes d/dt at t = 0.

**Lemma 2.** |K_t| and W(N_t) are differentiable at t = 0, and Ẇ = (9/32)θ·|K|˙.
*Proof.* We have |K_t| = (4/3)∭|[v v' v'']|dN_t³, V(K_t,K_t,K) = (4/3)∭|[v v' v'']|dN_t²dN, |ΠK_t| = (32/3)∫⁶|[v₁×v₂, v₃×v₄, v₅×v₆]|dN_t⁶. By (Q2) N = S_{ΠK}/(2c) vanishes on great circles. So for N-almost all vectors these determinants are not 0 (for the last one: v₁×v₂ and v₃×v₄ are not parallel, p = (v₁×v₂)×(v₃×v₄) ≠ 0, and [p v₅v₆] ≠ 0 for almost all v₅,v₆).
By dominated convergence all three functions are differentiable at 0, and V̇ = (2/3)|K|˙ by symmetry. By Minkowski's inequality cV(K_t,K_t,K) = V(K_t,K_t,Π²K) = V(ΠK,ΠK,ΠK_t) ≥ |ΠK|^{2/3}|ΠK_t|^{1/3}, with equality at t = 0. Hence the derivatives of c³V(K_t,K_t,K)³ and |ΠK|²|ΠK_t| at 0 agree: 3c³|K|²V̇ = c²|K|²|ΠK|˙, that is, |ΠK|˙ = 2c|K|˙. By Lemma 1 (64/9)Ẇ = 16|K||K|˙−2c|K|˙ = 2θ|K|˙. ∎

(1.3) Ẇ = ∫⁶[m'(q;q̇)+m(q)Σ_{i≤6}ρ(v_i)]dN⁶, where m'(q;·) is the one-sided directional derivative. Here m' ≥ 0 if m(q) = 0, and if m(q) > 0, then m'(q;q̇) is the minimum of sgn(q_i)q̇_i over the i with |q_i| = m(q).

So a solution that is not a prism cannot have a variation with Ẇ ≥ c₁θ and |K|˙ small. We construct one near the cube. The idea: near the cube each q_i is a product of two determinants, these are almost homogeneous under a suitable scaling of the small deviations, and all relevant q_i have a degree ≥ 1.

## 2. Notation near the cube

Suppose that Theorem 2 is false. Then there are solutions K_j, not prisms, with K_j → K₀ = [−1,1]³ after linear maps. N_j → N₀ = ½Σ(δ_{e_i}+δ_{−e_i}), |K_j| → 8, θ_j → 0, θ_j > 0. The index j is suppressed.
*Normalized vectors.* Divide v by its component of largest modulus (the first one, if there are several). The vectors with v_i = 1 form region i. They are written

(1,a₂,a₃), (b₁,1,b₃), (c₁,c₂,1); X_ij denotes the component j of a vector of region i (so X₁₂ = a₂, X₂₁ = b₁, …), |X_ij| ≤ 1.

N̂ is the image of |v|_∞N on the normalized vectors; it replaces N. Each region has mass 1+o(1), and N̂{|X| > r} → 0 for every r > 0. All integrals below are with respect to N̂.
ϑ ∈ (0,10⁻³) is fixed at the end. C is an absolute constant, C_ϑ depends on ϑ, and o(1) → 0 as j → ∞ for fixed ϑ. All three may change from line to line.
𝔠_i: vectors of region i with max|X| ≤ 2ϑ. *Small* vectors: max|X| ≤ ϑ/2. All others are *large*. Let (ij) = ∫_{𝔠_i}|X_ij|, η = Σ_{i≠j}(ij) = o(1).
o(v) = min_l|v_l|. A large vector w has a component 1, a middle component s, ϑ/2 < |s| ≤ 1, and a component of modulus o(w); if this is the component i (i not the region of w), then w ∈ E_i. The mass of all large vectors is o(1). The pair (kl) is *off i* if i ∈ {k,l}.
Pairs (ij),(ik) and pairs (ij),(kj) with different i,j,k are called adjacent. Let

T_A = (13)(32)+(32)(21)+(21)(13), T_B = (12)(23)+(23)(31)+(31)(12).

## 3. A priori estimates

**Lemma 3.** Let u₁,u₂,u₃ be vectors with |u_i| ≤ 2, |[u₁u₂u₃]| ≥ δ, v = Σy_iu_i, |v| ≤ 2. If R ≥ R(δ), then M_R(v,u₁,u₂,u₃) := ∫_{|x|≤R}m(x·z₁,…,x·z₄)dx ≥ c(δ)min_i|y_i|.
*Proof.* Up to order and a common sign, z = D(v,−y₁u₁,−y₂u₂,−y₃u₃), D = [u₁u₂u₃]. Let |y₃| be the smallest. For all x with (sgn y_i)x·u_i ∈ [1,1.2], i = 1,2, and (sgn y₃)x·u₃ ∈ [−1.2,−1] we have x·v ≥ |y₁|+|y₂|−1.2|y₃| ≥ 0.8|y₃|; so the pattern of signs is (+,−,−,+) (times sgn D) and m ≥ 0.8δ|y₃|. These x form a parallelepiped of volume (0.2)³/|D| in a ball |x| ≤ R(δ). (If some y_i = 0, there is nothing to prove.) ∎

By (1.2) ∫⁴M_R dN̂⁴ ≤ C_Rθ. M_R is symmetric in the four vectors.
*Choice of the axes.* Let r_j → 0 so slowly that the vectors of region i with |X| ≤ r_j still have mass 1+o(1). For u₁,u₂,u₃ among these vectors, u_i in region i, consider ∫M_R(v,u₁,u₂,u₃)dN̂(v) and ∬M_R(v,v',u_k,u_l)dN̂² for k<l, for R = R₁ (absolute) and R = R₂(ϑ). Their averages over (u₁,u₂,u₃) are at most C_Rθ. By Markov's inequality there is a triple with all eight values at most 20C_Rθ. Apply the linear map g → 1 with gu_i = e_i.
(θ is multiplied by |det g|, and M_R(gv₁,…,gv₄) ≤ 2M_{2R}(v₁,…,v₄); so we start with 2R.) From now on

(3.1) ∫M(v,e₁,e₂,e₃)dN̂(v) ≤ Cθ, ∬M(v,v',e_k,e_l)dN̂² ≤ Cθ for M = M_{R₁}, and the same with C_ϑ for M = M_{R₂}.

**Lemma 4.** (a) ∫o(v)dN̂(v) ≤ Cθ over all v.
(b) For {i,j,k} = {1,2,3}: ∫∫_{𝔠_i×𝔠_i}min(|X_ij(v)|,|X_ik(v')|) ≤ Cθ, ∫∫_{𝔠_i×𝔠_i}min(|X_ij(v)−X_ij(v')|,|X_ik(v)−X_ik(v')|) ≤ Cθ, ∫∫_{𝔠_i×𝔠_k}min(|X_ij(v)|,|X_kj(v')|) ≤ Cθ. Hence adjacent products are small: (ij)(ik) ≤ Cϑθ, (ij)(kj) ≤ Cϑθ.
(c) (ik)(kj) ≤ Cθ. (d) N̂(E_i)(kl) ≤ C_ϑθ if (kl) is off i; N̂(E_i)N̂(E_k) ≤ C_ϑθ if i ≠ k. (e) min(T_A,T_B) ≤ Cϑθ.
(f) Let A(s) = ∫_{𝔠₁}min(s,|a₃|), B(s) = ∫_{𝔠₂}min(s,|b₃|). Then ∫_{E₃}min(A(o(w)),B(o(w)))dN̂(w) ≤ CθN̂(E₃)^{1/3} = o(θ).

*Proof.* (a) Lemma 3 with u_i = e_i, y = v.
(b) Let i = 1. By (a) ∫_{𝔠₁}min(|a₂|,|a₃|) ≤ Cθ. As v' = v+(a₂'−a₂)e₂+(a₃'−a₃)e₃, Lemma 3 gives min(|a₂'−a₂|,|a₃'−a₃|) ≤ CM(v,v',e₂,e₃). Let r = min(|a₂|,|a₃'|). If |a₃| ≥ r/2, then min(|a₂|,|a₃|) ≥ r/2; if |a₂'| ≥ r/2, then min(|a₂'|,|a₃'|) ≥ r/2; otherwise |a₂'−a₂|, |a₃'−a₃| ≥ r/2. This gives the first two claims.
For the third let v = (1,a₂,a₃), v' = (b₁,1,b₃), |b₃| ≤ |a₃| (the other case is symmetric). The four vectors z of the quadruple e₁,v,e₂,v' are ±((b₃−a₃b₁)e₁, −b₃v, (a₂b₃−a₃)e₂, a₃v'). If |b₃| ≥ 2|a₃b₁|, then for |x_l| ∈ [1,1.2] the first two numbers x·z have opposite signs and the last two, too, and all moduli are at least 0.4|b₃|; so |b₃| ≤ CM(e₁,v,e₂,v'). If |b₃| < 2|a₃b₁| ≤ |b₁|, then |b₃| = min(|b₁|,|b₃|) = o(v'). Use (3.1) and (a).
The products: |X||X'| = max·min ≤ 2ϑ·min.
(c) Let v = (1,a₂,a₃), v' = (c₁,c₂,1). As v = (1−a₃c₁)e₁+(a₂−a₃c₂)e₂+a₃v', Lemma 3 gives min(|a₂−a₃c₂|,|a₃|) ≤ CM(v,v',e₁,e₂). As |a₃c₂| ≤ |a₃|, we get |a₃c₂| ≤ min(|a₃|,|a₂|)+min(|a₃|,|a₂−a₃c₂|). So (13)(32) ≤ Cθ; the other products are the same up to the names of the axes.
(d) Let i = 3, w ∈ E₃; |w₁|,|w₂| ≥ ϑ/2. *(13):* for v = (1,a₂,a₃) ∈ 𝔠₁ the coordinates of w in the basis v,e₂,e₃ are w₁, w₂−w₁a₂, w₃−w₁a₃. If |a₂| ≤ ϑ/8, the first two are at least 3ϑ/8 in modulus, so |w₃−w₁a₃| ≤ C_ϑM and |a₃| ≤ C_ϑ(o(w)+M). If |a₂| > ϑ/8, then |a₃| ≤ 16min(|a₂|,|a₃|) = 16·o(v). *(23)* is symmetric.
*(31),(32):* for v = (c₁,c₂,1) ∈ 𝔠₃ we have v = (c₂/w₂)w+(c₁−w₁c₂/w₂)e₁+(1−w₃c₂/w₂)e₃ and v = (c₁/w₁)w+(c₂−w₂c₁/w₁)e₂+(1−w₃c₁/w₁)e₃. Let |c₁| ≥ |c₂|. If |c₂| ≥ (ϑ/4)|c₁|, then |c₁| ≤ C_ϑo(v); otherwise |c₂−w₂c₁/w₁| ≥ (ϑ/4)|c₁|, and the second representation gives |c₁| ≤ C_ϑM. The case |c₂| ≥ |c₁| is symmetric.
*Two large vectors:* let w ∈ E₃, w' ∈ E₂. By (a) we may assume o(w),o(w') ≤ ϑ³. In the basis w,e₂,e₃ the coordinates of w' are w₁'/w₁, w₂'−w₂w₁'/w₁, w₃'−w₃w₁'/w₁, with moduli at least ϑ/2, ϑ²/8, ϑ/4. So M ≥ c(ϑ). The other cases are the same up to the names of the axes.
(e) A product of one term of T_A and one term of T_B is a product of two adjacent products, e.g. (13)(32)·(12)(23) = (13)(23)·(32)(12), (13)(32)·(23)(31) = (13)(23)·(32)(31), (13)(32)·(31)(12) = (13)(12)·(32)(31); the six others follow by the cyclic permutation. So T_AT_B ≤ 9(Cϑθ)².
(f) Let A = A(s), B = B(s). As N̂(𝔠₁) ≤ 2, A ≤ A/2+sN̂{|a₃| > A/4}, so N̂{|a₃| > A/4} ≥ A/(2s); the same for B. By (b) Cθ ≥ ¼min(A,B)·AB/(4s²), so min(A,B) ≤ C(θs²)^{1/3}. By Hölder's inequality and (a) the integral is at most Cθ^{1/3}(∫o)^{2/3}N̂(E₃)^{1/3}. ∎

The exchange of the coordinates 1 and 2 exchanges T_A and T_B. So we may assume, along a subsequence, **T_B ≤ Cϑθ**.

## 4. The variation

Let σ(t) = t for |t| ≤ ϑ/2, σ(t) = 2(1−|t|/ϑ)t for ϑ/2 ≤ |t| ≤ ϑ, σ(t) = 0 for |t| ≥ ϑ; |σ(t)| ≤ |t|, σ has the Lipschitz constant 2; χ(t) = σ(t)/t.

*Small vectors:* ρ = 0, and ξ(1,a₂,a₃) = 0, ξ(b₁,1,b₃) = (b₁,0,b₃), ξ(c₁,c₂,1) = (c₁,0,0).
*Large vectors:* ρ = 5, and
E₁: ξ(w₁,1,s) = (w₁,0,σ(s)), ξ(w₁,s,1) = (w₁,0,0); E₂: ξ(1,w₂,s) = 0, ξ(s,w₂,1) = (σ(s),0,0);
E₃: ξ(1,s,w₃) = (0,0,κw₃), ξ(s,1,w₃) = (σ(s),0,κw₃), where κ = 1 if A(|w₃|) ≤ B(|w₃|), and otherwise κ = 0 for (1,s,w₃), κ = χ(s) for (s,1,w₃).

|K|˙ = O(∫(|ξ|+ρ)dN̂) = o(1), because η = o(1), ∫o(v) ≤ Cθ and the mass of the large vectors is o(1).

## 5. Determinants of three small vectors

Ḋ is the derivative of a determinant D. Δ is the difference of a component for v' and v; [a,a'] = a₂a₃'−a₃a₂', [b,b'] = b₃b₁'−b₁b₃', [c,c'] = c₁c₂'−c₂c₁'. Then

v₁×v₁' = ([a,a'],−Δa₃,Δa₂), v₂×v₂' = (Δb₃,[b,b'],−Δb₁), v₃×v₃' = (−Δc₂,Δc₁,[c,c']),

(5.1) |Ḋ−d·D| ≤ e(D), where the *degree* d and the error e are:

| D (v_i in region i) | value | d | e(D) |
|---|---|---|---|
| [v₁v₁'v₃] | Δa₂−c₂Δa₃+c₁[a,a'] | 0 | abs. value of c₁[a,a'] |
| [v₁v₁'v₂] | −Δa₃+b₃Δa₂+b₁[a,a'] | 0 | b₃Δa₂, b₁[a,a'] |
| [v₂v₂'v₃] | −Δb₁+c₁Δb₃+c₂[b,b'] | 1 | c₁Δb₃, c₂[b,b'] |
| [v₂v₂'v₁] | Δb₃−a₃Δb₁+a₂[b,b'] | 1 | a₂[b,b'] |
| [v₃v₃'v₂] | Δc₁−b₁Δc₂+b₃[c,c'] | 1 | b₃[c,c'] |
| [v₃v₃'v₁] | −Δc₂+a₂Δc₁+a₃[c,c'] | 0 | a₂Δc₁, a₃[c,c'] |
| three vectors of region 1, 2, 3 | | 0, 2, 1 | 0 |

(If several expressions are listed, e is the sum of their absolute values.) For one vector of each region D = 1−a₂b₁−a₃c₁−b₃c₂+a₂b₃c₁+a₃b₁c₂, |D−1| ≤ Cϑ², |Ḋ| ≤ Cϑ²; we put d = 0, e = 0 and note |Ḋ| ≤ Cϑ|D|.
By Lemma 4(b) and T_B ≤ Cϑθ, **∭e(D) ≤ Cϑθ** in all cases: b₃Δa₂, c₁Δb₃, a₂Δc₁ give T_B, and the integrals of [a,a'], [b,b'], [c,c'] are at most twice the adjacent products (12)(13), (21)(23), (31)(32).

## 6. Determinants that contain large vectors

**Lemma 5.** For every determinant D of three vectors, at least one of which is large, |Ḋ| ≤ 2|D|+e(D), where the integral of e(D) over all such triples is at most (Cϑ+o(1))θ.

*Proof. One large vector w ∈ E_i and two small vectors v,v'.* D = w·(v×v'), with the vector products of Section 5 and v₁×v₂ = (a₂b₃−a₃, a₃b₁−b₃, 1−a₂b₁), v₁×v₃ = (a₂−a₃c₂, a₃c₁−1, c₂−a₂c₁), v₂×v₃ = (1−b₃c₂, b₃c₁−b₁, b₁c₂−c₁).
The following monomials are *negligible*: (n1) those with the factor w_i (|w_i| = o(w)) and at least one component of a small vector; by Lemma 4(a) their integrals are at most Cηθ = o(θ); (n2) those with two components X_kl, X_k'l' of small vectors, one of which is off i; by Lemma 4(d) their integrals are at most C_ϑηθ = o(θ). One checks in the lists above that every monomial without the factor w_i and with two small components is of this kind (if both components were not off i, all three vectors would lie in the plane e_i^⊥ up to negligible terms, and the determinant would contain w_i or an off-component). The derivative of a negligible monomial is at most 3 times its modulus.
Let M be the sum of the other monomials. We show |Ṁ| ≤ 2|M|+(errors), where the errors are of three kinds: *(T)* |σ(s)X| with a product of the type T_B; here |s| ≤ ϑ, so w ∈ 𝔠_l, and the integral is at most CT_B; *(m)* min(|Δc₁|,|Δc₂|) for w ∈ E₃, with an integral at most CN̂(E₃)θ = o(θ) by Lemma 4(b); *(κ)*, see below. The lines give M → Ṁ for the pairs (12),(13),(23),(11'),(22'),(33') of regions of v,v'.

w = (w₁,1,s) ∈ E₁: s−b₃ → σ(s)−σ(b₃); −1+sc₂ → σ(s)c₂; w₁−b₁−sc₁ → M−σ(s)c₁ (T: (23)(31)); −Δa₃+sΔa₂ → σ(s)Δa₂ (T: (23)(12)); −sΔb₁ → −(s+σ(s))Δb₁; Δc₁ → Δc₁.
w = (w₁,s,1) ∈ E₁: 1−sb₃ → −sb₃; −s+c₂ → 0; w₁−sb₁−c₁ → M; −sΔa₃+Δa₂ → 0; −Δb₁ → M; sΔc₁ → M.
w = (1,w₂,s) ∈ E₂: s−a₃ → 0; a₂−w₂+sc₂ → 0; 1−sc₁ → −sc₁; sΔa₂ → 0; Δb₃−sΔb₁ → M; −Δc₂ → 0.
w = (s,w₂,1) ∈ E₂: 1−sa₃ → −σ(s)a₃; sa₂−w₂+c₂ → σ(s)a₂ (T: (31)(12)); s−c₁ → σ(s)−σ(c₁); Δa₂ → 0; sΔb₃−Δb₁ → M+σ(s)Δb₃ (T: (31)(23)); −sΔc₂ → −σ(s)Δc₂.
w = (1,s,w₃) ∈ E₃: (κ); a₂−s → 0; 1−sb₁ → −sb₁; −sΔa₃ → 0; Δb₃ → M; −Δc₂+sΔc₁ → sΔc₁ (m).
w = (s,1,w₃) ∈ E₃: (κ); sa₂−1 → σ(s)a₂; s−b₁ → σ(s)−σ(b₁); −Δa₃ → 0; sΔb₃ → (s+σ(s))Δb₃; −sΔc₂+Δc₁ → −σ(s)Δc₂+Δc₁ = χ(s)M+(1−χ(s))Δc₁ (m).

In all lines without a mark |Ṁ| ≤ 2|M|, because σ has the Lipschitz constant 2, |σ(s)| ≤ |s|, and terms like sb₃ are at most ϑ ≤ |M| if M contains ±1. In the lines (m) we use both sΔc₁ and M+Δc₂, resp. χM+(1−χ)Δc₁ and M+(1−χ)sΔc₂.
*(κ):* the pair (12) for w ∈ E₃: M = w₃−u−y with u = w₂b₃, y = w₁a₃; Ṁ = κw₃−u−τy with τ = 0 for (1,s,w₃), τ = χ(s) for (s,1,w₃), and κ ∈ {1,τ}. If κ = 1, then Ṁ = M+(1−τ)y = τM+(1−τ)(w₃−u), so |Ṁ| ≤ |M|+min(|a₃|,|w₃|)+min(|a₃|,|b₃|); the integral of the error over v,v' is at most C(A(o(w))+θ), and A ≤ B at o(w).
If κ = τ, then Ṁ = τM−(1−τ)u = M−(1−τ)(w₃−y), so |Ṁ| ≤ |M|+min(|b₃|,|w₃|)+min(|b₃|,|a₃|), with an integral at most C(B(o(w))+θ), and B < A at o(w). By Lemma 4(b),(f) the integral over w ∈ E₃ is at most o(θ).
Together: |Ḋ| ≤ |Ṁ|+3|negligible| ≤ 2|D|+5|negligible|+errors.

*Two large vectors w,w' and a small vector v of region l.* Let w ∈ E_i, w' ∈ E_k. If i ≠ k, let D° be the determinant with w_i, w'_k and the X-components of v replaced by 0. It is one product of components (or 0), so |Ḋ°| ≤ 2|D°|; and D−D° and its derivative are at most C(o(w)+o(w')+|X(v)|), with an integral at most C(N̂(large)∫o+N̂(E_i)N̂(E_k)η) = o(θ).
If i = k and l = i, then D is the 2×2 determinant D° of the components ≠ i of w,w', plus terms at most C(o(w)+o(w'))|X(v)|. For vectors of the same region D° = ±(s−s') and Ḋ° = ±(σ̃(s)−σ̃(s')) with σ̃ = σ or σ̃ = 0; for vectors of different regions D° = ±(1−ss') and Ḋ° = ∓σ(s)s' or 0, where |s| ≤ ϑ if σ(s) ≠ 0. So |Ḋ°| ≤ 2|D°|.
If i = k and l ≠ i, then |D|, |Ḋ| ≤ C(o(w)+o(w')+|X_li(v)|), and (li) is off i; the integral is at most C(N̂(E_i)∫o+N̂(E_i)²(li)) = o(θ) by Lemma 4(a),(d).
*Three large vectors.* If all are in E_i, |D|,|Ḋ| ≤ CΣo(·), with an integral o(θ). If not, the measure of these triples is at most C_ϑθN̂(large) = o(θ) by Lemma 4(d). ∎

## 7. Conclusion

Let q_i = ±DD' be as in (1.1), |D|,|D'| ≤ 6, and let i be an index with |q_i| = m(q) > 0. Let ê be the sum of e(D) over all triples from v₁,…,v₆; ∫⁶ê ≤ (Cϑ+o(1))θ.

*(A) At least one of the six vectors is large.* By Lemma 5 and (5.1), sgn(q_i)q̇_i ≥ −4m−Cê. As Σρ ≥ 5, the integrand in (1.3) is at least m−Cê.
*(B) All six are small.* By (5.1) sgn(q_i)q̇_i ≥ (d+d'−Cϑ)m−Cê ≥ −Cϑm−Cê.
*(C) All six are small, v₅ in region 2, v₆ in region 3 (or conversely).* We claim that the integrand is at least (1−Cϑ)m−Cê, except for a set of 6-tuples on which the integral of m is at most Cϑθ. Indeed, [v_iv₅v₆] has degree 1 if v_i is in region 2 or 3. If v_i is in region 1 and d+d' = 0, then by the table the regions of the three other vectors among v₁,…,v₄ are (1,2,3), (1,1,2), (1,1,3), (1,3,3) or (1,1,1).
 – (1,2,3): then |q_i| ≥ ½, but for the vector of region 2 |q| ≤ Cϑ. So i is not a minimal index.
 – (1,1,2), (1,1,3), (1,1,1): then m ≤ C|[v v'v'']| for three of the vectors, all in region 1; the integral is at most C(12)(13) ≤ Cϑθ.
 – (1,3,3): v₁,v₁',v₃,v₃'. Then m ≤ |[v₁v₁'v₃']|·|[v₃v₅v₆]|, where the two factors contain different vectors. The integral is at most C((12)+(13)(32)+(12)(13))((31)+(21)(32)+(31)(32)). Here (12)(31) ≤ T_B; (13)(32)·(21)(32) ≤ Cθϑ by Lemma 4(c); all other products contain an adjacent product. So it is at most Cϑθ.

By (1.2) and h_K(v₅×v₆) = 1+O(ϑ)+o(1), the integral of m over all 6-tuples with v₅,v₆ small, one in region 2 and one in region 3, is 2·(3/16)θ(1+O(ϑ)+o(1)). In these 6-tuples the integrand of (1.3) is at least (1−Cϑ)m−Cê up to the exceptional set, also if one of v₁,…,v₄ is large, by (A). In all other 6-tuples it is at least −Cϑm−Cê. As W ≤ 2θ,

Ẇ ≥ (3/8)θ−(Cϑ+o(1))θ.

Fix ϑ so small that Cϑ < 1/8. By Lemma 2 and Section 4 Ẇ = (9/32)θ|K|˙ = o(θ). For large j this is a contradiction, because θ > 0. ∎ (Theorem 2, Proposition 4)

*Proof of Theorem 3 and the corollary.* The space of zonoids with interior points modulo GL(3) is compact, the set of prisms is closed in it, and limits of solutions are solutions. If (i) fails for all ε₀, there are solutions K_j, not prisms, that converge to a prism, against Theorem 1 or Theorem 2. If (ii) fails, there are solutions K_j, not prisms, with c_j/|K_j| → 8; a limit is a solution with c = 8|K|, a prism by (Q3), against (i). A limit of elements of 𝒮 is a solution; by (i) it is not a prism, and by (Q4) it is not an ellipsoid. ∎

## 8. Remarks

1. *The path.* It scales the deviations b₁,b₃,c₁ from the cube. Modulo the linear maps diag(t^{p₁},t^{p₂},t^{p₃}) this is the same as scaling a₃,b₁,c₂ with t and a₂,b₃,c₁ with t². The reason for the two different degrees is the first-order effect of Π²: a₂ is reproduced as a₂'+(a₃−a₃')c₂, so a₂ has the size of the product a₃c₂.
2. *Why the preprint on Petty's inequality does not give this.* It contains no path (see `NOTE.md`); the path here is found from Lemma 1, that is, from the exact form of Saroglou's upper bound, not from the lower bound.
3. *Consequences for the classification.* The strictly convex solutions other than ellipsoids, if there are any, form a compact set modulo GL(3), and for them c/|K| ≤ 8−δ₀. If Petty's inequality in R³ with its equality case is used (unrefereed preprint, checked in `NOTE.md`), also c/|K| ≥ 3π²/4+δ₁ with some δ₁ > 0.
4. *Dimension d ≥ 4:* Lemma 1 needs the inequality Π²K ⊂ 2^d|K|^{d−2}K with an explicit nonnegative remainder, which is not known (Saroglou's Conjecture 1.3).

## 9. Tests (`code_A/euler_field.py`, `euler_field.txt`; evidence only)

(1) Lemma 1 for a random zonotope with 7 segments: 7426.371587235 on both sides. (2) Random small vectors with a₃,b₁,c₂ ~ ε, a₂,b₃,c₁ ~ ε²: for v₅,v₆ in the regions 2 and 3 the derivative of ∫m along the field is 1.0004 times ∫m at ε = 10⁻³, for every type of (v₁,…,v₄) at least 1 up to 10⁻⁸; for the other v₅,v₆ it is 0.49 times ∫m. (3) The table of Section 6 for 2·10⁵ random vectors on many scales, with and without coincidences: (|Ḋ|−2|D|)/(error terms) ≤ 1.

## 10. Proposed text for the sheet N108 (only after the checks of both reports)

*Status line:* "In ℝ³ every prism and every ellipsoid is isolated from all other solutions; the remaining solutions, if there are any, are strictly convex and smooth and form a compact set modulo linear maps, with c ≤ (8−δ₀)|K|. Open: whether every strictly convex solution in ℝ³ is an ellipsoid; for d ≥ 4, the classification beyond polytopes and bodies of revolution."
*New item:* "**Prisms are isolated.** There is an absolute ε₀ > 0 such that every solution in ℝ³ with a Banach–Mazur distance less than 1+ε₀ to some prism is a prism."
