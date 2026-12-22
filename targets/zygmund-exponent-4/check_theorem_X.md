Curated by Paata Ivanisvili

# Check of Theorem X (dust with small holes, any number of scales, all ratios ≥ 2; problem N133)

22 December 2026. OWN PROOF SAVED 12:22 PT, before the proof in `theorem_X.md` was read.

@@VERDICT@@

## 1. Own proof of Theorem X

*What I knew.* The statement (Section 1 of `theorem_X.md`, md5 9c8cdadfd6406e4dab5c358c9add009a) and the titles of its sections, which I had seen in a list of headings. Tools: Statements C and D and (F1)–(F3) of `blind_statements_A.md`; C and D are proved in `blind_reconstruction_A.md`.

**Conventions.** n = ⌊8R/μ⌋ ≥ 8, X = 2R/μ ≥ 2. Subsets of 𝕋 are 1-periodic subsets of ℝ. K^e is the closed e-neighbourhood. A hole of scale j has length ≤ h_j := ρ_jd_j ≤ c_0d_j/A. Holes are closed. We delete every hole that is contained in a hole of a larger scale; E does not change. The closure of the complement of I is one more hole 𝓗_0 (none if I = 𝕋), of scale 0.

**Statement C with a fixed n.** Statement C holds for every measurable G ⊃ E in the place of E, with |G| ≥ μ, with the same n and with μ in the factor 4(n+1)/μ, as soon as |⋂_{k≤n}(G−kt)| ≥ μ/2: in the proof dim V ≤ 4R/(μ/2), so dim V ≤ n. Hence if t is random and every x ∈ B ⊂ 𝕋∖G satisfies P_t(|G_x| ≤ N, G_x ⊂ [−w,w]) ≥ ½, where w ≤ Cn, then by averaging over t
(1.1) ∫_{G∪B}|f|² ≤ X^{CN}∫_G|f|² for f ∈ L²_Λ.

**Random steps.** Let t be uniform in [τ/2,τ], x ∈ ℝ and D' measurable. Then
(1.2) Σ_{l≠0}P(x+lt ∈ D') ≤ (4/τ)|D'|.
Indeed for l ≥ 1 the sum is (2/τ)∫1_{D'}(x+u)Σ_{l: lτ/2≤u≤lτ}l^{−1}du, and the inner sum is 0 for u < τ/2, at most 1 for τ/2 ≤ u < τ, and at most (u/τ+1)·τ/u ≤ 2 for u ≥ τ.

**Constants.** M = 2^{14}, m_0 = 15, ν = 31, c_1 = 1/100, c_0 = c_1/(100νM), κ_0 = 100ν, and θ_0 > 0 is a small absolute constant, chosen in 1.4.

### 1.1. Batches

We divide {L,…,1} from the smallest cells upwards into batches b = 1, 2, … of consecutive scales, batch b = {j: h_b' < j ≤ i_b}, i_1 = L, i_{b+1} = h_b'. Let D_b = d_{h_b'+1} be the largest and d_{i_b} the smallest cell of the batch, m_b the number of its scales and σ_b = Σ_{j∈b}ρ_j. Numbers ϑ_b ≥ 0 are defined in 1.2; ϑ_{b−1} depends only on the batches before b, ϑ_0 = 0. Let i = i_b be given. Let h ≤ i be the smallest index ≥ 0 with An(Σ_{h<j≤i}ρ_j+ϑ_{b−1}) ≤ θ_0 (h = i if already ϑ_{b−1} or ρ_i is too large).
- *Light batch*, if h < i and d_{h+1} ≥ M²d_i: h_b' = h, u_b := D_b/M.
- *Short batch*, otherwise: h_b' is the largest index with d_{h_b'} ≥ Md_i, or 0 if there is none; u_b := d_i.

Put r_b = c_1u_b/A. In a short batch D_b < Md_i, so m_b ≤ m_0. We have
(1.3) r_b ≥ Mr_{b−1}, u_b ≤ D_b, h_j ≤ r_b/(100ν) for j ∈ b.
For the first claim note that u_b ≥ Md_{i_b} if b is light, and u_b = d_{i_b} if b is short; moreover d_{i_b} ≥ 2D_{b−1} = 2Mu_{b−1} if b−1 is light and d_{i_b} ≥ Mu_{b−1} if b−1 is short. For the last claim D_b ≤ Mu_b in both cases.

### 1.2. Trees of holes

Let H be a hole of batch b. If there is a hole of a later batch (𝓗_0 included) at a distance ≤ r_b from H, we choose one of them as the *parent* of H; otherwise H is *free*. So the holes form trees whose roots are the free holes and 𝓗_0. Let a_1 < b be the batch of a descendant. By (1.3) every descendant from the batches < b of a hole K lies in K^{1.1r_{b−1}}, because the links have lengths ≤ r_a+r_a/100 with different a < b.

*Mass.* Let Θ_a be the maximal total length of all those descendants of a hole of a batch > a whose chain to this hole contains only batches ≤ a. A child of K from batch a and of scale j is not contained in K and has distance ≤ r_a from K, so it meets one of the two intervals of length r_a next to K. So there are at most 2(r_a/d_j+2) such children. Hence with Θ_0 = 0
Θ_a ≤ Θ_{a−1}+Σ_{j∈a}2(r_a/d_j+2)(h_j+Θ_{a−1}).
Put ϑ_a = Θ_a/d_{i_{a+1}} (for the last batch it is not needed). As the ratios are ≥ 2, Σ_{j∈a}1/d_j ≤ 2/d_{i_a}, Σ_{j∈a}h_j ≤ σ_aD_a and d_{i_{a+1}} ≥ 2D_a. So
ϑ_a ≤ (2r_aσ_a+4σ_aD_a)/d_{i_{a+1}}+ϑ_{a−1}((4m_a+1)d_{i_a}+4r_a)/d_{i_{a+1}} ≤ 3σ_a+¼ϑ_{a−1}.
For the second term: if a is short, then d_{i_{a+1}} ≥ Md_{i_a}, m_a ≤ 15; if a is light, then d_{i_{a+1}} ≥ 2max(M²,2^{m_a−1})d_{i_a}; and 4r_a ≤ 4c_1D_a. Therefore
(1.4) Σ_aϑ_a ≤ 4Σ_jρ_j.

### 1.3. One batch: geometry

Let 𝒟_{b−1} be the union of all trees whose root belongs to a batch ≥ b or is 𝓗_0, and E_{b−1} = 𝕋∖𝒟_{b−1}. So E_0 = E, E_{b−1} ⊂ E_b, and 𝒟_{b−1} contains all holes of the batches ≥ b. In step b we fill the trees whose root lies in batch b.

Let K_0 be a free hole of batch b, x a point of its tree, and W = K_0^{r_b/2}. No hole of a later batch meets K_0^{r_b}. Let H' ⊂ 𝒟_{b−1} be a hole of a batch < b that meets W. Its first ancestor Y from a batch ≥ b has distance ≤ 1.1r_{b−1} from it, so Y meets K_0^{r_b} and belongs to batch b. So 𝒟_{b−1}∩W is contained in the union of the holes Y of batch b that meet K_0^{0.6r_b} and of their descendants. There are at most 1.3r_b/d_j+2 such Y of scale j. Hence
(1.5) |𝒟_{b−1}∩W| ≤ Σ_{j∈b}(1.3r_b/d_j+2)(h_j+ϑ_{b−1}d_{i_b}) ≤ 4σ_bD_b+ϑ_{b−1}(2.6r_b+2m_bd_{i_b}) ≤ C_5(σ_b+ϑ_{b−1})Ar_b.
(Short: D_b < Md_{i_b} and d_{i_b} = Ar_b/c_1. Light: m_bd_{i_b} ≤ D_b and D_b = MAr_b/c_1.)

Let t be uniform in [τ/2,τ], τ = r_b/(κ_0n), so nt ≤ r_b/κ_0.

*Hypothesis of Statement C for E_{b−1} and every such t.* Let x ∈ E_{b−1}, x+kt ∈ 𝒟_{b−1}, 1 ≤ k ≤ n. A hole Y of a batch ≥ b together with its descendants from the batches < b lies in Y^{1.1r_{b−1}}. So for each Y the measure of these x is at most 2.2r_{b−1}+r_b/κ_0 ≤ r_b/10. The later batches have at most 2|I|/d_{i_{b+1}} ≤ |I|/D_b holes, together at most (|I|/D_b)·c_1D_b/(10A) ≤ μ/1000; 𝓗_0 gives at most r_b/10 ≤ c_1d_1/10 ≤ μ/1000. In a short batch there are at most 2|I|/d_{i_b} holes Y, together at most μ/500. In a light batch we use instead that the measure is at most n times the mass, n Σ_{j∈b}(|I|/d_j)(h_j+ϑ_{b−1}d_{i_b}) ≤ 2n|I|(σ_b+ϑ_{b−1}) ≤ 2θ_0μ. The sum is less than μ/4, so |⋂_k(E_{b−1}−kt)| ≥ |E_{b−1}|−μ/4 ≥ μ/2.

### 1.4. One batch: filling

*Light batch.* For 1 ≤ |l| ≤ n we have x+lt ∈ W. By (1.2) and (1.5) the probability that some x+lt, 1 ≤ |l| ≤ n, lies in 𝒟_{b−1} is at most (4/τ)C_5(σ_b+ϑ_{b−1})Ar_b = 4C_5κ_0An(σ_b+ϑ_{b−1}) ≤ 4C_5κ_0θ_0 ≤ ½, if θ_0 is small. So G_x = {0} with probability ≥ ½. By (1.1) with N = w = 1 the step costs a factor X^C.

*Short batch.* 𝒟_{b−1}∩W is covered by at most Σ_{j∈b}(1.3r_b/d_j+2) ≤ 0.03+2m_0 < ν intervals Y^{1.1r_{b−1}} of lengths ≤ r_b/(100ν)+2.2r_b/M ≤ r_b/(40ν). A chain that starts at x, has steps of length ≤ nt ≤ r_b/(100ν) and runs in 𝒟_{b−1}∩W moves by at most ν(r_b/(40ν)+r_b/(100ν)) < r_b/20. As x ∈ K_0^{1.1r_{b−1}}, it stays in K_0^{r_b/10}, so by induction over its steps it never leaves W. So G_x ⊂ {l: x+lt ∈ 𝒟_{b−1}∩W}, |l| ≤ r_b/τ = κ_0n =: w. By (1.2) and (1.5) the expected number of these l ≠ 0 is at most κ_b := 4C_5κ_0An(σ_b+ϑ_{b−1}). So |G_x| ≤ 1+2κ_b with probability ≥ ½, and by (1.1) the step costs a factor X^{C(1+κ_b)}.

### 1.5. Sum

By (1.4) Σ_bκ_b ≤ CAnΣ_jρ_j. *Number of batches.* Let b be light with h ≥ 1. By the choice of h, An(σ_b+ρ_h+ϑ_{b−1}) > θ_0 and h belongs to batch b+1. Let b be short with h ≥ 1. The scales j with d_j < M²d_{i_b} lie in the batches b and b+1 (a short batch b+1 contains all scales with d_j < Md_{i_{b+1}}, and d_{i_{b+1}} ≥ Md_{i_b}; a light one contains even more). So h lies in one of the batches b, b+1, b+2, and An(σ_b+σ_{b+1}+σ_{b+2}+ϑ_{b−1}) > θ_0. If h = 0, then b is the last or the last but one batch. So the number of batches is at most 2+(C/θ_0)AnΣ_jρ_j, and all steps together cost at most X^{C(1+AnΣ_jρ_j)}.

After the last batch only the tree of 𝓗_0 is left. It lies in 𝓗_0^{1.1r}, r ≤ c_1d_1/A ≤ c_1μ/4. So the last set contains an arc of length ≥ |I|/2 (or is 𝕋), and (F3) gives the factor exp(CR/μ). Altogether
log C(E,Λ) ≤ CR/μ+C(1+AnΣ_jρ_j)log(2R/μ) ≤ C(R/μ)(1+AΣ_jρ_j·log(2R/μ)),
because n ≤ 8R/μ and log(2R/μ) ≤ 2R/μ. ∎
