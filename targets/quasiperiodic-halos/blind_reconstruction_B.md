Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): exponential sums over dilated superlevel sets (N223)

FIRST VERSION (22 December 2026, Pacific time). Read: the rules and `blind_statements_B.md` only. Nothing else in this folder was listed or opened. No literature search before this version was saved.

## Verdict

| Claim | Verdict |
|---|---|
| Theorem L | **VALID**, complete proof in Sections 1–4 |
| Corollary, increasing unions | **VALID**, Section 5 |
| Corollary, neighbourhoods | **VALID**, Section 5 |

Route: iterate the one-dimensional theorem of McGehee, Pigno and Smith (MPS) along the coordinates; this gives a lower bound by a weighted sum over a tree. The bound can only be spoiled by nodes with few children. For superlevel sets such nodes lie in a thin layer {u < G_i ≤ u+δ} of the partial maxima G_i of F. For almost every u the layer has volume O(δ), and lattice points in it are counted by volume, for all real N at the same time.

## 1. The tree of a finite set

Let S ⊂ ℤ^n be finite and non-empty. For 0 ≤ i ≤ n let T_i ⊂ ℤ^i be the set of all κ = (k_1,…,k_i) that are the first i coordinates of a point of S (*nodes of level i*). T_0 contains only the root ∅, and T_n = S. The *children* of a node κ ∈ T_i, i < n, are the integers m with (κ,m) ∈ T_{i+1}; their number is R(κ) ≥ 1. For κ ∈ T_i and j ≤ i the *rank* r_j(κ) is the position of k_j in the increasing list of the children of (k_1,…,k_{j−1}). Put w(κ) = ∏_{j≤i} 1/(r_j(κ)+1), w(∅) = 1.

**Lemma 1.** ‖S‖ ≥ c_1^n Σ_{k∈S} w(k).

*Proof.* For κ ∈ T_i let f_κ(t′) = Σ e(k′·t′), t′ ∈ 𝕋^{n−i}, where the sum is over all k′ ∈ ℤ^{n−i} with (κ,k′) ∈ S and e(s) = e^{2πis}; for i = n put f_κ = 1. Let ‖f_κ‖ be the L¹ norm. Let i < n and let m_1 < … < m_R be the children of κ. Then f_κ(t_1,t″) = Σ_j f_{(κ,m_j)}(t″) e(m_j t_1). For fixed t″ we apply MPS in the variable t_1 with a_j = f_{(κ,m_j)}(t″), and then we integrate over t″:

  ‖f_κ‖ ≥ c_1 Σ_{j=1}^R ‖f_{(κ,m_j)}‖/(j+1).

We start with κ = ∅, where f_∅ is the exponential sum of S, and iterate n times. ∎

## 2. A deterministic criterion

**Proposition 2.** Let 0 < σ_1 ≤ … ≤ σ_n ≤ 1. There is N_* = N_*(n,σ_1,…,σ_n) such that the following holds for all real N ≥ N_*. Let S ⊂ ℤ^n be finite and non-empty. Call a node κ ∈ T_i, 0 ≤ i < n, *poor* if R(κ) < N^{1−σ_{i+1}/2}. Suppose that the root is not poor, and that for 1 ≤ i < n at most N^{i−2(σ_1+…+σ_i)} nodes of level i are poor. Then

  ‖S‖ ≥ c_1^n ∏_{i=1}^n (σ_i/8) · (log N)^n.

*Proof.* Let T_i^* be the set of all κ ∈ T_i with r_j(κ) ≥ N^{1−σ_j} for all j ≤ i, and m_i = Σ_{κ∈T_i^*} w(κ). So m_0 = 1. We show m_i ≥ c_i′ (log N)^i with c_i′ = ∏_{j≤i} σ_j/8 by induction. By definition

  m_{i+1} = Σ_{κ∈T_i^*} w(κ) Σ_r 1/(r+1), where r runs over the integers with N^{1−σ_{i+1}} ≤ r ≤ R(κ).

If κ is not poor, the inner sum is at least ∫ ds/s from N^{1−σ_{i+1}}+2 to R(κ)+2, so at least log(N^{1−σ_{i+1}/2}/(3N^{1−σ_{i+1}})) = (σ_{i+1}/2) log N − log 3 ≥ (σ_{i+1}/4) log N for N ≥ N_*. If i ≥ 1 and κ ∈ T_i^*, then w(κ) ≤ N^{−i+σ_1+…+σ_i}. So the poor nodes in T_i^* have together the weight at most N^{−(σ_1+…+σ_i)} ≤ N^{−σ_1} ≤ ½c_i′(log N)^i ≤ ½m_i for N ≥ N_*. For i = 0 there is no poor node. Hence m_{i+1} ≥ (σ_{i+1}/4) log N · m_i/2. This is the induction step. Since Σ_{k∈S} w(k) ≥ m_n, Lemma 1 gives the claim. ∎

## 3. Almost every level

**Lemma 3.** Let ν be a finite Borel measure on ℝ and 0 < b ≤ 1. The set E_b(ν) of all u with limsup_{r→0} r^{−b} ν([u−r,u+r]) = ∞ has b-dimensional Hausdorff measure 0. (For b = 1 this is Lebesgue measure 0.)

*Proof.* Let K, ε > 0. Every u ∈ E_b(ν) is the centre of an interval [u−r,u+r] with r < ε and ν([u−r,u+r]) > K r^b. By Vitali's covering lemma there are countably many disjoint intervals I_l = [u_l−r_l,u_l+r_l] of this kind such that the intervals [u_l−5r_l,u_l+5r_l] cover E_b(ν). Then Σ_l (10r_l)^b ≤ 10^b K^{−1} Σ_l ν(I_l) ≤ 10^b ν(ℝ)/K. Let K → ∞, then ε → 0. ∎

Let F be as in Theorem L, |F(x)−F(x′)| ≤ H|x−x′|^a, M = max F. For 0 ≤ i ≤ n and x ∈ ℝ^i let G_i(x) = max{F(x,z) : z ∈ ℝ^{n−i}}. So G_n = F and G_0 = M.

- G_i(x) = max_{s∈ℝ} G_{i+1}(x,s) for i < n.
- |G_i(x)−G_i(x′)| ≤ H|x−x′|^a: if G_i(x) = F(x,z), then G_i(x′) ≥ F(x′,z) ≥ G_i(x) − H|x−x′|^a.
- {G_i > 0} is bounded. Let ν_i be the image under G_i of the Lebesgue measure on {G_i > 0} ⊂ ℝ^i. It is a finite measure.

## 4. Proof of Theorem L, in a stronger form

**Theorem L⁺.** Let F be as in Theorem L and 0 < b ≤ 1. For all u ∈ (0,M) outside a set of b-dimensional Hausdorff measure 0 there is N_0 = N_0(F,u,b) such that for all real N ≥ N_0 and all y ∈ ℝ^n

  ‖ℤ^n ∩ (NW_u + y)‖ ≥ c(n,ab) (log N)^n, where c(n,s) = (c_1/8)^n (s/8)^{n(n−1)/2}.

Theorem L is the case b = 1, y = 0.

*Proof.* Let u ∈ (0,M) be outside the sets E_b(ν_i), 1 ≤ i < n. So there are K and r_0 > 0 with ν_i([u−r,u+r]) ≤ K r^b for 0 < r ≤ r_0 and 1 ≤ i < n. Put

  σ_i = (ab/8)^{n−i} (1 ≤ i ≤ n), δ_i = 2H N^{−aσ_{i+1}/2} (0 ≤ i < n), ρ = H(√n/N)^a.

Let S = ℤ^n ∩ (NW_u+y) = {k : F((k−y)/N) > u}. For κ ∈ ℤ^i let p_κ = (κ−(y_1,…,y_i))/N ∈ ℝ^i. Let N ≥ n; then ρ ≤ δ_i/2 for all i, because σ_{i+1} ≤ 1. "N large" means N ≥ N_0(F,u,b); no such condition depends on y.

*(1) A node of level i has G_i(p_κ) > u.* This is clear, since F((k−y)/N) > u for some k ∈ S that begins with κ.

*(2) If κ ∈ ℤ^i, i < n, and G_i(p_κ) > u+δ_i, then κ is a node and R(κ) ≥ N^{1−σ_{i+1}/2}.* Choose s with G_{i+1}(p_κ,s) = G_i(p_κ). If |s′−s| ≤ (δ_i/2H)^{1/a} = N^{−σ_{i+1}/2}, then G_{i+1}(p_κ,s′) > u+δ_i/2 ≥ u+ρ. At least 2N^{1−σ_{i+1}/2} − 1 ≥ N^{1−σ_{i+1}/2} integers m satisfy |(m−y_{i+1})/N − s| ≤ N^{−σ_{i+1}/2}. For each of them there is z ∈ ℝ^{n−i−1} with F(p_{(κ,m)},z) > u+ρ. Some k″ ∈ ℤ^{n−i−1} satisfies |(k″−(y_{i+2},…,y_n))/N − z| ≤ √n/N, so F > u at the point ((κ,m,k″)−y)/N. So m is a child of κ.

*(3) Counting.* By (1) and (2) every poor node of level i satisfies u < G_i(p_κ) ≤ u+δ_i. The root is not poor for large N, because G_0 = M > u and δ_0 → 0. Let 1 ≤ i < n. The cubes p_κ+[0,1/N)^i, κ ∈ ℤ^i, are disjoint and have volume N^{−i}. If u < G_i(p_κ) ≤ u+δ_i, then u−ρ ≤ G_i ≤ u+δ_i+ρ on the cube of κ, and u−ρ > 0 for large N. So the number of poor nodes of level i is at most

  N^i ν_i([u−ρ,u+δ_i+ρ]) ≤ N^i K(2δ_i)^b ≤ K(4H)^b N^{i−abσ_{i+1}/2}   for N large.

We have σ_1+…+σ_i ≤ σ_{i+1} Σ_{j≥1} (ab/8)^j ≤ abσ_{i+1}/7. So abσ_{i+1}/2 − 2(σ_1+…+σ_i) ≥ (3/14)abσ_{i+1} > 0, and for large N there are at most N^{i−2(σ_1+…+σ_i)} poor nodes of level i.

Proposition 2 gives ‖S‖ ≥ c_1^n ∏(σ_i/8)(log N)^n = (c_1/8)^n (ab/8)^{0+1+…+(n−1)} (log N)^n. ∎

## 5. Proof of the Corollary, with c(n) = c(n,1)

*Increasing unions.* Let W be bounded, open and non-empty. F(x) = dist(x, ℝ^n∖W) is Lipschitz with constant 1, F > 0 exactly on W, and supp F is compact. So Theorem L applies with a = 1. The sets W_u = {F > u} are open, they increase when u decreases, and ⋃_{u>0} W_u = W. Choose u_1 > u_2 > … → 0 in (0,max F) from the set of full measure in Theorem L, and W_j = W_{u_j}.

*Neighbourhoods.* Let W be bounded and non-empty and T > 0. F(x) = max(T−dist(x,W),0) is Lipschitz with constant 1 and has compact support, and max F = T. For 0 < u < T we have {F > u} = {dist(·,W) < T−u}. So the claim holds for almost every t = T−u ∈ (0,T). Take T = 1, 2, 3, …. ∎

## 6. Tests, remarks, literature

To be added.
