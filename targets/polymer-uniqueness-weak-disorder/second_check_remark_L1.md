Curated by Paata Ivanisvili

# Second reading of `remark_L1_failure.md` (N215): failure of the factorization formula in L¹ between the two thresholds

Second reader (hostile), 22 December 2026, 02:53–03:21 PT. File read: `remark_L1_failure.md`, md5 03fd53f126d9137d914575757110327c.

**Verdict: VALID. Every step of the proof is correct; no repair.** For β_{L²} < β < β_c the mean of Z^∞_{x,s}Z^{y,t}_{−∞} grows exponentially in t−s, so ⟨|δ^{y,t}_{x,s}|⟩ → ∞, uniformly for |y−x| ≤ a(t−s), a < √λ₁.

**Two additions are needed for the sheet.**
1. *Is the interval (β_{L²}, β_c) non-empty?* The remark leaves this open for the present model. In print the strict inequality is proved for polymers on ℤ^d; for the present model it is only asserted (Section 3.1). I give a proof for every φ ≥ 0 and every d ≥ 3 (Section 3.2; my own, **one check only**).
2. *Credit.* The mechanism, with the same identity for the mean of the product, is in Y. Shmalo's preprint (4 December 2026) for the Poisson environment, at special points.

## 1. The proof, step by step

| Step | Verdict | What I checked |
|---|---|---|
| Setting: (1), martingales | VALID | For fixed paths the exponents are Gaussian with variance β²R(0)\|I\| and covariance β²∫_I R(X_r−X′_r)dr; (1) follows |
| The β with uniform integrability form an interval | VALID | With W_ϑ = cos ϑ·W+sin ϑ·W̃ one has E[Z_{β′}(W_ϑ)\|W] = Z_{β′cos ϑ}(W). So ⟨G(Z_β)⟩ ≤ ⟨G(Z_{β′})⟩ for convex G, β < β′; de la Vallée-Poussin |
| β_{L²} ≤ β_c; monotonicity | VALID | By (1), ⟨(Z^T)²⟩ = E₀exp(β²∫₀^T R(X_r)dr) with generator Δ, increasing in β and T. sup spec(Δ+γR) is non-decreasing in γ |
| Step 1: conditional independence | VALID | Z^∞ uses the noise in (0,∞), Z^{y,t}_{−∞} the noise in (−∞,t). Given the noise in (0,t) they depend on independent noises. Non-negative variables: E[UV\|𝒢] = E[U\|𝒢]E[V\|𝒢] |
| Step 1: E[Z^∞\|𝒢] = Z^t, E[Z_{−∞}\|𝒢] = Z^{y,t}_0 | VALID | Uniform integrability at β < β_c. The backward martingale has the law of the forward one (time reversal of white noise) |
| (3) | VALID | (1) for the laws of X (from 0) and Y (backwards from y); both are probability laws on paths over [0,t] |
| Step 2: formula (4) | VALID | \|e\|²+\|e′\|² = ½\|e−e′\|²+½\|e+e′\|² and (4πt·πt)^{−d/2} = (2πt)^{−d} give p_t(e)p_t(e′) = p_{2t}(e−e′)p_{t/2}((e+e′)/2). With e = x′, e′ = y−w: e−e′ = b−a and (e+e′)/2 = y+(a+b)/2. The factor p_{2t}(b−a) cancels the one in Feynman–Kac; the Jacobian of (w,x′) ↦ (a,b) is 1. Numerical test in d = 1 (two independent discretizations, four parameter sets): relative difference at most 5·10^{−4} |
| Step 3: ‖T‖ ≤ 1/γ if λ₁ ≤ 0 | VALID | f = G√Ru: ∫\|∇f\|² = ⟨u,Tu⟩, √Rf = Tu; C_c^∞ is dense in the homogeneous Sobolev space (d ≥ 3), and ∫R\|f\|² is continuous there. So γ‖Tu‖² ≤ ‖u‖‖Tu‖ |
| Step 3: the series | VALID | The Green function of X (generator Δ) is the kernel of (−Δ)^{−1}. (GR)^k1 = G√RT^{k−1}√R. √Rg ∉ L² if d ≥ 4; T^{k₀}√Rg ∈ L² for large k₀, because every application of G lowers 1/p by 2/d. All kernels are ≥ 0, so Tonelli allows the move. Terms with k ≤ k₀ are at most (sup GR1)^k. Ratio γ′‖T‖ ≤ γ′/γ < 1 |
| Step 3: contradiction | VALID | sup_T⟨(Z^T)²⟩ < ∞ at √γ′ > β_{L²} contradicts the definition. (So in fact β²_{L²} = 1/‖T‖) |
| Step 3: eigenvalue, ψ > 0 | VALID | R(1−Δ)^{−1} is compact; the essential spectrum is (−∞,0]; q_t ≥ p_{2t} > 0 |
| Step 4 | VALID | e^{tH} ≥ e^{λ₁t}⟨·,ψ⟩ψ as operators; \|y+(a+b)/2\| ≤ \|y\|+1 for \|a\|,\|b\| ≤ 1; p_{t/2}(z) = (πt)^{−d/2}e^{−\|z\|²/t} |
| Error ≥ mean of the product − 1 | VALID | ⟨𝒵^{y,t}_{x,s}⟩ = 1. If the mean of the product is infinite, the error is infinite |
| Uniformity | VALID | c = π^{−d/2}⟨f,ψ⟩² and λ₁ depend on β, φ, d only. For \|y−x\| ≤ aT the exponent is ≥ (λ₁−a²)T−2a−1/T |

**Weakest points.** (i) The limits exist and have mean 1 only because β < β_c; this is used in Step 1 and nowhere else. (ii) (4) mixes the free motion of the centre with the pinned motion of the difference; the test function f keeps both under control at a polynomial cost. (iii) √λ₁ is natural: both paths have to travel from x to y together, at the cost |y−x|²/(t−s).

*What the bound means.* The restriction to |a|, |b| ≤ 1 in (4) keeps the pairs of paths that both start near x and both end near y. So the mean of the product is at least a localized second moment of the point-to-point function, and this grows exponentially as soon as β > β_{L²}. On ℤ^d this is a direct inequality (Section 2).

## 2. Consequence for N215

- **Is the formula of the source false in L¹ in a part of weak disorder? Yes:** for every β with β_{L²} < β < β_c, at all displacements |y−x| ≤ a(t−s), in particular for |y−x| ≤ (t−s)^σ and for y = x. That such β exist is known on ℤ^d; for the present model it is Proposition S below (one check only). In probability it stays true (sheet; `constructor_A3.md`, (W2)), and in L¹ with factors on time windows of length √(t−s).
- **No contradiction to the source.** Theorem 2.3 of the source assumes α_dλ < 1. This is exactly the L² region of the lattice model: the number of meetings of two walks is geometric with parameter π = α_d/(1+α_d), and (1+λ)π < 1 ⇔ λα_d < 1. The Question on the sheet is asked for small β, where the answer is yes. So the status of N215 does not change.
- **The same holds in the setting of the source (ℤ^d, i.i.d. noise)** (my addition; one check only). Let α_dλ > 1 and let the partition functions be uniformly integrable. As in Step 1, ⟨Z^∞_{x,s}Z^{y,t}_{−∞}⟩ is the mean of the product of the two functions on [s,t], and each of them is at least Z^{y,t}_{x,s}. So it is at least a_n(z) = ⟨(Z^{y,t}_{x,s})²⟩, z = y−x, n = t−s. By renewal theory Σ_za_n(z) ≥ cρ^n with ρ > 1. Gluing two pieces at time n and a_n(−z) = a_n(z) give a_{2n}(0) ≥ cΣ_za_n(z)² ≥ c′n^{−d}ρ^{2n}; |z|₁ further steps to z cost at most (2d)^{−2|z|₁}. So ⟨|δ^{y,t}_{x,s}|⟩ → ∞ uniformly for |y−x|₁ ≤ ε(t−s) (y−x of the right parity), for some ε > 0. **Hence the hypothesis α_dλ < 1 of Theorem 2.3 cannot be replaced by weak disorder**; only α_dλ = 1 stays undecided. On ℤ^d the interval is non-empty for every d ≥ 3 (Section 3.1).
- *At β = β_{L²}* (not treated in the remark). Heuristically the mean of the product tends to 1 for d ≥ 4 and to a number > 1 for d = 3, because the kernel q_t decays like t^{−1/2} at the threshold in d = 3. Not checked.

## 3. The strict inequality β_{L²} < β_c

### 3.1. What is in print

- *Polymers on ℤ^d, d ≥ 3, i.i.d. environment:* proved. Birkner–Sun (Ann. IHP 46 (2010), Section 1.4) for d ≥ 4; Berger–Toninelli (EJP 15 (2010)) and Birkner–Sun (Ann. IHP 47 (2011)) for d = 3; stated for all d ≥ 3 as Theorem B of Junk–Lacoin, arXiv:2402.02562 (see also Lygkonis–Zygouras, arXiv:2005.12706, Section 1). The remark cites only Junk–Lacoin, arXiv:2612.34815, Proposition 1.1; that is correct, but the original sources should be named.
- *The present model:* Cosco–Nakajima–Nakashima (2022), Section 1.2: "it is widely believed that β_{L²} < β_c, this strict inequality being proved for the discrete polymer". Bazaes–Lammers–Mukherjee (Probab. Theory Related Fields 190 (2024)), footnote 1: γ_c "is different and strictly larger than the L²-threshold", without proof or reference. T.-C. Wang, arXiv:2402.06874, Section 2, states it with reference to that paper, to Junk (Comm. Math. Phys. 389 (2022)) and to Birkner–Sun (2010); the last two treat the lattice. I found no proof for this model.

### 3.2. Proof for the present model (own; one check only)

**Proposition S.** Let d ≥ 3 and φ as in the remark (bounded, φ ≥ 0, compact support, not a.e. zero). Then β_{L²} < β_c.

The way is known for ℤ^d (comparison with a disordered renewal pinning model; mentioned by Birkner and Sun and in Comets' lecture notes). *Notation:* γ = β², γ₂ = β²_{L²}, D = Brownian motion with covariance 2I, 𝐄_x its expectation, θ ∈ (0,1). It is enough to find γ > γ₂ and θ > 0 with sup_T⟨(Z^T_{0,0})^{1+θ}⟩ < ∞ at β = √γ.

**(A) Comparison.** Choose ρ₁ > 0 with r₀ := min{R(z): |z| ≤ 2ρ₁} > 0. Put B′ = B(0,ρ₁/2), ν = uniform law on B′, κ = γ₂r₀, and c₀ = |B′|·inf_{B′×B′}p^{Dir}, where p^{Dir} is the kernel at time 1 of D killed outside B(0,ρ₁). Let 𝒦_γ(x,dy) = 𝐄_x[e^{γ∫₀¹R(D_r)dr}; D₁ ∈ dy] and 𝓡(x,dy) = c₀1_{B′}(x)ν(dy). Mark the step [i,i+1] with the conditional probability (inf_{B′×B′}p^{Dir}/p^{Dir}(D_i,D_{i+1}))·exp(−γ∫_i^{i+1}R(D_r)dr) ≤ 1, given D, if D_i, D_{i+1} ∈ B′ and D stays in B(0,ρ₁) on the step, and never otherwise; the marks are independent given D. Then the marked part of the weighted step has the kernel 𝓡, and after a marked step D starts afresh with law ν. Let δ_i = 1 if step i is marked.

By the Cameron–Martin formula ⟨(Z^T)^{1+θ}⟩ = E^Y⟨(∫M_Y(dX)exp(β∫ξ(r,X_r)dr−½γR(0)T))^θ⟩ with M_Y(dX) = P(dX)e^{γ∫R(X_r−Y_r)dr}. For given Y mark the steps of D = X−Y. If step i is marked for X and for X′, then |X_r−X′_r| ≤ 2ρ₁ on it. As R ≥ 0, the covariance γ∫₀^T R(X_r−X′_r)dr of the Gaussian exponents is at least κΣ_iδ_i(X)δ_i(X′), the covariance of √κΣ_iδ_iω_i with i.i.d. standard Gaussian ω_i. By Kahane's inequality for the concave function z^θ the expectation does not decrease if the first field is replaced by the second. Now the noise ω does not depend on Y, and Jensen's inequality moves E^Y inside the power:

 (S1) ⟨(Z^T_{0,0})^{1+θ}⟩ ≤ E_ω[(𝐄₀[e^{γ∫₀^T R(D_r)dr}∏_{i<T}ζ_i^{δ_i}])^θ], ζ_i = e^{√κω_i−κ/2}, T ∈ ℕ.

With 𝒦₀ = 𝒦_γ−𝓡 ≥ 0 the inner expectation is (𝒦₀^T1)(0)+Σ_{0≤i₁<…<i_m<T}a(i₁)ζ_{i₁}·∏_{j≥2}K_γ(i_j−i_{j−1})ζ_{i_j}·b(T−1−i_m), where K_γ(n) = c₀ν𝒦₀^{n−1}1_{B′}, a(n) = c₀(𝒦₀^n1_{B′})(0), b(n) = ν𝒦₀^n1. This is a renewal pinning model with Gaussian disorder. (Toy test of (S1) with walks on cycles, 4·10⁵ samples, four parameter sets: holds, the difference is at least 9 standard errors.)

**(B) Bounds.** *There are ε₀ > 0 and C such that for γ₂ ≤ γ ≤ γ₂+ε₀: K_γ(n) ≤ Cn^{−d/2}, a(n) ≤ C(n+1)^{−d/2}, b(n) ≤ C, (𝒦₀^n1)(0) ≤ C; and Σ_nK_γ(n) → Σ_nK_{γ₂}(n) ≤ 1 as γ ↓ γ₂.*

Let γ < γ₂ and Φ(x) = 𝐄_xe^{γ∫₀^∞R(D_r)dr}, a bounded solution of (Δ+γR)Φ = 0 with Φ ≥ 1. By the strong Markov property its supremum is its supremum over supp R. So Harnack's inequality gives Φ(x) ≤ C_H∫Φdν for all x, with C_H independent of γ < γ₂. Let G₀ = Σ_{n≥0}𝒦₀^n. Decomposition at the first marked step: Φ(x) ≥ c₀(G₀1_{B′})(x)·∫Φdν. So c₀G₀1_{B′} ≤ C_H; by monotone convergence also for γ = γ₂. The renewal sequence u(n) = c₀ν𝒦_γ^{n−1}1_{B′} (u(0) = 1) of K_γ is summable for γ < γ₂, because Φ is finite, so ΣK_γ < 1 there, and ΣK_{γ₂} ≤ 1.

Write 𝒦₀ = P₀+𝒱 with P = e^Δ, P₀ = P−𝓡, 𝒱 = 𝒦_γ−P ≥ 0; all kernels are symmetric. P₀ ≥ c₂P, because a bridge of D of length 1 leaves B(0,ρ₁) with probability at least c₂ > 0. If supp R ⊂ B(0,ρ), then 𝒱1(y) ≤ C(1+|y|)^de^{−(|y|−ρ)₊²/4} ≤ C′P²1_{B′}(y) ≤ C″𝒦₀²1_{B′}(y) (P² has the Gaussian factor e^{−|z|²/8}). Hence f := 1+G₀𝒱1 ≤ B at γ₂, with a number B. Let 𝒬 = Σ_{g≥0}P₀^g𝒱. Then f = Σ_{k≥0}𝒬^k1 and 𝒬f = f−1 ≤ (1−1/B)f, so 𝒬^k1 ≤ B(1−1/B)^k at γ₂. As 𝒱_γ ≤ (1+η)𝒱_{γ₂} with η → 0 for γ ↓ γ₂, there are ϱ < 1 and ε₀ with

 (S2) 𝒬^k1 ≤ Bϱ^k for all k and all γ ≤ γ₂+ε₀.

This bounds G₀𝒱1, b(n) and 𝒦₀^n1 ≤ 1+G₀𝒱1. For the decay expand 𝒦₀^N = ΣP₀^{g₀}𝒱P₀^{g₁}⋯𝒱P₀^{g_k}. If k ≤ N/2, some g_i is at least N/(2k+2), and P₀^{g_i} ≤ P^{g_i} ≤ C((k+1)/N)^{d/2}; by symmetry the two remaining parts sum to at most CB²ϱ^k. If k > N/2 use (S2) only. The sum over k is at most CN^{−d/2}. The convergence of ΣK_γ follows by dominated convergence.

**(C) Reduction.** Let A_N = E_ω[(Σ_{0=t₀<…<t_m=N}∏_jK_γ(t_j−t_{j−1})ζ_{t_j})^θ]. As (Σx_i)^θ ≤ Σx_i^θ and Eζ^θ ≤ 1, (S1) and (B) give ⟨(Z^T)^{1+θ}⟩ ≤ C(1+Σ_na(n)^θ·(1+Σ_NA_N)), and Σa(n)^θ < ∞ for θ > 2/d. *So it is enough to have Σ_NA_N < ∞ for some γ > γ₂ and θ > 2/d.*

**(D) d ≥ 4.** Fix θ ∈ (4/5,1) if d = 4 and θ ∈ (2/(d−2),1) if d ≥ 5; C_θ = θ/(2−2θ). Let ΣK_γ ≤ 1+ε. Shifting ω₁,…,ω_N by −λ and Hölder's inequality give

 (S3) A_N ≤ e^{C_θλ²N}(Σ_me^{−√κλm}K_γ^{*m}(N))^θ,

and the same for A_N^{(L)}, the sum over configurations with all gaps ≤ L.

*N ≥ L³.* Here m ≥ N/L. Take λ = θ√κ/(4C_θL) and ε ≤ √κλ/2. Then A_N^{(L)} ≤ CL^θe^{−c₁N/L²} with c₁ = θ²κ/(16C_θ), so Σ_{N≥L³}A_N^{(L)} ≤ CL^{θ+2}e^{−c₁L}.

*N < L³.* Take λ = N^{−1/2} and ε ≤ ½√κL^{−3/2}. Then A_N ≤ C U(N)^θ with U(N) = Σ_me^{−s_*m}K̄^{*m}(N), s_* = ½√κN^{−1/2}, K̄ = K_γ/ΣK_γ. *Claim: U(N) ≤ CN^{1−d/2}.* Split according to the largest gap g, for n ≥ N/3^J; U ≤ 1 and Σ_jU(j) ≤ CN^{1/2}; G = N^{5/8}.
 (i) g > n/3: at most (ΣU)²·sup_{g>n/3}K̄(g) ≤ C_JN·N^{−d/2}.
 (ii) G < g ≤ n/3: one of the two other parts is at least n/3, so at most 2ΣU·Σ_{g>G}K̄(g)·sup_{n′≥n/3}U(n′) ≤ CN^{1/2}G^{1−d/2}sup_{n′≥n/3}U(n′) ≤ CN^{−1/8}sup_{n′≥n/3}U(n′).
 (iii) all gaps ≤ G: terms with m ≥ N^{17/32} carry the factor e^{−s_*m} ≤ e^{−cN^{1/32}}; for m < N^{17/32} Chernoff's bound with the exponent u = (log N)/(32G) gives at most exp(−un+CuN^{17/32+1/32}log N) ≤ e^{−un/2}. Both are smaller than any power of N.
 After J iterations of (i)–(iii), J/8 ≥ d/2−1, the claim follows.

So S_L := 1+Σ_NA_N^{(L)} ≤ CL^{3(1−θ)} for d = 4 and ≤ C for d ≥ 5. Cutting at the gaps > L: 1+ΣA_N ≤ Σ_{r≥0}S_L^{r+1}(Σ_{n>L}K_γ(n)^θ)^r, and S_LΣ_{n>L}K_γ(n)^θ ≤ CL^{4−5θ} (d = 4), CL^{1−dθ/2} (d ≥ 5). Both exponents are negative. Choose L so large that this is ≤ ½, then ε, then γ > γ₂ by (B). ∎ (d ≥ 4)

**(E) d = 3.** The renewal has the marginal exponent 1/2, and I use a published theorem. By (S2) and dominated convergence K_γ(n) = (C_γ+o(1))n^{−3/2} with C_γ > 0, uniformly for γ₂ ≤ γ ≤ γ₂+ε₀ and with C_γ continuous: only terms with exactly one gap of order n contribute, and n^{3/2}P₀^n(x,y) → (4π)^{−3/2}h(x)h(y), where h(x) > 0 is the probability that D (without weights), started at x, never has a marked step; this holds because D is transient. So K_γ ≤ e^{h_γ}K_{γ₂} with h_γ → 0. Hence A_N is at most the fractional moment of the pinning model of Giacomin, Lacoin and Toninelli (Comm. Pure Appl. Math. 63 (2010), 233–265; arXiv:0811.0723) with K = K_{γ₂}/ΣK_{γ₂}, disorder strength √κ and h ≤ h_γ. Their Theorem 3.5 (disorder is relevant for the exponent 1/2, at every strength) is proved by such a bound: for θ ∈ (2/3,1) and small h their inequality (5.20) bounds A_{kM} by the partition function of a homogeneous pinning model with K̂(n) ∝ n^{−3θ/2} and a negative parameter. This is at most CM^{−3θ/2}, which is summable; for the other N use A_{N′} ≥ A_NE[ζ^θ]K(N′−N)^θ with k | N′. So Σ_NA_N < ∞ for some γ > γ₂. ∎

*For a third reader:* the points to check are (S1) (Kahane's inequality with marks that depend on Y; R ≥ 0 is essential), Harnack's constant in (B), and the summability in (E), which the source does not state as a theorem.

## 4. Is the failure in L¹ known?

- **Poisson environment, special points:** Y. Shmalo, preprint of 4 December 2026 (DOI 10.5281/zenodo.24847035; unrefereed; automated assistance disclosed by the author), Theorem 1.5: for d ≥ 3 and large λ = e^β−1 with intensity λ^{−υ} the model is in weak disorder and ⟨W_t·(backward W_t)⟩ ≥ e^{ct}; the same conditional expectations as in Step 1; lower bound by confining both paths. It does not treat all β between the thresholds, and not the Gaussian noise.
- **ℤ^d:** Junk–Lacoin, arXiv:2611.02998, Remark 2, on factors that overlap: "Without this restriction we have no guarantee that the product … remains bounded in L^p". So they do not state the failure.
- **Conjecture.** Comets and Cosco (arXiv:1805.10899, Conjecture 4.3.2) recall as a long-standing conjecture that the local limit theorem, with two infinite factors and an error that tends to 0 in L¹ (their Theorem 4.3.1), holds in the whole weak disorder region. In this L¹ form the analogue is false for the Gaussian noise and on ℤ^d for all β strictly between the thresholds. In probability it is true.
- *Searches* (22 December, 02:58–03:21 PT; arXiv: 19 queries by subject and by author — Junk, Lacoin, Comets–Yoshida, Cosco, Nakajima, Lygkonis, Zygouras, Vargas; web). I searched the texts of arXiv:2612.34815, 2611.02998, 2402.02562, 2307.05097, 2502.04113, 2410.06801, 2005.12689, 2005.12706, 2211.08996 and 2608.29501 for a statement on overlapping or infinite factors: nothing else. Junk (arXiv:2307.05097, Corollary 1.6) and Junk–Lacoin use factors on separate windows; Cosco–Nakajima–Nakashima and Lygkonis–Zygouras (arXiv:2005.12706) stay in the L² region. **New as far as I can tell:** the failure for every β between the thresholds, for the Gaussian noise and on ℤ^d; Proposition S for the present model.

## 5. Text for the sheet

`/tmp/coord/N215_L1_addition.tex` (six changes with exact old and new text, statement with a complete proof, credits, bibliography entries; tested in a copy of the sheet: 9 pages, 0 overfull, 0 undefined; the script `/tmp/coord/N215_L1/apply_test.py OUTPUT` applies all changes). The sheet itself was not changed. The addition does not use Proposition S; a variant sentence for the time after a further check of Section 3.2 is included as a comment. It contains the remark on ℤ^d of Section 2, which its recorder should read.

Changes that the remark itself needs (wording only): name the original sources for ℤ^d (Section 3.1); credit Shmalo for the mechanism; "we do not claim that the interval is non-empty for this model" may be replaced by a reference to Proposition S after a further check.
