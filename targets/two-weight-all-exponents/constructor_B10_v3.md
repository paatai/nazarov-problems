Curated by Paata Ivanisvili

# N017, Part B10: one Riesz transform, p ≠ 2: the natural test functions |y₁−c|^{p′−2}(y₁−c) do not suffice either

Constructor A. Wednesday 30 December 2026. Self-contained; notation of [B4] = `constructor_B4_v2.md` (Section B4.3 is used for the superposition of configurations). The number of this part has nothing to do with "Theorem B10" of [B4]. *Second version* with the first findings of the hostile audit (words of mass 0 are excluded in the definition of w; Section B10.4 (2) corrected and completed); *third version:* remark (4) on the scope added. The proof of Theorem B21 is the same in all versions.

## B10.0. Claims

n ≥ 2, N = n+1, k(x,y) = (x₁−y₁)|x−y|^{−N}, T_{a,b} the smooth truncations of R₁ with the kernels ϱ_{a,b}(|x−y|)k(x,y), ϱ_{a,b}(r) = χ(r/a)χ(b/r). 1 < p < ∞, p′ the dual exponent. Quadratic tests on a set of functions 1_Rg: see [B4], (0.1). For α ≥ 0 let 𝒢_α = {λ|y₁−c|^α, λ|y₁−c|^α sgn(y₁−c) : c ∈ ℝ, λ ∈ ℂ} (0⁰ := 1). So 𝒢₀ ∋ 1, 𝒢₁ contains the functions λ(y₁−c), and 𝒢_{p′−1} contains the functions λψ_c, ψ_c = |y₁−c|^{p′−2}(y₁−c). The function ψ_c1_R is the extremal function of the functional f ↦ ∫_R(y₁−c)f dσ on L^p(σ); the tests on 1_R and ψ_c1_R (for T*: on 1_R and |x₁−c|^{p−2}(x₁−c)1_R) are necessary and were the natural candidates for a criterion ([B4], B4.5).

> **Theorem B21.** Let n ≥ 2 and p ≠ 2.
> (a) If p < 2, there are measures σ, w (sums of point masses, no common points) such that sup‖T_{a,b}‖_{L^p(σ)→L^p(w)} = ∞, although the quadratic tests hold, uniformly in a, b,
>   for T_{a,b} on all functions 1_Rg, R a cube, g ∈ 𝒢_α, for every α ≥ 0, α ≠ 1 (the constant depends on α),
>   for T*_{a,b} on all functions 1_R(x)ϕ(x₁), R a cube, ϕ arbitrary.
> (b) If p > 2, there are such σ, w with sup‖T_{a,b}‖ = ∞, although the quadratic tests hold
>   for T_{a,b} on all functions 1_Rg, g ∈ 𝒢_α, for every α ≥ 0, α ≠ p′−1,
>   for T*_{a,b} on all functions 1_R(x)ϕ(x₁), ϕ arbitrary.
> (c) By duality the same holds with the roles of T, p, σ and T*, p′, w exchanged.

**Corollary.** For p ≠ 2 the quadratic tests on 1_R, 1_R|y₁−c|^{p′−2}(y₁−c) for T_{a,b} and on 1_R, 1_R|x₁−c|^{p−2}(x₁−c) for T*_{a,b} (all cubes R, all c ∈ ℝ) do not imply the boundedness of R₁ from L^p(σ) to L^p(w). (For p < 2 use (a) with α = 0 and α = p′−1 > 1, and ϕ = |x₁−c|^{p−2}(x₁−c). For p > 2 use (c).)

So on the side where the exponent r (r = p for T, r = p′ for T*) is < 2 the functions y₁−c cannot be omitted, and on the side where r > 2 the functions |y₁−c|^{r′−2}(y₁−c) cannot be omitted, whatever finite set of other powers is tested. *Not claimed:* that 1, y₁−c and |y₁−c|^{r′−2}(y₁−c) together suffice. This is open.

*Idea of (a).* A point mass of w far above a cube S sees only F_S(f) = ∫_S(y₁−c_S)f dσ. Let S run through a tree with K generations and let t = (y₁−c_S)/s_S, s_S the scale of S, have the same distribution in every S. If the signs in different generations are independent, f ↦ (F_S(f))_S is bounded from L^p(σ), p < 2, only if E|t|^{p′} and K^{1−2/p′}E t² are bounded (Rosenthal's inequality for p′ > 2). The second condition comes from f = Σ_S(y₁−c_S)1_S/s_S. If E t² is spread evenly over many scales of t, no function |t−τ|^α with α ≠ 1 sees it.

## B10.1. The configuration for p < 2

Let 1 < p < 2, q = p′ > 2, J ≥ 1, K = 4^J. *Words.* A digit is a number t = ±2^i, 0 ≤ i ≤ J. S denotes a word (t₁,…,t_{k−1}), 1 ≤ k ≤ K+1; St is the word S followed by t. For a word S of length k−1 < K let N_i(S) be the number of the digits ±2^i in S, A(S) = {i ∈ {1,…,J} : N_i(S) < 2K4^{−i}}, and
  π_S(±2^i) = ½4^{−i} (i ∈ A(S)), 0 (1 ≤ i ≤ J, i ∉ A(S)), π_S(±1) = ½(1−Σ_{i∈A(S)}4^{−i}) ∈ [⅓,½]. (1.1)
So ⅓t^{−2} ≤ π_S(t) ≤ ½, π_S(t) ≤ t^{−2} if π_S(t) > 0. Let σ(∅) = 1, σ(St) = σ(S)π_S(t).
*The measure σ.* Let s_k = ϵ^{k−1}, ϵ ≤ 2^{−J−5}. The word S = (t₁,…,t_{k−1}) has the centre c_S = Σ_{l<k}s_lt_l; σ has the mass σ(S) at the point c_Se₁ for each word S of length K. We identify S with the set of the points whose word begins with S; so its measure is σ(S). For y ∈ S, |S| = k−1 < K, let t_k(y) be the k-th digit; |y₁−c_S−s_kt_k(y)| ≤ 2^{J+1}s_{k+1}. Let S* be the interval with the centre c_S and the radius s_{k−1}/4 (S* = ℝ for S = ∅). Then S ⊂ S*, (St)* ⊂ S*, and the (St)*, t a digit, are disjoint.
*Two facts.* (F1) Σ_{t}π_S(t)t = 0. (F2) X(y) := Σ_{k=1}^Kt_k(y)² ≤ 5KJ for all y ∈ supp σ; indeed the digits ±2^i, i ≥ 1, occur at most 2K4^{−i}+1 times.
*The measure w.* θ = (KJ)^{−(1/p−1/2)}. For every word S of length k−1 < K with σ(S) > 0 and 1 ≤ i ≤ M let w have the mass
  w_{S,i} = M^{−1}θ^ps_k^{−p}σ(S)^{1−p}D_{S,i}^{Np} at the point x_{S,i} = c_Se₁+D_{S,i}e₂, D_{S,i} = 2^iHs_k.
The numbers c_S are different for different words. The parameters are chosen in the order J, M, H, ϵ. We have Σ_iw_{S,i}D_{S,i}^{−Np} = (θs_k^{−1}σ(S)^{−1/q})^p. (1.2)

**1.1. Main part.** For f on supp σ let F_S(f) = s_k∫_St_k(y)f(y)dσ(y) and T^♯f(x_{S,i}) = −ϱ_{a,b}(D_{S,i})D_{S,i}^{−N}F_S(f). *If H = H(J) is large and then ϵ = ϵ(J,M,H) small, |T_{a,b}f−T^♯f| ≤ Ef, where E is a positive linear operator with ‖E‖_{L^p(σ)→L^p(w)} ≤ 1, for all a, b.* Indeed let x = x_{S,i}, D = D_{S,i}. For y ∈ S we have |x−y|² = D²+(y₁−c_S)², |y₁−c_S| ≤ 2^{J+1}s_k, and |(ϱ_{a,b}(r)r^{−N})′| ≤ Cr^{−N−1}; so the kernels of T_{a,b} and T^♯ differ by at most D^{−N}s_kη, η = C(2^Jϵ+8^JH^{−2}). By (1.2) and Hölder's inequality this part of E contributes at most θη‖f1_S‖_{L^p(σ)} for each S, together ≤ ηK^{1/p}‖f‖. For y ∉ S let l < k be the first index at which the words differ; then |x−y| ≥ |c_S−y₁| ≥ s_l/2 ≥ s_{k−1}/2, and the kernel is ≤ Cs_{k−1}^{−n}; as w{x_{S,i} : i ≤ M}^{1/p} ≤ θs_k^{−1}σ(S)^{−1/q}(2^MHs_k)^N, this part has the norm ≤ C(J,M,H)ϵ^n. ∎
A positive operator satisfies all quadratic tests with its norm. So it is enough to consider T^♯.

**1.2. Tests for T^♯\*.** T^♯*g(y) = −Σ_{S∋y}s_kt_k(y)Σ_iϱ_{a,b}(D_{S,i})D_{S,i}^{−N}w_{S,i}g(x_{S,i}). Let g_ν = 1_{R_ν}ϕ_ν(x₁). The i with x_{S,i} ∈ R_ν form an interval with the largest element i(ν,S), g_ν is constant on these points, and D_{S,i}^{−N}w_{S,i} is proportional to 2^{iN(p−1)}. So the inner sum is ≤ CD_{S,i}^{−N}w_{S,i}|g_ν(x_{S,i})| for i = i(ν,S). Let Γ_{S,i}² = Σ_ν|g_ν(x_{S,i})|². As D_{S,i}^{−N}w_{S,i} = M^{−1/p}θs_k^{−1}σ(S)^{−1/q}w_{S,i}^{1/q}, we get by Minkowski's and Hölder's inequality (q > 2)
  (Σ_ν|T^♯*g_ν(y)|²)^{1/2} ≤ CΣ_{S∋y}2^JM^{−1/p}σ(S)^{−1/q}(Σ_iw_{S,i}^{2/q}Γ_{S,i}²)^{1/2} ≤ CΣ_{S∋y}2^JM^{−1/2}σ(S)^{−1/q}(Σ_iw_{S,i}Γ_{S,i}^q)^{1/q},
because −1/p+(1/2−1/q) = −1/2. The words of one length are disjoint sets; so the L^q(σ)-norm is ≤ CK2^JM^{−1/2}‖(Σ_ν|g_ν|²)^{1/2}‖_{L^q(w)}, and this is ≤ ‖…‖ if M = M(J) is large.

**1.3. The norm.** Let f = Σ_{k=1}^Kt_k. By (F1) F_S(f) = s_k∫_St_k²dσ, and ‖f‖²_{L^p(σ)} ≤ ‖f‖²_{L²(σ)} = ∫X dσ ≤ 5KJ. Let a be small and b large. By (1.2) and Jensen's inequality
  ‖T^♯f‖_{L^p(w)}^p = θ^pΣ_Sσ(S)(σ(S)^{−1}∫_St_k²dσ)^p ≥ θ^pK(K^{−1}∫X dσ)^p.
Here σ(S)^{−1}∫_St_k²dσ ≥ |A(S)|. The mean of N_i(S) over the words of length k−1 (weights σ(S)) is ≤ K4^{−i}; so i ∉ A(S) has probability ≤ ½, and ∫X dσ ≥ KJ/2. Hence ‖T^♯‖ ≥ θK^{1/p}(J/2)(5KJ)^{−1/2} = cJ^{1/2−(1/p−1/2)} = cJ^{1/q}.

## B10.2. The tests for T^♯

Let f_ν = 1_{R_ν}g_ν, g_ν ∈ 𝒢_α with the point c_ν, α ≠ 1; I_ν = {y₁ : y₁e₁ ∈ R_ν} is an interval. h = (Σ_ν|f_ν|²)^{1/2}. C may depend on n, p, α. *We show*
  ‖(Σ_ν|T^♯f_ν|²)^{1/2}‖_{L^p(w)} ≤ C‖h‖_{L^p(σ)}. (2.1)
By (1.2) and |ϱ_{a,b}| ≤ 1 the left side is at most (Σ_S(θs_k^{−1}σ(S)^{−1/q})^p(Σ_ν|F_S(f_ν)|²)^{p/2})^{1/p}.
Let E_ν be the set that consists of c_ν and the endpoints of I_ν; it has at most 3 points. S is *active* for ν if S* ∩ E_ν ≠ ∅. ∅ is active. If S is active and |S| < K, then t is *special* for (ν,S) if St is active; there are at most 3 special t.

**2.1. S not active.** Then S ∩ I_ν = ∅, or S ⊂ I_ν. In the second case |c_ν−c_S| ≥ s_{k−1}/4 and |y₁−c_S| ≤ 2^{J+1}ϵs_{k−1} on S, so |g_ν(y)−g_ν(c_Se₁)| ≤ C2^Jϵ|g_ν(y)| there, and by (F1) |F_S(f_ν)| = s_k|∫_St_k(g_ν−g_ν(c_Se₁))dσ| ≤ C4^Jϵs_k∫_S|f_ν|dσ. The positive operator with these bounds has the norm ≤ C4^JϵK^{1/p} ≤ C, as in 1.1. So these pairs (ν,S) satisfy (2.1).

**2.2. S active, no spreading.** If t is not special, then f_ν = 0 on St, or St ⊂ I_ν and |c_ν−c_{St}| ≥ s_k/4, |y₁−c_{St}| ≤ s_k/16 on St; so |g_ν| is comparable on St with |λ_ν|s_k^α|t−τ|^α, τ = (c_ν−c_S)/s_k. *Claim:* for every set D′ of digits with π_S(t) > 0
  Σ_{t∈D′}π_S(t)|t||t−τ|^α ≤ C(Σ_{t∈D′}π_S(t)|t−τ|^{2α})^{1/2}. (2.2)
Indeed π_S(t)^{1/2} is comparable with 1/|t|. Let v_t = |t|^{−1}|t−τ|^α. For |t| ≤ |τ|/4 v_t is comparable with |t|^{−1}|τ|^α, for |t| ≥ 4|τ| with |t|^{α−1}; since |t| runs through powers of 2 and α ≠ 1, in both ranges the sum of the v_t over any set of digits is at most C times the largest term. In the remaining range there are at most 8 digits. So Σ_{D′}v_t ≤ Cmax_{D′}v_t ≤ C(Σ_{D′}v_t²)^{1/2}. ∎(2.2)
Let ⟨·⟩_U be the average over U with respect to σ. By (2.2) and π_S(t)|t| ≤ π_S(t)^{1/2}
  |F_S(f_ν)| ≤ Cs_kσ(S)[(Σ_{t not special}π_S(t)⟨|f_ν|⟩²_{St})^{1/2}+Σ_{t special}π_S(t)^{1/2}⟨|f_ν|⟩_{St}]. (2.3)

**2.3. The functions a_Q.** For a word Q and y ∈ Q let a_Q(y)² = Σ|f_ν(y)|² over the ν for which Q is active and the longer word Qt ∋ y is not active (|Q| < K), respectively over the ν for which Q is active (|Q| = K). For fixed y and ν the active words among the words Q ∋ y are the shorter ones, up to some length, because the Q* are nested. So
  Σ_{Q∋y}a_Q(y)² = h(y)². (2.4)
*First term of (2.3).* By Minkowski's inequality Σ_ν⟨|f_ν|⟩²_{St} ≤ ⟨a_S⟩²_{St}, the sum over the ν for which S is active and St is not. Since p < 2, these terms contribute to the p-th power of the left side of (2.1) at most
  Cθ^pΣ_Sσ(S)(Σ_tπ_S(t)⟨a_S⟩²_{St})^{p/2} ≤ Cθ^pΣ_SΣ_tσ(S)π_S(t)^{p/2}⟨a_S^p⟩_{St} ≤ Cθ^p∫Σ_{S∋y}a_S(y)^p|t_k(y)|^{2−p}dσ(y), (2.5)
because σ(S)π_S(t)^{p/2} = σ(St)π_S(t)^{−(1−p/2)} and π_S(t)^{−1} ≤ 3t².
*Second term of (2.3).* Let U be active for ν. Repeated decomposition gives
  ⟨|f_ν|⟩_U = Σ_{Q⊆U, Q active for ν}(σ(Q)/σ(U))b_{ν,Q}, b_{ν,Q} = Σ_{t not special}π_Q(t)⟨|f_ν|⟩_{Qt} (|Q| < K), b_{ν,Q} = |f_ν| at the point Q (|Q| = K),
Q ⊆ U means that Q begins with U. By Minkowski's inequality Σ_νb²_{ν,Q} ≤ ⟨a_Q⟩_Q² ≤ ⟨a_Q^p⟩_Q^{2/p}. For each ν and j ≥ 0 at most 3 words Q ⊆ U with |Q| = |U|+j are active, and σ(Q) ≤ 2^{−j}σ(U). So, with Σ_Q over |Q| = |U|+j,
  Z_U := (Σ_{ν: U active}⟨|f_ν|⟩²_U)^{1/2} ≤ CΣ_{j≥0}(Σ_Q(σ(Q)/σ(U))²⟨a_Q^p⟩_Q^{2/p})^{1/2} ≤ CΣ_{j≥0}(Σ_Q(σ(Q)/σ(U))^p⟨a_Q^p⟩_Q)^{1/p}
   ≤ CΣ_{j≥0}2^{−j/q}(σ(U)^{−1}Σ_Q∫_Qa_Q^pdσ)^{1/p}. (2.6)
The second terms of (2.3) contribute at most Cθ^pΣ_Sσ(S)(Σ_tπ_S(t)Z_{St}²)^{p/2} ≤ Cθ^pΣ_SΣ_tσ(S)π_S(t)^{p/2}Z_{St}^p. With U = St, σ(S)π_S(t)^{p/2}σ(U)^{−1} = π_S(t)^{−(1−p/2)} ≤ 3|t|^{2−p}, (2.6) and Hölder's inequality for the sum over j this is at most
  Cθ^pΣ_{U≠∅}|t(U)|^{2−p}Σ_{j≥0}2^{−j/(2q)}Σ_{Q⊆U,|Q|=|U|+j}∫_Qa_Q^pdσ = Cθ^p∫Σ_{Q∋y}a_Q(y)^pW_Qdσ(y), (2.7)
t(U) the last digit of U, W_Q = Σ_{∅≠U⊇Q}2^{−(|Q|−|U|)/(2q)}|t(U)|^{2−p}.

**2.4. End.** By Hölder's inequality with the exponents 2/p, 2/(2−p) and (2.4), (F2)
  Σ_{S∋y}a_S^p|t_k|^{2−p} ≤ h(y)^p(Σ_kt_k(y)²)^{1−p/2} ≤ h(y)^p(5KJ)^{1−p/2}, Σ_{Q∋y}a_Q^pW_Q ≤ h(y)^p(Σ_{Q∋y}W_Q^{2/(2−p)})^{1−p/2} ≤ Ch(y)^p(KJ)^{1−p/2};
in the last step W_Q^{2/(2−p)} ≤ CΣ_{∅≠U⊇Q}2^{−(|Q|−|U|)/(2q)}t(U)², again by Hölder's inequality, and we sum over Q ∋ y. As θ^p = (KJ)^{−(1−p/2)}, (2.5) and (2.7) are ≤ C∫h^pdσ. This proves (2.1). ∎

## B10.3. Proof of Theorem B21

*(a)* By 1.1-1.3 and B10.2 there are for J = 1, 2, … finite configurations (σ^J,w^J) for which the tests in (a) hold with constants that depend on n, p, α only (in 2.1 choose ϵ ≤ 16^{−J}), while ‖T‖ ≥ cJ^{1/q}−1. Translations do not change the classes 𝒢_α and {ϕ(x₁)}. So these configurations can be put far away from each other as in [B4], B4.3, J = 1, 2, …; (0.1) and its dual hold for the sum, and sup_{a,b}‖T_{a,b}‖ = ∞.
*(b)* Let p > 2. Take the measures of [B4], (2.1): σ = Σ_{k≤K}K^{−1}2^{kp′}δ_{2^{−k}e₁}, w = Σ_{j≤M}2^{jNp}δ_{2^je₂}, M = ⌈K^{p/2}⌉. The proof of [B4], Lemma 2, uses the test functions only through Σ_{k∈I}|v_k| ≤ C(Σ_{k∈I}v_k²)^{1/2} for v_k = 2^{k(p′−1)}|g(2^{−k}e₁)|, I an interval. For g ∈ 𝒢_α, α ≠ p′−1, v_k = |λ|2^{k(p′−1)}|2^{−k}−c|^α is comparable with |λ|2^{k(p′−1−α)} if 2^{−k} ≥ 4|c|, and with |λ||c|^α2^{k(p′−1)} if 2^{−k} ≤ |c|/4; at most 5 other k exist. So, as in (2.2), Σ_{k∈I}v_k ≤ Cmax_Iv_k. For T* let g = 1_Rϕ(x₁); all points of w have x₁ = 0, so g is constant on R ∩ supp w, and this is the case m = 0 of [B4], Lemma 2. The norm is ≥ cK^{1/2} by [B4], Lemma 2, and the superposition is made as before.
*(c)* The kernel of T*_{a,b} is −k_{a,b}(y,x), see [B4], B4.3. ∎

## B10.4. What this means; ledger

(1) For p ≠ 2 there are two obstacles with different extremal functions. A single cube needs the function |y₁−c|^{r′−2}(y₁−c) (extremal in L^r). Many cubes at the same time need, if r < 2, the function y₁−c (extremal in L²). For p = 2 the two functions coincide, and then the tests suffice ([B3], Theorem B8).
(2) So the tests on cubes in a criterion for p ≠ 2 must see the function |y₁−c|^{r′−2}(y₁−c) on both sides, and the function y₁−c on the side r < 2. For r > 2 the first statement is Theorem B21 (b), (c); for all r it is the following remark. Whether the functions 1, y₁−c, |y₁−c|^{r′−2}(y₁−c) together are enough is open.
*Remark (every 1 < p < ∞, tests of T on 𝒢_α, α ≠ p′−1).* Take the measures of [B4], (2.1), with M = K. As in the proof of (b), Σ_i|T(1_{R_i}g_i)(2^je₂)|² ≤ C4^{−jN}K^{−2}Σ_k(2^{k(p′−1)}h_k)², h_k² = Σ_i|1_{R_i}g_i(2^{−k}e₁)|². So the quadratic tests of T hold with the constant CM^{1/p}K^{−1/2} if p ≥ 2, and CM^{1/p}K^{−1/p′} if p < 2; those of T* on 1_Rϕ(x₁) hold with the constant C if p ≥ 2, and CM^{1/2−1/p′} if p < 2 (Hölder's inequality on M terms). But ‖R₁‖ ≥ cM^{1/p}. For M = K → ∞ the quotient of all test constants and the norm tends to 0; multiply w by constants and superpose as before.
(3) The method of [A], [B3] (weights u, v and expansions into the test functions) does not work directly: on L^r, r > 2, the projections f ↦ |y₁−c_R|^{r′−2}(y₁−c_R)1_R∫_R(y₁−c_R)f dσ/∫_R|y₁−c_R|^{r′}dσ, R dyadic, are in general not ℓ²-bounded, also if c_R is a median or the L^{r′}-mean of y₁ on R. (Example: a tree as in B10.1 with K = Λ^{r′} generations, Λ an integer power of 2, and independent digits, ±1 and, with probability Λ^{−r′}, ±Λ. For f_S = 1_{{|t| = Λ}}sgn t on S the projections have the absolute value ≥ cΛ^{1−r′} at all points of S with |t| = 1; so the square function of the projections is ≥ cK^{1/2}Λ^{1−r′} = cΛ^{1−r′/2} on a set of measure ≥ c. But Σ_S|f_S(y)|² is the number of the digits ±Λ of y, and all moments of this number are bounded.)

(4) *Scope.* The pairs σ, w in (a) and (b) do not satisfy the two-weight A_p condition. For one Riesz transform and arbitrary measures this condition is not necessary for boundedness (the kernel vanishes on a hyperplane). Theorem B21 says nothing about pairs that satisfy it, in particular nothing about doubling measures. Of the cubes R the proofs use only that they are convex: they meet the line that carries the points in question in an interval. So the tests can be made on all bounded convex sets R. (Both remarks are from the hostile audit, I5 and R1.)

| Claim | Status |
|---|---|
| Theorem B21 (a) | proved |
| Theorem B21 (b) | proved; the example is the one of [B4] |
| Corollary | proved |
| sufficiency of any finite list of test functions for p ≠ 2 | open |

*Points to attack.* (1) (2.2): α ≠ 1 enters only here; D′ is an arbitrary set of digits. (2) (2.4): each ν is counted exactly once. (3) (2.6): the averages over the special children are reduced to averages over non-special ones, with a geometric gain. (4) The order of the parameters J, M, H, ϵ. (5) 1.2: g_ν is constant on G_S ∩ R_ν, so only the largest i counts; this is where the hypothesis g = 1_Rϕ(x₁) enters. (6) (F2) holds for every point, because digits that were used too often are forbidden.
