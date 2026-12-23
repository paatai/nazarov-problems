Curated by Paata Ivanisvili

# Constructor A — the factorization formula for Brownian polymers in random fields that are correlated in time (problem N215)

Started 02:05 PT, 22 December 2026; complete version 02:43 PT, read twice as a hostile referee. (Notation: δ^{y,t}_{x,s} is the error term; τ, τ₀, τ₁ are radii in θ-space.)

**Status: PROVED** (pending hostile audit and blind reconstruction). For d ≥ 3 and small |β| the factorization formula

  Z^{y,t}_{x,s} = ⟨Z^{y,t}_{x,s}⟩ (Z^∞_{x,s} Z^{y,t}_{−∞} + δ^{y,t}_{x,s}), ⟨|δ^{y,t}_{x,s}|⟩ ≤ C (t−s)^{−ϑ(σ)} for |y−x−m(t−s)| ≤ (t−s)^σ, every σ < 1,

is proved for stationary fields ξ(t,x) on ℝ×ℝ^d of two classes: (F) general fields with a finite range of dependence in time, an exponential moment of ξ(0,0) and decorrelation in space faster than |x|^{−2}; (G) Gaussian fields whose covariance decays exponentially in time and faster than |x|^{−2} in space. The heat kernel of the white-noise case is replaced by the annealed kernel ⟨Z^{y,t}_{x,s}⟩, for which a local limit theorem with a renormalized diffusion matrix is proved. The vector m is the drift of the annealed path measure; m = 0 if the law of ξ is invariant under x → −x or under t → −t. Not claimed: larger β; non-Gaussian fields that are only mixing in time; optimal exponents.

## 1. Claims

### 1.1 Setting

d ≥ 3, p_r(z) = (2πr)^{−d/2}e^{−|z|²/(2r)}, and E^{y,t}_{x,s} is the expectation for the Brownian bridge B with B_s = x, B_t = y. ξ = (ξ(t,x))_{(t,x)∈ℝ×ℝ^d} is a real random field on a probability space with expectation ⟨·⟩, jointly measurable in (t,x) and the random parameter, and its law is invariant under all translations of ℝ×ℝ^d. For β ∈ ℝ and s < t

 (1.1) Z^{y,t}_{x,s} = p_{t−s}(y−x) E^{y,t}_{x,s} exp(β∫_s^t ξ(r,B_r)dr).

Two continuous paths ω, ω′ (on subsets of a time interval) are called *ℓ-separated* if there are a unit vector e and c ∈ ℝ with e·ω_r ≤ c and e·ω′_r ≥ c+ℓ for all r.

**Class F (finite range in time).**
- (F1) There is r₀ < ∞ such that for every a ∈ ℝ the σ-fields σ(ξ(t,·): t ≤ a) and σ(ξ(t,·): t ≥ a+r₀) are independent.
- (F2) ⟨e^{β₀|ξ(0,0)|}⟩ < ∞ for some β₀ > 0.
- (F3) There are q > 2, C₀ < ∞, β₂ > 0 such that for all n ∈ ℕ, ℓ ≥ 1, |β| ≤ β₂, all Borel sets S, S′ ⊂ [0,n] and all ℓ-separated continuous paths ω, ω′ on [0,n]
  |Cov(e^{β∫_Sξ(r,ω_r)dr}, e^{β∫_{S′}ξ(r,ω′_r)dr})| ≤ C₀^n ℓ^{−q}.

(F3) follows from (F1), (F2) and any of the following (Lemma 1): (a) finite range of dependence in space; (b) strong mixing in space with the rate C₀^nℓ^{−q₀}, q₀ > 2; (c) approximation in L⁴ by fields of range ℓ in space with an error O(ℓ^{−q}), q > 2.

**Class G (Gaussian).** ξ is a centred Gaussian field and C(t,x) := ⟨ξ(0,0)ξ(t,x)⟩ satisfies |C(t,x)| ≤ C₀e^{−c₀|t|}(1+|x|)^{−q} with some q > 2, c₀ > 0, C₀ < ∞.

(A constant mean of ξ changes Z^{y,t}_{x,s} by a deterministic factor and none of the normalized quantities below.)

**Point-to-line functions.** For θ ∈ ℝ^d, T > 0 put

 (1.2) Z^{T,(θ)}_{x,s} = ∫e^{θ·(y−x)}Z^{y,s+T}_{x,s}dy / ⟨∫e^{θ·(y−x)}Z^{y,s+T}_{x,s}dy⟩, Ẑ^{T,(θ)}_{y,t} = ∫e^{θ·(y−x)}Z^{y,t}_{x,t−T}dx / ⟨∫e^{θ·(y−x)}Z^{y,t}_{x,t−T}dx⟩.

They are non-negative and have mean 1. For θ = 0 the superscript is dropped.

### 1.2 Theorem

Let ξ belong to class F or to class G. Fix q̄ ∈ (2,q) with q̄ ≠ d and put γ = (min{q̄,d}−2)/2 > 0. There are β₁ > 0, τ₁ > 0, c₁ > 0, c > 0, C < ∞, depending only on d, q̄ and the law of ξ, such that for |β| ≤ β₁ the following holds.

**(A) Annealed kernel.** There are real-analytic functions λ and a > 0 on {θ ∈ ℝ^d: |θ| < τ₁} with

 (1.3) ⟨∫e^{θ·y}Z^{y,T}_{0,0}dy⟩ = a(θ)e^{Tλ(θ)}(1+O(e^{−cT})) (T ≥ 1).

As β → 0, λ(θ)−|θ|²/2 → 0 and a(θ) → 1 together with all derivatives, uniformly. Put m = ∇λ(0), Σ = ∇²λ(0) (positive definite). For |v−m| ≤ c₁ the equation ∇λ(θ) = v has exactly one solution θ = θ(v) with |θ| < τ₁; let I(v) = θ(v)·v−λ(θ(v)). Then for T ≥ 1 and |z−mT| ≤ c₁T, with v = z/T,

 (1.4) ⟨Z^{z,T}_{0,0}⟩ = a(θ(v)) (2πT)^{−d/2} (det∇²λ(θ(v)))^{−1/2} e^{−TI(v)} (1+O(T^{−1/2})).

In particular, uniformly for |z−mT| ≤ c₁T,

 (1.5) ⟨Z^{z,T}_{0,0}⟩ = a(0)e^{Tλ(0)} (2πT)^{−d/2}(detΣ)^{−1/2} exp(−(z−mT)·Σ^{−1}(z−mT)/(2T)+O(|z−mT|³/T²)) (1+O(T^{−1/2}+|z−mT|/T)).

If the law of ξ is invariant under (t,x) → (t,−x) or under (t,x) → (−t,x), then λ is even, m = 0, and |z|³/T² can be replaced by |z|⁴/T³.

**(B) Limits.** For |θ| ≤ τ₁ the limits Z^{∞,(θ)}_{x,s} = lim_{T→∞}Z^{T,(θ)}_{x,s} and Z^{y,t,(θ)}_{−∞} = lim_{T→∞}Ẑ^{T,(θ)}_{y,t} exist in L², have mean 1 and bounded second moments, and the L² distance to the limit is at most CT^{−γ/2} for T ≥ 1.

**(C) Tilted factorization.** For T = t−s ≥ 1, v = (y−x)/T, |v−m| ≤ c₁,

 (1.6) ⟨|Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩ − Z^{∞,(θ(v))}_{x,s}Z^{y,t,(θ(v))}_{−∞}|⟩ ≤ C T^{−ϑ₀}, ϑ₀ = min{γ/(2+2γ), 1/4}.

**(D) The formula of the question.** Define δ^{y,t}_{x,s} by Z^{y,t}_{x,s} = ⟨Z^{y,t}_{x,s}⟩(Z^∞_{x,s}Z^{y,t}_{−∞}+δ^{y,t}_{x,s}). For T = t−s ≥ 1 and |y−x−mT| ≤ c₁T

 (1.7) ⟨|δ^{y,t}_{x,s}|⟩ ≤ C(T^{−ϑ₀}+|(y−x)/T−m|^{ϑ₁}), ϑ₁ = γ/(1+γ).

Hence for every σ < 1 there is C_σ with ⟨|δ^{y,t}_{x,s}|⟩ ≤ C_σ(t−s)^{−ϑ(σ)}, ϑ(σ) = min{ϑ₀,(1−σ)ϑ₁} > 0, for all t−s ≥ 1 and |y−x−m(t−s)| ≤ (t−s)^σ; and ⟨|δ^{y,t}_{x,s}|⟩ → 0 uniformly in the range |y−x−m(t−s)| = o(t−s).

For decay faster than |x|^{−d} one can take min{q̄,d} = d, so γ = (d−2)/2, ϑ₁ = (d−2)/d and, for d = 3, ϑ₀ = 1/6.

### 1.3 Comments

1. *The annealed kernel has to replace the heat kernel*, and in the range σ > 3/4 it is in general not close to any Gaussian kernel (Section 7.1).
2. *If m ≠ 0* (only possible without the two symmetries) the region |y−x| ≤ (t−s)^σ of the source has the velocity 0 ≠ m; there (C) applies and the formula holds with the limits tilted by θ(v).
3. *The condition q > 2* is the natural one. For Gaussian noise that is white in time with a spatial covariance ≍ |x|^{−q} Lacoin (Ann. Probab. 39 (2011), Theorem 1.2) proved: for d ≥ 3 weak disorder holds for small β if q > 2, and strong disorder holds for all β ≠ 0 if q < 2.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem (A)–(D), classes F and G | [proved], Sections 3–6 |
| Lemma 1 (sufficient conditions for (F3)) | [proved] |
| Section 7.1 (the annealed kernel is not Gaussian for \|z\| ≫ T^{3/4}, example) | [proved] |
| identity (3.5) | [proved]; also tested exactly for N ≤ 7, `code_A/` |
| fields that are only mixing in time, non-Gaussian | [open here] |

## 3. Blocks and expansions

### 3.1 Conventions

*Scaling.* The field ξ′(t,x) = ξ(r₀t,√r₀x) with β′ = r₀β has the partition functions r₀^{d/2}Z^{√r₀y,r₀t}_{√r₀x,r₀s}. So in class F we may and do assume **r₀ = 1**.

*Blocks.* Let h ∈ [1,2]. The block k ∈ ℤ is Δ_k = ((k−1)h,kh]. For T ≥ 1 we shall use N = ⌊T⌋ and h = T/N ∈ [1,2), so T = Nh. **All estimates are uniform in h ∈ [1,2].** By translation invariance we take (x,s) = (0,0) or any other convenient point. [a,b] denotes an interval of integers (blocks). For a path ω

 (3.1) E_k = E_k(ω) = exp(β∫_{Δ_k}ξ(r,ω_r)dr), φ_k = φ_k(ω) = ⟨E_k(ω)⟩, η_k = E_k/φ_k−1.

*Constants.* C, c > 0 depend only on d, q̄ and the law of ξ (later also on the number τ, which is fixed in Section 4). ε denotes numbers ε = ε(β) ≥ 0 that depend on the same data and on β and tend to 0 as β → 0. C, c, ε may change from line to line. |β| is always assumed to be small enough, depending on these data only.

In class G we assume c₀ ≤ 1; in class F we put c₀ = 1. Let

 (3.2) c₂ = c₀/32, τ₀ = √c₂/2.

So for |Re θ| ≤ τ₀ and a Brownian motion ω: E|e^{θ·(ω_{nh}−ω_0)}| = e^{|Re θ|²nh/2} ≤ e^{c₂n/4}.

*Densities.* If F₁(ω),…,F_r(ω) are bounded functionals of the pieces of ω on consecutive intervals J₁,…,J_r of blocks, invariant under ω → ω+const, then for every z

 (3.3) p_{Nh}(z)E^{z,Nh}_{0,0}[F₁⋯F_r] = (f₁∗⋯∗f_r)(z), f_i(z) = p_{n_ih}(z)E^{z,n_ih}_{0,0}[F_i], n_i = |J_i|,

because the bridge is Markov at the block ends. If |F_i| ≤ b_i, then |f_i(z)| ≤ b_ip_{n_ih}(z).

**Lemma 1.** Assume (F1) with r₀ = 1 and (F2). (F3) holds, with the exponent q given below, in each of these cases.
(a) There is ρ₀ such that ξ|_{ℝ×U} and ξ|_{ℝ×U′} are independent if U and U′ are separated by a slab of width ρ₀; every q.
(b) For all half-spaces H, H′ at distance ℓ ≥ 1 with disjoint parallel boundaries the strong mixing coefficient of σ(ξ(t,x): 0 ≤ t ≤ n, x ∈ H) and σ(ξ(t,x): 0 ≤ t ≤ n, x ∈ H′) is at most C₀^nℓ^{−q₀}, q₀ > 2; every q < q₀.
(c) For every ℓ ≥ 1 there is a jointly measurable field ξ^ℓ on the same probability space that satisfies (F1), sup_{t,x}⟨e^{β₀|ξ^ℓ(t,x)|}⟩ ≤ M < ∞ with M independent of ℓ, the independence in (a) with ρ₀ = ℓ, and sup_{t,x}‖ξ(t,x)−ξ^ℓ(t,x)‖_{L⁴} ≤ C₀ℓ^{−q}; this q.
*Example for (c):* ξ(t,x) = Σ_ig(t−t_i,x−x_i), (t_i,x_i) the points of a Poisson process of constant intensity, g bounded, g(t,x) = 0 for |t| > ½ and |g(t,x)| ≤ C(1+|x|)^{−p}, p > max{d,2+d/2}; q = p−d/2.
*Proof.* First, for P ≥ 1, |β| ≤ β₀/(4P) and Borel S ⊂ [0,n]: ‖e^{β∫_Sξ(r,ω_r)dr}‖_P ≤ C_P^n. Indeed split [0,n] into unit intervals; unit intervals with numbers of the same parity have independent contributions, so by the Cauchy–Schwarz inequality the P-th moment is at most the product of the numbers ⟨e^{2P|β|∫_0^1|ξ(r,ω_r)|dr}⟩^{1/2} ≤ ⟨e^{β₀|ξ(0,0)|}⟩^{1/2} (Jensen's inequality and stationarity). (a) The covariance vanishes for ℓ ≥ ρ₀ and is at most C^n otherwise. (b) Davydov's inequality |Cov(F,G)| ≤ 12α^{1−2/P}‖F‖_P‖G‖_P with 1−2/P = q/q₀. (The integrals ∫_Sξ(r,ω_r)dr are measurable for the completed σ-fields.) (c) For ξ^ℓ the covariance vanishes. |e^{β∫_Sξ}−e^{β∫_Sξ^ℓ}| ≤ |β|∫_0^n|ξ−ξ^ℓ|(r,ω_r)dr·(e^{|β|∫_0^n|ξ|}+e^{|β|∫_0^n|ξ^ℓ|}), and by Hölder's inequality the L² norm is at most C^nℓ^{−q}. *Example:* let ξ^ℓ be the sum with g·1_{|x|<ℓ/2}, plus the constant that makes the means equal. The difference is a compensated Poisson integral of g_> = g1_{|x|≥ℓ/2}, whose L⁴ norm is at most C(‖g_>‖_{L²}+‖g_>‖_{L⁴}) ≤ Cℓ^{d/2−p}. ∎

**Lemma 2 (one block; class F).** For P ≥ 1 there is C_P such that for small |β| and every path: ‖E_k−1‖_P ≤ C_P|β|, |φ_k−1| ≤ C|β| ≤ ½, ‖η_k‖_P ≤ C_P|β|. If Y_k are functions of the noise in the block k, then for every finite S ⊂ ℤ: ‖∏_{k∈S}Y_k‖_P ≤ ∏_{k∈S}‖Y_k‖_{2P}. If S₁, S₂ ⊂ ℤ and |j−k| ≥ 2 for all j ∈ S₁, k ∈ S₂, max S₁ < min S₂, then (Y_k)_{k∈S₁} and (Y_k)_{k∈S₂} are independent.
*Proof.* Let u = β∫_{Δ_k}ξ(r,ω_r)dr and β̄ = β₀/(4P). |e^u−1| ≤ |u|e^{|u|}, and for |β| ≤ β̄ this is at most (|β|/β̄)e^{2|u|β̄/|β|}. So ‖E_k−1‖_P^P ≤ (|β|/β̄)^P⟨exp(2Pβ̄∫_{Δ_k}|ξ(r,ω_r)|dr)⟩ ≤ (|β|/β̄)^P⟨e^{β₀|ξ(0,0)|}⟩, by Jensen's inequality, as 2Pβ̄h ≤ β₀. The rest of the first claim follows. Blocks j, k with |j−k| ≥ 2 have the distance ≥ h ≥ 1 = r₀ in time. This gives the last claim, and with the Cauchy–Schwarz inequality for the even and the odd k ∈ S the second. ∎

### 3.2 Free weights

Fix N. Let B ⊂ [1,N] be the set of blocks on which a path ω is *present*. For k ∉ B we put E_k = φ_k = 1, η_k = 0. For an interval G = [a,b] ⊂ [1,N] define the *free weight*

 (3.4) class F: A_G(ω) = φ_b⟨∏_{a≤k<b}E_k⟩ if b < N, A_G(ω) = ⟨∏_{a≤k≤N}E_k⟩ if b = N; class G: A_G(ω) = ⟨∏_{k∈G}E_k⟩.

A_∅ = 1. Free weights are positive, invariant under ω → ω+const, and depend on ω|_G only. If ω is present on all of G, then A_G, as a functional of the path on G, depends only on g = |G| and on the *type* (b = N: "end type"; b < N: "inner type"). Let K_g (end type) and K°_g (inner type) be the kernels

 K_g(z) = p_{gh}(z)E^{z,gh}_{0,0}[A_G(ω)] (b = N), K°_g(z) the same for b < N (g ≥ 1); K₀ and K°₀ are the Dirac measure at 0.

In class G, K°_g = K_g. In both classes K_N(z) = ⟨Z^{z,Nh}_{0,0}⟩.

### 3.3 The two-replica identity

Let ω, ω′ be two paths with presence sets B, B′ ⊂ [1,N]; a prime marks quantities of ω′.

*Class F.* η_S = ∏_{k∈S}η_k. For an interval I ≠ ∅ let D_I = Σ_{S∪S′=I}(⟨η_Sη′_{S′}⟩−⟨η_S⟩⟨η′_{S′}⟩), D_∅ = 0. For J = [a,b] ⊂ [1,N] put
 𝔇_J(ω,ω′) = ∏_{k∈J}φ_kφ′_k · (D_{[a,b−1]}+1_{\{b=N\}}D_{[a,b]}).

*Class G.* c_{jk}(ω,ω′) = β²∫_{Δ_j}∫_{Δ_k}C(r−r′,ω_r−ω′_{r′})dr′dr if ω is present on j and ω′ on k, and 0 otherwise. As C(−t,−x) = C(t,x), c_{jk}(ω,ω) = c_{kj}(ω,ω). Edges: *first kind* {j,k} with j < k, f = e^{c_{jk}(ω,ω)}−1; *second kind* the same with ω′; *cross edges* (j,k) ∈ [1,N]², f = e^{c_{jk}(ω,ω′)}−1. The *length* of an edge is |j−k|; it *covers* the cut i|i+1 if min(j,k) ≤ i < max(j,k). A finite set 𝒢 of edges with ends in J = [a,b] is *irreducible on J* if every cut i|i+1, a ≤ i < b, is covered. Put
 𝔇_J(ω,ω′) = ∏_{k∈J}φ_kφ′_k · Σ_𝒢∏_{e∈𝒢}f_e, the sum over all 𝒢 irreducible on J that contain a cross edge.

**Lemma 3.** In both classes, for all paths and presence sets,

 (3.5) ⟨∏_{k=1}^NE_kE′_k⟩ = Σ_{m≥0}Σ_{J₁<…<J_m}∏_{i=1}^m𝔇_{J_i}(ω,ω′)∏_{i=0}^mA_{G_i}(ω)A_{G_i}(ω′),

the sum over all families of pairwise disjoint intervals J₁ < … < J_m in [1,N]; G₀,…,G_m are the intervals (possibly empty) between them: G₀ ends before J₁, G_i lies between J_i and J_{i+1}, G_m begins after J_m. Moreover 𝔇_J = 0 if ω or ω′ is absent on all of J.
*Proof, class F.* ⟨∏E_kE′_k⟩ = ∏φ_kφ′_kΣ_{S,S′}⟨η_Sη′_{S′}⟩. Decompose S∪S′ into runs (maximal intervals). Between two runs there is a block without η, so by Lemma 2 the runs are independent: ⟨η_Sη′_{S′}⟩ = ∏_I⟨η_{S∩I}η′_{S′∩I}⟩ and ⟨η_S⟩ = ∏_I⟨η_{S∩I}⟩, I the runs of S∪S′. Write ⟨η_{S∩I}η′_{S′∩I}⟩ = ⟨η_{S∩I}⟩⟨η′_{S′∩I}⟩+Cov_I and expand the product over I. We get the sum over all families of intervals I with at least one block between any two of them, each marked "D", with the factor D_I, or "free", with the factor v_I = Σ_{S∪S′=I}⟨η_S⟩⟨η′_{S′}⟩. Fix the D-intervals I₁ < … < I_m and put J_i = I_i∪{max I_i+1}, or J_i = I_i if max I_i = N. The J_i are disjoint, and every family of disjoint J_i of this form occurs. The free intervals lie in the G_i, and for i < m they do not contain the last block of G_i (it separates them from I_{i+1}); nothing else is required. Let G_i^− be G_i without its last block for i < m, G_m^− = G_m. The sum over the free intervals in G_i^− is Σ_{S,S′⊂G_i^−}⟨η_S⟩⟨η′_{S′}⟩ = ⟨∏_{k∈G_i^−}(1+η_k)⟩⟨∏_{k∈G_i^−}(1+η′_k)⟩, and with the factors φ, φ′ of the blocks of G_i this is A_{G_i}(ω)A_{G_i}(ω′). The factors φφ′ of J_i go into 𝔇_{J_i}. For given J = [a,b] the interval I is [a,b−1], or [a,b] if b = N. If ω is absent on J, only S = ∅ contributes to D_I, and D_I = 0.
*Class G.* ⟨∏E_kE′_k⟩ = exp(½Σ_{j,k}(c_{jk}(ω,ω)+c_{jk}(ω′,ω′))+Σ_{j,k}c_{jk}(ω,ω′)) = ∏φ_kφ′_k∏_e(1+f_e) over all edges, because φ_k = e^{c_{kk}(ω,ω)/2}. Expand into sets 𝒢 of edges and cut [1,N] at all cuts that are not covered. 𝒢 splits into irreducible sets on the resulting intervals. Let J₁ < … < J_m be the intervals that carry a cross edge. The sum over all sets of edges of the first and second kind with ends in G_i gives, with the factors φφ′, A_{G_i}(ω)A_{G_i}(ω′). ∎

### 3.4 One replica: the renewal structure

Let G = [a,b], ω present on G. A *composition* of G is a sequence of consecutive intervals J₁,…,J_r with union G. In class F let w_J = φ_k for J = {k}, w_J = ∏_{k∈J}φ_k·⟨η_{J∖{max J}}⟩ for |J| ≥ 2, and w^e_J = ∏_{k∈J}φ_k·⟨η_J⟩, |J| ≥ 2. In class G let w_J = φ_k for J = {k} and w_J = ∏_{k∈J}φ_k·Σ_𝒢∏_{e∈𝒢}f_e for |J| ≥ 2, 𝒢 irreducible on J with edges of the first kind only. As in the proof of Lemma 3 (without ω′)

 (3.6) A_G(ω) = Σ_{compositions of G}∏_iw_{J_i}(ω) for the inner type; for the end type in class F the last interval J_r of the composition may also carry w^e_{J_r} in place of w_{J_r} (both possibilities are summed).

By stationarity w_J, w^e_J depend, as functionals of the path on J, only on |J|. For θ ∈ ℂ^d, |Re θ| ≤ τ₀, put q̂(θ) = E[φ₁(ω)e^{θ·(ω_h−ω_0)}], ŵ_n(θ) = E[w_{[1,n]}(ω)e^{θ·(ω_{nh}−ω_0)}] and ŵ^e_n(θ) similarly (n ≥ 2), K̂_g(θ) = ∫e^{θ·z}K_g(z)dz, K̂°_g(θ) = ∫e^{θ·z}K°_g(z)dz, and

 W(u,θ) = uq̂(θ)+Σ_{n≥2}ŵ_n(θ)u^n, V(u,θ) = 1+Σ_{n≥2}ŵ^e_n(θ)u^n in class F, V = 1 in class G.

Increments of ω over disjoint blocks are independent. So as formal power series

 (3.7) Σ_{g≥0}K̂°_g(θ)u^g = 1/(1−W(u,θ)), Σ_{g≥0}K̂_g(θ)u^g = V(u,θ)/(1−W(u,θ)).

### 3.5 Bounds for the weights

**Lemma 4.** For all paths, all presence sets and all intervals J with n blocks:
(a) |φ_k−1| ≤ ε; |w_J| ≤ εe^{−8c₂n}, |w^e_J| ≤ εe^{−8c₂n} for n ≥ 2; |𝔇_J| ≤ εe^{−8c₂n} for n ≥ 1.
(b) Let x, x′ ∈ ℝ^d, ρ = |x−x′|. If |ω_r−x| ≤ ρ/4 and |ω′_r−x′| ≤ ρ/4 at all times of J at which the path is present, then |𝔇_J| ≤ εe^{−8c₂n}(1+ρ)^{−q̄}.
*Proof, class F.* By Lemma 2, |⟨η_I⟩| ≤ (C|β|)^{|I|}; it is 0 for |I| = 1. So w_J = 0 for n = 2, |w_J| ≤ 2^n(C|β|)^{n−1} for n ≥ 3, |w^e_J| ≤ 2^n(C|β|)^n for n ≥ 2; as 8c₂ = ¼ this gives the bounds for w, w^e. In D_I every k ∈ I belongs to S only, to S′ only, or to both; so there are 3^{|I|} terms, and |⟨η_Sη′_{S′}⟩|, |⟨η_S⟩⟨η′_{S′}⟩| ≤ (C|β|)^{|I|} by Lemma 2 and the Cauchy–Schwarz inequality. Hence |D_I| ≤ 2(3C|β|)^{|I|}, which gives (a). (b) Let ρ ≥ 2. The paths are ρ/2-separated: take e = (x′−x)/ρ, c = e·x+ρ/4. (To times at which a path is absent we extend it inside the ball of radius ρ/4 around x, respectively x′; this changes nothing in D_I.) Expand η_S = Σ_{R⊂S}(−1)^{|S∖R|}∏_{k∈R}E_k/φ_k; by (F3) (time interval of length |I|h ≤ 2|I|) every covariance in D_I is at most C^{|I|}ρ^{−q}, so |D_I| ≤ C^{|I|}ρ^{−q}. With the first bound and s = q̄/q ∈ (0,1): |D_I| ≤ (2(3C|β|)^{|I|})^{1−s}(C^{|I|}ρ^{−q})^s ≤ 2(C|β|^{1−s})^{|I|}ρ^{−q̄}. As |I| ≥ 1 and n ≤ |I|+1, (b) follows; for ρ < 2 it follows from (a).
*Class G.* For r ∈ Δ_j, r′ ∈ Δ_k: |r−r′| ≥ |j−k|−1. So |c_{jk}| ≤ Cβ²e^{−c₀|j−k|}, and for all three kinds |f_e| ≤ C′β²e^{−c₀|e|}, |e| the length. If 𝒢 is irreducible on J, then Σ_{e∈𝒢}|e| ≥ n−1, since each of the n−1 cuts is covered. So ∏_{e∈𝒢}|f_e| ≤ e^{−c₀(n−1)/2}∏_{e∈𝒢}C′β²e^{−c₀|e|/2}. For every k there are at most 4 edges of a given length with smaller end k (one of the first kind, one of the second kind, two cross edges). So the sum over all non-empty 𝒢 with ends in J is at most e^{−c₀(n−1)/2}(∏_e(1+C′β²e^{−c₀|e|/2})−1) ≤ e^{−c₀(n−1)/2}(e^{Cβ²n}−1) ≤ Cβ²n e^{Cβ²n}e^{−c₀n/2}, and φ_k ≤ e^{Cβ²}. As 8c₂ = c₀/4, this proves (a) for small β. (b) Under the hypothesis |ω_r−ω′_{r′}| ≥ ρ/2 for all r, r′, so every cross edge has |f_e| ≤ C′β²e^{−c₀|e|}(1+ρ/2)^{−q}. Every 𝒢 in the definition of 𝔇_J contains a cross edge; sum over the choice of one cross edge and over the remaining edges as before. ∎

Let κ(u) = (1+|u|)^{−q̄}, u ∈ ℝ^d.

**Lemma 5 (integrated bounds for 𝔇).** Let |θ|, |θ′| ≤ τ₀ and let J have n blocks.
(a) Let ω, ω′ be independent Brownian motions that start at the beginning of J at x, x′, where both are present; let y, y′ be their positions at the end of J (or at the end of the last block of J at which the path is present, if it is present on an initial part of J only). Then E[|𝔇_J(ω,ω′)|e^{θ·(y−x)+θ′·(y′−x′)}] ≤ εe^{−4c₂n}κ(x−x′).
(b) The same holds backwards in time: if both paths are present at the end of J, for Brownian motions that run backwards from y, y′, with κ(y−y′).
(c) Let both paths be present on all of J. The density of (y,y′), given x, x′, with the weight |𝔇_J|e^{θ·(y−x)+θ′·(y′−x′)} is at most εe^{−4c₂n}. If ω is present on all of J and ω′ only on a part of J, then the density of y, given x, with this weight, integrated over ω′ (which starts at a given point at an end of J or, if J meets two intervals of B′, consists of two pieces that start at given points at the two ends of J) is at most εe^{−4c₂n}.
*Proof.* (c) |𝔇_J| ≤ εe^{−8c₂n}, e^{θ·z}p_{nh}(z) ≤ e^{|θ|²nh/2} ≤ e^{c₂n/4}, and exponential moments of the pieces of ω′ are at most e^{c₂n/2}. (a) Let ρ = |x−x′|. On the event that |ω_r−x| ≤ ρ/4 and |ω′_r−x′| ≤ ρ/4 on J use Lemma 4(b); the exponential has the mean ≤ e^{c₂n/2}. The complement has probability ≤ Ce^{−cρ²/n}; there use |𝔇_J| ≤ εe^{−8c₂n} and the Cauchy–Schwarz inequality; the result is ≤ εe^{−8c₂n}e^{c₂n}(Ce^{−cρ²/n})^{1/2} ≤ εe^{−7c₂n}Cn^{q̄/2}(1+ρ)^{−q̄}. (b) is the same after time reversal, since Lemma 4 is symmetric. ∎

## 4. One replica: the annealed kernel

For τ > 0 let 𝒯_τ = {θ ∈ ℂ^d: |Re θ| < τ, |Im θ| < τ}; θ·θ = Σθ_i².

**Proposition 6.** There is τ ∈ (0,τ₀], depending only on c₂ and d, such that for small |β| and all h ∈ [1,2] the following holds.
(a) There are analytic functions Λ_h, a_h, a°_h on 𝒯_τ, real for real θ, with |Λ_h(θ)−e^{hθ·θ/2}| ≤ ε, |a_h−1|, |a°_h−1| ≤ ½ and
  |K̂_g(θ)−a_h(θ)Λ_h(θ)^g|+|K̂°_g(θ)−a°_h(θ)Λ_h(θ)^g| ≤ Ce^{−c₂g}|Λ_h(θ)|^g (g ≥ 0, θ ∈ 𝒯_τ).
(b) λ_h = ln Λ_h is analytic on 𝒯_τ, and the derivatives of λ_h(θ)−hθ·θ/2 of order ≤ 3 are at most ε on 𝒯_{τ/2}. For real θ with |θ| ≤ τ/2 put H = ∇²λ_h(θ) and let 𝔤_M be the centred Gaussian density with the covariance matrix M. Then for g ≥ 1
  sup_z|Λ_h(θ)^{−g}e^{θ·z}K_g(z)−a_h(θ)𝔤_{gH}(z−g∇λ_h(θ))| ≤ Cg^{−(d+1)/2}, and the same for K°_g, a°_h.
*Proof.* (a) Let R = e^{2c₂}. By Lemma 4(a) and (3.2), |ŵ_n(θ)|, |ŵ^e_n(θ)| ≤ εe^{−7c₂n} and |q̂(θ)−e^{hθ·θ/2}| ≤ ε for |Re θ| ≤ τ₀. So W and V are analytic in {|u| < e^{7c₂}}×𝒯_{τ₀}, and for |u| ≤ R, θ ∈ 𝒯_τ: |W(u,θ)−u| ≤ C(ε+τ²), |V−1| ≤ ε. Fix τ so small, and then ε, that |W(u,θ)−u| ≤ (R−1)/8 there, and also e^{−c₂/4} ≤ |e^{hθ·θ/2}| ≤ e^{c₂/4} on 𝒯_τ. On |u| = R we have |1−u| ≥ R−1. By Rouché's theorem 1−W(·,θ) has exactly one zero u_* = u_*(θ) in |u| < R, a simple one; it satisfies |1−u_*| = |W(u_*)−u_*| ≤ (R−1)/8. It is analytic in θ (u_* = (2πi)^{−1}∮_{|u|=R}u(−W′)/(1−W)du) and real for real θ. By the residue theorem, for |u| = R as the contour, the coefficient of u^g in V/(1−W) is V(u_*)/(u_*W′(u_*))·u_*^{−g}+O(R^{−g}); W′ = ∂_uW = 1+O(ε+τ²). Put Λ_h = 1/u_*, a_h = V(u_*)/(u_*W′(u_*)), a°_h = 1/(u_*W′(u_*)). From W(u_*) = 1 we get Λ_h = q̂+O(ε) = e^{hθ·θ/2}+O(ε), hence |Λ_h| ≥ e^{−c₂/2} and R^{−g} ≤ e^{−c₂g}|Λ_h|^g.
(b) The derivatives: Cauchy's inequalities. We write K for K or K°, and Λ, λ, a for the functions with index h. Let θ be real, |θ| ≤ τ/2. By (3.6) and (3.3), K_g is a finite sum over *words*: convolutions of the densities q(z) = p_h(z)E^{z,h}_{0,0}[φ₁], w_n(z), w^e_n(z) of the letters. For every letter l of n blocks the function e^{θ·z}|l(z)| has L¹ and L^∞ norms ≤ C for l = q and ≤ εe^{−7c₂n} for the others. For g = 1 the claim only says that the left side is bounded, which is clear; let g ≥ 2. *Words with one letter* contribute ≤ Cεe^{−7c₂g}; divided by Λ^g this is ≤ Ce^{−6c₂g}. *Words with at least two letters.* Their transform ϑ ↦ ∏l̂_i(θ+iϑ) is integrable, since each l̂_i(θ+i·) is bounded and in L²; the convolution is continuous, so the inversion formula holds for every z. High frequencies |ϑ| ≥ τ/2: |q̂(θ+iϑ)| ≤ e^{h(|θ|²−|ϑ|²)/2}+ε ≤ e^{h|θ|²/2}e^{−τ²/8}+ε ≤ s := Λ(θ)e^{−τ²/16} for small ε, and |ŵ_n|, |ŵ^e_n| ≤ εe^{−7c₂n}. Estimate the first two letters of a word in L²(dϑ), which costs a constant factor compared to these bounds, and the others by these bounds. So the integral over |ϑ| ≥ τ/2 of the sum over all words of |∏l̂_i| is at most C times the coefficient of u^g in (1+Σ_{n≥2}εe^{−7c₂n}u^n)/(1−su−Σ_{n≥2}εe^{−7c₂n}u^n). At u₁ = Λ(θ)^{−1}e^{c₄}, c₄ = min{τ²/32,c₂/2}, the denominator is ≥ 1−e^{−τ²/32}−Cε > c; so this coefficient is ≤ Cu₁^{−g} = CΛ^ge^{−c₄g}. Low frequencies |ϑ| ≤ τ/2: by (a), applied to all words, minus the words with one letter, the sum of the transforms is a(θ+iϑ)Λ(θ+iϑ)^g+O(e^{−c₂g/2}Λ(θ)^g); here we used |Λ(θ+iϑ)| ≤ |e^{h(θ+iϑ)·(θ+iϑ)/2}|+ε ≤ e^{h|θ|²/2}+ε ≤ Λ(θ)e^{c₂/4} for small ε. Altogether, uniformly in z,

 (4.1) Λ^{−g}e^{θ·z}K_g(z) = (2π)^{−d}∫_{|ϑ|≤τ/2}a(θ+iϑ)e^{g(λ(θ+iϑ)−λ(θ))−iϑ·z}dϑ+O(e^{−cg}).

By the bounds for the derivatives, λ(θ+iϑ)−λ(θ) = iϑ·∇λ(θ)−½ϑ·Hϑ+O(|ϑ|³), H = hI+O(ε), and Re(λ(θ+iϑ)−λ(θ)) ≤ −h|ϑ|²/2+ε|ϑ|² ≤ −|ϑ|²/4 (the first-order term of the perturbation λ−hθ·θ/2 is purely imaginary). As |e^A−e^{A′}| ≤ |A−A′|max(e^{Re A},e^{Re A′}) and a(θ+iϑ) = a(θ)+O(|ϑ|), replacing the integrand by a(θ)e^{g(iϑ·∇λ−½ϑ·Hϑ)−iϑ·z} costs ≤ C∫(g|ϑ|³+|ϑ|)e^{−g|ϑ|²/4}dϑ ≤ Cg^{−(d+1)/2}, and extending the integral to ℝ^d costs O(e^{−cg}). The result is a(θ)𝔤_{gH}(z−g∇λ(θ)). ∎

**Lemma 7 (independence of h).** λ(θ) := λ_h(θ)/h and a(θ) := a_h(θ) do not depend on h ∈ [1,2] (real θ, |θ| < τ).
*Proof.* Let M(T) = ⟨∫e^{θ·y}Z^{y,T}_{0,0}dy⟩ = E[⟨e^{β∫_0^Tξ(r,ω_r)dr}⟩e^{θ·ω_T}], so M(gh) = K̂_g(θ). M is continuous on [1,∞): for 1 ≤ T ≤ T′ ≤ T+1 and X_T = e^{β∫_0^Tξ(r,ω_r)dr} we have ‖X_{T′}−X_T‖₂ ≤ ‖X_T‖₄‖e^{β∫_T^{T′}ξ}−1‖₄ ≤ C_T(T′−T) for every path, as in Lemma 2 (in class G by direct computation), and E|e^{θ·ω_{T′}}−e^{θ·ω_T}| → 0. By Proposition 6(a), (gh)^{−1}ln M(gh) → λ_h(θ)/h as g → ∞, uniformly in h. So λ_h(θ)/h is continuous in h. If h′/h is rational, the sequences (gh)_g and (g′h′)_{g′} have infinitely many common members, and λ_h/h = λ_{h′}/h′. The h′ ∈ [1,2] with h′/h ∈ ℚ are dense. So λ_h/h is constant. The same argument for e^{−Tλ(θ)}M(T) shows that a_h is constant. ∎

**Proof of (A).** Let τ₁ = τ/4. (1.3) is Proposition 6(a) with N = ⌊T⌋, h = T/N. As β → 0, W(u,θ) → ue^{hθ·θ/2} and V → 1 uniformly for |u| ≤ R, θ ∈ 𝒯_τ; so Λ_h(θ) → e^{hθ·θ/2} and a(θ) → 1 uniformly on 𝒯_τ, and by Cauchy's inequalities all derivatives converge on 𝒯_{τ/2}. As ∇²λ = I+O(ε) on |θ| ≤ τ/2, the map ∇λ is injective on this ball, and its image of the ball |θ| < τ₁ contains the ball of radius c₁ := τ₁/2 around m = ∇λ(0). (1.4): Proposition 6(b) with g = N, z = N∇λ_h(θ) = T∇λ(θ), NH = T∇²λ(θ), Λ_h(θ)^N = e^{Tλ(θ)}. The error O(N^{−(d+1)/2}) there is a relative error O(N^{−1/2}). (1.5): I(m) = −λ(0), ∇I(m) = θ(m) = 0, ∇²I(m) = Σ^{−1}, and the third derivatives of I are bounded. *Symmetries.* If ξ(t,−x) has the law of ξ(t,x), then A(ω) := ⟨e^{β∫_0^Tξ(r,ω_r)dr}⟩ = A(−ω), so M(T) is even in θ and λ is even. If ξ(−t,x) has the law of ξ(t,x), then with stationarity A(ω) = A(ω^{rev}), ω^{rev}_r = ω_{T−r}; reversal changes the sign of ω_T−ω_0 and preserves the law of the increments of ω; again λ is even. Then a, I are even and the cubic term vanishes. ∎

**Normalized kernels.** For real |θ| ≤ τ/2 let k_g(z) = k^θ_g(z) = Λ_h(θ)^{−g}e^{θ·z}K_g(z), k°_g similarly, and r_g = ∫k_g, r°_g = ∫k°_g. These kernels are non-negative. By Proposition 6

 (4.2) r_g = a+O(e^{−c₂g}), r°_g = a°+O(e^{−c₂g}) (g ≥ 0); k_g(z), k°_g(z) ≤ Cg^{−d/2} (g ≥ 1); k_N(N∇λ_h(θ)) ≥ cN^{−d/2} (N ≥ N₀).

## 5. Two replicas

The first replica has the tilt θ, the second the tilt θ′; |θ|, |θ′| ≤ τ/2, real. All kernels are normalized: for J with n blocks the density of 𝔇_J (Lemma 5) is multiplied by e^{θ·(y−x)+θ′·(y′−x′)}Λ_h(θ)^{−n}Λ_h(θ′)^{−n}; we call it 𝔡_J. As Λ_h ≥ e^{−c₂/2} for real θ, Lemma 5 gives for 𝔡_J the bounds εe^{−3c₂n}κ(x−x′) (integrated over the end points), εe^{−3c₂n}κ(y−y′) (integrated over the starting points) and εe^{−3c₂n} (density).

### 5.1 Chains

**Lemma 8.** For g ≥ 0 and each of the two types, sup_{u∈ℝ^d}∫∫k^θ_g(z)k^{θ′}_g(z′)κ(u+z−z′)dzdz′ ≤ C(1+g)^{−1−γ}.
*Proof.* For g = 0 use κ ≤ 1. Let g ≥ 1. The density of z−z′ is at most ‖k^θ_g‖_∞‖k^{θ′}_g‖₁ ≤ Cg^{−d/2}, and its total mass is ≤ C. So the integral is at most Cg^{−d/2}∫_{|v|≤√g}κ(v)dv+Cg^{−q̄/2}. The first integral is ≤ Cg^{(d−q̄)/2} if q̄ < d and ≤ C if q̄ > d. ∎

A *left chain* is a sequence (g₀,n₁,g₁,n₂,…,g_{m−1},n_m), m ≥ 1, g_i ≥ 0, n_i ≥ 1; its length is Σg_i+Σn_i. It describes, for two replicas that start at the same point at time 0, free regions of g_i blocks (inner type) and intervals J_i of n_i blocks, up to the end of J_m. Its *absolute weight* is the integral of the product of the kernels k°_{g_i}⊗k°_{g_i} and |𝔡_{J_i}| over all positions at the ends of the regions and intervals after time 0. *Right chains* are defined in the same way backwards in time from the common end point of the two replicas at time Nh; the first free region then has the end type, the others the inner type.

**Lemma 9.** The absolute weight of a chain is at most ∏_{i}C(1+g_i)^{−1−γ}∏_iεe^{−3c₂n_i}. Hence for small |β|, for every fixed power P and all ℓ ≥ 1:
 (5.1) Σ_{chains}(m+1)^P·(absolute weight) ≤ C_Pε, Σ_{chains of length ≥ ℓ}(m+1)^P·(absolute weight) ≤ C_Pεℓ^{−γ}.
The bounds hold also if in the last interval J_m of a left chain (the first one of a right chain) one of the replicas is present on an initial (final) part only, and if e^{−3c₂n} is replaced by e^{−2c₂n}.
*Proof.* Integrate a left chain from its end: ∫|𝔡_{J_m}| ≤ εe^{−3c₂n_m}κ(x−x′) (Lemma 5(a)); then k°_{g_{m−1}}⊗k°_{g_{m−1}}, by Lemma 8; then J_{m−1}, and so on. At the start the two positions agree, u = 0 in Lemma 8. For right chains use Lemma 5(b). The first sum is ≤ Σ_m(m+1)^P(Cε)^m. If the length is ≥ ℓ, one of the 2m numbers g_i, n_i is ≥ ℓ/(2m), and Σ_{g≥ℓ/(2m)}(1+g)^{−1−γ} ≤ C(m/ℓ)^γ, Σ_{n≥max(1,ℓ/(2m))}εe^{−3c₂n} ≤ Cε(m/ℓ)^γ. ∎

For j ≥ 1 let F_j = F_j^{θ,θ′} be the signed measure on ℝ^{2d}, the sum over all left chains of length j of the products of the kernels, as a measure in the positions (z₁,z₁′) of the two replicas at time jh relative to the starting point; F₀ is the Dirac measure at (0,0). (It does not depend on N, if J_m does not end at N.) |F_j| is the sum of the absolute weights. In the same way F̂_{j}, for right chains of length j, in the positions (z₂,z₂′) at time (N−j)h relative to the common end point; F̂₀ is the Dirac measure at (0,0). Let f_j = ∫F_j, f̂_j = ∫F̂_j. By (5.1), Σ_{j≥0}∫|F_j| ≤ 1+ε, Σ_{j≥ℓ}∫|F_j| ≤ εℓ^{−γ} (ℓ ≥ 1), and the same for F̂.

**Lemma 10 (diffusive bound).** Let |θ|, |θ′| ≤ τ/4 and ℓ ≥ 1. Then Σ_{j≤ℓ}∫|F_j|(dz₁,dz₁′)|z₁−j∇λ_h(θ)|² ≤ Cℓ, the same for z₁′ (with θ′), and Σ_{j≤ℓ}∫|F̂_j||z₂+j∇λ_h(θ)|² ≤ Cℓ, the same for z₂′.
*Proof.* Let ℓ ≥ 16d/τ². For ς ∈ {−1,1}^d put ϑ = ςℓ^{−1/2}; |ϑ| ≤ τ/4. By the definition of the normalized kernels e^{ϑ·z₁}|F_j^{θ,θ′}| = (Λ_h(θ+ϑ)/Λ_h(θ))^j|F_j^{θ+ϑ,θ′}|. So Σ_{j≤ℓ}∫|F_j^{θ,θ′}|e^{ϑ·(z₁−j∇λ_h(θ))} ≤ max_{j≤ℓ}e^{j(λ_h(θ+ϑ)−λ_h(θ)−ϑ·∇λ_h(θ))}·Σ_j∫|F_j^{θ+ϑ,θ′}| ≤ Ce^{Cℓ|ϑ|²} ≤ C. Sum over ς: Σ_ςe^{ς·v} ≥ e^{|v|₁} ≥ |v|²/2. For ℓ < 16d/τ² use the same with ℓ replaced by 16d/τ². For the right chains the positions run backwards: e^{−ϑ·z₂}. ∎

### 5.2 Point-to-line functions

Let Z_N^{(θ)} = Z^{Nh,(θ)}_{0,0} and Ẑ_N^{(θ)} = Ẑ^{Nh,(θ)}_{y,t} for a fixed end point. Put

 (5.2) 𝒢(θ,θ′) = Σ_{j≥0}f_j, 𝒢̂(θ,θ′) = 1+(a°(θ)a°(θ′)/(a(θ)a(θ′)))Σ_{j≥1}f̂_j.

**Proposition 11.** For |θ|, |θ′| ≤ τ/4 and N ≤ N′: |⟨Z_N^{(θ)}Z_{N′}^{(θ′)}⟩−𝒢(θ,θ′)| ≤ CN^{−γ} and |⟨Ẑ_N^{(θ)}Ẑ_{N′}^{(θ′)}⟩−𝒢̂(θ,θ′)| ≤ CN^{−γ}. Consequently (B) holds.
*Proof.* Apply (3.5) on [1,N′] with B = [1,N], B′ = [1,N′] and integrate over two independent Brownian motions from 0, with the tilts. The denominators of Z_N^{(θ)}, Z_{N′}^{(θ′)} are, after normalization, r_N(θ), r_{N′}(θ′). A family J₁ < … < J_m with m ≥ 1 is a left chain followed by the free region G_m; by the last statement of Lemma 3 all J_i begin in [1,N]. *If J_m ends at j ≤ N/2,* the region after it contributes r_{N−j}(θ)r_{N′−j}(θ′) (for the first replica the last present block N is not decoupled, so the type is the end type). By (4.2) r_{N−j}(θ)/r_N(θ) = 1+O(e^{−c₂N/2}), and the same for θ′. So these terms and m = 0 give Σ_{j≤N/2}f_j(1+O(e^{−c₂N/2})). *If J_m ends at j > N/2,* the region after it contributes at most C, and the chain has length > N/2 (perhaps with one replica present on an initial part of J_m only); by (5.1) these terms are at most CεN^{−γ}. For the second claim consider the paths backwards from the common end point; the region before a right chain of length j ≥ 1 is followed by an interval J, so it has the inner type and contributes r°_{N−j}(θ)r°_{N′−j}(θ′); r°/r → a°/a.
Hence ‖Z_N^{(θ)}−Z_{N′}^{(θ)}‖₂² ≤ CN^{−γ}. So for every h the limit along T = gh exists in L², with the rate CT^{−γ/2} uniformly in h. It does not depend on h: T ↦ Z^{T,(θ)}_{0,0} is continuous in L² for T ≥ 1 (proof of Lemma 7 and Minkowski's inequality), so the limit is continuous in h, and it is the same for h, h′ with h′/h ∈ ℚ. Since every T ≥ 1 is ⌊T⌋h with h ∈ [1,2), this proves (B). ∎

**Proposition 12 (continuity in the tilt).** ‖Z^{∞,(θ)}_{x,s}−Z^∞_{x,s}‖₂+‖Z^{y,t,(θ)}_{−∞}−Z^{y,t}_{−∞}‖₂ ≤ C|θ|^{γ/(1+γ)} for |θ| ≤ τ/4.
*Proof.* We may assume that |θ| is small. Let h = 1, N ≥ N₁ large, N|θ|² ≤ 2. Let Z_N(dz) = Z^{z,N}_{0,0}dz/K̂_N(0) and μ_N(dz,dz′) = ⟨Z_N(dz)Z_N(dz′)⟩, a symmetric non-negative measure. Then Z_N^{(θ)}−Z_N = ∫G(z)Z_N(dz), G(z) = e^{θ·z}K̂_N(0)/K̂_N(θ)−1, and
 ‖Z_N^{(θ)}−Z_N‖₂² = ∫∫G(z)G(z′)μ_N(dz,dz′) ≤ ∫∫G(z)²μ_N(dz,dz′).
By Proposition 6(a), for large N, ln(K̂_N(θ)Λ(θ)^{−N}) is analytic and bounded on 𝒯_τ, so it is Lipschitz on real |θ| ≤ τ/2; hence |ln(K̂_N(θ)/K̂_N(0))−Nθ·∇λ(0)| ≤ C(N|θ|²+|θ|) ≤ C|θ|√N. With z̃ = z−N∇λ(0): |G(z)| ≤ |θ|√N(|z̃|/√N+C)exp(2|z̃|/√N+C) ≤ C|θ|√N e^{3|z̃|/√N}. For real |ϑ| ≤ τ/4, by Proposition 11, ∫∫e^{ϑ·z̃}μ_N(dz,dz′) = ⟨Z_N^{(ϑ)}Z_N⟩e^{−Nϑ·∇λ(0)}K̂_N(ϑ)/K̂_N(0) ≤ Ce^{C(N|ϑ|²+|ϑ|)}; with ϑ = 6ςN^{−1/2}, ς ∈ {−1,1}^d, this gives ∫∫e^{6|z̃|/√N}μ_N ≤ C. So ‖Z_N^{(θ)}−Z_N‖₂ ≤ C|θ|√N, and with (B) ‖Z^{∞,(θ)}−Z^∞‖₂ ≤ C(N^{−γ/2}+|θ|N^{1/2}). Take N = ⌈|θ|^{−2/(1+γ)}⌉. The backward case is the same. ∎

### 5.3 The point-to-point function

**Proposition 13.** Let |θ| ≤ τ/4, N ≥ N₀, z = N∇λ_h(θ), t = s+Nh, y = x+z, X = Z^{y,t}_{x,s}/⟨Z^{y,t}_{x,s}⟩. Let 1 ≤ L ≤ N/32 be an integer, M = 2L, and Y = Z^{Mh,(θ)}_{x,s}·Ẑ^{Mh,(θ)}_{y,t}. Then ⟨(X−Y)²⟩ ≤ C(L^{−γ}+L/N+N^{−1/2}).

*Proof.* Both replicas get the tilt θ; 𝒢 = 𝒢(θ,θ), 𝒢̂ = 𝒢̂(θ,θ), λ = λ_h, a^{[0]} = a, a^{[j]} = a° for j ≥ 1, k^{[0]} = k, k^{[j]} = k° for j ≥ 1. We show that ⟨X²⟩, ⟨XY⟩ and ⟨Y²⟩ all differ from 𝒢𝒢̂ = Σ_{j,j′≥0}f_jf̂_{j′}(a^{[j′]}/a)² by at most the right side.

*(i) ⟨Y²⟩.* In class F the two windows [1,M] and [N−M+1,N] are independent, so ⟨Y²⟩ = ⟨(Z_M^{(θ)})²⟩⟨(Ẑ_M^{(θ)})²⟩ = 𝒢𝒢̂+O(M^{−γ}). In class G the weight ⟨∏E_k⟩ of the four pieces of paths is the product of the weights of the two windows times the exponential of a sum of at most CM² terms c_{jk} with |j−k| ≥ N/2; this factor is 1+O(e^{−cN}), and all weights are positive; so the same holds.

*(ii) ⟨X²⟩.* By (3.5) with B = B′ = [1,N], ⟨X²⟩ = k_N(z)^{−2}Σ(…), the sum over all families J₁ < … < J_m of the integrals of the products of normalized kernels for two replicas from x to y. Call a family *good* if every J_i is contained in [1,L] or in [N−L+1,N].

Good families. Let j ≤ L be the end of the last J_i in [1,L] (j = 0 if there is none) and N−j′+1 the beginning of the first J_i in [N−L+1,N] (j′ = 0 if there is none). Between them lies one free region of g = N−j−j′ blocks, of the end type if j′ = 0 and of the inner type if j′ ≥ 1. So the good families contribute

 (5.3) Σ_{j,j′≤L}∫∫F_j(dz₁,dz₁′)F̂_{j′}(dz₂,dz₂′)k^{[j′]}_g(z+z₂−z₁)k^{[j′]}_g(z+z₂′−z₁′)/k_N(z)².

With z̃₁ = z₁−j∇λ(θ), z̃₂ = z₂+j′∇λ(θ) we have z+z₂−z₁−g∇λ(θ) = z̃₂−z̃₁. By Proposition 6(b), and as g ≥ N/2,

 (5.4) k^{[j′]}_g(z+z₂−z₁)/k_N(z) = a^{[j′]}/a+O(min{1,N^{−1/2}+L/N+(|z̃₁|²+|z̃₂|²)/N}).

The same holds for the second replica. Insert this in (5.3), and use Lemma 10 with ℓ = L and (5.1): the good families contribute Σ_{j,j′≤L}f_jf̂_{j′}(a^{[j′]}/a)²+O(N^{−1/2}+L/N) = 𝒢𝒢̂+O(L^{−γ}+N^{−1/2}+L/N).

Other families; here m ≥ 1. We estimate absolute values and use k_N(z)^{−2} ≤ CN^d. *Case 1: Σ|J_i| < N/2.* The longest region G_i (the first one if there are several) has g_i ≥ N/(2(m+1)) blocks, so k_{g_i}⊗k_{g_i} ≤ C((m+1)/N)^d. After this bound the integral splits into a left chain, formed by G₀,J₁,…,J_i, and a right chain, formed by J_{i+1},…,G_m (one of them may be empty). As the family is not good, some J_l is not contained in [1,L] and not in [N−L+1,N]. If l ≤ i, the left chain is longer than L; if l > i, the right chain is longer than L. The number g_i is determined by the two chains. So by (5.1), with P = d, these families contribute at most CεL^{−γ}. *Case 2: Σ|J_i| ≥ N/2.* Use e^{−3c₂n} = e^{−c₂n}e^{−2c₂n}; the product of the factors e^{−c₂|J_i|} is ≤ e^{−c₂N/2}. Bound the density of 𝔡_{J₁} by εe^{−3c₂|J₁|}. What remains is the integral of k°_{g₀}⊗k°_{g₀}, which is ≤ C, and a right chain J₂,…,G_m or the region G₁ alone; by (5.1) (with e^{−2c₂n}) the sum is ≤ C. So Case 2 contributes at most CN^de^{−c₂N/2}.

*(iii) ⟨XY⟩.* The first replica goes from x to y and is present on [1,N]. The second one consists of two paths, on [1,M] from x and on [N−M+1,N] to y; B′ is the union of the two windows. In class G we first omit the terms c_{jk}(ω′,ω′) with j, k in different windows; as in (i) this changes ⟨XY⟩ by a factor 1+O(e^{−cN}). After this, in both classes, the free weight A_G(ω′) is the product of the free weights of the two pieces of G∩B′. The denominators are k_N(z)r_M(θ)².

Good families, as in (ii): with j, j′ as there, the first replica gives (5.4). The second replica is free on the blocks j+1,…,M (end type; its end point is integrated) and N−M+1,…,N−j′ (end type if j′ = 0, inner type if j′ ≥ 1; its starting point is integrated); this gives r_{M−j}r^{[j′]}_{M−j′}/r_M² = a^{[j′]}/a+O(e^{−c₂L}), where r^{[0]} = r, r^{[j′]} = r° for j′ ≥ 1. So the good families contribute Σ_{j,j′≤L}f_jf̂_{j′}(a^{[j′]}/a)²+O(N^{−1/2}+L/N+e^{−c₂L}) = 𝒢𝒢̂+O(L^{−γ}+N^{−1/2}+L/N).

Other families. By Lemma 3 every J_i meets a window. Let k₀ = ⌈N/2⌉. A J_i ⊂ [1,k₀−1] begins in [1,M], where both replicas are present, and both replicas are present on the free regions between such J_i; a J_i ⊂ [k₀+1,N] ends in [N−M+1,N], and the same holds for the free regions between those. *Case 1: |J_i| < N/16 for all i.* As M ≤ N/16, all J_i lie in [1,N/8] or in [N−N/8,N], and k₀ lies in a free region G_i with g_i ≥ N/2; there k_{g_i}/k_N(z) ≤ C for the first replica, and the second replica contributes at most C. So the integral is at most C times the product of the absolute weights of a left and of a right chain (the last J_i of the left chain may leave the window [1,M]; then the second replica is present on an initial part of it only; similarly on the right), one of which is longer than L. By (5.1) the contribution is ≤ CεL^{−γ}. *Case 2: |J_l| ≥ N/16 for some l.* As in (ii) we gain the factor e^{−c₂N/16}. Bound the kernel of the first replica on the region or interval that contains k₀ by its supremum (≤ C for a region, by Lemma 5(c) for an interval), and integrate the second replica there. There remain a left chain, formed by the J_i to the left of k₀ and the regions before them, a right chain, and, if k₀ lies in an interval J_i, the free regions next to J_i that do not belong to these chains; such a region contributes at most C, because r_g, r°_g ≤ C. The contribution is ≤ CN^{d/2}e^{−c₂N/16}. ∎

## 6. Proof of (C) and (D)

(C) If T is bounded, both terms have mean at most C. Let T be large, N = ⌊T⌋, h = T/N, θ = θ(v), |θ| < τ₁ = τ/4. Then y−x = Tv = N∇λ_h(θ). Let L = ⌊N^{1/(1+γ)}/32⌋, X, Y as in Proposition 13. ⟨|X−Y|⟩ ≤ C(L^{−γ}+L/N+N^{−1/2})^{1/2} ≤ CT^{−ϑ₀}. By (B) and the Cauchy–Schwarz inequality ⟨|Y−Z^{∞,(θ)}_{x,s}Z^{y,t,(θ)}_{−∞}|⟩ ≤ C(Mh)^{−γ/2} ≤ CT^{−γ/(2+2γ)}. ∎

(D) By Proposition 12 and the Cauchy–Schwarz inequality ⟨|Z^{∞,(θ)}_{x,s}Z^{y,t,(θ)}_{−∞}−Z^∞_{x,s}Z^{y,t}_{−∞}|⟩ ≤ C|θ|^{ϑ₁}, and |θ(v)| ≤ 2|v−m| since ∇²λ = I+O(ε). With (C) this is (1.7). For |y−x−mT| ≤ T^σ and T^{σ−1} ≤ c₁ insert |v−m| ≤ T^{σ−1}; for the other T ≥ 1, which are bounded, use ⟨|δ|⟩ ≤ 1+⟨Z^∞_{x,s}Z^{y,t}_{−∞}⟩ ≤ C. ∎

## 7. What the theorem says about the question

### 7.1 The annealed kernel cannot be replaced by a Gaussian kernel in the whole range σ < 1

Let ξ be in class G with C(t,x) = ρ(t)R(x), where ρ ≥ 0 is continuous and positive definite, ρ(0) > 0, and R ≢ 0 has a Fourier transform R̂ ≥ 0 with ∫(1+|k|)⁵R̂(k)dk < ∞. The weights of Section 3 and Proposition 6(a) are analytic in the parameter b = β² near 0, with the same bounds for complex b (c_{jk} is proportional to b, and positivity is not used there). So λ(θ) = |θ|²/2+bΨ(θ)+O(b²) with all derivatives. Expanding ⟨∫e^{θ·y}Z^{y,T}_{0,0}dy⟩ = e^{T|θ|²/2}E exp(½b∫_0^T∫_0^TC(r−r′,ω_r−ω_{r′}+θ(r−r′))drdr′) to first order in b one finds Ψ(θ) = ∫_0^∞E[C(u,B_u+uθ)]du = (2π)^{−d}∫_0^∞ρ(u)∫R̂(k)e^{−u|k|²/2+iuk·θ}dkdu. The fourth derivative at 0 in the direction of a unit vector e is (2π)^{−d}∫_0^∞ρ(u)u⁴∫R̂(k)(k·e)⁴e^{−u|k|²/2}dkdu > 0. The field has the symmetries of (A), so λ is even, and for small β ≠ 0 the part of degree 4 of λ at 0 is a positive form. Hence I(v) = −λ(0)+½v·Σ^{−1}v−κ₄(v)+O(|v|⁶) with a form κ₄ of degree 4, κ₄(v) ≥ c|v|⁴, c = c(β) > 0. By (1.4), for T^{3/4} ≪ |z| ≪ T^{5/6}, ⟨Z^{z,T}_{0,0}⟩ divided by the Gaussian a(0)e^{Tλ(0)}𝔤_{TΣ}(z) of (1.5) is exp(Tκ₄(z/T)(1+o(1))), which tends to ∞. No other Gaussian kernel const·𝔤_{TΣ′}(z) does better, since for |z| = O(√T) only Σ′ = Σ is possible. So "Z = p(Z^∞Z_{−∞}+δ)" holds with p = ⟨Z⟩, with p = const·𝔤_{TΣ} for |y−x| = o((t−s)^{3/4}) (symmetric case), and not with a Gaussian p for all σ < 1.

### 7.2 Bearing on N215

The source asks for a formula in the fully continuous case and says that one "would need to assume that the correlations of the disorder field … are decaying sufficiently fast". The theorem gives it for all small β, all σ < 1, with a polynomial rate, for two natural readings of "sufficiently fast": finite range in time with decorrelation in space faster than |x|^{−2} (general law), and exponential decay in time and decay faster than |x|^{−2} in space (Gaussian law). Fields that are white in time were treated before (N215, `targets/continuous-factorization/`, `targets/polymer-factorization-poisson/`).
*Open:* non-Gaussian fields with an infinite range in time; Gaussian fields with polynomial decay in time; larger β (the L² region, weak disorder); optimal exponents.

## 8. Literature

*Searches (22 December 2026, 02:10–02:30 PT):* about 25 queries of the arXiv interface (polymer/heat equation/Anderson with time-correlated, coloured, space-time correlated noise; local limit theorem; factorization formula; stretched polymers), four web searches; the two 2026 preprints of Hurth, Khanin and Navarro Lameda; the introductions and main theorems of the papers below. *No factorization formula or point-to-point local limit theorem for noise that is correlated in time was found.*

- Source: T. Hurth, K. Khanin, B. Navarro Lameda, F. Nazarov, J. Stat. Phys. 190 (2023), Paper No. 165 (lattice, i.i.d.); arXiv:2605.09377 (lattice, continuous time, independent Wiener processes).
- Y. Gu, L. Ryzhik, O. Zeitouni, Comm. Math. Phys. 363 (2018), 351–388, arXiv:1710.00344: Gaussian noise of finite range in space-time, small β, d ≥ 3; Markov chain for the annealed path measure, effective diffusivity, Edwards–Wilkinson limit. A. Dunlap, Y. Gu, L. Ryzhik, O. Zeitouni, Arch. Ration. Mech. Anal. 242 (2021), 827–873, arXiv:1808.07557, Theorem 1.1: for such noise the solution with constant data converges in L² to a space-time stationary solution; Theorem 1.3: pointwise approximation for macroscopic smooth data. So for class G with a compactly supported covariance of product form the existence of the limit in (B), θ = 0, is known. Point-to-point functions are not treated.
- C. Mukherjee, Ann. Appl. Probab. 32 (2022), no. 3, arXiv:1706.09345: central limit theorem for the annealed path measures. Local limit theorems for such measures: not found; the method of Section 4 (renewal structure, one simple pole, Fourier inversion) is standard, e.g. for Ornstein–Zernike asymptotics.
- White noise in time: C. Cosco, S. Nakajima, M. Nakashima, Stochastic Process. Appl. 151 (2022), Theorem B.1; Poisson environment: V. Vargas, Ann. Inst. H. Poincaré 42 (2006), Theorem 2.9. S. Junk, H. Lacoin, arXiv:2611.02998 (lattice, i.i.d., weak disorder).
- J. Chen, arXiv:2412.14712: lattice polymers in Markovian fields correlated in time; free energy, localization; no local limit theorem. S. Kotitsas, arXiv:2405.01519: d = 2, time-correlated Gaussian noise, Edwards–Wilkinson fluctuations.
- H. Lacoin, Ann. Probab. 39 (2011), 139–175, Theorem 1.2: spatial covariance |x|^{−q}, white in time; q = 2 is the threshold.

*Verdict:* (C), (D) and (1.4) for fields correlated in time: NEW AS FAR AS WE CAN TELL. (B) for θ = 0: known for a part of class G. Method: second moments of two replicas and removal of the middle part are due to Sinai and Vargas; the exact expansion (3.5) and the use of tilts in place of shear invariance are ours as far as we can tell (cluster expansions of this kind are standard in statistical mechanics).

## 9. Steps to attack

1. Lemma 3 (identity (3.5)), in particular the last block of the free regions in class F and partial presence. Exact numerical test: `code_A/check_two_types.py`.
2. Lemma 4(b): the decay in the distance of the replicas survives together with the small factor (interpolation).
3. Proposition 6(b): words with one letter, high frequencies, the constant c₄.
4. Proposition 13: the same constant 𝒢𝒢̂ in ⟨X²⟩, ⟨XY⟩, ⟨Y²⟩ (types of the free regions), and the bound for the families that are not good.
5. Uniformity in h ∈ [1,2] and Lemma 7.

## 10. Proposed sheet text

```latex
\subsection*{Fields that are correlated in time}
Let $d\ge3$ and let $\xi(t,x)$, $(t,x)\in\R\times\R^d$, be a jointly measurable random field whose law is invariant under translations. Put
$Z^{y,t}_{x,s}=p_{t-s}(y-x)\,\E^{y,t}_{x,s}\exp(\beta\int_s^t\xi(r,B_r)\,dr)$. We consider two classes.
\begin{itemize}
\item[\textup{(F)}] The field has a finite range of dependence in time, $\langle e^{\beta_0|\xi(0,0)|}\rangle<\infty$ for some $\beta_0>0$, and it decorrelates in space faster than $|x|^{-2}$: for some $q>2$ the covariance of
$e^{\beta\int_S\xi(r,\omega_r)dr}$ and $e^{\beta\int_{S'}\xi(r,\omega'_r)dr}$, $S,S'\subset[0,n]$, is at most $C_0^n\ell^{-q}$ for small $\beta$ if the paths $\omega,\omega'$ are separated by a slab of width $\ell\ge1$. (This holds for fields of finite range in space, for fields that are strongly mixing in space with a rate $\ell^{-q'}$, $q'>2$, and for shot noise with a kernel of compact support in time and fast decay in space.)
\item[\textup{(G)}] The field is Gaussian and $|\langle\xi(0,0)\xi(t,x)\rangle|\le C_0e^{-c_0|t|}(1+|x|)^{-q}$ with some $q>2$.
\end{itemize}
Let $Z^\infty_{x,s}$ and $Z^{y,t}_{-\infty}$ be the $L^2$ limits, as $T\to\infty$, of $\int Z^{y,s+T}_{x,s}dy$ and $\int Z^{y,t}_{x,t-T}dx$ divided by their means.
\begin{theorem*}
Let $\xi$ belong to \textup{(F)} or \textup{(G)}. There is $\beta_1>0$ such that for $|\beta|\le\beta_1$ these limits exist, and there are $m\in\R^d$ and a positive definite matrix $\Sigma$, close to $0$ and $I$ for small $\beta$, with the following properties.
\begin{itemize}
\item[\textup{(1)}] For every $\sigma<1$ there are $\vartheta>0$ and $C$ with
\[
Z^{y,t}_{x,s}=\langle Z^{y,t}_{x,s}\rangle\bigl(Z^\infty_{x,s}Z^{y,t}_{-\infty}+\delta^{y,t}_{x,s}\bigr),\qquad\langle|\delta^{y,t}_{x,s}|\rangle\le C(t-s)^{-\vartheta}
\]
for all $t-s\ge1$ and $|y-x-m(t-s)|\le(t-s)^\sigma$. The error tends to $0$ in the whole range $|y-x-m(t-s)|=o(t-s)$.
\item[\textup{(2)}] $\langle Z^{y,t}_{x,s}\rangle=(1+o(1))\,a\,e^{\lambda(t-s)}\,\mathfrak g_{(t-s)\Sigma}\bigl(y-x-m(t-s)\bigr)$ with constants $a>0$, $\lambda\in\R$, as $t-s\to\infty$, uniformly for $|y-x-m(t-s)|=o((t-s)^{2/3})$; $\mathfrak g_M$ is the centred Gaussian density with covariance $M$.
\end{itemize}
If the law of $\xi$ is invariant under $x\mapsto-x$ or under $t\mapsto-t$, then $m=0$, and in \textup{(2)} the exponent $\frac23$ can be replaced by $\frac34$. In general it cannot be replaced by any number larger than $\frac34$.
\end{theorem*}
\noindent\emph{Proof in brief.} Cut time into blocks of length about $1$ and write the weight of a path $\omega$ in the block $k$ as $\varphi_k(1+\eta_k)$, $\langle\eta_k\rangle=0$. The $\eta_k$ are $O(\beta)$ in every $L^p$, and those of blocks that are not neighbours are independent. So $\langle\prod_k(1+\eta_k)\rangle$ is a sum over families of separated runs of blocks with weights $O(\beta)^{n}$ for runs of length $n$. This is a renewal structure; its generating function has one simple pole, and Fourier inversion gives the local limit theorem (2), also with an exponential tilt $e^{\theta\cdot(y-x)}$. For two paths $\omega,\omega'$ compare the mean of the product with the product of the means: the difference is carried by runs in which the two paths interact; their weights are $O(\beta)^n$ and decay in the distance of the paths, and between them the two paths have exactly the product of their annealed weights. For $d\ge3$ and decay faster than $|x|^{-2}$ the sum over all interacting runs converges, and runs far from both end points contribute little. So $\langle X^2\rangle$, $\langle XY\rangle$, $\langle Y^2\rangle$ have the same limit, with a power rate, for $X=Z^{y,t}_{x,s}/\langle Z^{y,t}_{x,s}\rangle$ and $Y$ the product of the point-to-line functions, tilted by the velocity $(y-x)/(t-s)$, on two short time windows at the ends. The tilt replaces the shear invariance of white noise; removing it costs a power of the velocity. For Gaussian fields the annealed weights are explicit, and one expands in pairs of blocks in place of runs.

\emph{Credit.} For Gaussian noise of finite range in space-time and small $\beta$, the annealed path measure and the limit $Z^{y,t}_{-\infty}$ were studied by Gu, Ryzhik and Zeitouni and by Dunlap, Gu, Ryzhik and Zeitouni; the central limit theorem for the annealed measure is also due to Mukherjee. The scheme for the point-to-point function is that of Sinai and Vargas. New as far as we can tell: the factorization for fields that are correlated in time, and (2). The condition $q>2$ is natural: for Gaussian noise that is white in time with spatial covariance of order $|x|^{-q}$, $q<2$, Lacoin proved strong disorder for all $\beta\ne0$.

\emph{What remains open:} fields that are not Gaussian and only mixing in time; polynomial decay in time; larger $\beta$.
```
Bibliography: Y. Gu, L. Ryzhik, O. Zeitouni, *The Edwards–Wilkinson limit of the random heat equation in dimensions three and higher*, Comm. Math. Phys. 363 (2018), 351–388, arXiv:1710.00344. A. Dunlap, Y. Gu, L. Ryzhik, O. Zeitouni, *The random heat equation in dimensions three and higher: the homogenization viewpoint*, Arch. Ration. Mech. Anal. 242 (2021), 827–873, arXiv:1808.07557. C. Mukherjee, *Central limit theorem for Gibbs measures on path spaces including long range and singular interactions and homogenization of the stochastic heat equation*, Ann. Appl. Probab. 32 (2022), no. 3, arXiv:1706.09345. H. Lacoin, *Influence of spatial correlation for directed polymers*, Ann. Probab. 39 (2011), 139–175, arXiv:0912.3732.

---

## Errata after the audit (22 December 2026)

The text above is unchanged. No statement of the theorem changes, except that the exponents can be improved (E6).

- **E1** (Proposition 13, (ii) Case 2 and (iii) Case 2). The free region G₁ between J₁ and the right chain has to be integrated as well, which costs a constant, and the lengths g₀, g₁ are not determined by the other data. So the remaining sum is at most CN, not C. The contributions are at most CN^{d+1}e^{−c₂N/2} in (ii) and CN^{d/2+2}e^{−c₂N/16} in (iii).
- **E2** (Section 7.1). "No other Gaussian kernel" also holds if the constant and the matrix Σ′ depend on T. Let σ ∈ (3/4,5/6), e a unit vector, z = ρT^σe with ρ = 1 and ρ = ½, α_T = ½T^{2σ−1}e·(Σ^{−1}−Σ′_T^{−1})e and β_T = T^{4σ−3}κ₄(e). If const_T·𝔤_{TΣ′_T}(z) = (1+o(1))⟨Z^{z,T}_{0,0}⟩ uniformly for |z| ≤ T^σ, then, after division by the values at z = 0, ρ²α_T−ρ⁴β_T → 0 for both ρ. So β_T → 0, but β_T → ∞.
- **E3** (Section 1.1). Z^{y,t}_{x,s} and the limits are defined almost surely for each fixed pair of end points; nothing is claimed for all end points at once. Positivity of the limits is not claimed.
- **E4** (Section 8). Add: T. Hurth, K. Khanin, B. Navarro Lameda, arXiv:2605.23222, remark 3 after Theorem 3 (they say, without proof, that independence in x and whiteness in t are technical conditions); D. Ioffe, Y. Velenik, Ann. Probab. 40 (2012), 714–742 (annealed renewal structure and second moments of two paths for stretched polymers); C. Boldrighini, R. A. Minlos, A. Pellegrinotti, Markov Process. Related Fields 8 (2002), 81–105 (lattice polymers in an environment that is Markov in time, d ≥ 3, small randomness: almost sure central limit theorem; only the abstract was read); V. Betz, H. Spohn, Probab. Theory Related Fields 131 (2005), 459–478; S. Polzer, Lett. Math. Phys. 113 (2023) (renewal approach for path measures of this kind). For (B) with θ = 0 also the rate T^{−(d−2)/4} in L² is in Dunlap–Gu–Ryzhik–Zeitouni, Theorem 1.1.
- **E5** (Sections 1.3, 7). The heat kernel itself, multiplied by constants that depend on t−s, cannot be used either: in the example of Section 7.1 ∇²Ψ(0) is negative definite, so Σ = I+β²∇²Ψ(0)+O(β⁴) ≠ I, and by (1.5) and (D) the formula with c_Tp_T would fail at y = x or at |y−x| = √T. In general m ≠ 0: for ξ(t,x−tw), ξ the field of Section 7.1, one has m = −β²∇Ψ(w)+O(β⁴).
- **E6** (better exponents; from the blind reconstruction, Sections 4, 6, 7 there; checked by the auditor; valid for all three classes). Let γ₁ = min{γ,1}. **(C) holds with ϑ₀ = γ₁/2; Proposition 12 and (D) hold with ϑ₁ = γ₁ if γ ≠ 1, and with every ϑ₁ < 1 if γ = 1.** The steps, in the notation of this file:
 (a) For real |θ| ≤ τ/4, g ≥ 1 and ζ = z−g∇λ_h(θ), for all types: k^θ_g(z) ≤ Cg^{−d/2}exp(−c min{|ζ|²/g,|ζ|}). Indeed k^θ_g(z) = (Λ_h(θ+σe)/Λ_h(θ))^ge^{−σe·z}k^{θ+σe}_g(z) ≤ Cg^{−d/2}e^{−σe·ζ+C₂σ²g} for unit vectors e and 0 ≤ σ ≤ τ/4; take e = ζ/|ζ|, σ = min{|ζ|/(2C₂g),τ/4}.
 (b) In place of Lemma 10: Σ_{j≤ℓ}∫|F_j|(|z₁−j∇λ_h(θ)|⁴+|z₁′−j∇λ_h(θ)|⁴+j²) ≤ Cℓ^{2−γ₁}, and for a large constant K and θ = θ′ the bound Σ_{j≥ℓ}∫|F_j| ≤ Cℓ^{−γ} remains true with the additional factor exp(2(|z₁−j∇λ_h(θ)|+|z₁′−j∇λ_h(θ)|)/√(j+K)). Write the deviation as the sum of the deviations of the at most 2m pieces and use (a); the same for right chains.
 (c) Proposition 13. Expand ⟨(X−Y)²⟩ = ⟨X²⟩−2⟨XY⟩+⟨Y²⟩ at once. Outside the middle free region of a good family the factors of X and Y are the same, and the chains are symmetric in the two replicas. So the good families contribute Σ_{j,j′≤L}∬F_j(dz₁,dz₁′)F̂_{j′}(dz₂,dz₂′)(P_X−P_Y)(z₁,z₂)(P_X−P_Y)(z₁′,z₂′), where P_X, P_Y are the factors of one path in this region. By (5.4), with (j+j′)/N in place of L/N, both are a^{[j′]}/a+O(N^{−1/2}+(j+j′)/N+(|z̃₁|²+|z̃₂|²)/N). By (b) the sum is O(N^{−1}+N^{−2}L^{2−γ₁}). With L = ⌊N/32⌋: ⟨(X−Y)²⟩ ≤ CN^{−γ₁}, and (C) follows with (B) for windows of length Mh, M = 2L.
 (d) Proposition 12. Let |θ| be small and N = ⌈|θ|^{−2}⌉, h = 1. In the expansion of ⟨(Z_N^{(θ)}−Z_N)²⟩ the family without intervals contributes (1−1)² = 0. After a left chain of length j the integration over the rest of one path gives a factor of modulus at most C|θ|√(j+K)exp(2|z₁−j∇λ(0)|/√(j+K)), by Proposition 6(a) and λ(ϑ)−λ(0)−ϑ·∇λ(0) = O(|ϑ|²), as |θ|²N is bounded. By (b) ⟨(Z_N^{(θ)}−Z_N)²⟩ ≤ C|θ|²(1+Σ_{k≤N}k^{−γ}), and by (B) the distance to the limits is at most CN^{−γ/2} = C|θ|^γ. ∎
 So ⟨|δ^{y,t}_{x,s}|⟩ ≤ C(T^{−1/2}+|v−m|)^{γ₁} for γ ≠ 1. For decay faster than |x|^{−d} and d = 3: γ₁ = 1/2.
