Curated by Paata Ivanisvili

# Blind reconstruction A — factorization formula for Brownian polymers in random fields correlated in time

**Input.** `blind_statements_A.md` (md5 62bfb34f7af1792761f39791c6a79f1c, opened 22 December 2026, 02:52 PT) and `blind_statements_A2.md` (md5 9b86799f512cc776d5d28a3e72e98f8d, opened 02:55 PT). No other file of the folder was opened or listed, also not `blind_hints_A.md`; none of the forbidden files, no git history. **Level 1 for every claim.** First version with all proofs: 03:16 PT, with ϑ₀ = min{γ/2,1/4} and ϑ₁ = γ/(1+γ). The literature was searched from 03:20 PT on; no text from a copy of this repository appeared. The better exponents (present form of Proposition 6 and Lemma 7) were added at 03:36 PT. Final version: 03:39 PT. Code: `code_blind_A/`.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| **(A)** classes F, G | **VALID** | Section 3 |
| **(B)** classes F, G, with rate T^{−γ/2} | **VALID** | Section 5 |
| **(C)** classes F, G | **VALID**; the proof gives the better exponent ϑ₀ = min{γ,1}/2 | Section 6 |
| **(D)** classes F, G | **VALID**; better exponent ϑ₁ = min{γ,1} (every ϑ₁ < 1 if γ = 1) | Section 7 |
| explicit exponents | **VALID**: min{γ/(2+2γ), 1/4} ≤ min{γ,1}/2 and γ/(1+γ) < min{γ,1} | Sections 5–7 |
| **(E)** | **VALID**, also if Σ′ may depend on T | Section 8 |
| **(F)** (a), (b), (c) | **VALID** | Section 9 |
| **(M)** (A)–(D) for class M, exponents with q̄ ∈ (2,q] | **VALID** | Section 10 |
| **(X)** | **VALID** | Section 11 |

No correction of the statements is needed.

**Route.** Cut time into blocks. Expand the average over the noise in clusters that are short in time; for two paths some clusters couple the paths, and a coupled cluster costs a factor ε(β)(1+distance)^{−q̄}. (i) One path: the averaged kernels satisfy a renewal equation with exponentially small tails; this gives (A) with full uniformity. (ii) Two paths: coupled clusters far from both ends of the time interval have total weight O(T^{−γ}), because Σ_n n^{−min(q̄,d)/2} converges. (iii) For (C) expand ⟨(X−Y)²⟩, where X = Z/⟨Z⟩ and Y is the product of the two partition functions on the first and last third of the time interval. In the long gap in the middle the factors of X and Y agree up to the error of the local limit theorem. Class M (part A2) is treated together with F and G; only Lemma 1 has a separate proof for each class.

## 1. Conventions

C, c > 0 are constants that depend on d and the law of ξ (and on q̄) only; they may change from line to line. ε = ε(β) is a number with ε(β) → 0 as β → 0; it may increase by a constant factor from line to line. "β small" means |β| ≤ β₁, where β₁ is decreased finitely many times. q̄ ∈ (2,q) for class F and q̄ ∈ (2,q] for G and M, q̄ ≠ d; **1+γ = min{q̄,d}/2**, so γ > 0; **γ₁ = min{γ,1}**.

**Blocks.** h = ⌈max(1,r₀)⌉ for class F, h = 1 for G and M. For T ≥ h let N = ⌊T/h⌋ and h′ = T/N ∈ [h,2h). For k ∈ ℤ let Δ_k = [s+(k−1)h′, s+kh′). *All estimates are uniform in h′ ∈ [h,2h].* An *interval* is a set of consecutive integers, |J| its cardinality. For finite I ⊂ ℤ, a path on I is a function ω on ∪_{k∈I}Δ_k that is continuous on (the closure of) each component. X_k(ω) = ∫_{Δ_k}ξ(r,ω_r)dr and W_I(ω) = exp(βΣ_{k∈I}X_k(ω)). For paths over n consecutive blocks from a to b, ∫…dω is the integral with respect to p_{nh′}(b−a)·(law of the bridge).

**Measurability.** Let 𝒢 be a complete σ-field such that ξ(r,ω_r) is 𝒢-measurable for all r ∈ S. Then V = ∫_Sξ(r,ω_r)dr is 𝒢-measurable: for bounded Y, ⟨YV⟩ = ∫_S⟨E[Y|𝒢]ξ(r,ω_r)⟩dr = ⟨E[Y|𝒢]V⟩ = ⟨Y E[V|𝒢]⟩. In class G, V belongs to the closed Gaussian space H spanned by the ξ(t,x), since ⟨YV⟩ = ∫⟨Yξ(r,ω_r)⟩dr = 0 for Y ⊥ H. So V is centred Gaussian, and its variance is the double integral of the covariance.

**(1.1)** *Class F: for p ≥ 1 and |β| ≤ c_p, ‖e^{βX_k(ω)}−1‖_{L^p} ≤ C_p|β| for all ω.* By Jensen ⟨e^{b|X_k|}⟩ ≤ ⟨e^{2hb|ξ(0,0)|}⟩, and |e^{βX}−1| ≤ |β|b^{−1}e^{2b|X|} for |β| ≤ b. Take b small, depending on p.

## 2. Cluster expansion

**2.1 Factors and covers.** In the classes F and M we write W_I(ω) = Π_{α∈𝒜(I)}(1+ζ_α(ω)), where ζ_α(ω) depends on ω on one block k(α) ∈ I, and we attach to α an interval c(α) ∋ k(α), its *cover*:
- *Class F:* α = k ∈ I, ζ_k = e^{βX_k(ω)}−1, c(k) = {k, k+1}.
- *Class M:* α = (k,i), k ∈ I, i ≥ 0, ζ_{k,i} = exp(β∫_{Δ_k}ξ_i(r,ω_r)dr)−1, c(k,i) = {k−i−1, …, k+i+1}.

**(Ind)** *If the covers of the factors in A₁, …, A_s lie in disjoint intervals J₁ < … < J_s, then the families (ζ_α)_{α∈A₁}, …, (ζ_α)_{α∈A_s} are independent (for arbitrary paths).* Class F: the base blocks of A_i lie in J_i∖{max J_i}. So between the base blocks of A₁∪…∪A_i and those of A_{i+1} there is the whole block max J_i, of length ≥ h ≥ r₀, and (F1) can be applied successively. Class M: ζ_{k,i} is measurable with respect to 𝒲(∪_{l∈c(k,i)}Δ_l×ℝ^d), because Δ_l are half open and h′ ≥ 1; now use the independence of the noise on disjoint sets.

A finite family of covers is *connected with union J* if J is its union and it cannot be split into two nonempty families with disjoint unions; J is then an interval. Every finite family of covers splits uniquely into connected subfamilies whose unions, its *components*, are pairwise disjoint intervals.

For an interval G ⊂ ℤ (finite or infinite) and a path ω on I let
 A[G;ω] = Σ⟨Π_{α∈A}ζ_α(ω)⟩, sum over the finite A ⊂ 𝒜(I) with c(α) ⊂ G for all α ∈ A (A = ∅ gives 1).
So A[ℤ;ω] = ⟨W_I(ω)⟩. Let φ_J(ω) be the sum of ⟨Π_Aζ_α(ω)⟩ over the A ⊂ 𝒜(I) whose covers are connected with union J. For a path ω on I and a path ω′ on I′ let
 C_J(ω,ω′) = Σ Cov(Π_{α∈A}ζ_α(ω), Π_{α∈A′}ζ_α(ω′)),
sum over nonempty A ⊂ 𝒜(I), A′ ⊂ 𝒜(I′) such that the covers of A and A′ together are connected with union J.

**(2.1)** A[G;ω] = Σ_{m≥0}Σ_{J₁<…<J_m⊂G}Π_iφ_{J_i}(ω).
**(2.2)** ⟨W_I(ω)W_{I′}(ω′)⟩ = Σ_{m≥0}Σ_{J₁<…<J_m}Π_{i=1}^mC_{J_i}(ω,ω′)·Π_{i=0}^mA[G_i;ω]A[G_i;ω′],
where G₀ = (−∞,min J₁−1], G_i = [max J_i+1,min J_{i+1}−1] (possibly empty), G_m = [max J_m+1,∞), and G₀ = ℤ for m = 0. The J_i are disjoint finite intervals; adjacent ones are allowed.

*Proof.* (2.1) is (Ind). For (2.2) expand both products. For given A, A′ let K₁, …, K_s be the components of all covers. By (Ind) the average is Π_i(m_im′_i+Cov_i), where m_i, m′_i are the averages of the factors of ω and of ω′ in K_i, and Cov_i is their covariance (0 if one of the two sets is empty). Expand this product and let J₁ < … < J_m be the components for which Cov is chosen. For fixed J₁, …, J_m the sum over the factors in J_i gives C_{J_i}. The covers of the other factors do not meet ∪J_i; as they are intervals, each lies in one G_i. By (Ind) the product of their m_im′_i is the average of all these factors of ω times the average of those of ω′, and the sum over them is Π_iA[G_i;ω]A[G_i;ω′]. Absolute convergence: finite sums in class F; for class M see 10.2. ∎ (Exact test: `code_blind_A/identity_test.py`.)

*Class G.* Let 𝖢(t,x) = ⟨ξ(0,0)ξ(t,x)⟩. A *bond of ω* is b = (i,j), i ≤ j, i, j ∈ I, with cover {i,…,j} and f_b(ω) = e^{V_b}−1, V_b = κβ²∬_{Δ_i×Δ_j}𝖢(r−r′,ω_r−ω_{r′})drdr′, κ = 1 for i < j and κ = ½ for i = j. Bonds of ω′ are defined in the same way. A *cross-bond* is (i,j) ∈ I×I′ with cover the interval between i and j and V_b = β²∬_{Δ_i×Δ_j}𝖢(r−r′,ω_r−ω′_{r′})drdr′. Then ⟨W_I(ω)⟩ = Π(1+f_b(ω)) and ⟨W_I(ω)W_{I′}(ω′)⟩ is the product of all 1+f_b. Put A[G;ω] = Π_{c(b)⊂G}(1+f_b(ω)), φ_J = the sum of Πf_b over the sets of bonds of ω that are connected with union J, and C_J = the same sum over connected sets of bonds of all three kinds that contain at least one cross-bond. Then (2.1), (2.2) hold: expand, and call a component coupled if it contains a cross-bond.

**2.2 Lemma 1.** *There is c₂ > 0 such that for small β, all h′, all finite I, all I′ ⊂ I, all paths and all finite intervals J:*
**(2.3)** |φ_J(ω)| ≤ εe^{−c₂|J|}.
**(2.4)** |C_J(ω,ω′)| ≤ εe^{−c₂|J|}·min{1, (1+|ω_{r₁}−ω′_{r₁}|)^{−q̄}(1+M_J)^{q̄}}
*for every time r₁ in the closure of the blocks in J∩I′; M_J is the sum of sup|ω_r−ω_{r₁}| and sup|ω′_r−ω′_{r₁}| over the times of J at which the path is defined. φ_J = 0 if J∩I = ∅ and C_J = 0 if J∩I′ = ∅. φ_J and C_J do not change if all paths are translated by the same vector or if everything is shifted by a number of blocks.*

The invariance follows from the invariance of the law of ξ. Let D = |ω_{r₁}−ω′_{r₁}|.

*Proof for class F.* If the covers of S ⊂ I are connected with union J = {k,…,l}, then S = {k,…,l−1}, |J| ≥ 2. Factors at odd k are independent, and so are those at even k. By Cauchy–Schwarz and (1.1), |φ_J| ≤ Π_k‖ζ_k‖_{L²} ≤ (C|β|)^{|J|−1}, which is (2.3) for every fixed c₂, say c₂ = 1. Now let S∪S′ = {k,…,l−1}, n₁ = |S|+|S′| ≥ |J|−1. In the same way Cov is at most 2(C|β|)^{n₁} in modulus (use L⁴ norms). This gives the first bound in (2.4), as there are ≤ 3^{|J|} pairs (S,S′). Suppose D ≥ 2 and M_J ≤ D/4. With e = (ω′_{r₁}−ω_{r₁})/D the two paths are ℓ-separated on J with ℓ = D/2 ≥ 1. We extend both to an interval of integer length ≤ 2h|J|+1, by constants at the ends and by linear interpolation between two components; half-spaces are convex, so the paths remain ℓ-separated. As Π_{k∈S}ζ_k = Σ_{B⊂S}(−1)^{|S∖B|}exp(β∫_{∪_BΔ_k}ξ(r,ω_r)dr), (F3) and the stationarity in time give |Cov| ≤ 2^{n₁}C₀^{2h|J|+1}ℓ^{−q} ≤ C^{|J|}ℓ^{−q}. With κ = q̄/q < 1 and min{a,b} ≤ a^{1−κ}b^κ we get |Cov| ≤ C^{|J|}|β|^{(1−κ)(|J|−1)}ℓ^{−q̄}, and the sum over (S,S′) gives (2.4) with ε = C|β|^{1−κ}. If D < 2 or M_J > D/4, then 1+D ≤ C(1+M_J), and (2.4) follows from the first bound. ∎

*Proof for class G.* Let 3c₂ = c₀. As |r−r′| ≥ (|i−j|−1)h′ on Δ_i×Δ_j, |V_b| ≤ Cβ²e^{−3c₂|i−j|} and |f_b| ≤ Cβ²e^{−3c₂|i−j|}. If a set of bonds is connected with union J, then every pair k, k+1 ∈ J lies in one cover, so Σ_b|i_b−j_b| ≥ |J|−1. Hence the sum of Π|f_b| over these sets is at most
 e^{−2c₂(|J|−1)}[Π_{b⊂J}(1+Cβ²e^{−c₂|i_b−j_b|})−1] ≤ e^{−2c₂(|J|−1)}(e^{Cβ²|J|}−1) ≤ Cβ²e^{−c₂|J|}.
This gives (2.3) and the first bound in (2.4). A cross-bond has in addition the factor sup(1+|ω_r−ω′_{r′}|)^{−q} ≤ (1+D)^{−q}(1+M_J)^q, since 1+D ≤ 1+|ω_r−ω′_{r′}|+M_J. We use this factor for one cross-bond. ∎ *Class M:* Section 10.

**2.3 A crude bound.** Let I be {1,…,N} or a subset with at most two components, I′ ⊂ I. For each k ∈ I the sum of |φ_J| over the J with min(J∩I) = k is ≤ ε (geometric series in the two end points), and disjoint J have different values of min(J∩I). So |A[G;ω]| ≤ (1+ε)^N ≤ e^{εN}. In the same way, for L ≥ 0,
**(2.5)** Σ_{J₁<…<J_m, Σ|J_i|≥L}Π|C_{J_i}|·Π|A[G_i;ω]A[G_i;ω′]| ≤ e^{εN−c₂L/2}.

## 3. One path: proof of (A)

**3.1 Kernels.** Let I = {1,…,n}, n ≥ 1, let g₋, g₊ ∈ {0,1,…,∞} (*margins*), and
 A_n^{g₋,g₊}(z) = ∫A[[1−g₋,n+g₊];ω]dω, paths ω on I from 0 to z.
So A_n^{∞,∞}(z) = ⟨Z^{z,nh′}_{0,0}⟩. Group the sum (2.1) by the traces J∩I. A trace that contains neither 1 nor n belongs to only one J, namely itself; for the others the sum over the possible J is bounded by (2.3). By the Markov property A_n^{g₋,g₊} is the sum over all decompositions n = j₁+…+j_m of convolutions of kernels K̂_{j₁}∗…∗K̂_{j_m} with
 K̂_j = 1_{j=1}p_{h′}+K_j, |K_j(z)| ≤ εe^{−c₂j}p_{jh′}(z).
For the pieces in the interior K_j(z) = ∫φ_{{1,…,j}}dω; the first and the last piece have other K_j^∓ (depending on g_∓) with the same bound, and also the single piece if m = 1. For margin 0 they are the interior ones. Changing a margin g into ∞ changes K_j^∓ by at most εe^{−c₂(j+g)}p_{jh′}.

**3.2 Lemma 2.** *There are τ₂ > 0 and functions λ, ρ, ℓ, r, analytic in 𝔹 = {θ ∈ ℂ^d: |θ| < τ₂}, with λ = θ²/2+O(ε), ρ, ℓ, r = 1+O(ε) uniformly in 𝔹 (θ² = Σθ_i²), such that for n ≥ 1, θ ∈ 𝔹 and all margins*
 ∫e^{θ·z}A_n^{g₋,g₊}(z)dz = a^{g₋,g₊}(θ)e^{λ(θ)nh′}(1+O(e^{−cn})), a^{g₋,g₊} = ρℓ_{g₋}r_{g₊},
*where ℓ₀ = r₀ = 1, ℓ_∞ = ℓ, r_∞ = r, and ℓ_g, r_g are analytic with |ℓ_g−ℓ|+|r_g−r| ≤ εe^{−cg}. Put a = a^{∞,∞} = ρℓr. The functions λ and a do not depend on h′.*

*Proof.* Take hτ₂² ≤ c₂/16. Let k_j(θ) = ∫e^{θz}K_j, so |k_j(θ)| ≤ εe^{−c₂j}e^{jh′|Re θ|²/2} ≤ εe^{−15c₂j/16}, and b(θ) = e^{h′θ²/2}, |b| ∈ [e^{−c₂/16},e^{c₂/16}]. The interior sums (margins 0) have the generating function Σ_nA_n(θ)w^n = 1/D(w,θ), D = 1−b(θ)w−Σ_jk_j(θ)w^j, A₀ = 1. For |w| ≤ R = e^{c₂/2} the last sum is O(ε), and |1−bw| ≥ e^{7c₂/16}−1 on |w| = R. By Rouché's theorem D(·,θ) has exactly one zero w₀(θ) in |w| < R; it is simple, analytic in θ, and w₀ = 1/b+O(ε). The residue theorem gives A_n(θ) = ρw₀^{−n}+O(R^{−n}), ρ = −1/(w₀∂_wD(w₀,θ)) = 1+O(ε). As |w₀|^{−1} ≥ e^{−c₂/8}, the error is relatively O(e^{−cn}). For other margins let κ_i^∓ be the transforms of the first and last pieces. Then the transform is κ_n^{single}+Σ_{i+j≤n}κ_i^−κ_j^+A_{n−i−j}, and inserting the formula for A_m gives ρw₀^{−n}ℓ_{g₋}r_{g₊} with ℓ_{g₋} = Σκ_i^−w₀^i, r_{g₊} = Σκ_j^+w₀^j, up to relative errors O(e^{−cn}), because |κ_i^∓| ≤ Ce^{−15c₂i/16} for i ≥ 2, |w₀| ≤ e^{c₂/8} and Σ|κ_i^∓|R^i < ∞. For margin 0 this factor is b w₀+Σk_iw₀^i = 1, since D(w₀,θ) = 0; the last remark in 3.1 gives the bound for ℓ_g−ℓ and r_g−r. Put λ = −(1/h′)log w₀ (principal branch).
*Independence of h′.* For real θ the function F_θ(T) = ∫e^{θz}⟨Z^{z,T}_{0,0}⟩dz = E₀[e^{θB_T}⟨W_{0,T}(B)⟩] is positive and continuous in T, and F_θ(nh′) = a_{h′}e^{λ_{h′}nh′}(1+O(e^{−cn})) uniformly in h′ ∈ [h,2h]. So λ_{h′} = lim(nh′)^{−1}log F_θ(nh′) and a_{h′} = lim F_θ(nh′)e^{−λ_{h′}nh′} are uniform limits of continuous functions of h′. If h′/h″ is rational, then nh′ = n″h″ for infinitely many n, so λ_{h′} = λ_{h″} and a_{h′} = a_{h″}. By density and continuity both are constant in h′. For complex θ use the identity theorem. ∎

**3.3 First part of (A).** With n = N = ⌊T/h⌋ Lemma 2 gives F_θ(T) = a(θ)e^{Tλ(θ)}(1+O(e^{−cT})) for T ≥ h; for 1 ≤ T ≤ h both sides are bounded from above and below. λ is real for real θ since w₀ is the only zero and D is real. As β → 0, λ → θ²/2 and a → 1 uniformly in 𝔹, so all derivatives converge on smaller balls. Let **τ₁ = τ₂/8**. For real |θ| ≤ τ₂/4 we have ∇²λ = Id+O(ε), so ∇λ is injective on balls, and |∇λ(θ)−∇λ(0)−θ| ≤ ε|θ|; by Banach's fixed point theorem every v with |v−m| ≤ c₁ := τ₁/4 has exactly one θ(v) in |θ| < τ₁, and |θ(v)| ≤ 2|v−m|.

**3.4 Lemma 3 (local limit).** *Let θ be real, v_θ = ∇λ(θ), Σ_θ = ∇²λ(θ), T_n = nh′, Ã_n(z) = e^{θ·z−λ(θ)T_n}A_n^{g₋,g₊}(z), ζ = z−v_θT_n. Uniformly in z ∈ ℝ^d, n ≥ 1, the margins, h′:*
**(3.1)** Ã_n(z) = (2πT_n)^{−d/2}(det Σ_θ)^{−1/2}[a^{g₋,g₊}(θ)exp(−ζ·Σ_θ^{−1}ζ/(2T_n))+O(T_n^{−1/2})] (|θ| ≤ τ₂/4),
**(3.2)** |Ã_n(z)| ≤ CT_n^{−d/2}exp(−c·min{|ζ|²/T_n, |ζ|}) (|θ| ≤ τ₁).

*Proof.* Write K̂₁ = p_{h′}+K₁ and expand. The terms without a factor p_{h′} have a sum 𝒩_n with |𝒩_n(z)| ≤ Cε(1+ε)^ne^{−c₂n}p_{nh′}(z), so e^{θz−λT_n}|𝒩_n(z)| ≤ Ce^{−cn}. In the other terms split at the first factor p_{h′}: A_n−𝒩_n = Σ_{i=0}^{n−1}𝒩_i^−∗p_{h′}∗A^{0,g₊}_{n−1−i}. The Fourier–Laplace transform of this at θ+iη has the factor |b(θ+iη)| = e^{h′(|θ|²−|η|²)/2}, so Fourier inversion is allowed. Let τ₃ = τ₂/4. For |η| > τ₃ use majorants: with ϱ = e^{−h′|θ|²/2+h′τ₃²/4} we have |b(θ+iη)|ϱ ≤ e^{−h′τ₃²/4} < 1, so for small ε Σ_m|A_m(θ+iη)|ϱ^m ≤ C and |A_m(θ+iη)| ≤ Cϱ^{−m} ≤ Ce^{λ(θ)mh′−cm}, as λ(θ) = |θ|²/2+O(ε). So this part of the inversion integral is O(e^{λ(θ)T_n−cn}). For |η| ≤ τ₃ use Lemma 2. Hence
 Ã_n(z) = (2π)^{−d}∫_{|η|≤τ₃}e^{−iη·z}a^{g₋,g₊}(θ+iη)e^{T_n(λ(θ+iη)−λ(θ))}dη+O(e^{−cn}).
Since λ−θ²/2 is analytic and O(ε), Re(λ(θ+iη)−λ(θ)) ≤ −|η|²/4 and |λ(θ+iη)−λ(θ)−iη·v_θ+½η·Σ_θη| ≤ C|η|³. Replacing a(θ+iη) by a(θ) and the exponent by its second order part costs ∫(|η|+T_n|η|³)e^{−T_n|η|²/4}dη = O(T_n^{−d/2−1/2}). This is (3.1). In particular |Ã_n| ≤ CT_n^{−d/2} for |θ| ≤ τ₂/4. For (3.2) let e = ζ/|ζ| and 0 ≤ σ ≤ τ₁. As ∇²λ ≤ 2, λ(θ+σe)−λ(θ) ≤ σe·v_θ+σ², so |Ã_n^{θ}(z)| = e^{−σe·z+(λ(θ+σe)−λ(θ))T_n}|Ã_n^{θ+σe}(z)| ≤ CT_n^{−d/2}e^{−σ|ζ|+σ²T_n}. Take σ = min{|ζ|/(2T_n), τ₁}. ∎

**3.5 Second part of (A).** Let |z−mT| ≤ c₁T, v = z/T, θ = θ(v). Then ζ = 0, and (3.1) with margins ∞ gives ⟨Z^{z,T}_{0,0}⟩ = e^{−θ·z+λ(θ)T}(2πT)^{−d/2}(det∇²λ(θ))^{−1/2}(a(θ)+O(T^{−1/2})), which is the claim since θ·z−λ(θ)T = TI(v) and a = 1+O(ε). (For bounded T ≥ 1 both sides are comparable to 1.) I is analytic, I(m) = −λ(0), ∇I(m) = θ(m) = 0, ∇²I(m) = Σ^{−1}, so TI(z/T) = −Tλ(0)+(z−mT)·Σ^{−1}(z−mT)/(2T)+O(|z−mT|³/T²), and the error is o(1) for |z−mT| = o(T^{2/3}). If the law of ξ is invariant under x → −x, then F_θ(T) = F_{−θ}(T). If it is invariant under t → −t, reversing the paths gives ⟨Z^{z,T}_{0,0}⟩ = ⟨Z^{0,T}_{z,0}⟩ = ⟨Z^{−z,T}_{0,0}⟩, and again F_θ = F_{−θ}. So λ and I are even, m = 0, and the error is O(|z|⁴/T³). ∎ **(A) is proved.**

## 4. Two paths: sums over coupled clusters

Fix a real θ, |θ| ≤ τ₁, v = v_θ. *Normalized* weights: each path gets the factor e^{θ·(displacement)−λ(θ)(time)}; Ã_g is as in Lemma 3.

**(4.1)** *Let Γ₀ = 1 and, for g ≥ 1, let Γ_g be the supremum over x₀ ∈ ℝ^d and the margins of ∬|Ã_g(z)||Ã_g(z′)|(1+|x₀+z−z′|)^{−q̄}dzdz′. Then Γ_g ≤ Cg^{−1−γ}.* By (3.2) ∫|Ã_g| ≤ C and |Ã_g| ≤ Cg^{−d/2}. So for all w, ∫|Ã_g(z)|(1+|z−w|)^{−q̄}dz ≤ Cg^{−d/2}∫_{|y|≤√g}(1+|y|)^{−q̄}dy+Cg^{−q̄/2} ≤ Cg^{−min{q̄,d}/2}, as q̄ ≠ d. With an additional factor |z−vgh′|⁴ or |z′−vgh′|⁴ the bound is Cg²·g^{−1−γ}, again by (3.2).

**(4.2)** *Let J be a coupled cluster, j = |J|. Fix the values (a,a′) of the two paths at the first time of J∩I and integrate |C_J| with the normalized weights over the paths on J (with free ends). The result is ≤ εe^{−c₂j/2}(1+|a−a′|)^{−q̄}.* Here J∩I′ starts at the same block as J∩I. Indeed e^{θ·(ω_end−a)−λ(time)}dω is e^{(|θ|²/2−λ)(time)} ≤ e^{εj} times the law of Brownian motion with drift θ, for which (1+M_J)^{q̄} has a mean ≤ C(1+j)^{2q̄}; use (2.4) with r₁ = the first time. An additional factor |displacement−v·(time)|⁴ costs a factor C(1+j)⁴, which is absorbed. The same holds backwards in time: fix the values at the last time of J∩I, if J∩I′ ends at the same block.

**Left sums.** Let two paths start at x at time s. For u ≥ 1 let Λ_u be the signed measure on ℝ^{2d} that gives the values (a,a′) at the end of block u, with the density Σ_{m≥1}Σ_{J₁<…<J_m, max J_m=u}Π_{i=1}^mC_{J_i}Π_{i=0}^{m−1}A[G_i;ω]A[G_i;ω′] and normalized weights. It depends only on the blocks ≤ u. Let |Λ|_u be the measure that arises when every C_{J_i} is replaced by |C_{J_i}| and the kernel of every gap by its absolute value |Ã_g|.

**Lemma 4.** *For U ≥ 1 and a large constant S₀:* **(4.3)** Σ_{u≥U}|Λ|_u(ℝ^{2d}) ≤ εU^{−γ}.
**(4.4)** Σ_{u≤U}∫(u²+|a−x−vuh′|⁴+|a′−x−vuh′|⁴)d|Λ|_u ≤ εU^{2−γ₁}.
**(4.5)** *(4.3) remains true if d|Λ|_u is multiplied by* exp(2(|a−x−vuh′|+|a′−x−vuh′|)/√(uh′+S₀)).
*The part of (4.3) that comes from exactly m clusters is ≤ m^{1+γ}(Cε)^mU^{−γ}, and ≤ (Cε)^m for U = 1.*

*Proof.* Let g_i be the number of blocks of {1,…,u} in G_i, j_i = |J_i|, n_i = g_{i−1}+j_i. Then Σn_i ≥ u. Integrate from the right to the left: J_m costs εe^{−c₂j_m/2}(1+|a_m−a_m′|)^{−q̄} by (4.2), where (a_m,a_m′) are the positions at the beginning of J_m; the gap before it costs Γ_{g_{m−1}} uniformly in the positions at the end of J_{m−1}, and so on. So the total weight is ≤ Π_iCεΓ_{g_{i−1}}e^{−c₂j_i/2} (the sum over the possible parts of J₁ to the left of block 1 is geometric), and Σ_{g+j=n}Γ_ge^{−c₂j/2} ≤ C(1+n)^{−1−γ}. If Σn_i ≥ U, then n_i ≥ U/m for some i; this gives m(Cε)^m(U/m)^{−γ}. Sum over m.
(4.4): write a−x−vuh′ as the sum of the deviations of the at most 2m pieces, |Σ|⁴ ≤ (2m)³Σ|·|⁴, and use the additional factors in (4.1), (4.2). For one i the factor (1+n_i)^{−1−γ} becomes C(1+n_i)^{1−γ}, n_i ≤ U+(part to the left of block 1), and Σ_{n≤U}n^{1−γ} ≤ CU^{2−γ₁}. For the term u² use Σ_{u≤U}u²|Λ|_u(ℝ^{2d}) ≤ Σ_{k≤U}2kΣ_{u≥k}|Λ|_u(ℝ^{2d}) ≤ 2εΣ_{k≤U}k^{1−γ}.
(4.5): the exponent is at most the sum of 2|ζ_P|/√(t_P+S₀) over the pieces P (gaps and clusters) of both paths, where ζ_P is the deviation and t_P ≤ uh′ the duration. For a gap and large S₀ we have 2|ζ_P|/√(t_P+S₀) ≤ (c/2)min{|ζ_P|²/t_P,|ζ_P|}+C with the c of (3.2), so (3.2) remains true with other constants. In (4.2) the exponential costs at most a factor Ce^{c₂j/8}, because v_θ−θ = O(ε); it is absorbed. ∎

**Right sums.** Let both paths end at y at time t = the end of block N. For u′ ≥ 1 let Λ′_{u′} be the measure for the values (b,b′) at the beginning of block N−u′+1, with Σ over J₁ < … < J_m, min J₁ = N−u′+1, of Π_{i=1}^mC_{J_i}Π_{i=1}^mA[G_i;ω]A[G_i;ω′]. By the backward version of (4.2) Lemma 4 holds for Λ′, with y−b−vu′h′.

## 5. Proof of (B)

**Lemma 5.** *Let h′ ∈ [h,2h], T = Nh′, T₁ = N₁h′, 1 ≤ N₁ ≤ N, |θ| ≤ τ₁. Then ‖Z^{T,(θ)}_{x,s}−Z^{T₁,(θ)}_{x,s}‖_{L²} ≤ CT₁^{−γ/2}.*

*Proof.* The sum of the absolute values of all terms that occur below is ≤ C by Lemma 4; in particular ‖Z^{T,(θ)}_{x,s}‖_{L²} ≤ C for all T ≥ h, and the lemma is trivial for bounded N₁. ⟨Z^{T,(θ)}Z^{T₁,(θ)}⟩ is the integral of ⟨W_I(ω)W_{I′}(ω′)⟩, I = {1,…,N}, I′ = {1,…,N₁}, over two paths from x with free ends, with the weights e^{θ·(ω_end−x)}/F_θ(T) and e^{θ·(ω′_end−x)}/F_θ(T₁). Insert (2.2). The term m = 0 gives exactly 1. Let m ≥ 1 and u = max J_m. If u ≤ N₁/2, then after J_m both paths have only a gap with margins (0,∞), and by Lemma 2 the sum of these terms is Λ_u(ℝ^{2d})·(ρr/a)²(1+O(e^{−cN₁})) = ℓ^{−2}Λ_u(ℝ^{2d})(1+O(e^{−cN₁})). If u > N₁/2, integrate absolute values as in Lemma 4; J_m meets I′, so (4.2) applies also if J_m is not contained in I′ or in I, and the gaps after J_m have total mass ≤ C. As Σn_i ≥ u > N₁/2, these terms are ≤ εN₁^{−γ} in total. So
**(5.1)** ⟨Z^{T,(θ)}Z^{T₁,(θ)}⟩ = 1+ℓ^{−2}Σ_{u≤N₁/2}Λ_u(ℝ^{2d})+O(N₁^{−γ}).
The same formula, with the same sum, holds for ⟨(Z^{T,(θ)})²⟩ and ⟨(Z^{T₁,(θ)})²⟩. ∎

*Existence of the limit.* By Lemma 5 with N replaced by 2^kN, Z^{2^kT,(θ)} is a Cauchy sequence for every T ≥ h; let Y_T be its limit. Then ‖Z^{T,(θ)}−Y_T‖ ≤ CT^{−γ/2}. If T′/T is rational, then for large k 2^kT and 2^kT′ are multiples of one h′ ∈ [h,2h], so Y_T = Y_{T′}. For general T′ choose T″ → T′ with T″/T rational: ‖Y_{T″}−Y_{T′}‖ ≤ ‖Z^{2^kT″,(θ)}−Z^{2^kT′,(θ)}‖+C2^{−kγ/2}. For fixed k the first term tends to 0, because S ↦ Z^{S,(θ)} is continuous in L² (‖W_{0,S}(ω)−W_{0,S′}(ω)‖_{L²} → 0 with bounds that are uniform in ω, and dominated convergence in the paths). Then let k → ∞. So Y_T does not depend on T. Hence Z^{∞,(θ)}_{x,s} exists in L², has mean 1, and
**(5.2)** ‖Z^{T,(θ)}_{x,s}−Z^{∞,(θ)}_{x,s}‖_{L²} ≤ CT^{−γ/2} for T ≥ 1, |θ| ≤ τ₁ (trivial for bounded T).
Reversing time maps Ẑ^{T,(θ)}_{y,t} into Z^{T,(−θ)} for the field ξ(−t,x), which is in the same class. (F1), (F3), the covariance bound and the definition of class M are symmetric in time. So the statements for Ẑ follow. ∎ **(B) is proved,** with the rate T^{−γ/2}.

## 6. Proof of (C)

For bounded T the left side is ≤ 1+‖Z^{∞}‖_{L²}‖Z_{−∞}‖_{L²} ≤ C. Let T = Nh′ be large, v = (y−x)/T, θ = θ(v), so v_θ = v. Let N₁ = ⌊N/3⌋, τ = N₁h′, I_L = {1,…,N₁}, I_R = {N−N₁+1,…,N}, and
 X = Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩, Y = Z^{τ,(θ)}_{x,s}·Ẑ^{τ,(θ)}_{y,t}.

**Proposition 6.** ‖X−Y‖_{L²} ≤ CT^{−γ₁/2}.

*Proof.* X is the integral of W_I(ω), I = {1,…,N}, over paths from (x,s) to (y,t), divided by ⟨Z^{y,t}_{x,s}⟩ (a *full* path). Y is the integral of W_{I_L∪I_R}(ω) over a *broken* path: a path on I_L from x with free end, weight e^{θ·(ω_end−x)}/F_θ(τ), and a path on I_R with free start and end y, weight e^{θ·(y−ω_start)}/F_θ(τ). So ⟨X²⟩, ⟨XY⟩ and ⟨Y²⟩ are integrals of ⟨W_I(ω)W_{I′}(ω′)⟩ with ω full or broken, ω′ full or broken, I′ ⊂ I, and we can use (2.2). The total masses of these path measures are at most Ce^{εN}: for the full path this is p_T(y−x)/⟨Z⟩ ≤ Ce^{(|θ|²/2−λ(θ))T} by (3.1) and |w|²/(2T) ≥ θ·w−|θ|²T/2, w = y−x.

*Good configurations.* Call (J₁,…,J_m) good if for some i ∈ {0,…,m} u := max J_i ≤ N/8 (u := 0 if i = 0) and u′ := N+1−min J_{i+1} ≤ N/8 (u′ := 0 if i = m). Then i is unique, and good configurations correspond to pairs of a configuration for Λ_u (or nothing, u = 0) and one for Λ′_{u′} (or nothing). The gap G_i contains the blocks u+1,…,N−u′. Its left margin is 0 if u > 0 and ∞ if u = 0, similarly on the right. Let Q_f(a,b) and Q_b(a,b) be the normalized factor of a full and of a broken path in this gap, for given positions a at its beginning and b at its end. Everything outside this gap is the same for full and broken paths, and Λ_u, Λ′_{u′} are symmetric under the exchange of the two paths. So the good configurations contribute to ⟨X²⟩−2⟨XY⟩+⟨Y²⟩ exactly
**(6.1)** Σ_{u,u′≤N/8}∬dΛ_u(a,a′)dΛ′_{u′}(b,b′)(Q_f−Q_b)(a,b)·(Q_f−Q_b)(a′,b′) (Λ₀ = Λ′₀ = unit mass at (x,x), (y,y)).
We claim
**(6.2)** |Q_f−Q_b| ≤ CE, E(a,b) = (u+u′)/N+(|a−x−vuh′|²+|y−b−vu′h′|²)/T+T^{−1/2}.
It suffices to show that Q_f and Q_b are q_{u,u′}+O(E), where q_{u,u′} = ℓ^{−1[u>0]}r^{−1[u′>0]}.
- *Full path.* With g = N−u−u′ ≥ 3N/4, Q_f = Ã_g(b−a)/Ã_N(y−x). Here ζ = 0 for the denominator and ζ = b−a−vgh′ = −(a−x−vuh′)−(y−b−vu′h′) for the numerator. By (3.1) Q_f = (N/g)^{d/2}[(a^{g₋,g₊}/a)e^{−ζ·Σ_θ^{−1}ζ/(2gh′)}+O(T^{−1/2})]/(1+O(T^{−1/2})), and a^{g₋,g₊}/a = q_{u,u′}.
- *Broken path.* A[G_i;ω] is a sum over disjoint clusters. Let mid = ⌊N/2⌋. The terms in which some J contains mid and mid+1 are at most e^{εN−cN} in total, because such a J meets I_L∪I_R and has ≥ N/7 elements. The other terms factorize into A[G_i∩(−∞,mid];ω_L]·A[G_i∩[mid+1,∞);ω_R]. The first factor has the right margin mid−N₁ ≥ N/7. By Lemma 2 its integral over the free end, divided by F_θ(τ)e^{−λτ}, is ℓ^{−1[u>0]}(1+O(e^{−cN})), and similarly for the second one. So Q_b = q_{u,u′}+O(e^{−cN}).

By E(a,b)E(a′,b′) ≤ E(a,b)²+E(a′,b′)² and (4.3), (4.4) the sum (6.1) is ≤ C(N^{−2}N^{2−γ₁}+T^{−1}) ≤ CT^{−γ₁}.

*Bad configurations* have in each of the three moments a total absolute weight O(T^{−γ}):
- Those with Σ|J_i| ≥ N/24 are O(e^{−cN}) by (2.5) and the bound Ce^{εN} for the masses.
- *Both paths full, Σ|J_i| < N/24.* The longest gap G_i has g ≥ N/(2(m+1)) blocks of I. By (3.2) the two factors in this gap are ≤ C(m+1)^dT^{−d}, and the two normalizing denominators give T^d. The clusters before G_i (i of them) and after G_i (m−i of them) give |Λ|_u- and |Λ′|_{u′}-weights. As the configuration is bad, u > N/8 or u′ > N/8. By Lemma 4 the sum is ≤ CΣ_mΣ_{i≤m}(m+1)^{d+1+γ}(Cε)^mN^{−γ} ≤ CN^{−γ}.
- *One or two broken paths, Σ|J_i| < N/24.* Each J_i meets I_L∪I_R but not both parts, since there are ≥ N/3 blocks between them. Let J₁,…,J_i meet I_L and J_{i+1},…,J_m meet I_R. Then G_i has ≥ N/4 blocks. A full path has there a factor ≤ CT^{−d/2}, which is compensated by its denominator. For a broken path A[G_i;ω] factorizes into a left and a right part up to O(e^{−cN}), as above; the kernel from the end of J_i to the free end has a total mass ≤ C, and the same holds on the right. If J_i or J_{i+1} contains the free end of a broken path, use (4.2) with a path that ends inside the cluster. Since u > N/8 or u′ > N/8, Lemma 4 gives ≤ CN^{−γ}. ∎

*End of the proof of (C).* By (5.2) and Cauchy–Schwarz
 ⟨|Y−Z^{∞,(θ)}_{x,s}Z^{y,t,(θ)}_{−∞}|⟩ ≤ ‖Z^{τ,(θ)}_{x,s}−Z^{∞,(θ)}_{x,s}‖‖Ẑ^{τ,(θ)}_{y,t}‖+‖Z^{∞,(θ)}_{x,s}‖‖Ẑ^{τ,(θ)}_{y,t}−Z^{y,t,(θ)}_{−∞}‖ ≤ CT^{−γ/2}.
With Proposition 6: ⟨|X−Z^{∞,(θ(v))}_{x,s}Z^{y,t,(θ(v))}_{−∞}|⟩ ≤ CT^{−γ₁/2}. So **(C) holds with ϑ₀ = γ₁/2 = min{γ,1}/2**, which is at least the exponent min{γ/(2+2γ), 1/4} of the statement. ∎

## 7. Proof of (D)

In this section m = ∇λ(0) is the drift.

**Lemma 7.** *If γ ≠ 1, then ‖Z^{∞,(θ)}_{x,s}−Z^{∞,(0)}_{x,s}‖_{L²} ≤ C|θ|^{γ₁} for |θ| ≤ τ₁. If γ = 1, the bound is C|θ|(1+|log|θ||)^{1/2}. The same holds for Z_{−∞}.*

*Proof.* We may assume that |θ| > 0 is small. Let S = |θ|^{−2} = Nh′ ≥ S₀. Then ⟨(Z^{S,(θ)}−Z^{S,(0)})²⟩ is the integral of ⟨W_I(ω)W_I(ω′)⟩𝒟(ω)𝒟(ω′), I = {1,…,N}, 𝒟(ω) = e^{θ·(ω_S−x)}/F_θ(S)−1/F₀(S). Insert (2.2). The term without clusters is (∫⟨W_I(ω)⟩𝒟(ω)dω)² = (1−1)² = 0. In the other terms let u be the last block of the last cluster, t = min{u,N}h′, n = N−min{u,N}, a the position of ω at time s+t, and f_n(θ) = ∫e^{θ·z}A_n^{0,∞}(z)dz, f₀ = 1. Integration over the remaining part of ω gives the factor
 Q(a) = Φ(1)−Φ(0), Φ(σ) = e^{σθ·(a−x)}f_n(σθ)/F_{σθ}(S).
By Lemma 2 Φ(σ) = e^{σθ·(a−x)−λ(σθ)t}g_n(σθ), where g_n is analytic and bounded in 𝔹, uniformly in n and N. So ∇g_n is bounded for |θ| ≤ τ₁. Let ζ = a−x−mt. We have |∇λ(σθ)−m| ≤ 2|θ|, |λ(σθ)−λ(0)−σθ·m| ≤ |θ|², |θ|²t ≤ 1. Hence
 |Φ′(σ)| ≤ Ce^{−λ(0)t+|θ||ζ|}(|θ||ζ|+|θ|²t+|θ|) ≤ C|θ|R_t·e^{−λ(0)t+2|ζ|/R_t}, R_t = √(t+S₀),
because |θ|R_t ≤ √2. The same bound holds for Q(a), and for the factor Q(a′) of ω′. Let μ_u be the mass of |Λ|_u for θ = 0 (with paths stopped at the end of block N if u > N), multiplied by the exponential in (4.5). By (4.5) Σ_{u≥k}μ_u ≤ εk^{−γ}. So
 ⟨(Z^{S,(θ)}−Z^{S,(0)})²⟩ ≤ C|θ|²Σ_uR_t²μ_u ≤ C|θ|²(1+Σ_{k≤N}Σ_{u≥k}μ_u) ≤ C|θ|²(1+Σ_{k≤N}k^{−γ}).
For γ ≠ 1 this is ≤ C|θ|²S^{1−γ₁} = C|θ|^{2γ₁}; for γ = 1 it is ≤ C|θ|²(1+|log|θ||). By (5.2) ‖Z^{∞,(θ)}−Z^{S,(θ)}‖+‖Z^{∞,(0)}−Z^{S,(0)}‖ ≤ CS^{−γ/2} = C|θ|^γ. For Z_{−∞} reverse the time. ∎

As Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩ = Z^∞_{x,s}Z^{y,t}_{−∞}+δ^{y,t}_{x,s}, (C), Lemma 7, Cauchy–Schwarz and |θ(v)| ≤ 2|v−m| give
**(7.1)** ⟨|δ^{y,t}_{x,s}|⟩ ≤ C(T^{−γ₁/2}+|v−m|^{ϑ₁}), ϑ₁ = γ₁ if γ ≠ 1, every ϑ₁ < 1 if γ = 1.
In particular ϑ₁ = γ/(1+γ) < γ₁ is allowed. If |y−x−mT| ≤ T^σ, then |v−m| ≤ T^{σ−1}, which gives the last statement with ϑ = min{ϑ₀,(1−σ)ϑ₁}; for the bounded T with T^σ > c₁T use ⟨|δ|⟩ ≤ 1+‖Z^∞‖‖Z_{−∞}‖ ≤ C. ∎ **(D) is proved.**

## 8. Proof of (E)

ρ(−t) = ρ(t) and R(−x) = R(x), so the law of ξ is invariant under x → −x, and m = 0. The proofs of Lemma 1 (class G) and Lemma 2 are valid for complex β² with small |β²|, so λ(θ) is analytic in (θ,β²), and λ(θ) = θ²/2+β²λ₂(θ)+O(β⁴) uniformly in 𝔹, where λ₂ is the derivative in β² at 0. The limit T^{−1}log F_θ(T) → λ(θ) is uniform for (θ,β²) in a complex neighbourhood, so with C(t,x) = ρ(t)R(x) and Brownian motion with drift θ
 λ₂(θ) = lim_T T^{−1}E^θ[½∬_{[0,T]²}C(r−r′,B_r−B_{r′})drdr′] = ∫₀^∞ρ(t)E[R(B_t+θt)]dt = (2π)^{−d}∫₀^∞ρ(t)∫R̂(k)e^{−|k|²t/2}cos(tk·θ)dkdt.
Its homogeneous part of degree 4 is P₄(θ) = (1/24)(2π)^{−d}∫₀^∞ρ(t)t⁴∫R̂(k)(k·θ)⁴e^{−|k|²t/2}dkdt. As ρ ≥ 0 is continuous, ρ(0) > 0, R̂ ≥ 0, R̂ ≢ 0, we have P₄(θ) > 0 for θ ≠ 0, so P₄(θ) ≥ c|θ|⁴. The part of degree 4 of λ is Λ₄ = β²P₄+O(β⁴)|θ|⁴ by Cauchy's estimates, so Λ₄(θ) ≥ cβ²|θ|⁴ for small β ≠ 0. Since λ is even, I(v) = −λ(0)+½v·Σ^{−1}v−Λ₄(Σ^{−1}v)+O(|v|⁶).
Suppose ⟨Z^{z,T}_{0,0}⟩ ~ A(T)exp(−z·Σ′^{−1}z/(2T)) uniformly for |z| ≤ T^σ, σ > 3/4; Σ′ may depend on T. We may take σ ∈ (3/4,5/6). Dividing by the value at z = 0 and using (A) (a(θ(v)) → a(0) and det → det Σ since |z|/T → 0) we get
 ½T^{−1}z·(Σ^{−1}−Σ′^{−1})z−T^{−3}Λ₄(Σ^{−1}z)+O(T^{−5}|z|⁶) → 0 uniformly for |z| ≤ T^σ.
Fix a unit vector e and take z = T^σe and z = ½T^σe. With α_T = ½T^{2σ−1}e·(Σ^{−1}−Σ′^{−1})e and β_T = T^{4σ−3}Λ₄(Σ^{−1}e) this says α_T−β_T → 0 and α_T/4−β_T/16 → 0. Hence β_T → 0. But β_T ≥ cβ²T^{4σ−3} → ∞, a contradiction. ∎
*Example.* d = 3, ρ(t) = e^{−|t|}, R(x) = e^{−|x|²/2}: λ₂(θ) = ∫₀^∞e^{−t}(1+t)^{−3/2}exp(−|θ|²t²/(2(1+t)))dt, P₄ = (|θ|⁴/8)∫₀^∞e^{−t}t⁴(1+t)^{−7/2}dt > 0.

## 9. Proof of (F)

*Moments.* If (F1) and sup⟨e^{β₀|ξ(t,x)|}⟩ < ∞ hold, then for p ≥ 1 and |β| ≤ c_p, ‖exp(β∫_Sξ(r,ω_r)dr)‖_{L^p} ≤ C_p^n for all S ⊂ [0,n] and all ω: cut [0,n] into unit intervals, use Hölder's inequality for the classes modulo K ≥ r₀+2, independence in each class, and Jensen's inequality. Let 𝒢, 𝒢′ be the σ-fields generated by ξ on [0,n]× the two half-spaces in the definition of ℓ-separated paths, V = exp(β∫_Sξ(r,ω_r)dr), V′ = exp(β∫_{S′}ξ(r,ω′_r)dr). V is 𝒢-measurable and V′ is 𝒢′-measurable (Section 1).
(a) If the range is ℓ₀, then Cov(V,V′) = 0 for ℓ ≥ ℓ₀, and |Cov(V,V′)| ≤ 2C₂^{2n} ≤ 2C₂^{2n}ℓ₀^qℓ^{−q} for 1 ≤ ℓ < ℓ₀.
(b) *If α is the strong mixing coefficient of 𝒢, 𝒢′ and p > 2, then |Cov(V,V′)| ≤ 10α^{1−2/p}‖V‖_{L^p}‖V′‖_{L^p}.* Normalize the norms to 1, let K = α^{−1/p} and split V = V1_{|V|≤K}+V1_{|V|>K}, and V′ in the same way. The bounded parts contribute ≤ 4αK². In the other three terms use ⟨|V|1_{|V|>K}⟩ ≤ K^{1−p} and ‖V1_{|V|>K}‖_{L²}² ≤ K^{2−p}; they contribute ≤ 6K^{2−p}. Both are multiples of α^{1−2/p}. With α ≤ C₀^nℓ^{−q₀} and p so large that q := q₀(1−2/p) > 2 this is (F3).
(c) Let V^ℓ, V′^ℓ be defined with ξ^ℓ. They are independent, as the two half-spaces have distance ℓ. By |e^a−e^b| ≤ |a−b|(e^a+e^b), ‖V−V^ℓ‖_{L²} ≤ |β|·‖∫_S(ξ−ξ^ℓ)(r,ω_r)dr‖_{L⁴}(‖V‖_{L⁴}+‖V^ℓ‖_{L⁴}) ≤ C^nℓ^{−q}, and the same for V′. So |Cov(V,V′)| = |Cov(V,V′)−Cov(V^ℓ,V′^ℓ)| ≤ C^nℓ^{−q}. ∎

---

# Part A2: fields with infinite range in time that are not Gaussian

## 10. Proof of (M)

Sections 2–7 were written for class M too. It remains to prove Lemma 1 and the absolute convergence of the expansion. Here h = 1, h′ ∈ [1,2].

**10.1 A Hölder inequality.** *Let (𝒲_l)_{l∈ℤ} be independent σ-fields, f₁,…,f_m ≥ 0, f_a measurable with respect to ∨_{l∈c_a}𝒲_l, c_a finite, p_a ≥ 1 and Σ_{a: l∈c_a}1/p_a ≤ 1 for every l. Then ⟨Πf_a⟩ ≤ Π‖f_a‖_{L^{p_a}}* (Finner's inequality). *Proof.* Fix l and let 𝒢 = ∨_{l′≠l}𝒲_{l′}. By the conditional Hölder inequality E[Π_{a: l∈c_a}f_a|𝒢] ≤ Πf̃_a, f̃_a = E[f_a^{p_a}|𝒢]^{1/p_a}. By independence f̃_a is measurable with respect to ∨_{l′∈c_a∖{l}}𝒲_{l′}, and ‖f̃_a‖_{p_a} = ‖f_a‖_{p_a}. So l can be removed from all c_a. Repeat this for all l. ∎

**10.2 Moments.** Let 𝒲_l = 𝒲(Δ_l×ℝ^d) and p_i = Pe^{c₀i/2}, P so large that 2Σ_{i≥0}(2i+3)/p_i ≤ 1. A block l belongs to the cover of (k,i) for 2i+3 values of k, so 10.1 applies to all families of factors ζ_{k,i} of two paths. Let Y = e^{c₀i}|∫_{Δ_k}ξ_i(r,ω_r)dr|. By Jensen and (M2) ⟨e^{β₀Y/2}⟩ ≤ 2, so ‖Y‖_{L^p} ≤ Cp for p ≥ 1. As |β|e^{−c₀i}p_i ≤ P|β|,
**(10.1)** ‖ζ_{k,i}‖_{L^{p_i}} ≤ ‖βe^{−c₀i}Y‖_{L^{2p_i}}‖e^{|β|e^{−c₀i}Y}‖_{L^{2p_i}} ≤ C|β|e^{−c₀i}p_i ≤ δ_i := C₁|β|e^{−c₀i/2}.
So the average of Π(1+|ζ_{k,i}(ω)|)Π(1+|ζ_{k,i}(ω′)|) is ≤ Π_{k∈I}Π_i(1+δ_i)² < ∞. This proves the absolute convergence of the expansions in 2.1. (Σ_i|ξ_i(t,x)| < ∞ a.s., and moments of W_I of any fixed order are finite for small β.)

**10.3 (2.3) and the first bound in (2.4).** By 10.1 the average of a product of factors and each term of the covariance are at most the product of the δ_i. If covers are connected with union J, then Σ(2i+3) ≥ |J|. Let c₂ = c₀/16. Then δ_i ≤ C₂|β|e^{−c₀i/4}·e^{−2c₂(2i+3)}, and the sum over all these families is, up to a factor 2 for the covariances, ≤ e^{−2c₂|J|}[Π_{k∈J}Π_i(1+C₂|β|e^{−c₀i/4})²−1] ≤ e^{−2c₂|J|}(e^{C|β||J|}−1) ≤ C|β|e^{−c₂|J|}.

**10.4 The second bound in (2.4), with q̄ = q.** Let ℓ be the infimum of |ω_r−ω′_{r′}| over the times r, r′ of J at which the paths are defined. If ℓ < 1, then 1+D ≤ 2(1+M_J) and the first bound suffices. Let ℓ ≥ 1, and let ζ^ℓ_{k,i} be defined with ξ_i^ℓ. By (M3) and (M2), ⟨exp(½β₀e^{c₀i}|ξ_i^ℓ|)⟩ ≤ 2, and as in 10.2 ‖ζ^ℓ_{k,i}‖_{L^{p_i}} ≤ δ_i and, by |e^a−e^b| ≤ |a−b|e^{|a|+|b|}, ‖ζ_{k,i}−ζ^ℓ_{k,i}‖_{L^{p_i}} ≤ δ_iℓ^{−q} (with a larger C₁). For the path ω the factors ζ^ℓ_{k,i} with covers in J are measurable with respect to 𝒲(Q), Q = (∪_{l∈J}Δ_l)×∪_rB(ω_r,ℓ/2), and for ω′ with respect to 𝒲(Q′) with ω′ in place of ω (open balls). As Q∩Q′ = ∅, the covariance of the products of the ζ^ℓ is 0. Replacing the factors one by one and using 10.1 we get |Cov(Π_Aζ,Π_{A′}ζ′)| ≤ 2(|A|+|A′|)ℓ^{−q}Πδ_i. Since |A|+|A′| ≤ 2^{|A|+|A′|}, the sum over A, A′ is ≤ ε e^{−c₂|J|}ℓ^{−q}, as in 10.3. Finally 1+D ≤ 1+ℓ′+M_J for every value ℓ′ = |ω_r−ω′_{r′}|, so ℓ^{−q} ≤ 2^q(1+ℓ)^{−q} ≤ 2^q(1+D)^{−q}(1+M_J)^q. ∎

So Lemma 1 holds with every q̄ ∈ (2,q], and Sections 3–7 give (A)–(D) for class M. The law of (ξ_i) is invariant under translations, which is what the invariance statements in Lemma 1 need. **(M) is proved,** with the exponents of the statement for q̄ ∈ (2,q], q̄ ≠ d, and with the better exponents of Sections 6 and 7.

## 11. Proof of (X)

𝒲(Q) = the completed σ-field generated by Ŵ(Q₁), Q₁ ⊂ Q bounded, is a noise. Let g_i = g·1_{i≤|t|<i+1} and η_i(t,x) = ∫g_i(t−t′,x−x′)Ŵ(dt′,dx′). As p > d/2, g_i ∈ L²; (t,x) ↦ η_i(t,x) is continuous in L² and has a jointly measurable version.
*A moment bound.* If f ∈ L² and b‖f‖_∞ ≤ 1, then ⟨e^{±b∫fdŴ}⟩ ≤ e^{b²‖f‖₂²} (Gaussian: equality with b²/2; compensated Poisson: exp∫(e^{±bf}−1∓bf) and |e^s−1−s| ≤ s² for |s| ≤ 1). So ⟨e^{b|∫fdŴ|}⟩ ≤ 2e^{b²‖f‖₂²}, and by Jensen ⟨e^{b′|∫fdŴ|}⟩ ≤ 2 for b′ = b/3 if also b‖f‖₂ ≤ 1.
*Linear case.* ‖g_i‖₂+‖g_i‖_∞ ≤ Ce^{−ci}, so (M2) holds with c₀ = c. (M1) is clear. Let η_i^ℓ be defined with g_i1_{|x|<ℓ/2}. Then η_i−η_i^ℓ has the kernel f = g_i1_{|x|≥ℓ/2} with ‖f‖₂ ≤ Ce^{−ci}(∫_{|x|≥ℓ/2}(1+|x|)^{−2p}dx)^{1/2} ≤ Ce^{−ci}ℓ^{−(p−d/2)} and ‖f‖_∞ ≤ Ce^{−ci}ℓ^{−p}. So (M3) holds with q = p−d/2 > 2.
*Lipschitz case.* Let S_i = η₀+…+η_i, S_i^ℓ = η₀^ℓ+…+η_i^ℓ, ξ₀ = F(S₀), ξ_i = F(S_i)−F(S_{i−1}) for i ≥ 1, and ξ_i^ℓ in the same way with S^ℓ. Then Σξ_i = F(Ση_i) since S_i → Ση_i in L² (and a.s., by the exponential moments), and (M1) holds. |ξ₀| ≤ |F(0)|+L|S₀| and |ξ_i| ≤ L|η_i| give (M2) (small β₀). For (M3) let i ≥ 1. On the one hand |ξ_i−ξ_i^ℓ| ≤ L(|S_i−S_i^ℓ|+|S_{i−1}−S_{i−1}^ℓ|) =: ℓ^{−(p−d/2)}U₁, on the other hand |ξ_i−ξ_i^ℓ| ≤ L(|η_i|+|η_i^ℓ|) =: e^{−ci}U₂, where U₁, U₂ have exponential moments that are bounded uniformly in i, ℓ, (t,x). Choose κ ∈ (0,1) with q := κ(p−d/2) > 2. Then |ξ_i−ξ_i^ℓ| ≤ ℓ^{−q}e^{−(1−κ)ci}U₁^κU₂^{1−κ} and U₁^κU₂^{1−κ} ≤ U₁+U₂. So (M3) holds with c₀ = (1−κ)c. For i = 0 the first estimate suffices. The law of (ξ_i) is invariant under translations, since Ŵ is. ∎

## 12. Checks and remarks

- *Where the hypotheses enter.* (A) uses only (2.3), so it needs neither (F3) nor q > 2, and it holds in every dimension d ≥ 1. In (B)–(D) d ≥ 3 and q > 2 enter only through γ > 0. (F3) for general Borel sets S, S′ is needed because Πζ_k is a combination of exponentials over unions of blocks. In class F the loss from q to q̄ comes from the interpolation in Lemma 1; in G and M there is none.
- *Degenerate cases.* β = 0: all φ_J = C_J = 0 and Z = ⟨Z⟩. A random field that depends on t only satisfies (F1), (F2) in simple examples but violates (F3), and then the second moment of Z^T/⟨Z^T⟩ grows exponentially and (B) fails; so (F3) cannot be dropped. ξ need not be centred: a constant ξ ≡ c is in class F and gives λ = θ²/2+βc, a = 1.
- *Exponents.* The proof gives ‖Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩−Z^{τ,(θ)}_{x,s}Ẑ^{τ,(θ)}_{y,t}‖_{L²} ≤ CT^{−min{γ,1}/2} for τ ≈ T/3, θ = θ(v), and (7.1). For γ ≠ 1 the bound in (7.1) is C(T^{−1/2}+|v−m|)^{min{γ,1}} up to a constant, so its two terms have the same order at the diffusive distance |y−x−mT| ≈ √T.
- *Exact test of (2.2)* with rational arithmetic for toy variables with the covers of classes F and M; I = I′, I′ shorter, I′ broken: `code_blind_A/identity_test.py`, all identities hold.
- *Lattice analogue of (C)* (`code_blind_A/lattice_test.py`, output `lattice_test.txt`; Monte Carlo, evidence only). Walk on ℤ³ with steps 0, ±e_i, field g(t,x)+g(t+1,x) with independent signs g: the noise is correlated in time and not Gaussian, and λ(θ), a(θ) are explicit. β = 0.3, τ = T/3, T = 12, 24, 48; mean of |X−Y| over a window of end points (standard error of the last digits in brackets). For v = 0: 0.212(4), 0.167(6), 0.144(11). For v = (0.5,0,0) and θ = θ(v): 0.275(5), 0.214(9), 0.183(15). Both agree with the rate T^{−1/4} of Proposition 6 (d = 3, γ = 1/2). For v = (0.5,0,0) and θ = 0 instead of θ(v): 0.404(7), 0.446(15), 0.453(31), no decay. So the tilt in (C) is necessary.

## 13. Literature (searched after the proofs were written)

- *Noise that is independent or white in time.* The factorization formula for |y−x| ≤ R√(t−s) is due to Ya. Sinai (1995, i.i.d. noise on ℤ^{d+1}), Yu. Kifer (Probab. Theory Relat. Fields 108 (1997), 29–65, Theorem 6.1; discrete time, and continuous time with independence on disjoint time intervals) and V. Vargas (Ann. Inst. H. Poincaré Probab. Stat. 42 (2006), 521–534; also Brownian polymers). For |y−x| < (t−s)^σ, σ < 1, with a power rate: T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov (J. Stat. Phys. 190 (2023), 165; arXiv:2107.12738, Theorem 2.3; i.i.d.) and T. Hurth, K. Khanin, B. Navarro Lameda (arXiv:2605.09377, Theorem 2.4; white noise in time, space ℤ^d). Beyond the L² region: S. Junk (arXiv:2307.05097), S. Junk and H. Lacoin (arXiv:2611.02998), both for i.i.d. noise. In all these models the average of the weight does not depend on the path. So λ is there the logarithmic moment generating function of the free walk plus a constant, and (A) is the classical local limit theorem.
- *Remark 2 in arXiv:2107.12738* says that a similar formula should hold in the continuous case if the correlations of the field decay sufficiently fast.
- *Noise correlated in time.* C. Boldrighini, R. Minlos, A. Pellegrinotti (Markov Process. Related Fields 8 (2002), 81–105; only the abstract was read): discrete space and time, Markov dependence in time, d ≥ 3, small noise, almost sure central limit theorem. Y. Gu, L. Ryzhik, O. Zeitouni (Comm. Math. Phys. 363 (2018), 351–388), A. Dunlap, Y. Gu, L. Ryzhik, O. Zeitouni (Arch. Ration. Mech. Anal. 242 (2021), 827–873; arXiv:1808.07557), C. Mukherjee (arXiv:1706.09345): Gaussian fields smoothed in time; diffusion with an effective covariance matrix for the averaged path measure, fluctuations, stationary solutions. Theorem 1.1 of Dunlap, Gu, Ryzhik and Zeitouni is (B) for θ = 0 for such fields with compactly supported covariance, with E|·|² ≤ CT^{−d/2+1}. This is the rate T^{−γ/2} of Section 5 for q̄ > d. J. Chen (arXiv:2412.14712): free energies of polymers in fields correlated in time. S. Parekh (arXiv:2503.17888): d = 1, noise that tends to 0.
- I found no factorization formula for the point-to-point partition function in a field that is correlated in time. So (A) in this form, (C), (D) and (M) seem to be new. The tools are standard: cluster expansion in time, renewal argument, second moment method.
- *Inequality 10.1* is due to H. Finner (Ann. Probab. 20 (1992), 1893–1901); a proof is given above. Everything else that is used is proved here or is a textbook fact (Rouché, Banach's fixed point theorem, Fourier inversion, Jensen, Hölder, exponential formula for Poisson integrals).
