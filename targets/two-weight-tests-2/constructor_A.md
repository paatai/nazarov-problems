Curated by Paata Ivanisvili

# N017. The local tests on cubes imply the Muckenhoupt conditions: for all measures exactly if the kernel has no zero direction, for doubling measures if it is elliptic in one direction

Problem: N017 (real-variable two-weight characterization for Calderón–Zygmund operators). Role: constructor A, folder `targets/two-weight-tests-2`. Started 22 December 2026, 09:00 PT; times of the versions in `MAIN_READY.txt`.

**Status: PROVED** (Theorems 1, 2, 3; unconditional, self-contained). Corollary 4 is conditional on Theorem 3.1 of the unrefereed preprint arXiv:2612.32079v1, through `targets/two-weight-t1-corollaries` (called **[T1C]**).

**What is proved.** The sheet asks whether, for n ≥ 2, the local tests on indicators of cubes imply the A_2 conditions for non-degenerate kernels. The answer is yes: for every dimension n, every 1 < p < ∞, every kernel with |k(x,y)| ≈ |x−y|^{−s} (s = n for Calderón–Zygmund kernels, any s > 0 is allowed) that is continuous in a scale invariant sense, and all pairs of measures. For homogeneous kernels Ω((x−y)/|x−y|)|x−y|^{−s} with continuous Ω this is false as soon as Ω has a zero; so the condition "Ω has no zero" is necessary and sufficient. For *doubling* measures one direction in which the kernel does not vanish is enough (Theorem 3): each of the two local tests alone implies the classical A_p condition. So, conditionally on the preprint, for doubling measures and every smooth kernel that is elliptic in the sense of Stein, for instance one Riesz transform, the two local tests alone characterize boundedness (Corollary 4); in [T1C] and on the sheet A_2 was a separate hypothesis.

**Not claimed.** That the tests on indicators imply the norm inequality for general non-degenerate kernels, n ≥ 2 (open; see Section 7). Explicit constants: one lemma is proved by compactness.

---

## Claims

**Definitions.** n, m ≥ 1, s > 0, 1 < p < ∞, 1/p+1/p′ = 1. σ, w: positive locally finite Borel measures on ℝⁿ, common point masses allowed. Cubes are closed, with sides parallel to the axes; ℓ(Q) side, c_Q centre. |·| is the Euclidean norm, |·|_∞ the maximum norm, Q(x,r) = {y: |x−y|_∞ ≤ r}.
*Kernels.* Let ω: (0,½] → (0,∞) be nondecreasing, ω(t) → 0 as t → 0, and C_0, c_0 > 0. 𝒦 = 𝒦(n,m,s,ω,C_0,c_0) is the set of the k: {x ≠ y} → ℝ^m with
 (K1) |k(x,y)| ≤ C_0|x−y|^{−s}; (K2) |k(x,y)−k(x′,y)|+|k(y,x)−k(y,x′)| ≤ C_0ω(|x−x′|/|x−y|)|x−y|^{−s} if 0 < |x−x′| ≤ ½|x−y|;
 (K3) |k(x,y)| ≥ c_0|x−y|^{−s} (non-degeneracy).
*Truncations.* χ ∈ C^∞([0,∞)) is fixed, nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞). For a > 0 let k_a(x,y) = χ(|x−y|/a)k(x,y), k_a(x,x) = 0, and for bounded f, g with bounded support
 T_af(x) = ∫k_a(x,y)f(y)dσ(y), T_a^tg(y) = ∫k_a(x,y)g(x)dw(x).
*Local tests.* 𝒯 = sup_{a>0,R}‖1_RT_a1_R‖_{L^p(w)}σ(R)^{−1/p}, 𝒯^t = sup_{a>0,R}‖1_RT_a^t1_R‖_{L^{p′}(σ)}w(R)^{−1/p′}, over all cubes R with nonzero denominators.
*One-tailed conditions.* 𝒜 = 𝒜^{(1)}+𝒜^{(2)},
 𝒜^{(1)} = sup_Qσ(Q)^{1/p′}(∫_{Q^c}(ℓ(Q)+|x−c_Q|)^{−sp}dw(x))^{1/p}, 𝒜^{(2)} = sup_Qw(Q)^{1/p}(∫_{Q^c}(ℓ(Q)+|y−c_Q|)^{−sp′}dσ(y))^{1/p′}.
*Norm.* N = sup_{a>0}‖T_a‖_{L^p(σ)→L^p(w)}.

> **Theorem 1.** For all k ∈ 𝒦 and all σ, w: 𝒜 ≤ C(𝒯+𝒯^t), C = C(n,m,s,p,ω,C_0,c_0,χ).
>
> **Theorem 2.** Let Ω: S^{n−1} → ℝ^m be continuous (S⁰ = {−1,1}), k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−s}. Equivalent are: (i) Ω(θ) ≠ 0 for all θ; (ii) there is C with 𝒜 ≤ C(𝒯+𝒯^t) for all σ, w; (iii) 𝒜 < ∞ for all σ, w with N < ∞.
>
> **Theorem 3 (doubling measures).** Let σ, w be doubling: σ, w ≠ 0 and σ(2Q) ≤ C_dσ(Q), w(2Q) ≤ C_dw(Q) for all cubes Q. Let k satisfy (K1), (K2), but instead of (K3) only: there is a unit vector e with |k(x,x+re)| ≥ c_0r^{−s} for all x ∈ ℝⁿ, r > 0 (*Stein ellipticity*). Then
> sup_Qσ(Q)^{1/p′}w(Q)^{1/p}ℓ(Q)^{−s} ≤ C min(𝒯,𝒯^t), C = C(n,m,s,p,ω,C_0,c_0,C_d,χ).
>
> **Corollary 4** (conditional). Let p = 2, s = n, let σ, w be doubling, and let k have continuous derivatives in x and in y up to order n+1 with |D_x^jk|+|D_y^jk| ≤ C_0|x−y|^{−n−j}, 0 ≤ j ≤ n+1, and be Stein elliptic (for example one Riesz transform, an iterated Riesz transform, the Beurling–Ahlfors transform). Define N and the tests as on the sheet, with the truncations χ(|x−y|/a)χ(b/|x−y|), 0 < a < b < ∞. Then N ∼ 𝒯_sh+𝒯_sh^t (the two local tests on indicators of cubes, as on the sheet).

**Remarks.** (1) The tests on the sheet are the suprema over the truncations χ(|x−y|/a)χ(b/|x−y|), 0 < a < b < ∞. For b ≥ 2√nℓ(R) they agree with T_a on R×R. So the tests here are not larger, and Theorems 1 and 3 hold with the tests of the sheet. (2) If the tests are given for sharp truncations |x−y| > a, then they hold for T_a, because χ(r/a) = ∫_1²1_{r>at}χ′(t)dt and χ′ ≥ 0. (3) 𝒜 ≤ C N for k ∈ 𝒦 follows from Theorem 1; for p = 2, s = n this was known.

**Ledger.** Theorems 1, 2, 3 [proved]. Corollary 4 [conditional on Theorem 3.1 of arXiv:2612.32079v1]. The remark after Lemma 1 [proved, not used]. The comment to (O1) in Section 7 [not checked in detail]. The two combinatorial identities in Lemma 1 (Step 4) and Lemma 5 were also checked numerically for n ≤ 4 (`code_A/check_decompositions.py`) [numerical, not used].

---

## 1. Conventions

C, c > 0 depend only on the parameters in Theorem 1. 𝒯_* = 𝒯+𝒯^t; we may assume 𝒯_* < ∞. The transposed kernel k^t(y,x) = k(x,y) belongs to 𝒦 as well. "By duality" means the exchange (k,σ,w,p,𝒯) → (k^t,w,σ,p′,𝒯^t).
*Scaling.* For x_0 ∈ ℝⁿ, r > 0 let k′(x,y) = r^sk(x_0+rx,x_0+ry) and σ′(E) = σ(x_0+rE). Then k′ ∈ 𝒦, and for the corresponding operators
 T′_a1_R(x) = r^sT_{ar}1_{x_0+rR}(x_0+rx). (1.1)
*Half-open cubes.* The tests hold for the cubes R = ∏(α_i,α_i+h] too: the closed cubes R_δ = ∏[α_i+δ,α_i+h] increase to R as δ ↓ 0, T_a1_{R_δ}(x) → T_a1_R(x) for every x (k_a is bounded), and Fatou's lemma gives ‖1_RT_a1_R‖^p_{L^p(w)} ≤ 𝒯^pσ(R).

## 2. One point

Let 𝐐 = [−1,1]ⁿ. For a set E ⊂ 𝐐, "relative" means relative to 𝐐, and ∂_𝐐E is the relative boundary.

**Lemma 1.** *For every ε ∈ (0,1) there are K, L ∈ ℕ, η ∈ (0,ε), numbers a_1,…,a_L > 0 and closed cubes R_1,…,R_L ⊂ 𝐐 with [−η,η]ⁿ ⊂ R_j, depending only on ε, n, m, s, ω, C_0, c_0, χ, such that for all k ∈ 𝒦, x_0 ∈ ℝⁿ, r > 0, all σ and all x ∈ Q(x_0,ηr)*
 σ(Q(x_0,r)∖Q(x_0,εr)) ≤ εσ(Q(x_0,r))+Kr^sΣ_{j≤L}|T_{a_jr}1_{x_0+rR_j}(x)|. (2.1)

The point is that only cubes inside Q(x_0,r) that contain x are used. So nothing has to be known about σ outside Q(x_0,r).

*Proof.* By (1.1) we may assume x_0 = 0, r = 1. Let (R_j,a_j), j = 1, 2, …, be an enumeration of all pairs of a closed cube R ⊂ 𝐐 with rational vertices and 0 ∈ int R and a rational a > 0. Suppose that the lemma is false for some ε. Then for every L (with K = L and a suitable η_L ≤ min(1/L,ε/2) such that [−η_L,η_L]ⁿ ⊂ R_j for j ≤ L) there are k_L ∈ 𝒦, σ_L and x_L ∈ [−η_L,η_L]ⁿ with
 σ_L(𝐐∖Q(0,ε)) > εσ_L(𝐐)+LΣ_{j≤L}|T^{(L)}_{a_j}1_{R_j}(x_L)|. (2.2)
So σ_L(𝐐) > 0, and we normalize σ_L(𝐐) = 1.

**Step 1 (limits).** By (K1), (K2) and the theorem of Arzelà and Ascoli a subsequence of k_L converges to a kernel k, uniformly on compact subsets of {x ≠ y}; |k(x,y)| ≥ c_0|x−y|^{−s}. Passing to further subsequences, 1_𝐐σ_L → ν and, for every j, 1_{R_j}σ_L → ν_j weakly as measures on 𝐐. Then ν(𝐐) = 1, and since 𝐐∖int Q(0,ε) is closed, (2.2) gives
 ν(𝐐∖int Q(0,ε)) ≥ ε. (2.3)
Let κ(y) = k(0,y), y ∈ 𝐐∖{0}. The functions y ↦ χ(|x_L−y|/a_j)k_L(x_L,y) converge to χ(|y|/a_j)κ(y) uniformly on 𝐐, because they vanish for |x_L−y| ≤ a_j. By (2.2) |T^{(L)}_{a_j}1_{R_j}(x_L)| ≤ 1/L for L ≥ j. Hence
 ∫χ(|y|/a_j)κ(y)dν_j(y) = 0 for all j. (2.4)
Moreover 0 ≤ ν_j ≤ ν, ν_j is carried by R_j, and ν_j = ν on the relative interior of R_j. So
 0 ≤ 1_{R_j}ν−ν_j ≤ 1_{∂_𝐐R_j}ν. (2.5)

**Step 2 (general cubes).** Let 𝓡 be the set of the closed cubes R ⊂ 𝐐 with 0 ∈ int R and ν(∂_𝐐R) = 0. *For R ∈ 𝓡 and a > 0*
 ∫_Rχ(|y|/a)κ(y)dν(y) = 0. (2.6)
Let R = ∏[α_i,β_i]. There are cubes R_{j(l)} = ∏[α_i^{(l)},β_i^{(l)}] of our sequence and a_{j(l)} → a with α_i^{(l)} → α_i, β_i^{(l)} → β_i, such that α_i^{(l)} = −1 if α_i = −1 and β_i^{(l)} = 1 if β_i = 1. (If R = 𝐐, take R_{j(l)} = 𝐐. Otherwise the side h of R is < 2, for no i are both faces of R orthogonal to e_i in ∂𝐐, and we take a rational h^{(l)} → h and, for each i, a rational α_i^{(l)} → α_i or β_i^{(l)} → β_i, fixed equal to −1 or 1 where required; for large l these are cubes in 𝐐 with 0 in the interior.) The sets R△R_{j(l)} and ∂_𝐐R_{j(l)} lie in the relative neighbourhoods {y ∈ 𝐐: dist(y,∂_𝐐R) ≤ δ_l}, δ_l → 0, whose ν-measures tend to ν(∂_𝐐R) = 0. By (2.5) the total variation of 1_Rν−ν_{j(l)} tends to 0, and (2.6) follows from (2.4).

**Step 3 (all functions of |y|).** *Let G = Σ_lc_l1_{R_l} be a finite sum with R_l ∈ 𝓡 and G = 0 on a neighbourhood B(0,δ) of 0. Then for every ψ ∈ C([0,∞))*
 ∫_{𝐐∖{0}}ψ(|y|)G(y)κ(y)dν(y) = 0. (2.7)
For ψ = χ(·/a), a > 0, this is (2.6). The set of the ψ with (2.7) is a vector space, and only ψ on I = [δ,√n] matters; so it is enough that the span of the functions χ(·/a), a > 0, is dense in C(I). Let ϱ be a signed measure on I that annihilates these functions, and let ϱ̃ be its image under r ↦ log r. With X(t) = χ(e^t) we have ∫X(t−c)dϱ̃(t) = 0 for all c ∈ ℝ. Differentiation in c gives ∫X′(t−c)dϱ̃(t) = 0 for all c. Here X′ ∈ C_c^∞(ℝ), X′ ≥ 0, ∫X′ = 1. The left side is the convolution of ϱ̃ with X′(−·); the Fourier transforms of both are restrictions of entire functions, the second one is not identically 0, and their product is 0. So ϱ̃ = 0.

**Step 4 (ν = 0 off the origin).** Let μ = κν, an ℝ^m-valued measure on 𝐐∖{0}, finite off every neighbourhood of 0. For Z ⊊ {1,…,n} let H_Z = {y ∈ 𝐐: y_i = 0 ⟺ i ∈ Z}. These sets form a partition of 𝐐∖{0}. We prove |μ|(H_Z) = 0 by induction on #Z. Let |μ|(H_{Z′}) = 0 for all Z′ ⊊ Z (no assumption if Z = ∅). It is enough to find for every v ∈ H_Z a relative neighbourhood U of v with |μ|(U∩H_Z) = 0 (Lindelöf).
Let W = {1,…,n}∖Z ≠ ∅, v^* = max_{i∈W}|v_i| ≤ 1, v_* = min_{i∈W}|v_i| > 0. The interval (v^*,1+v_*) is not empty. We choose h in it such that
 h·#I ≠ 2Σ_{i∈I}|v_i| for all ∅ ≠ I ⊂ W, (2.8)
and such that the hyperplanes {y_i = ±h/2} (i ∈ Z) and, for the i ∈ W with |v_i| = 1, {y_i = v_i−h sgn v_i} are ν-null; only countably many h are excluded. Note h < 2. We may assume v_i > 0 for i ∈ W: apply the reflections y_i ↦ −y_i for the i with v_i < 0 to ν, κ and v; they preserve 𝐐, cubes, |y| and the sets H_Z, so (2.6), (2.7) and the induction hypothesis hold for the reflected ν, κ.
For i ∈ W let v_i^− < v_i^+ ≤ 1 be close to v_i, and such that the hyperplanes {y_i = v_i^±−h} are ν-null, and also {y_i = v_i^±}, except that v_i^+ = 1 is allowed. For θ ∈ {+,−}^W let
 R_θ = {y: v_i^{θ_i}−h ≤ y_i ≤ v_i^{θ_i} (i ∈ W), |y_i| ≤ h/2 (i ∈ Z)}.
If v_i^± is close to v_i, then −1 < v_i^±−h < 0 < v_i^± ≤ 1, because v^* < h < 1+v_*. So R_θ is a cube with side h, R_θ ⊂ 𝐐, 0 ∈ int R_θ, and R_θ ∈ 𝓡. For i ∈ W
 1_{[v_i^+−h,v_i^+]}−1_{[v_i^-−h,v_i^-]} = 1_{(v_i^-,v_i^+]}−1_{[v_i^-−h,v_i^+−h)}. (2.9)
Hence G = Σ_θ(∏_{i∈W}θ_i)1_{R_θ} = Σ_{I⊂W}(−1)^{#I}1_{B_I}, where B_I is the set of the y with y_i ∈ (v_i^-,v_i^+] for i ∈ W∖I, y_i ∈ [v_i^-−h,v_i^+−h) for i ∈ I, |y_i| ≤ h/2 for i ∈ Z. As W ≠ ∅, G = 0 near 0, and (2.7) applies.
On B_I all coordinates y_i, i ∈ W, are ≠ 0. So B_I is contained in the union of the H_{Z′}, Z′ ⊂ Z, and by the induction hypothesis only H_Z carries mass of μ there. On B_I∩H_Z we have y_i = 0 for i ∈ Z; so, as v_i^± → v_i, |y|² tends uniformly to ρ_I = Σ_{i∈W∖I}v_i²+Σ_{i∈I}(h−v_i)², and
 ρ_I−ρ_∅ = Σ_{i∈I}(h²−2hv_i) = h(h·#I−2Σ_{i∈I}v_i) ≠ 0 for I ≠ ∅ (2.10)
by (2.8). Therefore, if v_i^± are close enough to v_i, there is ψ ∈ C([0,∞)) with ψ(|y|) = 1 on B_∅∩H_Z and ψ(|y|) = 0 on B_I∩H_Z for all I ≠ ∅. By (2.7) with this function
 μ(B_∅∩H_Z) = 0, that is, μ{y ∈ H_Z: v_i^- < y_i ≤ v_i^+ for i ∈ W} = 0. (2.11)
(2.11) holds for all v_i^± in a set of the form {t ≤ 1: |t−v_i| < δ_v}∖(countable set), together with v_i^+ = 1 if v_i = 1. These boxes form a system that is closed under intersections and generates the relative Borel sets of H_Z near v. So μ vanishes on all Borel subsets of U∩H_Z for a relative neighbourhood U of v. This completes the induction.
Since |κ| > 0, we get ν(𝐐∖{0}) = 0, which contradicts (2.3). ∎

**Remark.** The truncations are used only in Step 3. They cannot be dropped in Lemma 1: for an odd φ ∈ C_c^∞(ℝ) the function
 f(u,v) = φ(u−v)(1_{u,v>0}−1_{u,v<0})+φ(u+v)(1_{u<0<v}−1_{v<0<u}) on ℝ²
satisfies ∫_Rf = 0 for every square R that contains 0. (Let R = [−q,p]×[−t,r], p+q = r+t, and let Φ be odd with Φ″ = φ. The four integrals give Φ(p)−Φ(r)−Φ(p−r), −Φ(t)+Φ(q)+Φ(t−q), Φ(r)−Φ(q)−Φ(r−q), −Φ(p)+Φ(t)+Φ(p−t), and p−r = t−q, p−t = r−q.) This remark is not used.

## 3. From one point to a cube

Lemma 1 is used with ε = 1/16; K, L, η, a_j, R_j are the corresponding data (for 𝒦, which is invariant under transposition). Fix ℓ > 0. For x ∈ ℝⁿ let S(x) = σ(Q(x,2ℓ)). We call x *σ-bad* if S(x) > 0 and σ(Q(x,2ℓ)∖Q(x,ℓ/8)) ≤ S(x)/8, and *σ-good* otherwise. *w-bad* and *w-good* are defined in the same way with w.

**Lemma 2.** (a) *If x is σ-good, then S(x)^{p−1}w(Q(x,2ηℓ)) ≤ C𝒯^pℓ^{sp}.* (b) *If x is w-good, then w(Q(x,2ℓ))^{p′−1}σ(Q(x,2ηℓ)) ≤ C(𝒯^t)^{p′}ℓ^{sp′}.* (c) *If x and x′ are σ-bad, then |x−x′|_∞ ≤ ℓ/4 or |x−x′|_∞ > 15ℓ/8. The same is true for w-bad points.*
*Proof.* (a) Let S(x) > 0. By Lemma 1 with x_0 = x, r = 2ℓ and because x is σ-good, for all z ∈ Q(x,2ηℓ)
 S(x)/8 < S(x)/16+K(2ℓ)^sΣ_{j≤L}|T_{2a_jℓ}1_{x+2ℓR_j}(z)|.
We subtract S(x)/16, take p-th powers and integrate over Q(x,2ηℓ) with respect to w. As Q(x,2ηℓ) ⊂ x+2ℓR_j ⊂ Q(x,2ℓ), the local tests give S(x)^pw(Q(x,2ηℓ)) ≤ Cℓ^{sp}Σ_j𝒯^pσ(x+2ℓR_j) ≤ C𝒯^pℓ^{sp}S(x). (b) is dual. (c) Let ℓ/4 < |x−x′|_∞ ≤ 15ℓ/8, both σ-bad, E = Q(x,ℓ/8), E′ = Q(x′,ℓ/8). Then E∩E′ = ∅, E′ ⊂ Q(x,2ℓ), E ⊂ Q(x′,2ℓ). So σ(E′) ≤ S(x)/8 and σ(E) ≤ S(x′)/8, while σ(E) ≥ 7S(x)/8 and σ(E′) ≥ 7S(x′)/8. Hence 7S(x′) ≤ S(x) and 7S(x) ≤ S(x′), a contradiction. ∎

**Lemma 3.** *Every closed cube Q_0 with side ℓ contains a closed cube Q_1 with side ℓ/2 such that*
 σ(Q_0)^{p−1}w(Q_0∖Q_1) ≤ C𝒯_*^pℓ^{sp} and σ(Q_0∖Q_1)^{p−1}w(Q_0) ≤ C𝒯_*^pℓ^{sp}. (3.1)
*Proof.* For x ∈ Q_0 we have Q_0 ⊂ Q(x,ℓ) ⊂ Q(x,2ℓ), so S(x) ≥ σ(Q_0) and w(Q(x,2ℓ)) ≥ w(Q_0).
*Case 1: there are a σ-bad point x ∈ Q_0 and a w-bad point y ∈ Q_0 with |x−y|_∞ > ℓ/2.* Every y′ ∈ Q(y,ℓ/8) satisfies ℓ/4 < |x−y′|_∞ ≤ 9ℓ/8, so y′ is σ-good by Lemma 2(c). Also Q(x,ℓ/8) ⊂ Q(y′,2ℓ), so S(y′) ≥ σ(Q(x,ℓ/8)) ≥ 7S(x)/8 ≥ 7σ(Q_0)/8. We cover Q(y,ℓ/8) by at most C cubes Q(y′,2ηℓ) with y′ ∈ Q(y,ℓ/8) and use Lemma 2(a): σ(Q_0)^{p−1}w(Q(y,ℓ/8)) ≤ C𝒯^pℓ^{sp}. As y is w-bad, w(Q(y,ℓ/8)) ≥ 7w(Q(y,2ℓ))/8 ≥ 7w(Q_0)/8. So σ(Q_0)^{p−1}w(Q_0) ≤ C𝒯^pℓ^{sp}, and (3.1) holds for every Q_1.
*Case 2: otherwise.* By Lemma 2(c) any two bad points of Q_0 (σ-bad or w-bad) have distance |·|_∞ ≤ ℓ/2, since distances in Q_0 are ≤ ℓ. So they lie in a closed cube Q_1 ⊂ Q_0 with side ℓ/2. All points of Q_0∖Q_1 are σ-good and w-good. We cover Q_0∖Q_1 by at most C cubes Q(x_i,2ηℓ), x_i ∈ Q_0∖Q_1. Lemma 2(a) gives the first inequality of (3.1); Lemma 2(b) gives w(Q_0)^{p′−1}σ(Q_0∖Q_1) ≤ C𝒯_*^{p′}ℓ^{sp′}, whose (p−1)-st power is the second one, because (p′−1)(p−1) = 1 and p′(p−1) = p. ∎

**Proposition 4 (off-diagonal condition).** *For every cube Q and disjoint Borel sets E, F ⊂ Q: σ(E)^{1/p′}w(F)^{1/p} ≤ C𝒯_*ℓ(Q)^s.*
*Proof.* Let ℓ = ℓ(Q), Q_0 = Q, and let Q_0 ⊃ Q_1 ⊃ Q_2 ⊃ … be obtained by iteration of Lemma 3; ℓ(Q_i) = 2^{−i}ℓ, ∩Q_i = {z}, and with D_i = Q_i∖Q_{i+1}
 σ(Q_i)^{p−1}w(D_i) ≤ C𝒯_*^p(2^{−i}ℓ)^{sp}, σ(D_i)^{p−1}w(Q_i) ≤ C𝒯_*^p(2^{−i}ℓ)^{sp}. (3.2)
Let σ(E), w(F) > 0, i_* = sup{i: w(F∩Q_i) ≥ ½w(F)}, j_* = sup{j: σ(E∩Q_j) ≥ ½σ(E)}. If i_* = j_* = ∞, then w(F∩{z}) ≥ ½w(F) > 0 and σ(E∩{z}) > 0, so z ∈ E∩F, which is impossible.
Let j_* ≤ i_*, j_* < ∞. Then σ(E∖Q_{j_*+1}) > ½σ(E), and w(Q_i) ≥ ½w(F) for i ≤ j_*. By the second part of (3.2)
 ½σ(E) ≤ Σ_{i≤j_*}σ(D_i) ≤ CΣ_i(𝒯_*^p(2^{−i}ℓ)^{sp}/w(F))^{1/(p−1)} ≤ C(𝒯_*^pℓ^{sp}/w(F))^{1/(p−1)}.
Let i_* < j_*. Then w(F∖Q_{i_*+1}) > ½w(F), σ(Q_i) ≥ ½σ(E) for i ≤ i_*, and by the first part of (3.2) ½w(F) ≤ Σ_{i≤i_*}w(D_i) ≤ C𝒯_*^pℓ^{sp}σ(E)^{−(p−1)}. In both cases σ(E)^{p−1}w(F) ≤ C𝒯_*^pℓ^{sp}. ∎

## 4. The tails: end of the proof of Theorem 1

By duality it is enough to bound 𝒜^{(1)}. It is enough to do this for half-open cubes Q = ∏(c_i−ℓ/2,c_i+ℓ/2]: a closed cube is the decreasing limit of the half-open cubes with the same centre and side ℓ+2δ, δ ↓ 0; replace σ(Q) by the larger number σ of the half-open cube, and use monotone convergence for the integral over the complements. Let c_Q = 0, σ(Q) > 0, and let Q_i be the half-open cube with centre 0 and side 2^iℓ, i ≥ 0; Q_0 = Q. By Proposition 4
 σ(Q_i)^{p−1}w(Q_{j+1}∖Q_i) ≤ C𝒯_*^p(2^jℓ)^{sp}, 0 ≤ i ≤ j. (4.1)

**Lemma 5.** *If m′ ≥ 1 and σ(Q_{m′}) ≤ 2σ(Q), then σ(Q)^{p−1}Σ_{j=0}^{m′−1}w(Q_{j+1}∖Q_j)(2^jℓ)^{−sp} ≤ C𝒯_*^p.*
*Proof.* Let Λ ≥ 4n be so large that C_0ω(√n/Λ) ≤ ½c_0. If |x|_∞ ≥ Λℓ and y ∈ Q, then |y| ≤ √nℓ ≤ ½|x|; so by (K2), (K3) |k(x,y)−k(x,0)| ≤ ½|k(x,0)|. All these vectors lie in the ball with centre k(x,0) and radius ½|k(x,0)|, hence, for 0 < a ≤ ℓ,
 |T_a1_Q(x)| ≥ ½c_0|x|^{−s}σ(Q) for |x|_∞ ≥ Λℓ. (4.2)
By (4.1) every single term of the sum in the lemma is ≤ C𝒯_*^pσ(Q_j)^{−(p−1)}σ(Q)^{p−1} ≤ C𝒯_*^p. So we may assume that m′ is large, 2^{m′−4} ≥ Λ, and we have to consider only the points of
 X = {x: Λℓ ≤ |x|_∞ ≤ h/4}, h = 2^{m′−2}ℓ,
because X contains Q_{j+1}∖Q_j for all but C values of j < m′.
*A decomposition of 1_Q.* For ξ ∈ {−1,0,1}ⁿ∖{0} let X_ξ be the set of the x with x_i > ℓ/2 if ξ_i = 1, x_i ≤ −ℓ/2 if ξ_i = −1, −ℓ/2 < x_i ≤ ℓ/2 if ξ_i = 0. These sets form a partition of ℝⁿ∖Q. Fix ξ and define functions u_i on ℝ:
 ξ_i = 1: u_i = 1_{(−ℓ/2,h−ℓ/2]}−1_{(ℓ/2,h+ℓ/2]}; ξ_i = −1: u_i = 1_{(ℓ/2−h,ℓ/2]}−1_{(−h−ℓ/2,−ℓ/2]};
 ξ_i = 0: u_i = 1_{(−ℓ/2,h−ℓ/2]}+1_{(ℓ/2−h,ℓ/2]}−1_{(−h/2,h/2]}.
All intervals have length h. In all cases u_i = 1_{(−ℓ/2,ℓ/2]}+e_i with |e_i| ≤ 1 and e_i = 0 off {h/2 ≤ |t| ≤ h+ℓ/2}; for ξ_i = 0 this is so because the sum of the first two indicators is 1_{(−ℓ/2,ℓ/2]}+1_{(ℓ/2−h,h−ℓ/2]} and h ≥ ℓ. So
 ∏_iu_i(y_i) = 1_Q(y)+E(y), |E| ≤ 2ⁿ, E = 0 off {h/2 ≤ |y|_∞ ≤ h+ℓ/2} ⊂ Q_{m′}, (4.3)
and the product is a sum Σ_θ±1_{R_θ} with at most 3ⁿ half-open cubes R_θ ⊂ Q_{m′} of side h. The point is: *every x ∈ X_ξ∩X lies in all the cubes R_θ.* (Check each coordinate: if ξ_i = 1, then ℓ/2 < x_i ≤ h/4; if ξ_i = −1, then −h/4 ≤ x_i ≤ −ℓ/2; if ξ_i = 0, then −ℓ/2 < x_i ≤ ℓ/2; and h ≥ 4ℓ.)
*Conclusion.* For x ∈ X_ξ∩X and y with E(y) ≠ 0 we have |x−y| ≥ h/4, so |T_aE(x)| ≤ Ch^{−s}σ(Q_{m′}). With (4.2), (4.3)
 ½c_0|x|^{−s}σ(Q) ≤ Σ_θ|T_a1_{R_θ}(x)|+Ch^{−s}σ(Q_{m′}), x ∈ X_ξ∩X.
We take p-th powers and integrate over X_ξ∩X with respect to w. Since X_ξ∩X ⊂ R_θ, the local tests (Section 1, half-open cubes) and σ(Q_{m′}) ≤ 2σ(Q) give
 σ(Q)^p∫_{X_ξ∩X}|x|^{−sp}dw ≤ C𝒯^pσ(Q_{m′})+Ch^{−sp}σ(Q_{m′})^pw(Q_{m′}∖Q) ≤ C𝒯_*^pσ(Q),
where the last term was estimated by (4.1): σ(Q)^{p−1}w(Q_{m′}∖Q) ≤ C𝒯_*^ph^{sp}. Divide by σ(Q) and sum over ξ. ∎

*End of the proof.* Let i_0 = 0 and, as long as it exists, let i_{q+1} be the smallest i > i_q with σ(Q_i) > 2σ(Q_{i_q}). Then σ(Q_{i_q}) ≥ 2^qσ(Q). For i_q ≤ i < i_{q+1} (i_{q+1} = ∞ if it does not exist) we have σ(Q_i) ≤ 2σ(Q_{i_q}). Lemma 5 for the cube Q_{i_q}, and (4.1) for the last index j = i_{q+1}−1, give
 Σ_{i_q≤j<i_{q+1}}w(Q_{j+1}∖Q_j)(2^jℓ)^{−sp} ≤ C𝒯_*^pσ(Q_{i_q})^{−(p−1)} ≤ C𝒯_*^p2^{−q(p−1)}σ(Q)^{−(p−1)}.
(If i_{q+1} = ∞, apply Lemma 5 with every m′.) We sum over q. As ℓ+|x| ≥ 2^{j−1}ℓ for x ∉ Q_j,
 σ(Q)^{p−1}∫_{Q^c}(ℓ+|x|)^{−sp}dw(x) ≤ Cσ(Q)^{p−1}Σ_{j≥0}w(Q_{j+1}∖Q_j)(2^jℓ)^{−sp} ≤ C𝒯_*^p. ∎

## 5. Proof of Theorem 2

*(i) ⇒ (ii).* Let |Ω| ≥ c_0 > 0 and let ω_Ω be the modulus of continuity of Ω. For z, z′ ≠ 0 with |z−z′| ≤ ½|z| we have |z/|z|−z′/|z′|| ≤ 2|z−z′|/|z| and ||z|^{−s}−|z′|^{−s}| ≤ C|z−z′||z|^{−s−1}. So k ∈ 𝒦 with ω(t) = ω_Ω(2t)+t and suitable C_0. Use Theorem 1.
*(ii) ⇒ (iii).* 𝒯 ≤ N, and 𝒯^t ≤ CN, because T_a^tg = (T_a^*(ge_1),…,T_a^*(ge_m)) with the adjoint T_a^*: L^{p′}(w;ℝ^m) → L^{p′}(σ).
*(iii) ⇒ (i).* Let Ω(θ_0) = 0; we construct σ, w with densities that are bounded on bounded sets, N < ∞ and 𝒜 = ∞. For j ≥ 1 let t_j = 2^{−j}, P_j = 2^{j+3}e_1. By continuity there is ϱ_j ∈ (0,t_j/(8n)] with |Ω(v/|v|)| ≤ 2^{−j}t_j^s whenever |v−t_jθ_0| ≤ 2ϱ_j. Let B_j = B(P_j,ϱ_j), B_j′ = B(P_j+t_jθ_0,ϱ_j),
 σ = Σ_j|B_j|^{−1}1_{B_j}dx, w = Σ_j|B_j′|^{−1}1_{B_j′}dx.
All these balls have mass 1, and a bounded set meets only finitely many of them. For x ∈ B_j′, y ∈ B_j we have |x−y| ≥ t_j/2, so |k(x,y)| ≤ C2^{−j}. For x ∈ B_i′, y ∈ B_j, i ≠ j, |x−y| ≥ 2^{max(i,j)+1}, so |k(x,y)| ≤ C2^{−s·max(i,j)}. As |k_a| ≤ |k|, |T_af| ≤ Σ_jb_{ij}∫_{B_j}|f|dσ on B_i′ with Σ_ib_{ij} ≤ C and Σ_jb_{ij} ≤ C. By Schur's test and ∫_{B_j}|f|dσ ≤ (∫_{B_j}|f|^pdσ)^{1/p} we get N ≤ C.
Let Q be the cube with centre P_j and side 2ϱ_j. Then σ(Q) ≥ 1, Q∩B_j′ = ∅ since (√n+1)ϱ_j < t_j, and ℓ(Q)+|x−c_Q| ≤ 2t_j on B_j′. So 𝒜^{(1)} ≥ (2t_j)^{−s} for all j. ∎

## 6. Doubling measures: Theorem 3 and Corollary 4

Let 𝒦_S be the class of the kernels with (K1), (K2) and Stein ellipticity (constants C_0, c_0, modulus ω; the vector e may depend on k). It is invariant under the scaling of (1.1), and so is the class of the doubling measures with constant C_d.

**Lemma 6.** *There are K, L ∈ ℕ, η ∈ (0,1), numbers a_1,…,a_L > 0 and closed cubes R_1,…,R_L ⊂ 𝐐 with [−η,η]ⁿ ⊂ R_j, depending only on n, m, s, ω, C_0, c_0, C_d, χ, such that for all k ∈ 𝒦_S, all doubling σ with constant C_d, all x_0 ∈ ℝⁿ, r > 0 and all x ∈ Q(x_0,ηr)*
 σ(Q(x_0,r)) ≤ Kr^sΣ_{j≤L}|T_{a_jr}1_{x_0+rR_j}(x)|. (6.1)
*Proof.* Let x_0 = 0, r = 1, and suppose that this is false. As in the proof of Lemma 1 there are k_L ∈ 𝒦_S with unit vectors e_L, doubling measures σ_L, normalized by σ_L(𝐐) = 1 (σ_L(𝐐) > 0, since σ_L is doubling), and points x_L → 0 with Σ_{j≤L}|T^{(L)}_{a_j}1_{R_j}(x_L)| ≤ 1/L. Steps 1–4 of the proof of Lemma 1 use (2.2) only through this last fact and through ν(𝐐) = 1, and they use (K3) only in their last sentence. So they give a limit kernel k with (K1), (K2) and a measure ν on 𝐐, ν(𝐐) = 1, such that κ = k(0,·) satisfies κν = 0 on 𝐐∖{0}, that is, κ = 0 ν-a.e. on 𝐐∖{0}. Passing to a subsequence, let e_L → e. By local uniform convergence |κ(ρe)| ≥ c_0ρ^{−s} for all ρ > 0. By (K2) |κ(y)−κ(|y|e)| ≤ C_0ω(|y/|y|−e|)|y|^{−s}; so κ ≠ 0 on the cone {y ≠ 0: |y/|y|−e| < δ_0} for some δ_0 > 0, and there is a closed cube Q ⊂ 𝐐∖{0} with side q > 0 on which κ ≠ 0. Since 𝐐 ⊂ (4/q)Q, the doubling property gives σ_L(Q) ≥ C_d^{−⌈log_2(4/q)⌉} for all L, and since Q is closed, ν(Q) ≥ limsup_Lσ_L(Q) > 0. This contradicts κ = 0 ν-a.e. on Q. ∎

*Proof of Theorem 3.* Let Q = Q(x_0,r), so ℓ(Q) = 2r. We take p-th powers in (6.1) and integrate over Q(x_0,ηr) with respect to w. As Q(x_0,ηr) ⊂ x_0+rR_j ⊂ Q, the local tests give σ(Q)^pw(Q(x_0,ηr)) ≤ Cr^{sp}𝒯^pσ(Q). By doubling, w(Q) ≤ Cw(Q(x_0,ηr)), and 0 < σ(Q) < ∞. So σ(Q)^{p−1}w(Q) ≤ C𝒯^pℓ(Q)^{sp}. For the bound with 𝒯^t apply this to the transposed kernel k^t(y,x) = k(x,y), the measures (w,σ) and the exponent p′; k^t is Stein elliptic with the vector −e, because |k^t(y,y−re)| = |k(y−re,y)| ≥ c_0r^{−s}. ∎

*Proof of Corollary 4.* [T1C, Theorem C] (conditional on Theorem 3.1 of arXiv:2612.32079v1): for doubling σ, w and kernels with the stated bounds for the derivatives N ≤ C(A_2^{1/2}+𝒯_sh+𝒯_sh^t), A_2 = sup_Qσ(Q)w(Q)|Q|^{−2}. By the mean value theorem (K2) holds with ω(t) = Ct. By Remark (1) 𝒯 ≤ 𝒯_sh, and Theorem 3 with p = 2, s = n gives A_2^{1/2} ≤ C𝒯 ≤ C𝒯_sh. The converse 𝒯_sh+𝒯_sh^t ≤ (1+√m)N is [T1C, (4.1)]. ∎

*Remark.* For arbitrary measures a zero of Ω destroys the implication "local tests ⟹ one-tailed conditions" (Theorem 2). In the limit argument the measure ν may then live on the zero cone of κ; for doubling measures this is impossible.

## 7. Bearing on the sheet, and what stays open

*Sheet, "What remains open":* "for n ≥ 2 and arbitrary measures, whether tests on indicators suffice in (a) …, and whether the local tests on cubes imply the A_2 conditions." The second question is answered. **Arbitrary measures:** yes for every non-degenerate kernel (Theorem 1; for p = 2, s = n this is 𝒜_2 ≤ C(𝒯+𝒯^t) with the tests of the sheet), and for homogeneous kernels only for these (Theorem 2). **Doubling measures:** yes for every Stein elliptic kernel, and then each of the two tests is enough (Theorem 3). For the vector of Riesz transforms and arbitrary measures this was known (Lemma 2.1 of arXiv:2612.32079v1).
*Consequence for the sheet:* in Theorem 1(c) there (doubling measures, smooth Stein elliptic kernels, conditional on (H)) the A_2 condition can be omitted: N ∼ 𝒯+𝒯^t. For doubling measures this gives, conditionally, the full T1 theorem for every smooth Stein elliptic kernel, for example for a single Riesz transform; the T1 theorems for doubling measures that we found in the literature have a Muckenhoupt condition as a separate hypothesis.

**Open.** (O1) Whether the two local tests on indicators characterize boundedness for non-degenerate kernels, n ≥ 2, arbitrary measures (T1 theorem; conditional on Theorem 3.1 of arXiv:2612.32079v1 it would be enough to bound the tests on polynomials by the tests on indicators). *Comment (not checked in detail):* in arXiv:2612.32079v1, after Lemma 2.1 and Theorem 3.1, the special form of the Riesz kernel seems to be used only in Section 7. There the normal component of the Riesz kernel near a smooth graph dominates the positive kernel (t_x+t_y)|x−y|^{−n−1}1_{|x−y|≥c·max(t_x,t_y)}, where t is the distance to the graph. For a general non-degenerate kernel, a bound for this positive operator by the tests of the kernel is missing. (O2) One Riesz transform and other degenerate kernels, arbitrary measures: which tests replace the A_2 conditions. (O3) p ≠ 2: Theorem 1 gives the scalar conditions 𝒜 for all p, but for p ≠ 2 scalar conditions and scalar tests are not sufficient (Alexis, Luna-Garcia, Sawyer and Uriarte-Tuero). (O4) Constants: C in Theorem 1 comes from a compactness argument.

## 8. Literature

[T1C] `targets/two-weight-t1-corollaries/constructor_A.md`: Theorem C (conditional), Lemma 7.1(c), (4.1); and the sheet N017.
[LSVW] J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, preprint). Lemma 2.1: local tests ⟹ one-tailed conditions for the vector of Riesz transforms in every dimension; the proof uses the oddness of the kernel (∬(x−y)·K(x−y) ≥ 0) and the sign of one component far from a cube. The grouping of the dilates 2^iQ by the growth of σ in our Section 4 is the same device.
[S26] E. T. Sawyer, arXiv:2302.13920v14, Lemma 3: for the Hilbert transform (n = 1) the local tests imply the A_2 condition for adjacent intervals; the argument uses the constant sign of the kernel on each side of the diagonal.
[SW] E. T. Sawyer, B. D. Wick, J. Geom. Anal. 35 (2025), 44 (arXiv:2211.01920), Theorem 1(1): for Stein elliptic kernels the (quadratic) tests with output in the tripled cube imply an offset A_p condition, in which the second cube may be chosen near the first one; for a homogeneous kernel this is a condition in the directions where Ω ≠ 0, so there is no conflict with Theorem 2.
[SSU16] E. T. Sawyer, C.-Y. Shen, I. Uriarte-Tuero, arXiv:1505.07816v3, Section 4: necessity of A_2 (with holes) from the norm inequality, for vectors of kernels that are elliptic in all directions.

| Statement | Verdict |
|---|---|
| Theorem 1, n = 1 | KNOWN for the Hilbert transform [S26], for real kernels by the same argument, and for vector-valued kernels in [T1C, audit]; for p ≠ 2 not found stated. |
| Theorem 1, vector of Riesz transforms, p = 2 | KNOWN [LSVW, Lemma 2.1]. |
| Theorem 1, all non-degenerate kernels, n ≥ 2, all p | NEW AS FAR AS WE CAN TELL. |
| Theorem 2 | NEW AS FAR AS WE CAN TELL; that A_2 is not necessary for the norm inequality for one Riesz transform is in Sawyer–Shen–Uriarte-Tuero, arXiv:1310.4484v3, Remark 1 (measures on a line), and in [T1C, D1] (densities). |
| Theorem 3 | NEW AS FAR AS WE CAN TELL. Known: for Stein elliptic kernels the tests with output in the tripled cube imply the A_p condition for doubling measures (offset condition of [SW, Theorem 1(1)]), and the norm inequality implies A_2 (M. Alexis, E. Sawyer, I. Uriarte-Tuero, arXiv:2111.06277v4, Lemma 10; [T1C, Theorem C]). |
| Corollary 4 | conditional on Theorem 3.1 of [LSVW]; new as far as we can tell. The T1 theorem for doubling measures with A_2 as a hypothesis: [T1C, Theorem C] (conditional), for the vector of Riesz transforms Lacey and Wick. |

Search (22 December 2026): arXiv abstracts "local testing" with "Muckenhoupt"/"two weight", "testing conditions" with "imply" and "Muckenhoupt", "elliptic" with "testing"; full texts of [LSVW], [S26], [SW], [SSU16] and of arXiv:1907.07571 for "local testing", "tripled", "necessity". No statement of Theorem 1 for general kernels was found.

## 9. The steps an auditor should attack first

1. Lemma 1, Step 1: the weak limits ν_j of 1_{R_j}σ_L, and (2.5); the uniform convergence of the truncated kernels at x_L → 0.
2. Lemma 1, Step 2: that R △ R_{j(l)} lies near the *relative* boundary of R in 𝐐 (faces of R in ∂𝐐 are kept fixed).
3. Lemma 1, Step 3: density of the span of χ(·/a) in C([δ,√n]).
4. Lemma 1, Step 4: the cube R_θ contains 0 in its interior and lies in 𝐐 for h ∈ (v^*,1+v_*); (2.10); the induction over the strata H_Z and the π-system in (2.11).
5. Lemma 2(c) and Case 1 of Lemma 3: the numbers 1/8, 1/4, 15/8.
6. Proposition 4: the case distinction with i_*, j_*.
7. Lemma 5: that x ∈ X_ξ∩X lies in *all* cubes R_θ, and that E vanishes near Q.
8. Theorem 2, (iii) ⟹ (i): Schur's test and the size of k between different clusters.
9. Lemma 6: that Steps 1–4 of Lemma 1 do not use (K3); that ν charges every cube of 𝐐 (doubling), and that κ ≠ 0 on a cone (Stein ellipticity, limits of the vectors e_L).
10. Corollary 4: the definitions of N and the tests (one or two truncations), and the statement of [T1C, Theorem C].

## 10. Proposed text for the sheet

```latex
\begin{theorem}[local tests and the Muckenhoupt conditions]\label{t:locA}
Let $1<p<\infty$, $s>0$, $n\ge1$, and let $k$ be a kernel with $|k(x,y)|\le C_0|x-y|^{-s}$,
$|k(x,y)-k(x',y)|+|k(y,x)-k(y,x')|\le C_0\,\omega\bigl(\tfrac{|x-x'|}{|x-y|}\bigr)|x-y|^{-s}$ for $|x-x'|\le\frac12|x-y|$, where $\omega(t)\to0$ as $t\to0$, and
$|k(x,y)|\ge c_0|x-y|^{-s}$. Let $T_a$ be the operator with the kernel $\chi(|x-y|/a)k(x,y)$ and the measure $\sigma$, and let $\mathcal T$, $\mathcal T^t$ be the local tests on indicators of cubes for $L^p(\sigma)\to L^p(w)$,
\[
\mathcal T=\sup_{a,R}\frac{\|\mathbf 1_RT_a\mathbf 1_R\|_{L^p(w)}}{\sigma(R)^{1/p}},\qquad
\mathcal T^t=\sup_{a,R}\frac{\|\mathbf 1_RT_a^t\mathbf 1_R\|_{L^{p'}(\sigma)}}{w(R)^{1/p'}} .
\]
Then for all positive locally finite measures $\sigma,w$ on $\R^n$
\begin{multline*}
\sup_Q\sigma(Q)^{1/p'}\Bigl(\int_{\R^n\setminus Q}\frac{dw(x)}{(\ell(Q)+|x-c_Q|)^{sp}}\Bigr)^{1/p}\\
+\sup_Qw(Q)^{1/p}\Bigl(\int_{\R^n\setminus Q}\frac{d\sigma(y)}{(\ell(Q)+|y-c_Q|)^{sp'}}\Bigr)^{1/p'}\le C(\mathcal T+\mathcal T^t).
\end{multline*}
For a homogeneous kernel $\Omega(\frac{x-y}{|x-y|})|x-y|^{-s}$ with continuous $\Omega$ such a bound holds if and only if $\Omega$ has no zero; if $\Omega(\theta_0)=0$ for some $\theta_0$, there are $\sigma,w$ for which $T_a$ is bounded uniformly in $a$, but the left side is infinite.

If $\sigma$ and $w$ are doubling, the condition $|k(x,y)|\ge c_0|x-y|^{-s}$ can be replaced by Stein ellipticity, $|k(x,x+re)|\ge c_0r^{-s}$ for one unit vector $e$ and all $x$, $r>0$; then $\sup_Q\sigma(Q)^{1/p'}w(Q)^{1/p}\ell(Q)^{-s}\le C\min(\mathcal T,\mathcal T^t)$.
\end{theorem}

\noindent For $p=2$, $s=n$ this answers the question whether, for $n\ge2$, the local tests on cubes imply the $A_2$ conditions: yes for all non-degenerate kernels, and for homogeneous kernels only for these. No smoothness beyond continuity (in a scale invariant sense) is needed. \emph{Consequence (conditional on (H)):} in Theorem~\ref{t:cond}(c) the $A_2$ condition is superfluous: for doubling measures and every smooth Stein elliptic kernel, for instance one Riesz transform, $N\sim\mathcal T+\mathcal T^t$.

\medskip\noindent\emph{Proof in brief.} \emph{One point.} For $\varepsilon>0$ there are finitely many cubes $R_j\subset[-1,1]^n$ with $0$ in the interior and numbers $a_j$ such that for all $\sigma$, $x_0$, $r$ and all $x$ near $x_0$
\[
\sigma(Q(x_0,r)\setminus Q(x_0,\varepsilon r))\le\varepsilon\,\sigma(Q(x_0,r))+Kr^s\sum_j|T_{a_jr}\mathbf 1_{x_0+rR_j}(x)|,\qquad Q(x_0,r)=\{|y-x_0|_\infty\le r\}.
\]
If not, a compactness argument gives a kernel $k$ and a measure $\nu\ne0$ on $[-1,1]^n\setminus\{0\}$ with $\int_R\chi(|y|/a)k(0,y)\,d\nu(y)=0$ for all cubes $R\ni0$ in $[-1,1]^n$ and all $a>0$. Linear combinations of the functions $\chi(|y|/a)$ approximate every function of $|y|$, so $|y|$ can be localized. The $2^n$ cubes $\prod_i[v_i^\pm-h,v_i^\pm]$ with alternating signs give the sum of the indicators of small boxes near the points with coordinates $v_i$ or $v_i-h$. For almost every $h$ the point $v$ is the only one of these points with its distance to $0$. So the measure $k(0,\cdot)\nu$ vanishes near every point $v$ (points on the coordinate planes by induction on the number of zero coordinates), and since $k\ne0$, $\nu=0$, a contradiction.
\emph{One cube.} If $\sigma$ is not concentrated near $x_0$, that is, if $\sigma(Q(x_0,r)\setminus Q(x_0,\varepsilon r))>2\varepsilon\,\sigma(Q(x_0,r))$, then integration over $x$ and the tests give $\sigma(Q(x_0,r))^{p-1}w(Q(x_0,\eta r))\le C\mathcal T^pr^{sp}$ for some $\eta=\eta(\varepsilon)$. The exceptional points lie in one cube of half the size, and iteration gives $\sigma(E)^{1/p'}w(F)^{1/p}\le C(\mathcal T+\mathcal T^t)\ell(Q)^s$ for disjoint $E,F\subset Q$.
\emph{Tails.} If $\sigma(2^mQ)\le2\sigma(Q)$, then $\mathbf 1_Q$ is, up to a function supported far from $Q$, a combination of $3^n$ cubes of side $2^{m-2}\ell(Q)$ that all contain a given point $x\notin Q$ (choose, for each coordinate, intervals to the left or to the right of $x_i$, or around it). So the tests bound $\sigma(Q)^{p-1}\int|x|^{-sp}dw$ over this range uniformly in $m$; then group the cubes $2^iQ$ by the growth of $\sigma$, as in \cite[Lemma~2.1]{LSVW}.
\emph{Zeros.} If $\Omega(\theta_0)=0$, take unit masses at very small balls near points $P_j$ and $P_j+2^{-j}\theta_0$, $P_j\to\infty$. \emph{Doubling measures.} In the compactness argument the limit $\nu$ of doubling measures charges every cube, and $k(0,\cdot)=0$ holds $\nu$-almost everywhere off the origin; so $k(0,\cdot)$ would vanish on a cube in the direction $e$, which contradicts Stein ellipticity. This gives $\sigma(Q(x_0,r))\le Kr^s\sum_j|T_{a_jr}\mathbf 1_{x_0+rR_j}(x)|$ for $x$ near $x_0$, and the test and the doubling property of $w$ give the $A_p$ condition. $\square$

\noindent\emph{Credit.} Known: the Hilbert transform (Sawyer \cite{S26}), and the vector of Riesz transforms in every dimension \cite[Lemma~2.1]{LSVW}, whose proof uses the oddness of the kernel; for kernels that are elliptic in the sense of Stein, tests with output in the tripled cube imply a condition for pairs of nearby cubes \cite[Theorem~1(1)]{SW}. New as far as we can tell: the theorem for general non-degenerate kernels ($n\ge2$), its converse, and the statement for doubling measures.
\emph{Open:} whether the two local tests on indicators characterize boundedness for non-degenerate kernels when $n\ge2$ (for the vector of Riesz transforms they do \cite{LSVW}).
```
