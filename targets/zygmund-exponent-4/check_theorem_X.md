Curated by Paata Ivanisvili

# Check of Theorem X (dust with small holes, any number of scales, all ratios ≥ 2; problem N133)

22 December 2026. FINAL VERSION, 12:30 PT. My own proof was saved at 12:22 PT (md5 of that version 2d0e8edbef1285f01f7ca5a624b67e0f), before I read the proof in `theorem_X.md`.

## Verdict

| Question | Answer |
|---|---|
| Own proof of Theorem X from the statement | **YES**, complete (Section 1) |
| Proof in `theorem_X.md`, md5 9c8cdadfd6406e4dab5c358c9add009a | **VALID**, no fix required (Section 2) |
| Corollaries X1 and X2 | **VALID** |
| Answer to Problem 8.4 of `paper/zygmund-exponent` | **YES**: log C(E,Λ) = O(n log n) with high probability, uniformly in Q and Λ. One sentence should be added for L ≍ n with a constant > 1 (Section 3, no. 2) |

Two improvements, not required: the hypothesis d_1 ≤ μ/4 can be dropped (Section 3, no. 1); for ratios Q_j ≥ 8 the factor A disappears from the hypothesis and from the bound (Section 4, Theorem Y; one author, needs a second check).

## 1. Own proof of Theorem X

*What I knew.* The statement (Section 1 of `theorem_X.md`, md5 9c8cdadfd6406e4dab5c358c9add009a) and the titles of its sections, which I had seen in a list of headings. Tools: Statements C and D and (F1)–(F3) of `blind_statements_A.md`; C and D are proved in `blind_reconstruction_A.md`.

**Conventions.** n = ⌊8R/μ⌋ ≥ 8, X = 2R/μ ≥ 2. Subsets of 𝕋 are 1-periodic subsets of ℝ. K^e is the closed e-neighbourhood. A hole of scale j has length ≤ h_j := ρ_jd_j ≤ c_0d_j/A. Holes are closed. We delete every hole that is contained in a hole of a larger scale; E does not change. The closure of the complement of I is one more hole 𝓗_0 (none if I = 𝕋), of scale 0. The hypothesis d_1 ≤ μ/4 is not used, only d_1 ≤ |I| = Aμ.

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

Let H be a hole of batch b. If there is a hole of a later batch (𝓗_0 included) at a distance ≤ r_b from H, we choose one of them as the *parent* of H; otherwise H is *free*. So the holes form trees whose roots are the free holes and 𝓗_0. For K = 𝓗_0 or a hole K of a batch ≥ b let T_{<b}(K) be the union of K and of all descendants of K whose chain to K contains only batches < b. By (1.3) T_{<b}(K) ⊂ K^{1.1r_{b−1}}, because the links have lengths ≤ r_a+r_a/100 with different a < b.

*Mass.* Let Θ_a be the maximal total length of all those descendants of a hole of a batch > a (𝓗_0 included) whose chain to this hole contains only batches ≤ a. A child of K from batch a and of scale j is not contained in K and has distance ≤ r_a from K, so it meets one of the two intervals of length r_a next to K. So there are at most 2(r_a/d_j+2) such children. Hence with Θ_0 = 0
Θ_a ≤ Θ_{a−1}+Σ_{j∈a}2(r_a/d_j+2)(h_j+Θ_{a−1}).
Put ϑ_a = Θ_a/d_{i_{a+1}} (for the last batch it is not needed). As the ratios are ≥ 2, Σ_{j∈a}1/d_j ≤ 2/d_{i_a}, Σ_{j∈a}h_j ≤ σ_aD_a and d_{i_{a+1}} ≥ 2D_a. So
ϑ_a ≤ (2r_aσ_a+4σ_aD_a)/d_{i_{a+1}}+ϑ_{a−1}((4m_a+1)d_{i_a}+4r_a)/d_{i_{a+1}} ≤ 3σ_a+¼ϑ_{a−1}.
For the second term: if a is short, then d_{i_{a+1}} ≥ Md_{i_a}, m_a ≤ 15; if a is light, then d_{i_{a+1}} ≥ 2max(M²,2^{m_a−1})d_{i_a}; and 4r_a ≤ 4c_1D_a. Therefore
(1.4) Σ_aϑ_a ≤ 4Σ_jρ_j.

### 1.3. One batch: geometry

Let 𝒟_{b−1} be the union of all trees whose root belongs to a batch ≥ b or is 𝓗_0, and E_{b−1} = 𝕋∖𝒟_{b−1}. So E_0 = E, E_{b−1} ⊂ E_b, and 𝒟_{b−1} is the union of the sets T_{<b}(Y), where Y runs over 𝓗_0 and all holes of the batches ≥ b. In step b we fill the trees whose root lies in batch b.

Let K_0 be a free hole of batch b, x a point of its tree, and W = K_0^{r_b/2}. No hole of a later batch meets K_0^{r_b}. Let H' ⊂ 𝒟_{b−1} be a hole of a batch < b that meets W. Its first ancestor Y from a batch ≥ b has distance ≤ 1.1r_{b−1} from it, so Y meets K_0^{r_b} and belongs to batch b. So 𝒟_{b−1}∩W is contained in the union of the sets T_{<b}(Y) for the holes Y of batch b that meet K_0^{0.6r_b}; by definition |T_{<b}(Y)| ≤ h_j+Θ_{b−1} if Y has scale j. There are at most 1.3r_b/d_j+2 such Y of scale j. Hence
(1.5) |𝒟_{b−1}∩W| ≤ Σ_{j∈b}(1.3r_b/d_j+2)(h_j+ϑ_{b−1}d_{i_b}) ≤ 4σ_bD_b+ϑ_{b−1}(2.6r_b+2m_bd_{i_b}) ≤ C_5(σ_b+ϑ_{b−1})Ar_b.
(Short: D_b < Md_{i_b} and d_{i_b} = Ar_b/c_1. Light: m_bd_{i_b} ≤ D_b and D_b = MAr_b/c_1.)

Let t be uniform in [τ/2,τ], τ = r_b/(κ_0n), so nt ≤ r_b/κ_0.

*Hypothesis of Statement C for E_{b−1} and every such t.* Let x ∈ E_{b−1}, x+kt ∈ 𝒟_{b−1}, 1 ≤ k ≤ n. Then x+kt ∈ T_{<b}(Y) ⊂ Y^{1.1r_{b−1}} for some Y as above, and x ∉ Y. So for each Y the measure of these x is at most 2.2r_{b−1}+r_b/κ_0 ≤ r_b/10. The later batches have at most 2|I|/d_{i_{b+1}} ≤ |I|/D_b holes, together at most (|I|/D_b)·c_1D_b/(10A) ≤ μ/1000; 𝓗_0 gives at most r_b/10 ≤ c_1|I|/(10A) = μ/1000. In a short batch there are at most 2|I|/d_{i_b} holes Y, together at most μ/500. In a light batch we use instead that the measure is at most n times the mass, n Σ_{j∈b}(|I|/d_j)(h_j+ϑ_{b−1}d_{i_b}) ≤ 2n|I|(σ_b+ϑ_{b−1}) ≤ 2θ_0μ. The sum is less than μ/4, so |⋂_k(E_{b−1}−kt)| ≥ |E_{b−1}|−μ/4 ≥ μ/2.

### 1.4. One batch: filling

*Light batch.* For 1 ≤ |l| ≤ n we have x+lt ∈ W. By (1.2) and (1.5) the probability that some x+lt, 1 ≤ |l| ≤ n, lies in 𝒟_{b−1} is at most (4/τ)C_5(σ_b+ϑ_{b−1})Ar_b = 4C_5κ_0An(σ_b+ϑ_{b−1}) ≤ 4C_5κ_0θ_0 ≤ ½, if θ_0 is small. So G_x = {0} with probability ≥ ½. By (1.1) with N = w = 1 the step costs a factor X^C.

*Short batch.* 𝒟_{b−1}∩W is covered by at most Σ_{j∈b}(1.3r_b/d_j+2) ≤ 0.03+2m_0 < ν intervals Y^{1.1r_{b−1}} of lengths ≤ r_b/(100ν)+2.2r_b/M ≤ r_b/(40ν). A chain that starts at x, has steps of length ≤ nt ≤ r_b/(100ν) and runs in 𝒟_{b−1}∩W moves by at most ν(r_b/(40ν)+r_b/(100ν)) < r_b/20. As x ∈ K_0^{1.1r_{b−1}}, it stays in K_0^{r_b/10}, so by induction over its steps it never leaves W. So G_x ⊂ {l: x+lt ∈ 𝒟_{b−1}∩W}, |l| ≤ r_b/τ = κ_0n =: w. By (1.2) and (1.5) the expected number of these l ≠ 0 is at most κ_b := 4C_5κ_0An(σ_b+ϑ_{b−1}). So |G_x| ≤ 1+2κ_b with probability ≥ ½, and by (1.1) the step costs a factor X^{C(1+κ_b)}.

### 1.5. Sum

By (1.4) Σ_bκ_b ≤ CAnΣ_jρ_j. *Number of batches.* Let b be light with h ≥ 1. By the choice of h, An(σ_b+ρ_h+ϑ_{b−1}) > θ_0 and h belongs to batch b+1. Let b be short with h ≥ 1. The scales j with d_j < M²d_{i_b} lie in the batches b and b+1 (a short batch b+1 contains all scales with d_j < Md_{i_{b+1}}, and d_{i_{b+1}} ≥ Md_{i_b}; a light one contains even more). So h lies in one of the batches b, b+1, b+2, and An(σ_b+σ_{b+1}+σ_{b+2}+ϑ_{b−1}) > θ_0. If h = 0, then b is the last or the last but one batch. So the number of batches is at most 2+(C/θ_0)AnΣ_jρ_j, and all steps together cost at most X^{C(1+AnΣ_jρ_j)}.

After the last batch only the tree of 𝓗_0 is left. It lies in 𝓗_0^{1.1r}, r ≤ c_1d_1/A ≤ c_1μ. So the last set contains an arc of length ≥ |I|/2 (or is 𝕋), and (F3) gives the factor exp(CR/μ). Altogether
log C(E,Λ) ≤ CR/μ+C(1+AnΣ_jρ_j)log(2R/μ) ≤ C(R/μ)(1+AΣ_jρ_j·log(2R/μ)),
because n ≤ 8R/μ and log(2R/μ) ≤ 2R/μ. ∎

## 2. Line-by-line check of `theorem_X.md`

All 35 numerical inequalities of Sections 3–8 were also recomputed by machine; all hold.

| Step | Result |
|---|---|
| (2.1) | correct; dim V ≤ n follows from 4R/\|E'\| < n+1 |
| Lemma T | correct: 1/m+log(2s/(τm)) ≤ 1+log 2 = 1.693 |
| (2.2), counting | correct: a closed interval of length q meets at most q/d_j+2 closed cells |
| Batches, (3.1)–(3.3) | correct. Σ_jw_j ≤ 14.94Σρ_i. At most 10 scales up to b_0. In (3.1) every w_j is used at most twice. m·min(2^{−m},2^{−10}) ≤ 10/1024 |
| Forest, (D1) | correct. The deletion of covered holes is needed and is used in (D2). 1.002(1+Θ^{−1}+…) < 1.2 |
| (D2) | correct. A child is not contained in its parent, so it meets one of the two adjacent intervals; this gives 2(εd/d_j+2) children per scale. The recursion for ν_i = X_{i−1}d_{B_i} has the factor 1/1024+0.01+0.04 = 0.051 ≤ 1/4 |
| (D3) | correct. The component c is the first one from a batch ≤ B on the path to the root; if it were from a batch < B, then h would not be free |
| (D4) | correct. For a fat batch after a thin one j−j_0 ≤ 10(i−i_0), so the weights θ^{j−j_0} lose only 2^{i−i_0}; the sum is 4.1·4 = 16.4 |
| Lemma R | correct. In (ii) only n\|D(h')\| is used, and \|D(h')\| is estimated by (D2). In (i) the sum is 0.0025μ, in (ii) 0.0007μ, in (iii) 0.016μ |
| Lemma M | correct; q ≤ 0.00252d_a |
| Lemma F, derivation from the claim | correct. K does not depend on t, so no measurable choice of a^{(t)} is needed. Measurability of (x,t) ↦ 1_{T_x}(t): correct |
| Lemma F, thin batch | correct: \|S\| ≤ 0.101t_B, and 1.7·0.101 < 1/4 |
| Lemma F, fat batch, (1) | correct. If the chain leaves [−ℓ,ℓ], every point of the arc x+[0,ℓ] has distance ≤ r from a hole of B; l_{i−1} may be negative, this does no harm. The four terms add up to 0.40ℓ |
| Lemma F, fat batch, (2) | correct; the constant in Chebyshev's inequality is 1.7/6.8 = 1/4 |
| End of the proof | correct. The number of batches and Σ(σ_B+β_B) are bounded by (3.1) and (D4); (F3) is needed in its strong form for the first term |
| Corollary X1 | correct |
| Corollary X2, every placement | correct. For n+1 < A/c_0 it uses the bound log C(E,Λ) ≤ CR²/μ²; this is on sheet N133 (power 2 without loss) |
| Corollary X2, random positions | correct. X_L ≥ (1−1/n)^L\|I\|+S, 𝔼S² ≤ \|I\|d_1/(2(n+1)²), 1/(2·0.198²) = 12.76 ≤ 13 |

*Comparison.* Both proofs use trees of attached holes, blocks of scales and random steps. Mine builds the blocks from the finest scale upwards and estimates the mass of the trees directly; the auditor builds them from the coarsest scale downwards, counts descendants, and needs the weights w_j instead. The numerical constants are independent of each other.

## 3. Remarks (optional)

1. **d_1 ≤ μ/4 is not needed.** It is used only in Lemma R (i) and for the arc J in Section 7. With d_1 ≤ |I| = Aμ alone these places give 0.0031μ and |J| ≥ 0.988|I|, which is sufficient. So Theorem X and its corollaries hold without this hypothesis, and in the random part of Corollary X2 the condition d_1 ≤ |I|/24 can be dropped; the exceptional probability is then at most 13/(n+1)² for every d_1. Problem 8.4 has no condition on d_1, so this makes the answer complete.
2. **L ≍ n.** The random part assumes L ≤ n. For L ≤ Kn, K > 1, we have (1−1/n)^L ≥ 0.36^K, and the same martingale gives A ≤ 2·0.36^{−K} with probability at least 1−C_K/n² (if nμ ≥ 8 is ensured by n|I| ≥ C_K). Then the first part gives log C(E,Λ) ≤ C_Kn log n.
3. *Cells.* It is not used that the cells of different scales are nested, only that the cells of one scale have disjoint interiors, length d_j and lie in I.

## 4. Addition: no factor A if the ratios are at least 8 (one author; needs a second check)

> **Theorem Y.** There are absolute constants c_0 > 0 and C such that the following holds. Let the dust be as in Theorem X, but assume only Q_j ≥ 8 and **ρ_j ≤ c_0** (no A, no condition on d_1). Let μ_j be the measure of I without the holes of the scales 1,…,j, μ_0 = |I|. Then for R ≥ 1, R(Λ) ≤ R
> log C(E,Λ) ≤ C R(1/|I|+log(2R/μ)·Σ_jρ_j/μ_j) ≤ C(R/μ)(1+Σ_jρ_j·log(2R/μ)).
> If every cell of scale j in I contains a hole of length ≥ κρ_jd_j, 0 < κ ≤ 1, then log C(E,Λ) ≤ (C/κ)(R/μ)log(2R/μ), for every number of scales and however small μ/|I| is.

It contains Theorem 2 of `blind_reconstruction_A.md` for ρ_j ≤ c_0, without the term Σ1/Q_j.

*Counting.* We delete every hole that is contained in the union of the holes of larger scales. Let m*_j be the number of remaining holes of scale j. By (6.1)–(6.3) in Section 6 of `blind_reconstruction_A.md`
(4.1) m*_j ≤ 2μ_{j−1}/d_j, μ_j ≥ (1−2ρ_j)μ_{j−1}, 1+Σ_{k≤j}m*_k ≤ 3μ_j/d_j.
This holds also for M < 4: the induction there gives m*_j ≤ 1.43μ_{j−1}/d_j, since 1+(8/27)·1.43 < 1.43, and then the last sum is at most (1.70+0.14)μ_j/d_j for j ≥ 2 and at most 2.1μ_1/d_1 for j = 1.

*Changes in Section 1.* We write i for i_b and h' for h_b', and put A = 1 in all definitions: h_j ≤ c_0d_j, r_b = c_1u_b. The threshold in 1.1 becomes ν_b(Σ_{h<j≤i}ρ_j+ϑ_{b−1}) ≤ θ_0 with ν_b = 16R/μ_i and θ_0 ≤ 1/100, and in step b we use n_b = ⌊8R/|E_{b−1}|⌋ in the place of n. Then (1.3), 1.2 and (1.5), with A = 1, hold with the same proofs, since they do not involve the measure of E.
- *Measure of E_{b−1}.* E_{b−1} is I without the holes of the scales ≤ i and what is attached to them and to 𝓗_0. By (4.1) the attached parts have measure at most (3μ_i/d_i)ϑ_{b−1}d_i = 3ϑ_{b−1}μ_i, and ϑ_{b−1} ≤ 4max_aσ_a ≤ 4max(15c_0,θ_0/16) ≤ 1/12. So |E_{b−1}| ≥ ¾μ_i and n_b ≤ ν_b.
- *Hypothesis of Statement C.* We have μ_{h'} ≤ 2μ_i, because ρ_j ≤ 1/64 and m_b ≤ 15 in a short batch, and σ_b ≤ θ_0 in a light one. For each hole Y the exceptional measure is at most 2.2r_{b−1}+r_b/κ_0 ≤ r_b/1000. The later batches and 𝓗_0 have at most 3μ_{h'}/d_{h'} elements with r_b ≤ c_1d_{h'}/8 (for h' = 0 there is only 𝓗_0, and r_b ≤ c_1|I| ≤ 2c_1μ_i); in a short batch there are at most 3μ_i/d_i holes, and r_b = c_1d_i. In a light batch the measure is at most n_bΣ_{j∈b}m*_j(h_j+ϑ_{b−1}d_i) ≤ 2n_bμ_{h'}(σ_b+2ϑ_{b−1}) ≤ 8θ_0μ_i. The sum is less than |E_{b−1}|/2.
- *Filling.* 1.4 is unchanged, with κ_b = 4C_5κ_0n_b(σ_b+ϑ_{b−1}).
- *Sum.* If j ∈ b, then μ_j ≤ μ_{h'} ≤ 2μ_i; if j belongs to a batch before b, then μ_j ≤ μ_i. So Σ_bν_b(σ_b+ϑ_{b−1}) ≤ CRΣ_jρ_j/μ_j. For the number of batches: if h ≥ 1, then ν_b(Σ_{h≤j≤i}ρ_j+ϑ_{b−1}) > θ_0, and μ_j ≤ μ_h ≤ 2μ_i for h ≤ j ≤ i, because Σ_{h<j≤i}ρ_j ≤ θ_0/ν_b if h < i. As in 1.5 there are at most 2+CRΣ_jρ_j/μ_j batches. With (F3) for an arc of length ≥ |I|/2
log C(E,Λ) ≤ CR/|I|+C(1+RΣ_jρ_j/μ_j)log(2R/μ).
- *The term 1·log(2R/μ).* By (4.1) 1/μ_j−1/μ_{j−1} ≤ 2ρ_j/μ_j, so Σ_jρ_j/μ_j ≥ ½(1/μ−1/|I|). If μ ≤ |I|/2, then 1 ≤ 4RΣ_jρ_j/μ_j. If μ > |I|/2, then log(2R/μ) ≤ 4R/|I|. ∎

*The last claim.* For j ≥ 2 the set I without the holes of the scales < j consists of at most 2.1μ_{j−1}/d_{j−1} intervals, so at least μ_{j−1}/d_j−4.2μ_{j−1}/d_{j−1} ≥ μ_{j−1}/(4d_j) cells of scale j are free of larger holes; for j = 1 all cells are. So μ_{j−1}−μ_j ≥ (κ/4)ρ_jμ_{j−1}, ρ_j/μ_j ≤ (4/κ)(1/μ_j−1/μ_{j−1}), and the sum over j is at most 4/(κμ). ∎

## 5. Disclosures

Before my own proof I saw the statement and the list of section titles of `theorem_X.md` ("Parameters and batches", "The forest of holes", "Relations", "Filling the free trees of a batch"), so the idea of trees was suggested by a title. After reading the auditor's proof I changed in Section 1 only wording: the sets T_{<b}(K) are defined explicitly, and the places that quoted d_1 ≤ μ/4 now use d_1 ≤ |I|. The argument and all estimates are those of the version saved at 12:22 PT. Of `audit_hostile_A2.md` I saw only headings and the lines that contain "Theorem X", cut to 40 characters.
