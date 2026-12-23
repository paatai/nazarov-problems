Curated by Paata Ivanisvili

# N197, second deep reading (reader B): the hierarchical formula for the independence ratio of random d-regular graphs

Text read: D. Goel, *Mézard–Parisi's (2001) spin-glass formula holds and gives exact Max-Cut on random regular graphs*, Theorem 1.2(iii).
Reading: 22 December 2026, 00:07 to 00:37 PT. The first report (`deep_check_N197_A.md`), `second_check_N197.md`, the sweep files and `targets/` were not opened before Sections 1 to 13 were on file. Section 14 was written afterwards.

## 1. Verdict

**VALID.** I read the complete proof line by line and re-derived every step that Theorem 1.2(iii) needs. I found no gap and no error that needs a repair.

1. The complete proof consists of **two unrefereed texts**: Goel's manuscript (Sections 2, 3, 4, 6, 7 and Lemma 5.1(i)) and a manuscript of 23 September 2026 without named human authors on Poisson degrees, called [S] below (Sections 3, 6, 7, 8). Goel quotes lemmas of [S] by number and says that its main induction applies "verbatim" to his model. I read [S] with the same care, and I wrote this step out for his model (Section 7 below). Under the status policy both readers must have read both texts.
2. The preprints of Panchenko and the theorem of Coja-Oghlan and Perkins are **not used** in the proof. They are cited as background only.
3. A second, independent route for the main step (Section 15, checked after the comparison) gives the same result without [S].
4. Match: the theorem closes item (ii) of the sheet (α*_d is the infimum of the r-step bounds). It gives α*_d as an infimum of explicit bounds, for every d ≥ 3. It gives no closed form and no new certified numerical value.

**Proposal for the status word:** SOLVED (preprint), "in the form of the Mézard–Parisi formula, for every d ≥ 3", if the first reading is also positive (it is, see Section 14). Reason: this is the answer that physics predicts, every trial law gives an explicit rigorous upper bound, and these bounds now converge to α*_d. If the coordinator wants a number before the word "solved" is used, the alternative is PARTIALLY SOLVED with item (ii) closed.

## 2. Texts and versions

| Text | Version | md5 |
|---|---|---|
| Goel, version 1 | 15 December 2026, Hexagon 2612.02323v1, 27 pp. | PDF c5446df55371774a765b1afd2c9691f5, TeX 68d0d34f49097afea2e5ee5400ccade0 |
| Goel, version 2 (read) | 17 December 2026, Zenodo record 25361155 (concept DOI 10.5281/zenodo.25230913), 28 pp. | PDF 609d2272d0596c74d7a4a5ac993bb34e, TeX 969fcb2b4ff90cad9a5f8890ed4f0ddc |
| [S] *The Mézard–Parisi formula for diluted spin glasses* | 23 September 2026, manuscript without named human authors, 36 pp. | PDF c66e2ebed5068e4014f3e777e3c1d76c |

I compared the TeX files of versions 1 and 2: the mathematical text is the same. Version 2 changes the chronology, adds a note on a formalization, and changes the acknowledgment. Equation numbers below are those of version 2. On 22 December (00:30 PT) there was no later version, erratum, withdrawal, comment or objection on the preprint server, on Zenodo, in the author's public repository or on arXiv.

Also opened: Panchenko–Talagrand math/0405357 (Section 5, TeX), Lelarge–Oulamara arXiv:1708.02457 (TeX), Harangi arXiv:2204.01353, Salez arXiv:1404.6647, Coja-Oghlan–Perkins arXiv:1808.03440, Panchenko arXiv:2610.39545, 2610.39542, 2611.20345, 2611.35973.

## 3. Match with the sheet

**Question (verbatim, Lyons–Nazarov, Section 1, p. 3).** "An open question is to determine the limiting independence ratio for random regular graphs as the number of vertices tends to infinity. The existence of this limit, but not its value, has recently been established by Bayati, Gamarnik, and Tetali (2010)."

**Theorem 1.2(iii) (verbatim).** "(Maximum independent set ratio α*(d).) For every fixed d ≥ 3 and every integer p ≥ 2 (even or odd), let α(G) denote the maximum cardinality of an independent set in G (a vertex subset containing no full hyperedge), and let Φ_r^{(d,p,IS)}(β) be the depth-r infimum (1.11) for the penalized independent-set interaction e^{θ_β(s)} = 1 − (1 − e^{−2β}) ∏_{ℓ=1}^p (1+s_ℓ)/2 with external field h_β(s) = β(1+s)/2. Then

α*(d,p) := lim_{N→∞, p|dN} (1/N) α(G_simple(N,d;p)) = inf_{β>0, r≥0} Φ_r^{(d,p,IS)}(β)/β.   (1.16)

In particular, setting p = 2 determines the exact independence ratio α*(d) of G_simple(N,d) for every fixed d ≥ 3 and establishes tightness of the Lelarge–Oulamara full-RSB variational upper bound [13]." (The limits hold in L¹ and in probability.)

**Formula for p = 2, written out.** Put κ = 1 − e^{−2β}. Let ζ be an iterated law (a probability measure on probability measures on … on [0,1], r+1 levels), 0 < m_1 < … < m_r < 1, and T_rV = V, T_aV = (E[(T_{a+1}V)^{m_{a+1}} | F_a])^{1/m_{a+1}}. Then

α*_d = inf_{β, r, ζ, m} (1/β) { E log T_0[1 + e^β ∏_{i=1}^d (1 − κx_i)] − (d/2) E log T_0[1 − κx_1x_2] },   x_1, x_2, … independent with the law coded by ζ.

(The spin s = −1 has U = 0; the spin s = +1 has weight e^β and U = log(1 − κx), x = probability of +1.)

| Point | Question / sheet | Theorem | Result |
|---|---|---|---|
| graphs | uniform random d-regular graphs | uniform simple d-regular graphs, dN even | same |
| degree | each fixed d ≥ 3 | every fixed d ≥ 3 | same |
| quantity | lim α(G_{n,d})/n, in probability | the same limit, also in L¹ | same |
| "determine", "value" | the sheet did not count the variational formula of Coja-Oghlan–Perkins | infimum over r of the r-step bounds | the formula predicted in physics; explicit bounds that converge to α*_d; no new number |
| item (ii) of the sheet | "Whether α*_d is the infimum of the r-step bounds over all r" | yes | closed (Section 8 below for all published forms of the bounds) |

Lelarge and Oulamara called exactly this statement open: "our main general result shows that the full RSB formula is an upper bound on the size of the maximum independent set. Showing that this bound is tight for all degrees is a challenging open problem."

**What stays open.** (i) A closed form or precise certified values of α*_d for 3 ≤ d < d_0 (for d = 3 only 0.4361 ≤ α*_3 ≤ 0.45078521). (iii) Whether α*_d = α^{(1)}_d for 20 ≤ d < d_0, and an explicit d_0. The number of steps that is really needed for small d is also open.

## 4. External results used by the proof of (iii)

| Result | Use | Check |
|---|---|---|
| Panchenko–Talagrand, Proposition 2 | E log Σ_γ v_γV(γ) = E log T_0V, for (2.1), (2.2), Lemma 2.3 | opened. Hypotheses: V ≥ 0, E V² < ∞, 0 < m_1 < … < m_r < 1. Here V lies in a compact subset of (0,∞). Fits |
| [S], Lemmas 3.1–3.3, 3.6, 6.1–6.4, 7.2, 7.3, 8.1, 8.2, Theorems 6.5, 7.1, Proposition 7.4, (8.5) | the lower bound | unrefereed; read and re-derived (Sections 6 and 7). All numbers quoted by Goel are right |
| Lelarge–Oulamara, Theorem 3 (refereed) | the upper bound, a second time; comparison in Section 8 | opened. Conditions: f = (1+s)/2 ≥ 0, b = −(1−e^{−A}), so E(−b)^n ≥ 0; bounded θ, h; constant degrees. Satisfied |
| Efron–Stein, Azuma–Hoeffding, Doob, Poisson add-one formula | Lemmas 4.1, 6.1, Theorem 2.4 | classical; Efron–Stein is proved in [S] |
| P(simple) → e^{−(d²−1)/4} for the configuration model (p = 2) | Proposition 6.2 | classical (Bender–Canfield, Bollobás; quoted from Janson 2009). I did not open the source |

Not used for (iii): the preprints of Panchenko, Coja-Oghlan–Perkins, Ding–Sly–Sun, Bayati–Gamarnik–Tetali (the existence of the limit is proved again), Aronow–Lopatto (bisection), Concetti, Blinovsky–Greenhill (p ≥ 3), and the machine-checked formalization that accompanies version 2.

## 5. Table of the proof, part 1: Goel's text (for p = 2, q = 2, θ = θ_β, h = h_β; B = 2β, H = β)

| Statement | Verdict | What I checked |
|---|---|---|
| Functional (1.6)–(1.11) | VALID | derived V_s, V_e for this model; normalization d(p−1)/p = d/2; tested exactly for d = 1, d = 2 and with Harangi's published 2-step value (Section 9) |
| Lemma 2.1 (regularization) | VALID, not needed | θ_β and h_β are bounded and not random |
| (2.1), (2.2); depth r' < r embeds in depth r | VALID | trial law coded by a map of r+1 uniform variables; Φ_r non-increasing in r |
| Lemma 2.2 | VALID | R(R−1) and R extensions; restriction is unique; every new factor lies in [e^{−B}, e^B] |
| Lemma 2.3 | VALID | (a) without/with replacement: total variation ≤ 1/R, cost B/R. (b) E log⟨C_α⟩ = E log T_0(ZC) − E log T_0(Z) = E log T_0C, because T_a is multiplicative on independent label groups. (c) Replica expansion: Δ_step = −Σ_n (E(−b)^n/(2n)) E⟨(X_n − Y_n)²⟩ ≤ 0; for p = 2 the polynomial X^p − pXY^{p−1} + (p−1)Y^p is a square; the series converges since κ < 1 |
| Theorem 2.4(i) | VALID | one step of the walk: ½[F(E+1,S') − F(E,S')] − [F(E,S'+1) − F(E,S')], S' = S − 1, R+1 ≥ L/2+1; increments of R are 1 − 2ξ (mean 0); exit probability ≤ 2exp(−cD^{1/3}); ends cost O(D^{2/3}). Error C·d·D^{−1/3} |
| G(N,m), (3.2), (3.5) | VALID | deleting m/2 edges costs Bm/2; every perturbation factor is in (1/2, 3/2), and power means keep such bounds |
| Lemma 3.1(i) | VALID | edge count: (dN−m)/2 + 2d = (d(N+2)−m')/2 with m = m'+2d. Under E_0 the partners of the 2d new half-edges are 2d different old half-edges; each configuration in E_0 comes from the same number of bijections. Also by enumeration (Section 9) |
| Lemma 3.1(ii) | VALID | E_0 is a function of the positions Q of the new half-edges, so (Q, Q_0) with Q = Q_0 on E_0 is a coupling with P(Q ≠ Q_0) = P(E_0^c). At most 4d edges differ. The slots that differ lie in C' ∩ Im Q and are independent of the perturbation counts. So (4pdB + log 3·pdΛ/m')P(E_0^c), P(E_0^c) = O(m'/N + 1/N) |
| Lemma 3.2 | VALID | P_{N,m'} − P^{C'}_{N,m} = E log Y_{0,b}, P_{N+2,m'}(·\|E_0) − P^{C'}_{N,m} = E log Y_{0,s}; thinning from C' to C changes 2Δ_0Λ/m factors on average, each costs ≤ 2 log 2; slots are exchangeable; drawing with replacement costs O(1/m). **All constants are independent of L, u, N** |
| Lemma 3.3 | VALID | m' = 2⌊εk_0⌋ and Λ = (2k_0)^{3/4} are fixed for k_0 ≤ k < 2k_0, so the sum of the increments telescopes exactly; ends: 2m'B/(4k_0) ≤ Bε and 2 log 2/(2k_0)^{1/4}. The bound \|b_{k+1} − b_k\| ≤ C_0 comes from Lemma 5.1(i). Residue classes: d odd, N even; d even, both parities |
| Lemma 5.1(i) | VALID | deletion of p half-edges: the partition that arises is invariant under permutations of the remaining half-edges, and these act transitively, so it is uniform |
| Lemma 4.1 | VALID | (a) π' = π∘(t t') with t' uniform on {t,…,dN} is, given the past, a uniform completion independent of π(t). Two edges and two slots change. (b) Σ_tE Δ_t² = O(N) + O(log N)(Λ + Λ²/m) = O(N). (c) Efron–Stein for the independent variables: O(N). (d) convexity: X_0'' ≥ m_1Var(D\|F_0) − 4n; difference quotients with ρ = N^{−1/8}: √N/(ρΛ) + ρ = O(N^{−1/8}) |
| Choice of (N_j, m'_j, Λ_j, u_j) | VALID | increments are bounded by C_2, so a set of parameters u of measure ≥ c(ε) > 0 has increment ≤ mean + ε; the score errors of the first j types are small outside a set of measure → 0; diagonal sequence for the moments |
| Proposition 4.2, Step 1 (identities) | VALID | Section 7.4 below. The new factor changes only the Poisson count, not the graph |
| Step 2 (decorrelation, "verbatim") | VALID | written out in Sections 7.5–7.7. Common host vertices of different slots do not matter: slots are only an index set |
| Step 3 (trial law) | VALID | η_{r−1} = Law(x \| prefix), η_a = Law(η_{a+1} \| prefix), r = L−1; by backward induction the joint law of the spins on every tree depends on the prefix only through η_a |
| Step 4 (comparison) | VALID | A = z(1+D), z = cosh C, \|D\| ≤ tanh C < 1; tail Σ_{k>K} c^k/k uniform in j, L; total variation of product laws ≤ 2d·TV; factorization of T_a over independent groups gives Φ_site − (d/2)Φ_edge |
| Theorem 4.3 | VALID | inf_rΦ_r ≤ B_{L−1}(ζ_{L,j}, m^{(L)}) ≤ Δ_j + C_1ε + o(1) ≤ F^{(r_0)} + (2 + B + C_1)ε. Order: j → ∞, L → ∞, η → 0, ε → 0 |
| Theorem 5.2, Corollary 5.3 | not needed | θ_β is bounded and symmetric, d is constant |
| Lemma 6.1, Proposition 6.2 (p = 2, d constant) | VALID | exchanging one edge changes at most p+1 edges; Var(X_N) = O(1/N); conditioning on simplicity costs O(N^{−1/2}) |
| Lemma 7.1 | VALID | α/N ≤ f_G(β) ≤ α/N + (log 2)/β for every graph; f_G' = −entropy/(β²N) ≤ 0 |
| max H_IS = α(G) | VALID | removing one end of a violated edge lowers Σσ_i by 1 and the penalty by ≥ 2. Simple graphs only, which is enough |
| Theorem 1.2(iii) | VALID | for each β: f_G(β) → φ(β) = inf_rΦ_r(β)/β in L¹; limsup_N E\|α/N − φ(β)\| ≤ (log 2)/β **uniformly in N**, so N → ∞ first and β → ∞ second is legitimate; φ is non-increasing, so the limit is the infimum |

## 6. Table of the proof, part 2: the manuscript [S]

| Statement of [S] | Verdict | What I checked |
|---|---|---|
| Lemma 3.1, (3.5), (3.6), (3.7) | VALID | density ∏A_a ∏Y_β^{γ_β}; derivative of log Y along one new path; telescoping over the non-root vertices |
| Analytic bounds | VALID | on Σ\|t_j\|‖D_j‖ ≤ ρ < 1 the argument of Y_d stays in [−arcsin ρ, arcsin ρ] and \|Y_d\| is bounded below, uniformly in the kernels |
| Lemma 3.2 (logarithm) | VALID | coefficients (−1)^{k−1}(k−1)! times a probability law Q_k on trees; compared with exact derivatives up to order 4 |
| Lemma 3.3 (one leaf factor cancelled) | VALID | used leaves are never differentiated again; compared with an exact mixed derivative |
| Lemma 3.4 (signed totals) | VALID | m_d − jm_{d+1}; own proof in 7.3(a); 300 random trees by program |
| Lemma 3.5 (absolute totals) | VALID | own proof in 7.3(b) |
| Lemma 3.6 (regular shapes) | VALID | a new branching vertex has probability δ/n per vertex with one child; union bound; each depth assignment has probability ≤ C_kL^{−a} |
| Lemma 6.1 | VALID | as Lemma 4.1 above |
| Lemma 6.3 (Poisson add-one) | VALID | the remaining system has exactly the old law; no type is removed, so H_N is the same function for all types with the same marks |
| Lemma 6.4 | VALID | Section 7.4, Step 3 |
| Theorem 6.5 | VALID | Section 7.4, Steps 4 and 5; polarization constant k^k/(2^kk!) |
| Lemma 7.2 | VALID | E[((A−μ)·B)²] ≤ N^{−2}Σ\|C_ij\| ≤ v^{1/2}; E(X·Y−X·Z)² = 2N^{−2}tr(C(C+μμ^T)) |
| Lemma 7.3 | VALID | increments of a bounded martingale along one path sum to ≤ 1; product difference inequality; shifts one vertex at a time |
| Proposition 7.4 | VALID | Sections 7.5, 7.6; class coefficients −c_ℓJ, m_eJ, total −δJ also by program |
| Theorem 7.1 | VALID | Section 7.7 |
| Lemmas 8.1, 8.2, (8.5), Proposition 8.3 | VALID | Section 7.8 |
| Section 4 (upper bound for Poisson degrees) | only skimmed | not needed: Goel proves the upper bound for his model |

## 7. The step called "verbatim", written out for labelled cavity slots

This is the step at which a reader of Goel's text must trust a transfer. Here is the complete argument in my words, for any q and p.

**7.1 Setting.** L ≥ 2, δ = 1/L, m_a = aδ. The reservoir G(N,m) has slots k = 1,…,m; τ_k ∈ [q] is the spin of the host vertex of slot k. A perturbation factor sits at a uniform slot k and equals 1 + tΣ_cg_c1{τ_k = c} + ug_0F_0(τ_k), with F_0 = 1 or F_0 = 1{· = c}; g_c, g_0 are rational functions, bounded by 1, of finitely many random signs, and each sign lives at a depth in {1,…,L−1}. A path consists of the root (graph, disorder, counts, slots), the signs at depths 1,…,L−1 and a spin configuration at depth L. The kernels are the tilted ones, K_a = e^{m_a(X_a−X_{a−1})}P_a for a < L, and K_L is the Gibbs measure. In a tree the children of a vertex are independent. F_a is generated by the prefix up to depth a.  
For a tree Γ with labels c_a ∈ [q] at its leaves put A_Γ = (∏_a1{τ_k^a = c_a})_{k ≤ m} ∈ {0,1}^m, x·y = m^{−1}Σ_kx_ky_k, ‖x‖² = x·x and R_Γ = 1·A_Γ. The slots are only an index set; two slots may have the same host.

**7.2 Insertion.** If the leaf weight is multiplied by A > 0, put Y_L = A, Y_{a−1} = (K_aY_a^{m_a})^{1/m_a}. The root logarithm changes by log Y_0. The new law of a tree T has the density W_T(A) = ∏_{leaves}A_a∏_βY_β^{γ_β}, γ_β = m_{d(β)} − n_βm_{d(β)+1} (β internal, n_β children): the edge from β to a child has the density (Y_child/Y_β)^{m_{d(β)+1}}. For A = 1 + Σt_jD_j one has ∂_{t_j}log Y_a = E^A[D_j/A | F_a] along one new path. So for a bounded function H on the old tree  
∂_{t_1}⋯∂_{t_k}E_T[H W_T(A)/A_{a*}] at t = 0 equals Σ_Ec_EE[H∏_jD_j^{a_j(E)}].   (1)  
The colours 1,…,k are placed one after the other. Colour j goes to an unused old leaf ≠ a* (coefficient 1) or to a new path that leaves the present tree at an internal vertex β (coefficient γ_β in the present tree). a* and used leaves carry A_a/A_a and are not differentiated again.

**7.3 Totals.** *(a)* References are a* and the colours already placed. Let the next colour leave the reference tree at a given vertex v of depth d with j ≥ 1 children that contain references. Then the sum of the coefficients over all possibilities is m_d − jm_{d+1}. Indeed, let v have n children in the present tree. A subtree below one of the n−j other children, with s leaves, contributes s + Σ_β(m_{d(β)} − n_βm_{d(β)+1}) = m_{d+1} (telescoping), and the new child of v contributes m_d − nm_{d+1}. So if the shape S of a* and the colours is prescribed, the total is κ(S) = ∏_v∏_{j=1}^{n_v−1}(m_{d(v)} − jm_{d(v)+1}), **the same for every old tree**, also for the single path a*.  
*(b)* If b branching vertices of S have depths at which the old tree does not branch, then Σ_E|c_E| ≤ C_{q,k}δ^b. Each of them is created in its own step by a new path that leaves a vertex with one child; such a step has total absolute coefficient ≤ δ·(number of leaves), any other step ≤ 2·(number of leaves). In κ(S) the factors with j = 1 are −δ, and those with j ≥ 2 have absolute value (j−1)m_d + jδ ≥ η if d ≥ ηL. So Σ|c_E| divided by the product of the factors of these b vertices is ≤ C(η).

**7.4 Identities.** Let T be an old tree, a* a leaf, f a product of overlaps R of leaves of T, c_1,…,c_k labels and 𝒞 a constraint on the depths at which a* and the colours split. Along the chosen sequence  
Σ_Ec_EE[fR_E] − E f·Σ_{E'}c_{E'}E[R_{E'}] → 0,   R_E = m^{−1}Σ_kF_0(τ_k^{a*})∏_j1{τ_k^{a_j(E)} = c_j},   (2)  
where E runs over the placements on T that satisfy 𝒞 and E' over those on the single path a*.  
*Step 1.* The score D_ι (sum of g_0F_0/ψ over the factors of type ι) satisfies E⟨|D_ι − E⟨D_ι⟩|⟩ = o(c_ιΛ) (Lemma 4.1). So E[fD_ι^{a*}] − E f E⟨D_ι⟩ = o(c_ιΛ).  
*Step 2.* By the add-one formula for Poisson points this difference, divided by c_ιΛ, is H_N(t_ι,u_ι), where H_N(t,u) = J_T − E f·J_{{a*}} and J_T = E[f g_0F_0^{a*}(A_{a*})^{−1}W_T(A)], A = 1 + tΣg_c1{τ_k=c} + ug_0F_0 at a new uniform slot k, over the unchanged reservoir. H_N does not depend on the number j that gives t_ι = 1/j and u_ι ∈ [j^{−j}, 2j^{−j}].  
*Step 3.* H_N is analytic and bounded for |t|,|u| < ρ, uniformly in N. By (1) the Taylor coefficients of H_N(·,0) are fixed finite combinations of moments of overlaps, which converge along the sequence. So H_N(·,0) → H locally uniformly. For every large j: |H(1/j)| ≤ limsup_N|H_N(1/j,u_ι)| + C·2j^{−j} = 2Cj^{−j}. An analytic function H ≠ 0 satisfies |H(1/j)| ≥ cj^{−s} for some s. So H = 0, and every Taylor coefficient of H_N(·,0) tends to 0.  
*Step 4.* The coefficient of t^k is a homogeneous polynomial of degree k in (g_c)_c. Polarize with g_c^{(ε)} = k^{−1}Σ_{ℓ: c_ℓ=c}ε_ℓw_ℓ, ε ∈ {−1,1}^k; these functions are rational and bounded by 1, so they belong to the family. The mixed derivative for A = 1 + Σ_ℓz_ℓw_ℓ1{τ_k = c_ℓ} tends to 0. Repeated labels are harmless because each colour has its own w_ℓ.  
*Step 5.* Let w_ℓ, g_0 be products of signs. For the requirement "the paths of a and b coincide at depth d" (1 ≤ d ≤ L−1) give a and b the same new sign at depth d; the average over the signs is the indicator. Differences of such indicators select "split exactly at depth d", 0 ≤ d ≤ L−1. The average over the slot k gives R_E. ∎  
For k = 0 and F_0 = 1{· = c}, f = R: Var(R) → 0 for one leaf.

**7.5 One leaf.** For a tree Γ and a depth d not after its first split put v(Γ,d) = E m^{−2}Σ_{k,l}Cov(A_{Γ,k},A_{Γ,l} | F_d)². Two facts: if B ∈ [−1,1]^m is independent of A_Γ given F_d, then ‖(A_Γ − E[A_Γ|F_d])·B‖_{L²} ≤ v(Γ,d)^{1/4}; if X, Y, Z are conditionally i.i.d. with covariance C, then E(X·Y − X·Z)² ≥ 2E m^{−2}tr C².  
Take two paths that split at d, both with label c, a* = path 1 with F_0 = 1{·=c}, one colour with label c that must split from a* at d, and f = X = R_{12}. Possibilities: path 2 (coefficient 1); a new path at the split (coefficient −c_d, c_d = 2m_{d+1} − m_d = (d+2)δ); a new path that follows path 2 and leaves it at ℓ > d (coefficient −c_ℓ = −δ). Since Σ_{ℓ≥d}c_ℓ = 1+δ and all X_ℓ have the law of X, (2) gives  
½Σ_{ℓ=d}^{L−1}c_ℓE(X − X_ℓ)² = δVar X + o(1).  
The term ℓ = d gives v(•,d) ≤ δ/c_d + o(1) ≤ δ/η + o(1) for d ≥ ηL.

**7.6 Induction.** Averages A_{L,η} are over depths that are η-regular: all depths in (ηL,(1−η)L), different depths more than ηL apart, normalized by L^{−(number of depths)}. Claim: A_{L,η}v(Γ,d) → 0 (N → ∞, then L → ∞) for every labelled topology Γ.  
Let Γ have k ≥ 2 leaves, first split at e > d with child trees T_1,…,T_s, and let a = ∏_iE[A_{T_i}|F_e] (product by coordinates). Replacing the children one after the other gives ‖(A_Γ − a)·B‖ ≤ p(Γ,e) := Σ_iv(T_i,e)^{1/4}.  
*Old tree:* two copies I, II of Γ (same labels, same depths) whose stems split at d. *Anchor:* a leaf of I with its label. *Target:* two copies of Γ⁺ (all branching depths of Γ increased by 1), split at d, the anchor at its place in the first copy; first the colours of the first copy, then those of the second. *Test:* f = A_I·A_II.  
The first copy stays below the stem of I. For the first colour of the second copy there are three classes: a new path at d (coefficient m_d − 2m_{d+1} = −c_d); a new path that leaves the stem of II at d < ℓ < e (coefficient −δ = −c_ℓ); all possibilities that follow the stem of II up to depth e. By 7.3(a) the total of all classes is m_d − m_{d+1} = −δ, so the third class has the total −δ + (d+2)δ + (e−1−d)δ = m_e. All later colours contribute κ(Γ⁺) for each copy. So with J = κ(Γ⁺)² the class totals are −c_ℓJ (d ≤ ℓ < e) and m_eJ, and the total is −δJ, also for the single path.  
The 2·(number of branching vertices of Γ) target vertices have depths q_v + 1, at which the old tree does not branch. So 7.3(b) gives Σ|c_E| ≤ C_{k,η}|J|. This is the reason for the shift by one.  
In every placement the target pair has the same marginal law. Its overlap is replaced by a·b_ℓ (or a·b in the third class), where a, b, b_ℓ are the projected vectors at depth e on the stems of I, of II and of the new path that leaves at ℓ. The L² error is ≤ C(p(Γ⁺,e+1) + h), where h comes from moving depths by 1 and satisfies A_{L,η}h² ≤ C/L: along one path the squared increments of the bounded martingales E[A_T|F_t] sum to ≤ 1. Multiplication by f (|f| ≤ 1) keeps this bound in L¹. The joint law of the old tree and the projected vectors depends only on the class. After division by J, (2) becomes, with Σ_{ℓ=d}^{e−1}c_ℓ = m_e + δ,  
Σ_{ℓ=d}^{e−1}c_ℓE[f(a·b − a·b_ℓ)] = δE[f a·b] − δE f E R_target + ρ,   |ρ| ≤ C(p(Γ⁺,e+1) + h) + o_N(1).  
Replace f by a·b (error 4p(Γ,e)). The left side is then ½Σc_ℓE(a·b − a·b_ℓ)² with non-negative terms, and c_d ≥ η. So E(a·b − a·b_d)² ≤ C(δ + p(Γ,e) + |ρ|), and the second fact in 7.5 gives  
v(Γ,d) ≤ C(δ + p(Γ,e) + p(Γ⁺,e+1) + h) + o_N(1).  
Every T_i has fewer leaves. Averaging (unused depths cost their own normalization; Jensen for the power 1/4) gives V_k(η) ≤ C_{k,η}(L^{−1/2} + V_{k−1}(η/2)^{1/4}), where V_k(η) is the largest averaged v for at most k leaves. By 7.5, V_1(η) ≤ δ/η. ∎

**7.7 Overlaps concentrate.** Let Γ first split at e. Old tree Γ, anchor any leaf with F_0 = 1, k new colours that form a copy of Γ and split from the anchor at depth e−1. There the old tree does not branch, so the first colour must be a new path (coefficient −δ) and all other colours lie in the new subtree; the total is −δκ(Γ) ≠ 0 on both sides of (2). With f = R_Γ and M = E[R_Γ|F_{e−1}], (2) says Var M → 0 at fixed L. Also E(R_Γ − M)² ≤ 2p(Γ,e)² + 2E(G − G⁻)², where G, G⁻ are the products of the child means at depths e, e−1, and the average of the last term is ≤ C/L. With 7.6: lim_L limsup_N A_{L,η}Var(R_Γ) = 0. This is (4.5). ∎

**7.8 Independent messages.** For a tree T with k leaves the empirical law of the label pattern at a uniform slot is π̂(c) = R_{T,c}, c ∈ [q]^k; its mean π̄ is the pattern law of one message of the trial law ζ_{L,j}. Drawing Δ_0 slots with replacement gives π̂^{⊗Δ_0}, independent messages give π̄^{⊗Δ_0}, and the total variation distance is ≤ (Δ_0/2)Σ_c|R_{T,c} − E R_{T,c}|. In the expansion log Y_0 = log z + Σ_k((−1)^{k−1}/k)E_{Q_k}E_T∏D_a the non-regular trees have Q_k-probability ≤ C_k(η + 1/L), and each assignment of a branching depths has probability ≤ C_kL^{−a}. By Cauchy–Schwarz and 7.7 every order k tends to 0 (N, then L, then η). The tail k > K is ≤ 2Σ_{k>K}(tanh C)^k/k. ∎

## 8. From formula (1.16) to the published r-step bounds

Goel's text treats the first point below briefly. I give all details, because item (ii) of the sheet speaks of the published bounds. For A ∈ (0,∞], λ > 1 put κ_A = 1 − e^{−A} and  
B_{λ,A}(ζ,m) = E log T_0[1 + λ∏_{i≤d}(1 − κ_Ax_i)] − (d/2)E log T_0[1 − κ_Ax_1x_2].

**8.1 Hard-core form (Lelarge–Oulamara, Theorem 3, with A → ∞).** α*_d = inf_{λ>1, r, ζ, m} B_{λ,∞}(ζ,m)/log λ.  
*"≤".* For A < ∞ independent sets pay no penalty, so α*_d log λ ≤ B_{λ,A}(ζ,m). As A ↑ ∞ the site factor stays in [1, 1+λ] and decreases, the edge factor decreases; dominated and monotone convergence give B_{λ,A} → B_{λ,∞} (possibly +∞).  
*"≥".* Given β and (ζ,m), replace every x by √κ·x, κ = κ_{2β}. Then 1 − κx_1x_2 is the hard-core edge factor of the new law, and 1 + λ∏(1 − √κx_i) ≤ 1 + λ∏(1 − κx_i). T_0 is monotone. So B_{λ,∞}(new law) ≤ B_{λ,2β}(ζ,m) with λ = e^β, and (1.16) finishes.

**8.2 Non-random top level (Harangi, Theorem 2.2).** Harangi starts with a fixed η ∈ 𝒫^r, not with a random one, and writes the exponents as products (m̂_r = m_1, m̂_{r−1} = m_1m_2, …; this is a bijection of (0,1)^r onto {0 < m̂_1 < … < m̂_r < 1}). A bound with random top level and exponents m_1 < … < m_r is the limit m_0 ↓ 0 of bounds with fixed top level and exponents m_0 < m_1 < … < m_r, because (1/m_0)log E X^{m_0} ↓ E log X for bounded X > 0. So the infimum over r of the bounds of Harangi's Theorem 2.2 is again α*_d:

α*_d = inf_{r≥1} inf_{λ>1, m∈(0,1)^r, η∈𝒫^r} [log T_r(1 + λ∏_{i≤d}(1−x_i)) − (d/2)log T_r(1−x_1x_2)] / (m_1⋯m_r log λ)   (T_r as in Harangi's Definition 2.1).

By weak continuity for A < ∞ it is enough to use finitely supported laws.

**8.3 The form used for the numerical bounds (Harangi, Corollary 2.3).** For λ_0 > 1 let C_{λ_0} be the infimum over all numbers of steps and all trial laws of the bound with site factor 1 + (λ_0−1)∏(1−q_i) and edge factor 1 − (1−1/λ_0)q_1q_2, divided by log λ_0. Then  
α*_d ≤ C_{λ_0} ≤ α*_d + (log 2)/log λ_0 for every λ_0 > 1, so inf_{λ_0}C_{λ_0} = α*_d.  
Proof. The first inequality is Harangi's corollary. Let β = log λ_0 and take the soft model with field β and penalty A = β (instead of 2β). Its maximum is still α(G), since removing an end of a violated edge does not lower Σσ_i − #(violated edges). By the theorem (Theorems 2.4 and 4.3 hold for every A > 0) and Lemma 7.1, inf B_{λ_0,β} = lim N^{−1}E log Z ≤ βα*_d + log 2. The edge factors are the same. For the site factors put y_i = 1−q_i, M = λ_0−1. Then λ_0(1−κ_βq_i) = 1 + My_i, and  
M∏y_i ≤ λ_0∏(1−κ_βq_i) = (1+M)^{1−d}∏(1+My_i) ≤ 1 + M∏y_i;  
the last inequality holds because both sides are affine in each y_i and it is true for y ∈ {0,1}^d. So the site factor of the corollary is at most the soft one, and the soft one is at most twice the site factor of the corollary. Hence C_{λ_0}·β ≤ inf B_{λ_0,β}. ∎

**8.4 Remark.** For rational finitely supported trial laws the bounds in 8.2 can be computed; they converge to α*_d from above. The mean independence ratio of the configuration model on n vertices is a finite computation and a lower bound for α*_d up to an explicit error of order √(log n/n) (Salez, Proposition 1; the independence number has κ = 1 there). So α*_d is a computable number for every d. This is of no practical use for d = 3: the best certified bound from below is still α*_3 ≥ 0.4361.

## 9. Own computations (own programs in /tmp, one process; tests, not arguments)

| Test | Result |
|---|---|
| Signed totals 7.3(a) on 300 random trees with random constraints | equal to κ(S), 0 failures |
| Class totals in 7.6 for 6 aligned pairs (2 leaves, a vertex with 3 leaves, a nested tree; L = 6 to 20) | −c_ℓJ, m_eJ, total −δJ in all cases; Σ\|c_E\|/\|J\| between 8.05 and 18.14, does not grow with L |
| Taylor coefficients of log Y_0, orders 1–4, against the tree side | difference ≤ 5·10^{−18} |
| Mixed derivative with cancelled anchor against (1) | difference 2·10^{−18} |
| Lemma 3.1(i), N = 4, d = 2, m' = 2, all 8! bijections | 20160 outcomes with equal weight, exactly the configurations in E_0; P(E_0^c) = 0.8384 ≤ bound 1.2121 |
| Functional for d = 2 (cycles), three parameter pairs | infimum over x = logarithm of the largest eigenvalue of the transfer matrix, 9 digits |
| Harangi's 2-step example for d = 3 | 0.450789952, as published |
| One-step values for d = 3, 4, 5 | 0.450860, 0.411195, 0.379268, as published |
| 8.3: difference of the soft bound and the corollary's bound, 300 random trial laws | in [0, 0.5772] ⊂ [0, log 2] |
| d = 3, configuration model, exact partition functions, N = 8, 12, 16, against the functional with r = 0 and one atom | β = 0.5: increments 0.678(2), 0.682(3) against 0.67792; β = 1: 0.769(4), 0.774(5) against 0.76769; β = 1.5: 0.908(5), 0.909(9) against 0.90277 |
| Toy reservoir with two symmetric states, one-leaf inequality of 7.5 in the form v(d)(d+2) ≤ 1 + o(1), L = 6 | d = 0: 1.27, 1.03, 1.02 and d = 1: 1.15, 0.64, 0.20 for 40, 160, 640 factors per depth |

## 10. Attempts to refute

1. **d = 1 and d = 2.** The method covers d ≥ 2. For d = 2 the formula gives the exact pressure of cycles. For d = 1 the infimum over one-atom laws is attained (reversed Cauchy–Schwarz for the matrix [[1,1],[1,e^{−A}]], which has one positive and one negative eigenvalue) and is the exact value.
2. **Large d.** α*_d = α^{(1)}_d for d ≥ d_0 (Ding–Sly–Sun, refereed). This is consistent: (1.16) then says that more steps do not help.
3. **3 ≤ d ≤ 19.** Harangi's bounds with r = 2,…,5 decrease slowly (for d = 3 the one-step value is 0.45085966 and the 5-step value 0.45078521). This is consistent with an infimum over all r.
4. **Lower bound for all θ.** Theorem 4.3 needs no sign of θ. For a ferromagnet it would be suspicious if it gave too much. It does not: the infimum is at most the value at the paramagnetic fixed point, which is below the true pressure.
5. **Two global states.** With a symmetry the state is not known at the root, and one could fear that R does not concentrate. The random signs at depth 1, 2, … break the symmetry; splits at depth o(L) are not regular and have small Q_k-weight. The toy reservoir shows this (Var of the overlap 0.81, 0.20, 0.01 for splits at depth 0, 1, 2).
6. **Exchange of limits.** The only error that is not o(1) for N → ∞ at fixed L is C_1ε, and C_1 depends only on (q,d,p,B,H). All constants that blow up with L multiply errors that vanish for N → ∞ at fixed L.

## 11. The five weakest points and why they hold

1. **"Verbatim" transfer of the induction to cavity slots with labels** (Proposition 4.2, Step 2). Goel gives half a page. It holds: the induction uses only the identities (2), the tree sampling rules and bounded vectors indexed by slots. Neither σ_i² = 1 nor different host vertices are used. Section 7 gives the complete argument.
2. **Vanishing of all Taylor coefficients** (Lemma 6.4 of [S]). It needs one function H_N for all probe parameters t = 1/j, and the size j^{−j} of u, smaller than every power of t. Both hold by construction, because the add-one formula removes no type.
3. **No deletion invariance for regular graphs.** The new reservoir has εN free half-edges; m' stays fixed when N grows, so the increments telescope exactly. The event E_0 has probability 1 − O(ε) only. The price C_1ε is independent of L and is removed at the very end.
4. **Concentration on the configuration model** (Lemma 4.1). The edges are dependent. The variance O(N) is enough, because Λ ≥ N^{3/4}/2 and √N/(N^{−1/8}Λ) → 0. The logarithm from the slots is multiplied by Λ + Λ²/m = o(N/log N).
5. **Zero temperature and the comparison with the hard-core bounds.** The squeeze (log 2)/β is uniform in the graph. The hard-core limit A → ∞ is taken in the trial functional only, not in the graph model. Section 8 covers all published forms.

## 12. Not checked; provenance; reception

*Not checked, not needed for (iii):* Appendix A (functional of Concetti), Max-Bisection, simplicity for p ≥ 3, Theorem 5.2 and Corollary 5.3 (general degree laws; only read), Section 4 of [S] (only skimmed). The source of the simplicity probability for p = 2 was not opened (classical). The machine-checked formalization that accompanies version 2 covers elementary steps only (its own scope note says that the tree decorrelation is not included); it is not used as an argument here.

*Provenance.* Automated assistance disclosed by the author: the work was done mostly by automated tools under his direction; he takes full responsibility for the results. The preprint server lists the level of human understanding as "some parts". [S] is a manuscript without named human authors; a machine-checked formalization of its main theorem (Ising spins, Poisson degrees) is announced, not checked here and not used.

*Reception.* No erratum, objection or withdrawal of either text was found (22 December 2026). No independent proof for regular graphs was found. For Poisson degrees D. Panchenko has an independent proof by a different method (arXiv:2610.39545, 2611.20345; automated assistance disclosed). He mentions [S] in three preprints as "another proof" (arXiv:2610.39545, 2611.20345, 2611.35973) and does not say that he checked it. His preprint arXiv:2612.20232 of 12 December 2026 (found through the first report) characterizes the possible limits of spin distributions; it does not mention regular graphs, but it gives the second route of Section 15.

## 13. Proposed text for the sheet

Status line: "SOLVED (preprint): for every d ≥ 3, α*_d is given by the hierarchical formula of Mézard and Parisi (Goel \cite{Goe26}, proof checked independently twice by this project). For 3 ≤ d < d_0 no closed form is known, and the certified numerical bounds from above and below do not meet."

New paragraph (replaces "Claimed, unrefereed (not counted)"):

> \subsection*{Every $d\ge3$: the hierarchical formula (preprint)}
> D.~Goel \cite[Theorem~1.2(iii)]{Goe26} proves that the $r$-step bounds are sharp as $r\to\infty$. In the notation of \cite[Definition~2.1 and Theorem~2.2]{Har}, for every $d\ge3$,
> \[
> \alpha^*_d=\inf_{r\ge1}\ \inf_{\lambda,m,\eta}\ \frac{\log T_r\bigl(1+\lambda\prod_{i=1}^d(1-x_i)\bigr)-\frac d2\log T_r(1-x_1x_2)}{m_1\cdots m_r\,\log\lambda},
> \]
> where $\lambda>1$, $m\in(0,1)^r$ and $\eta\in\mathcal P^r$ is an iterated probability measure on $[0,1]$. The inequality ``$\le$'' is \cite[Theorem~3]{LO}. The lower bound uses the method of an unrefereed manuscript without named human authors on Poisson degrees \cite{MPd}. Preprint of 15~December 2026, version~2 of 17~December 2026; automated assistance disclosed by the author; proof (both texts) checked independently twice by this project (records: \texttt{catalog/recheck/deep\_check\_N197\_A.md}, with a complete proof in one piece, and \texttt{deep\_check\_N197\_B.md}). The main step also follows from a structure theorem of D.~Panchenko \cite{PanS}.

"What remains open": delete item (ii); item (i) becomes "a closed form or precise certified values of $\alpha^*_d$ for $3\le d<d_0$; for $d=3$ only $0.4361\le\alpha^*_3\le0.45078521$ is known"; keep item (iii); possibly add "how many steps $r$ are needed for small $d$".

Bibliography:

> \bibitem{Goe26} D.~Goel, \emph{M\'ezard--Parisi's (2001) spin-glass formula holds and gives exact Max-Cut on random regular graphs}, Hexagon preprint 2612.02323v1 (15~December 2026); version~2 of 17~December 2026: DOI 10.5281/zenodo.25230913. Not refereed; automated assistance disclosed by the author.
> \bibitem{MPd} \emph{The M\'ezard--Parisi formula for diluted spin glasses}, manuscript without named human authors, 23~September 2026, 36~pp. Not refereed.
> \bibitem{PanS} D.~Panchenko, \emph{The M\'ezard--Parisi ansatz via the Franz--De~Sanctis identities}, arXiv:2612.20232 (2026); preprint, automated assistance disclosed by the author.

## 14. Comparison with the first report

Written after Sections 1 to 13 were on file (22 December 2026, 00:38 PT). I then opened `deep_check_N197_A.md` and `second_check_N197.md`.

**Same result.** Reader A: VALID, no gap, no repair, for Theorem 1.2(iii) with p = 2 and for the parts of [S] that are used. The same match (item (ii) settled in every published form of the bounds; no new number; item (iii) open), the same list of weak points, the same proposal SOLVED (preprint) with the same alternative. No difference affects the status.

**Differences in the way.**
- Reader A wrote the complete proof for graphs in one piece (his Part II). I read it line by line afterwards and found no error. It is the better reference for the sheet. Two simplifications there: the upper bound needs no cascades (the tree expansion gives −½Σ_k(c^k/k)E(X_T − y_T)² directly), and in the identities the parameter t is a fixed rational number while the size u_0 of the second parameter is an arbitrary rational number. Then H_N(t,0) → 0 for every rational t follows at once, and the size j^{−j} of [S] is not needed.
- For Harangi's Corollary 2.3 reader A changes the trial laws; I compare with the soft model with penalty A = β. My version gives more: for every fixed λ_0 the infimum over all steps lies in [α*_d, α*_d + (log 2)/log λ_0]. I checked his version too (it needs λ² − λ − 1 ≥ 0, that is λ ≥ 1.62, as he says).
- Reader A opened the source for the probability of simplicity (Janson); I did not.
- The numerical tests are different and agree.

**One source that I had missed.** D. Panchenko, *The Mézard–Parisi ansatz via the Franz–De Sanctis identities*, arXiv:2612.20232 (12 December 2026; automated assistance disclosed). Reader A uses it for a second route to the main step. See Section 15.

`second_check_N197.md` (21 December) concerns the formula of Coja-Oghlan and Perkins. It says that item (ii) is settled if Goel's text is confirmed. Its reasons against "SOLVED" were: no number can be computed from that formula, and later authors call the determination open. The first reason does not apply to the new formula: the published numerical bounds are its values for finite r. The second one remains true only for precise numerical values.

## 15. A second route for the main step (checked after the comparison)

**[P3]** D. Panchenko, *The Mézard–Parisi ansatz via the Franz–De Sanctis identities*, arXiv:2612.20232v1, 12 December 2026, 32 pp. (PDF md5 2d95e89d4ddc572c0fbf5d486773c7cc). Preprint of an established author; automated assistance disclosed. It does not mention regular graphs. Reader A describes this route in his Section 6. I read [P3] completely and checked the argument; I noticed no gap. The published theorems that it uses (ultrametricity from the Ghirlanda–Guerra identities, synchronization, hierarchical exchangeability, Bolthausen–Sznitman) I did not check again.

*What it proves.* Theorem 1.1: a separately exchangeable array of spins (sites i, replicas ℓ) in a compact space satisfies the Franz–De Sanctis identities if and only if its law is a weak limit of Mézard–Parisi trials of finite depth. Theorem A.1: a perturbation by random local factors e^{b(σ_J)+uδφ(σ_J)}, Poisson(c_js) many of type j, forces these identities in every limit, if E|log Z − E log Z| = o(s), averaged over u.

*What I checked in [P3].* Coefficients of the symmetric polarization (Lemma 3.3); the tilt changes neither supports nor cluster fields (Lemma 3.5); the tilt g^{1/x} of the clusters and the Poisson marking formula (Theorem 3.1); second moments on the two sides of a cut (Lemma 4.1); the procedure stops, because ‖(P_j − P_{j+2})f_j(Z_j)‖² ≥ η² contradicts the relative compactness of the test family (Proposition 4.2); errors occur only when replicas merge, so at most k−1 times (Proposition 5.3); the computation (A.5) and Lemma A.3.

*Lower bound for random d-regular graphs without [S].* Notation of Section 5, p = 2, spins of the slots τ ∈ {0,1}^m.
1. Put the factors of [P3, Appendix A] on tuples of slots of G(N,m), Poisson(c_jΛ) many of type j with p_j slots, M_j = 1 + ‖b_j‖ + 2δ_j‖φ_j‖, Σ_jc_jp_jM_j² < ∞. There are no auxiliary signs and no levels, so the root logarithm is log Z itself and Y_0(A) = ⟨A⟩.
2. Lemmas 3.1 to 3.3 hold with the same proofs: a factor costs at most M_j, and it meets a given set of 2d slots with probability ≤ 2dp_j/m. So for infinitely many N the averaged increment is ≤ F^{(r_0)} + Cε, and it equals ½(E log⟨A_s⟩ − E log⟨A_b⟩) + O(ε) + o(1).
3. Lemma 4.1 holds: in the permutation martingale the number of factors at a slot is replaced by w(slot) = 2Σ M_j over the factors that meet it, and E Σw² = O(Λ + Λ²/m). So Var log Z = O(N) for every u, and √N = o(Λ). This is the hypothesis of Theorem A.1 with s = Λ. The parameters with small increment have measure ≥ c(ε) > 0, and the errors of the identities tend to 0 in measure, so both can be chosen together.
4. The law of the system is invariant under permutations of the slots. So every limit of the array (τ_i^ℓ) is separately exchangeable and satisfies the identities. By Theorem 1.1 it is a limit of trials.
5. A_s and A_b have values in a compact interval in (0,∞), so E log⟨A⟩ = log z + Σ_k((−1)^{k−1}/k)E⟨D⟩^k converges uniformly, and E⟨D⟩^k = E∏_{ℓ≤k}D(τ^ℓ) depends on a finite block of the array only (2d random slots are different with probability 1 − O(1/m)). So the functional is continuous under weak convergence.
6. For a trial with law ζ and exponents m: ⟨A_s⟩ = Σ_αV_α∏_{a=1,2}[1 + e^β∏_l(1 − κx_α^{a,l})], and the cascade formula gives ½(E log⟨A_s⟩ − E log⟨A_b⟩) = Φ_site − (d/2)Φ_edge ≥ inf_rΦ_r.
7. So F^{(r_0)} + Cε ≥ inf_rΦ_r, and ε → 0 gives Theorem 4.3 for this model. ∎

This route uses only Lemmas 3.1–3.3 and 4.1 of Goel's text, [P3] and the cascade formula. So the lower bound is confirmed by two different methods: a direct induction with branching perturbations ([S]) and the structure theorem for exchangeable arrays ([P3]). The verdict of Section 1 does not depend on this section.

## 16. Addendum at the time of recording (22 December 2026, 01:14 PT)

1. **What was read of the two texts.** "Proof (both texts)" in Section 13 means: all parts of both texts on which Theorem 1.2(iii) rests (Goel, Sections 2–4, 6, 7 and Lemma 5.1(i); [S], Sections 3 and 6–8). It does not mean that every page was checked. Section 4 of [S] (upper bound for Poisson degrees) was only skimmed; see Section 12.
2. **Part II of the first report was revised after I had read it.** I compared the two versions and checked every changed passage: Theorem A for general λ and c, the level of x for r = 0, the variance of the Poisson numbers, the constants in Lemma 4, the new proof of Corollary 12. No error. So the present version is also read by both readers.
3. **[S] has a DOI:** 10.83295/2rm5-8whp (version 1, public since 6 October 2026). The text at this address agrees with the copy that was read (compared by word sequences, formulas excluded; the PDF there was not accessible to me).
4. **A further derivation of the main step.** A. S. Erichsen, *Cavity fixed points and the Mézard–Parisi formula for diluted spin glasses*, preprint of 19 December 2026, DOI 10.5281/zenodo.25421389 (unrefereed; automated assistance disclosed by the author). I read its introduction and Appendix A. Appendix A derives Section 7 of [S] again, for every system whose scores concentrate, without parity or positivity of the interaction, and reports no gap. For two leaves it computes the sum of the absolute coefficients exactly: 8 + 1/L after division. This agrees with my program (Section 9: 8.17, 8.12, 8.08, 8.05 for L = 6, 8, 12, 20). Its main result, that the infimum lies strictly below the pressure for some models with odd p, does not concern p = 2: there the upper bound holds (Section 5, Lemma 2.3). It does not treat regular graphs.
5. **A claimed better lower bound, not checked.** T. Correia, preprint of 16 December 2026, DOI 10.5281/zenodo.25269244 (computer-assisted, unrefereed; automated assistance disclosed by the author), Theorem 1: at least 0.445464 for cubic graphs of large girth, hence α*_3 ≥ 0.445464. The established bound is 0.4361.
6. **The word "solved".** The question asks for the value, and (1.16) is not a number. I still propose "solved", but only together with the words "in the form of the Mézard–Parisi formula".
