Curated by Paata Ivanisvili

# N017, Part B2: tests on indicators only for kernels WITH zeros (one Riesz transform, every symbol Ω ≢ 0), one measure doubling, the other arbitrary, all 1 < p < ∞. Status of the case of two arbitrary measures

Constructor A. Written Wednesday 30 December 2026. [A] = `constructor_A.md` (frozen, md5 b27c3016…), [B] = `constructor_B.md` (frozen, md5 668714fa…). Notation (cubes, k_{a,b}, T_{a,b}, χ, 𝒯_p, 𝒯*_{p′}, 𝒜, classes 𝒦(C₀,C₁,…)) as in [A], Section 0.

## B2.0. Claims

**Weak non-degeneracy.** A kernel k ∈ 𝒦(C₀,C₁,…) (values in ℂ or ℂ^m) satisfies (WN) if there are c₀ > 0, C₂ ≥ 1 such that for every z ∈ ℝⁿ and s > 0 there are points x′, y′ with
  s ≤ |x′−z| ≤ C₂s, |k(x′,z)| ≥ c₀s^{−n}, s ≤ |y′−z| ≤ C₂s, |k(z,y′)| ≥ c₀s^{−n}. (WN)
So k may vanish on large sets. *Every* kernel k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n} with Ω ∈ C^∞(S^{n−1}), Ω ≢ 0, satisfies (WN): if Ω(θ₀) ≠ 0, take x′ = z+sθ₀, y′ = z−sθ₀. Examples: each single Riesz transform R_i, Riesz transforms of every order, symbols with one-sided zeros, with zeros of infinite order, or that vanish on open sets.

A measure w ≠ 0 is *doubling* if w(2R) ≤ D w(R) for all cubes R (2R concentric).

> **Theorem B4.** Let 1 < p < ∞, k ∈ 𝒦(C₀,C₁,…) with (WN), let one of the measures σ, w be doubling and the other one an ARBITRARY locally finite positive measure. Then
>   sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≈ sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})),
> with constants that depend only on n, p, m, D, c₀, C₂, C₀, C₁, …. So the quadratic tests on INDICATORS of cubes characterize boundedness (for p = 2: one cube at a time), although k may have arbitrary zeros. Moreover the quadratic A_p condition [A], (0.2), is then necessary.

> **Corollary B5.** For each single Riesz transform R_i and for every symbol Ω ∈ C^∞(S^{n−1}), Ω ≢ 0, for all n and all 1 < p < ∞, and all pairs σ, w one of which is doubling: the operator is bounded from L^p(σ) to L^p(w) if and only if the quadratic tests on 1_R hold for T and T*.

> **Proposition B6 (p = 2, one Riesz transform).** Let k(x,y) = (x_i−y_i)/|x−y|^{n+1}, and let for one of the two measures, say w,
>   inf_{c∈ℝ}∫_R|x_i−c|²dw(x) ≥ c₁ℓ(R)²w(R) for all cubes R; (V_i)
> the other measure is arbitrary. Then sup_{a,b}‖T_{a,b}‖_{L²(σ)→L²(w)} is comparable with the best constant in the tests, uniform in a, b,
>   ‖T_{a,b}(1_Rq)‖_w ≤ C‖1_Rq‖_σ, ‖T*_{a,b}(1_Rq)‖_σ ≤ C‖1_Rq‖_w for all cubes R and all q(x) = α+βx_i, α, β ∈ ℂ.
> (V_i) holds for doubling w, but also for example for the length measure on a line parallel to the x_i-axis.

> **Proposition B7 (obstruction for the method).** The core theorem of [A] becomes false if its size condition is only required "in total" (precise statement in B2.4). For one Riesz transform and two arbitrary measures the A₂ condition 𝒜_P of [B] gives the size only in total.

*Not claimed:* one Riesz transform with two arbitrary measures and tests on 1_R, (y_i−c_i)1_R only. See B2.5. (With tests on polynomials of degree ≤ n+2 this is Corollary B2 of [B].)

## B2.1. Facts on doubling measures

C may depend on D. (D1) w(R) > 0 for all cubes, w has no point masses ([S], Section 7: a point mass would give infinitely many disjoint cubes in a bounded set with masses bounded below), and w(Q′) ≤ C(D,M)w(Q) if Q ⊂ Q′, ℓ(Q′) ≤ Mℓ(Q).
(D2) *Reverse doubling.* w(4R) ≥ (1+D^{−3})w(R). Indeed, let R have centre c and side ℓ and R₁ = R+(3/2)ℓe₁. Then R₁ ⊂ 4R, R₁∩R = ∅, R ⊂ 8R₁, so w(R) ≤ D³w(R₁) and w(4R) ≥ w(R)+w(R₁). Hence w(R) ≤ C2^{−εj}w(2^jR), j ≥ 0, ε = ε(D) > 0.
(D3) *Fefferman–Stein.* Let M_wF(x) = sup_{Q∋x}w(Q)^{−1}∫_Q|F|dw. For 1 < q, r < ∞: ‖(Σ_i(M_wh_i)^q)^{1/q}‖_{L^r(w)} ≤ C‖(Σ_i|h_i|^q)^{1/q}‖_{L^r(w)} (classical; ℝⁿ with a doubling measure is a space of homogeneous type).

## B2.2. Proof of Theorem B4

Necessity: [A], Section 0 (Marcinkiewicz-Zygmund). Let K₁ = sup_{a,b}(𝒯_p(T_{a,b})+𝒯*_{p′}(T_{a,b})) < ∞. By [A], Theorem 1 (for the components of k_{a,b}, which lie in one class 𝒦(C₀′,C₁′,…)) it is enough to show 𝒜 ≤ CK₁. The hypotheses, 𝒜 and K₁ are symmetric under (T,σ,w,p) ↔ (T*,w,σ,p′); so let w be doubling and σ arbitrary. Fix a finite family of cubes R_i and numbers a_i.

**First half of (0.2).** *Claim:*
  ‖(Σ_i|a_i|²σ(R_i)²(ℓ(R_i)+|x−c_{R_i}|)^{−2n})^{1/2}‖_{L^p(w)} ≤ CK₁‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)}. (1)
Let |x| ≤ ϱ, R = R_i, s = Λ₀(ℓ(R)+|x−c_R|). By (WN) with z = c_R there is x′ with s ≤ |x′−c_R| ≤ C₂s, |k(x′,c_R)| ≥ c₀s^{−n}. Let Q′ be the cube with centre x′ and side δs. If ξ ∈ Q′, y ∈ R, then, for δ and Λ₀^{−1} small, all points of the segments that are used have distance ≥ s/2 from each other, and
  |k(ξ,y)−k(x′,c_R)| ≤ |k(ξ,y)−k(ξ,c_R)|+|k(ξ,c_R)−k(x′,c_R)| ≤ C(ℓ(R)+δs)s^{−n−1} ≤ C(Λ₀^{−1}+δ)s^{−n} ≤ ½c₀s^{−n}.
Choose Λ₀, δ in this way; they depend only on n, c₀, C₁. All distances |ξ−y| that occur (|x| ≤ ϱ, all i) lie in a compact subset of (0,∞); so for one small a and one large b we have k_{a,b} = k there, and
  |T_{a,b}1_R(ξ)| ≥ |k(x′,c_R)|σ(R)−½c₀s^{−n}σ(R) ≥ ½c₀s^{−n}σ(R), ξ ∈ Q′.
The cube Q with centre x′ and side 4(C₂+1)s contains Q′ and x, because |x−x′| ≤ |x−c_R|+C₂s ≤ (1+C₂)s. By (D1) w(Q) ≤ Cw(Q′). Therefore
  σ(R)(ℓ(R)+|x−c_R|)^{−n} = Λ₀ⁿs^{−n}σ(R) ≤ Cw(Q)^{−1}∫_{Q′}|T_{a,b}1_R|dw ≤ CM_w(T_{a,b}1_R)(x).
By (D3) (q = 2, r = p) and the test (0.1) of [A] for this T_{a,b} the left side of (1), restricted to |x| ≤ ϱ, is ≤ CK₁‖…‖_{L^p(σ)}. Let ϱ → ∞.

**Second half of (0.2).** *Claim:*
  ‖(Σ_i|a_i|²w(R_i)²(ℓ(R_i)+|y−c_{R_i}|)^{−2n})^{1/2}‖_{L^{p′}(σ)} ≤ CK₁‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^{p′}(w)}. (2)
Let |y| ≤ ϱ. For each i let j = j_i(y) ≥ 0 be the integer with 2^jℓ(R_i) ≤ ℓ(R_i)+|y−c_{R_i}| < 2^{j+1}ℓ(R_i), and s = 2^jℓ(R_i). By (WN) with z = y there is x′ with s ≤ |x′−y| ≤ C₂s, |k(x′,y)| ≥ c₀s^{−n}. Let G_{i,j} be the half-open cube with centre c_{R_i} and side 2(C₂+4)2^jℓ(R_i). It contains R_i and x′, since |x′−c_{R_i}| ≤ (C₂+2)s. Divide G_{i,j} into Mⁿ equal half-open cubes S, M = M(n,c₀,C₁,C₂) so large that |k(ξ,y)−k(x′,y)| ≤ ½c₀s^{−n} for ξ in the cube S that contains x′. For this S, and for one small a and one large b (common for all i and |y| ≤ ϱ), by (D1)
  |T*_{a,b}1_S(y)| ≥ ½c₀s^{−n}w(S) ≥ cs^{−n}w(G_{i,j}).
With λ_{i,j} = w(R_i)/w(G_{i,j}) we get w(R_i)(ℓ(R_i)+|y−c_{R_i}|)^{−n} ≤ s^{−n}w(R_i) ≤ Cλ_{i,j}(Σ_{S⊂G_{i,j}}|T*_{a,b}1_S(y)|²)^{1/2}, j = j_i(y). So, by the triangle inequality and the quadratic test for T*_{a,b} (the S with fixed i, j are a partition of G_{i,j}), the left side of (2), restricted to |y| ≤ ϱ, is at most
  CΣ_{j≥0}‖(Σ_iΣ_{S⊂G_{i,j}}|a_i|²λ_{i,j}²|T*_{a,b}1_S|²)^{1/2}‖_{L^{p′}(σ)} ≤ CK₁Σ_{j≥0}‖(Σ_i|a_i|²λ_{i,j}²1_{G_{i,j}})^{1/2}‖_{L^{p′}(w)}
(only finitely many j occur for |y| ≤ ϱ). Now λ_{i,j}1_{G_{i,j}} ≤ M_w1_{R_i} because R_i ⊂ G_{i,j}, and λ_{i,j} ≤ C2^{−εj} by (D2). Choose θ ∈ (0,1) with q := 2(1−θ) > 1 and r := p′(1−θ) > 1. Then λ_{i,j}1_{G_{i,j}} ≤ C2^{−εθj}(M_w1_{R_i})^{1−θ}, and with h_i = |a_i|^{1/(1−θ)}1_{R_i}, by (D3),
  ‖(Σ_i|a_i|²(M_w1_{R_i})^{2(1−θ)})^{1/2}‖_{L^{p′}(w)} = ‖(Σ_i(M_wh_i)^q)^{1/q}‖_{L^r(w)}^{1−θ} ≤ C‖(Σ_ih_i^q)^{1/q}‖_{L^r(w)}^{1−θ} = C‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^{p′}(w)}.
Sum over j and let ϱ → ∞; this is (2).

(1) and (2) are (0.2) and its dual (the holes only make the left sides smaller). So 𝒜 ≤ CK₁, and Theorem B4 follows from [A], Theorem 1. ∎

## B2.3. Proof of Proposition B6

(V_i) and the claim are symmetric; let w satisfy (V_i). Let K₂ be the best constant in the tests. In the proof of [B], Theorem B1(ii), only the functions 1_Sb^Te and 1_Sa^Te, e ∈ ℂ², are tested, and b = (1,y_i), a = (x_i,−1), P(x,y) = x_i−y_i. These are the functions 1_S(α+β(y_i−c_{S,i})), 1_S(α+β(x_i−c_{S,i})), α, β ∈ ℂ. So 𝒜_P ≤ CK₂ (K₂ is meant for all α, β; see the remark at the end).
*A₂ on one scale.* ∫_R|x_i−y_i|²dw(x) ≥ c₁ℓ(R)²w(R) for every y, so c₁ℓ(R)²w(R)σ(R) ≤ ∫_R∫_R|x_i−y_i|²dσdw ≤ C𝒜_P²ℓ(R)^{2n+2}, that is w(R)σ(R) ≤ CK₂²ℓ(R)^{2n}.
*First tail.* Let A_j = 2^jR∖2^{j−1}R, j ≥ 1. A_j is a union of cubes P of side 2^{j−2}ℓ(R), and ∫_P|x_i−y_i|²dw ≥ c₁ℓ(P)²w(P) for every y. So
  σ(R)∫_{ℝⁿ∖R}|x−c_R|^{−2n}dw ≤ CΣ_jσ(R)w(A_j)(2^jℓ(R))^{−2n} ≤ C∫_R∫|x_i−y_i|²(ℓ(R)+|x−c_R|)^{−2n−2}dw(x)dσ(y) ≤ C𝒜_P².
*Reverse doubling.* If 4^{−m} ≤ c₁/2, then c₁(2^mℓ(R))²w(2^mR) ≤ ∫_{2^mR}|x_i−c_{R,i}|²dw ≤ ℓ(R)²w(R)+(2^mℓ(R))²w(2^mR∖R), so w(2^mR∖R) ≥ ½c₁w(2^mR) and w(R) ≤ (1−½c₁)w(2^mR). Hence w(R) ≤ C2^{−εj}w(2^jR).
*Second tail.* w(R)∫_{ℝⁿ∖R}|y−c_R|^{−2n}dσ ≤ CΣ_jw(R)σ(2^jR)(2^jℓ(R))^{−2n} ≤ CΣ_j2^{−εj}w(2^jR)σ(2^jR)(2^jℓ(R))^{−2n} ≤ CK₂².
So the one-tailed A₂ conditions hold with the constant CK₂², and by [A], Section 10, Remark (1) and Theorem 1 (p = 2) ‖T_{a,b}‖ ≤ CK₂. ∎
*Remark (which affine functions are tested).* It is enough to test the two functions q = 1 and q = x_i−c, where c is the mean of x_i on R with respect to σ (for T), respectively w (for T*): they are orthogonal on R, so ‖T(1_R(α+β(x_i−c)))‖ ≤ K(|α|‖1_R‖+|β|‖1_R(x_i−c)‖) ≤ √2K‖1_R(α+β(x_i−c))‖.
*Example.* For w = length on a line parallel to the x_i-axis, w(R) is 0 or ℓ(R) (up to the boundary) and ∫_R|x_i−c|²dw ≥ ℓ(R)³/12.

## B2.4. Proposition B7: "size in total" is not enough

*The model* ([A], 5.0). 𝒮 is a finite dyadic tree of cubes, σ a measure, f_P averages with respect to σ; the leaves ℓ have a location Q(ℓ) ∈ 𝒮, masses r_ℓ, numbers κ_ℓ, X_ℓ(P) (P ⊋ Q(ℓ)); d(ℓ,P) is the number of generations between Q(ℓ) and P;
  y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P), Vf(ℓ) = κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}f_PX_ℓ(P).
Conditions: (LT) Σ_{ℓ∈S}r_ℓ|y^S_ℓ|² ≤ Kσ(S) for all S; (N_β) Σ_{ℓ∈P}2^{βd(ℓ,P)}r_ℓ|X_ℓ(P)|² ≤ Kσ(P) for all P.
In [A], 5.0, X_ℓ(P) = μ_P·v_ℓ, μ_P, v_ℓ ∈ ℝ^D, and (N_1) is required for each of the D terms μ_P^iv_ℓ^i separately; then ‖V‖ ≤ C(D,K).

> **Proposition B7.** Let 0 < β < 2. There is K = K(β) such that for every M ≥ 1 there are data with (LT) and (N_β), with X_ℓ(P) = A_P(t_ℓ−τ_P) (so D = 2, v_ℓ = (1,t_ℓ), μ_P = A_P(−τ_P,1)), A_P, t_ℓ, τ_P ∈ ℝ, and ‖V‖² ≥ M/6.

*Proof.* Define regions R_t, t = M, M−1, …, 0, and numbers u(R_t), D_t. R_M is one cube with one leaf, r_ℓ = 1, u(R_M) = 1, D_M = 0. If R_{t+1} is known, put d_t = 1+D_{t+1}, N_t = ⌈2^{βd_t}⌉. R_t = P_1 ⊃ P_2 ⊃ … ⊃ P_{N_t} ∋ z_t is a chain of cubes, each a child of the preceding one; P_k has besides P_{k+1} (k < N_t; for k = N_t: a cube with the point z_t) one more child R^k, which carries a copy of R_{t+1}. Put u(R_t) = N_tu(R_{t+1}) (the number of leaves) and D_t = N_t+D_{t+1} (a bound for the depth of the leaves in R_t). All leaves have r_ℓ = 1 and lie in copies of R_M.
*σ:* a point mass σ(z_t) = ¾4^{−t}u(R_t) for each copy of R_t, t < M, and σ(R_M) = 4^{−M}. By induction σ(R_t) = 4^{−t}u(R_t), because ΣP_kσ(R^k) = N_t4^{−t−1}u(R_{t+1}) = ¼4^{−t}u(R_t). So ¾σ(R_t) ≤ σ(P_k) ≤ σ(R_t) for the cubes P_k of R_t.
*Numbers t_ℓ:* each copy of R_t has a centre T and a scale h > 0; its subregion R^k has the centre T+2^{−k}h and the scale 2^{−k−3}h; for R_M: t_ℓ = T. So T′ ≤ t_ℓ ≤ T′+h′ in a region with centre T′, scale h′, and for ℓ ∈ R^{k}: t_ℓ−T = 2^{−k}h(1+ϑ_ℓ), 0 ≤ ϑ_ℓ ≤ ⅛. For the cubes P_k of R_t let τ_{P_k} = T, A_{P_k} = 2^{−t−1}2^k/h; κ_ℓ = 2^{−M}. Then for ℓ ∈ R^{k′} ⊂ P_k, k′ ≥ k,
  X_ℓ(P_k) = 2^{−t−1}2^{−(k′−k)}(1+ϑ_ℓ) > 0. (3)
*(LT).* Let S = P_k in a copy of R_t, ℓ ∈ S. The cubes of this region contribute to y^S_ℓ at most 2^{−t−1}·2·(9/8), and in the same way the regions of the generations s > t; so 0 ≤ y^S_ℓ ≤ 2^{−M}+Σ_{s≥t}(9/8)2^{−s} ≤ 4·2^{−t} and Σ_{ℓ∈S}|y^S_ℓ|² ≤ 16·4^{−t}u(R_t) = 16σ(R_t) ≤ 22σ(S). For S = R_M it is 4^{−M} = σ(S).
*(N_β).* Let P = P_k in R_t. For ℓ ∈ R^{k′} we have d(ℓ,P) ≤ k′−k+d_t. By (3) the sum is at most Σ_{k′≥k}u(R_{t+1})2^{β(k′−k+d_t)}4^{−t−1}4^{−(k′−k)}(9/8)² ≤ C(β)4^{−t}2^{βd_t}u(R_{t+1}) ≤ C(β)4^{−t}u(R_t) ≤ C(β)σ(P), because N_t ≥ 2^{βd_t}.
*V is large.* Let f = 2^t at every point z_t (every copy, t = 0, …, M−1), f = 0 elsewhere. The copies of R_t have together u(R_0) leaves, so ‖f‖² = Σ_{t<M}4^t·¾4^{−t}u(R_0) = ¾Mu(R_0). For the cubes P_k of R_t f_{P_k} ≥ σ(z_t)2^t/σ(P_k) ≥ ¾2^t. Every leaf ℓ lies for each t < M in exactly one R^k of one copy of R_t, and X_ℓ(P_k) ≥ 2^{−t−1} for this k by (3). All terms are ≥ 0. So Vf(ℓ) ≥ Σ_{t<M}2^{−t−1}·¾2^t = ⅜M, ‖Vf‖² ≥ (9/64)M²u(R_0) and ‖V‖² ≥ (3/16)M ≥ M/6. ∎

*Remark.* If the X_ℓ(P) are arbitrary (no finite dimension D), take X_ℓ(P_k) = 2^{−t−1} for ℓ ∈ R^k and 0 for ℓ ∈ P_{k+1}; then the same proof works for every β > 0. In the example N_t grows like an iterated exponential; numerical experiments with trees of moderate depth do not show it.

## B2.5. Status: one Riesz transform, two arbitrary measures, tests on 1_R and (y_i−c_i)1_R

| Statement | Status |
|---|---|
| tests on polynomials of degree ≤ n+2, p = 2 | proved ([B]) |
| tests on 1_R (and all 1 < p < ∞) if one measure is doubling | proved (Theorem B4) |
| tests on 1_R, (y_i−c_i)1_R, p = 2, if one measure satisfies (V_i) | proved (Proposition B6) |
| tests on 1_R, (y_i−c_i)1_R, p = 2, two arbitrary measures | OPEN |

*Where the proof of [A] stops.* For R_1 write K = |x−y|^{−n−1}. The tail of P∖P′ at a leaf (martingale difference) with the location x is g_ℓ∫_{P∖P′}∂_jK(x,y)(x_1−y_1)dσ(y), g_ℓ = the coefficient of x_j, j ≠ 1; this has the form g_ℓ(A_P(t_ℓ−τ_P)+B_P), t_ℓ = the first coordinate of the leaf, and 𝒜_P controls it only in total. By Proposition B7 this information and the tests in the form (LT) are not enough. What the example does not respect is the test in L²(w) for the averages of T1_S over the cubes R^k: there the field ∫_{P∖P′}K(x_1−y_1)dσ is larger than the tail by the factor 2^{d}, it has no reason to be compensated, and since K > 0 the possible compensations are restricted (the functions x ↦ ∫_EK(x,y)(x_1−y_1)dσ(y) increase in x_1 up to lower order terms). *Heuristic:* for K > 0 this should exclude such examples; a complete proof was not found.
*For p ≠ 2 and two arbitrary measures* also the version with polynomials is open for R_i: the orthogonal projections on span{1,y_i}1_R are not uniformly bounded in L^p(σ), so the reduction to matrix measures of [B] is restricted to p = 2.

## B2.6. Ledger, sources, points to attack

| Claim | Status | Rests on |
|---|---|---|
| Theorem B4, Corollary B5 | proved | [A], Theorem 1; Fefferman–Stein inequality for doubling measures |
| Proposition B6 | proved | [A], Theorem 1 (p = 2); [B], proof of Theorem B1(ii), Steps 1-3 |
| Proposition B7 | proved | elementary |

*Sources.* (WN) is the usual notion of a non-degenerate kernel in the work on commutators (Hytönen, J. Math. Pures Appl. 2021). Doubling measures: for σ and w BOTH doubling, tests on indicators for smooth kernels are due to Sawyer (J. Anal. Math. 2022), Alexis, Sawyer and Uriarte-Tuero (p = 2), Sawyer and Wick (arXiv:2211.01920, quadratic, 1 < p < ∞). *New as far as we can tell* (no separate long search): one measure arbitrary, all kernels with (WN).
*Points to attack.* (1) (1): the cube Q′ depends on x and i; only the pointwise bound by M_w is used. (2) (2): the reverse doubling gives the sum over j; θ > 0 costs only a power of M_w1_{R_i}. (3) [A], Theorem 1 is used with 𝒜 WITHOUT any lower bound of k. (4) B2.3: (V_i) for all cubes P that make up an annulus. (5) B2.4: every leaf passes exactly one side cube R^k in each generation t.
