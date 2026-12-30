Curated by Paata Ivanisvili

# N013: testing conditions for almost intertwiners of finite rank (a matrix two-weight T1 theorem for the Cauchy transform)

Constructor S. Started Tuesday 29 December 2026, 7:57 PM PT.

**Status line.** PROVED (complete proof below, Sections 2-8; no audit yet). For every rank r < ∞ the commutator equation XU₁ − U₂X = BA* has a bounded solution X if and only if the two matrix spectral measures satisfy the matrix Poisson-A₂ condition and T_ρ, T_ρ* are bounded, uniformly in ρ < 1, on indicators of arcs times vector polynomials of degree ≤ 1. The least norm of X is comparable with the sum of the three constants, with constants that depend only on r. Not claimed: that the polynomials can be replaced by constant vectors if r ≥ 2; that A₂ follows from the tests; independence of r; anything for commutators of infinite rank.

## 1. Setting and claims

**Matrix measures.** 𝕋 is the unit circle, |I| the normalized length of an arc I (|𝕋| = 1). *Arc* means a half-open arc {e^{2πit} : a ≤ t < b}, 0 < b − a ≤ 1; 𝕋 itself is an arc. An r×r *matrix measure* σ is a countably additive map from the Borel sets of 𝕋 to the positive semidefinite complex r×r matrices. For bounded Borel f: 𝕋 → ℂʳ put ‖f‖_σ² = ∫⟨dσ f, f⟩; L²(σ) is the corresponding Hilbert space (functions with ‖f‖_σ = 0 are identified with 0). P_z[σ] = ∫ (1−|z|²)|ζ−z|⁻² dσ(ζ), |z| < 1.

**The operators.** Let σ, w be r×r matrix measures and 0 < ρ < 1. Put
  T_ρ f(ξ) = ∫ dσ(ζ) f(ζ) / (ξ − ρζ),  T_ρ: L²(σ) → L²(w);  T_ρ* g(ζ) = ∫ dw(ξ) g(ξ) / (ξ̄ − ρζ̄).
Both are bounded for fixed ρ (the kernel is bounded by (1−ρ)⁻¹).

**Three constants.**
  𝒜 = sup_{|z|<1} ‖P_z[σ]^{1/2} P_z[w]^{1/2}‖  (matrix Poisson-A₂),
  𝔗_ρ = sup ‖T_ρ(1_I p)‖_w / ‖1_I p‖_σ over arcs I and p(ζ) = e₀ + ζ̄e₁, e₀, e₁ ∈ ℂʳ,
  𝔗_ρ* = sup ‖T_ρ*(1_I p)‖_σ / ‖1_I p‖_w over arcs I and p(ξ) = e₀ + ξe₁, e₀, e₁ ∈ ℂʳ
(only nonzero denominators; sup ∅ = 0).

> **Theorem 1.** For every r there is C(r) such that for all r×r matrix measures σ, w and all 0 < ρ < 1
>   ‖T_ρ‖_{L²(σ)→L²(w)} ≤ C(r)(𝒜 + 𝔗_ρ + 𝔗_ρ*).
>
> **Theorem 2.** Let U₁, U₂ be unitary operators on Hilbert spaces H₁, H₂, 1 ≤ r < ∞, A: ℂʳ → H₁, B: ℂʳ → H₂ linear, and let M_A(E) = A*1_E(U₁)A, M_B(E) = B*1_E(U₂)B. Put σ = M_A, w = M_B. The following are equivalent:
> (a) there is a bounded X: H₁ → H₂ with XU₁ − U₂X = BA*;
> (b) 𝒜 < ∞ and sup_{0<ρ<1}(𝔗_ρ + 𝔗_ρ*) < ∞.
> If they hold, the least norm m of these X satisfies 𝒜 + sup_ρ 𝔗_ρ + sup_ρ 𝔗_ρ* ≤ 6m and m ≤ C(r)(𝒜 + sup_ρ 𝔗_ρ + sup_ρ 𝔗_ρ*).

No assumption on the spectra: absolutely continuous, singular continuous parts and atoms are allowed, also common atoms; see Section 9.

**Claim ledger.** Theorem 1 [proved, Sections 3-8]. Theorem 2 [proved: necessity 2.3, sufficiency 2.4]. Lemmas 1-6, Propositions 7, 8 [proved]. For r = 1: tests on indicators suffice [proved in 9.2 in brief; known]. Numerical sanity checks only for errors: the inequalities of Lemmas 1-3 on random matrix trees, and ‖T_ρ‖/(𝒜+𝔗_ρ+𝔗_ρ*) ≤ 0.45 in 72 random examples with r = 2 [numerical, not used].

**Outline.** (1) X exists iff the operators Σ_k ρᵏU₂^{−k−1}BA*U₁ᵏ are bounded uniformly in ρ, and these are unitarily equivalent to T_ρ (Section 2). (2) Two random dyadic grids, good arcs; cancellation against the functions 1_J(e₀+ξe₁) (Sections 4, 8). (3) The main sum is Σ_{P⊇Q} a_{P,Q}f_P, where f_P is the coefficient vector of the projection of f onto the affine functions on P. For scalar measures Li, Shen, Volberg and Wick (arXiv:2612.32079) sum it with stopping arcs, chosen by comparing σ(P) with m_P = Σ_{A⊇P}(|P|/|A|)²σ(A). For matrices this comparison depends on the direction and is not available. Instead we write f_P = g_P + y_P with the *Poisson average* g_P, the minimizer of c ↦ Σ_{A⊇P}(|P|/|A|)²‖1_A(f − c)‖². Three lemmas, all proved by telescoping a minimum of quadratic forms over the tree (Section 5), replace the stopping arcs: Σ_P⟨m_P(g_P − g_{P̂}), g_P − g_{P̂}⟩ ≤ ‖f‖²; a Carleson embedding for g_P; a Carleson embedding for y_P that has to be tested only on f = 1_S·(affine).

## 2. Reduction to T_ρ, and the necessity

**2.1.** For 0 < ρ < 1 let Y_ρ = Σ_{k≥0} ρᵏ U₂^{−k−1} BA* U₁ᵏ (norm convergent). Then
  U₂Y_ρ − ρY_ρU₁ = BA*,  (2.1)
because U₂Y_ρ = BA* + Σ_{k≥1}ρᵏU₂^{−k}BA*U₁ᵏ = BA* + ρY_ρU₁.

*If sup_ρ‖Y_ρ‖ = L < ∞*, let Y be a cluster point of Y_ρ, ρ → 1, in the weak operator topology (balls of B(H₁,H₂) are weakly compact). By (2.1) U₂Y − YU₁ = BA*, so X = −Y solves XU₁ − U₂X = BA*, and ‖X‖ ≤ L.

*If X is bounded and XU₁ − U₂X = BA**, then Y_ρ = Σ_{k≥0}ρᵏ(U₂^{−k−1}XU₁^{k+1} − U₂^{−k}XU₁ᵏ) = −X + ((1−ρ)/ρ)Σ_{k≥1}ρᵏU₂^{−k}XU₁ᵏ, hence ‖Y_ρ‖ ≤ ‖X‖ + ((1−ρ)/ρ)(ρ/(1−ρ))‖X‖ = 2‖X‖.

So (a) of Theorem 2 holds iff sup_ρ‖Y_ρ‖ < ∞, and m ≤ sup_ρ‖Y_ρ‖ ≤ 2m.

**2.2. ‖Y_ρ‖ = ‖T_ρ‖.** For a trigonometric polynomial f = Σζᵏe_k with e_k ∈ ℂʳ let J_Af = Σ_kU₁ᵏAe_k. By the spectral theorem ‖J_Af‖² = ∫⟨dM_A f, f⟩, so J_A extends to an isometry of L²(M_A) onto the closed span 𝒵_A of {U₁ᵏAe : k ∈ ℤ, e ∈ ℂʳ} (trigonometric polynomials are dense in L²(M_A), see 4.1). 𝒵_A reduces U₁ and contains ran A, so A*U₁ᵏ = 0 on 𝒵_A^⊥; on 𝒵_A we have A*U₁ᵏJ_Af = ∫ζᵏdM_A(ζ)f(ζ). In the same way J_B: L²(M_B) → H₂, ran J_B ⊇ {U₂^{−k−1}Be}, and J_B*U₂^{−k−1}Be = ξ^{−k−1}e. Hence Y_ρ vanishes on 𝒵_A^⊥, has its range in 𝒵_B, and
  J_B*Y_ρJ_Af(ξ) = Σ_kρᵏξ^{−k−1}∫ζᵏdM_A(ζ)f(ζ) = ∫dM_A(ζ)f(ζ)/(ξ − ρζ) = T_ρf(ξ).

**2.3. Necessity in Theorem 2.** Let X be bounded with XU₁ − U₂X = BA*. By 2.1 and 2.2, ‖T_ρ‖ ≤ 2‖X‖, so 𝔗_ρ, 𝔗_ρ* ≤ 2‖X‖ for all ρ. For |z| < 1 the operators C_i = (1 − z̄U_i)(U_i − z)^{−1} are unitary, and (1−|z|²)(U_i − z)^{−1} = C_i + z̄, since 1 − z̄U_i = (1−|z|²) − z̄(U_i − z). From XU₁ − U₂X = X(U₁−z) − (U₂−z)X we get
  (1−|z|²)(U₂−z)^{−1}BA*(U₁−z)^{−1} = (C₂+z̄)X − X(C₁+z̄) = C₂X − XC₁.
The left side is G₂G₁* with G₂ = (1−|z|²)^{1/2}(U₂−z)^{−1}B, G₁ = (1−|z|²)^{1/2}(U₁*−z̄)^{−1}A, and G₁*G₁ = P_z[M_A], G₂*G₂ = P_z[M_B]. As ‖G₂G₁*‖ = ‖(G₂*G₂)^{1/2}(G₁*G₁)^{1/2}‖, we get ‖P_z[M_B]^{1/2}P_z[M_A]^{1/2}‖ ≤ 2‖X‖, that is, 𝒜 ≤ 2‖X‖. Altogether 𝒜 + sup𝔗_ρ + sup𝔗_ρ* ≤ 6‖X‖.

**2.4. Sufficiency.** Theorem 1 with σ = M_A, w = M_B gives sup_ρ‖Y_ρ‖ = sup_ρ‖T_ρ‖ ≤ C(r)(𝒜 + sup𝔗_ρ + sup𝔗_ρ*), and 2.1 gives X with this bound. So Theorem 2 follows from Theorem 1, which is proved in Sections 3-8.

## 3. Conventions and consequences of A₂

From now on σ, w, r, ρ are fixed, T = T_ρ, 𝔗 = 𝔗_ρ, 𝔗* = 𝔗_ρ*, and 𝒜 + 𝔗 + 𝔗* < ∞. C denotes absolute constants, C_r constants that depend only on r. For a positive semidefinite matrix M and a vector c we write M[c] = ⟨Mc, c⟩. d(ξ,ζ) ∈ [0,½] is the normalized arc distance on 𝕋, so 4d(ξ,ζ) ≤ |ξ−ζ| ≤ 2πd(ξ,ζ). c_I is the centre of the arc I.

(3.1) *If 0 ≤ X ≤ X′ and 0 ≤ Y ≤ Y′, then ‖X^{1/2}Y^{1/2}‖ ≤ ‖X′^{1/2}Y′^{1/2}‖.* Indeed ‖X^{1/2}Y^{1/2}‖² = ‖X^{1/2}YX^{1/2}‖ ≤ ‖X^{1/2}Y′X^{1/2}‖ = ‖Y′^{1/2}XY′^{1/2}‖ ≤ ‖Y′^{1/2}X′Y′^{1/2}‖. Also ‖X^{1/2}Y^{1/2}‖² ≤ tr(XY) ≤ r‖X^{1/2}Y^{1/2}‖².

(3.2) *For every arc S:* tr( w(S) ∫ dσ(ζ)/(|S|+d(ζ,c_S))² ) ≤ C_r𝒜². Let first |S| ≤ ½ and z = (1−|S|)c_S. Then 1−|z|² ≥ |S| and |ζ−z| ≤ 2πd(ζ,c_S)+|S|, so (1−|z|²)|ζ−z|⁻² ≥ c|S|/(|S|+d(ζ,c_S))² for all ζ ∈ 𝕋, and this is ≥ c′/|S| on S. Hence P_z[w] ≥ (c′/|S|)w(S), P_z[σ] ≥ c|S|∫dσ/(|S|+d(·,c_S))², and (3.1) gives the claim. If |S| > ½, take z = 0: P₀[w] = w(𝕋) ≥ w(S) and P₀[σ] = σ(𝕋) ≥ ¼∫dσ/(|S|+d)².

(3.3) *If S, S′ are contained in an arc G, then tr(w(S)σ(S′)) ≤ tr(w(G)σ(G)) ≤ C_r𝒜²|G|².* Apply (3.2) to G and use d(ζ,c_G) ≤ |G| on G.

(3.4) *Vectors.* Let E ⊂ 𝕋 be a Borel set, ψ a bounded Borel function on E and u ∈ L²(σ). The vector v = ∫_E ψ dσ u ∈ ℂʳ satisfies |⟨v,e⟩| ≤ sup_E|ψ| ‖1_E u‖_σ σ(E)[e]^{1/2} for e ∈ ℂʳ. Hence v = σ(E)^{1/2}v′ with |v′| ≤ sup_E|ψ| ‖1_Eu‖_σ, and for every positive semidefinite W
  |W^{1/2}v| ≤ ‖W^{1/2}σ(E)^{1/2}‖ sup_E|ψ| ‖1_Eu‖_σ.
The same holds for w in place of σ.

## 4. Grids, projections, good arcs

**4.1. Projections.** For ω ∈ [0,1) let 𝒟 = 𝒟^ω be the dyadic grid with 𝒟₀ = {𝕋} and 𝒟_j = {e^{2πit} : ω+k2^{−j} ≤ t < ω+(k+1)2^{−j}}, 0 ≤ k < 2ʲ. For P ∈ 𝒟, P ≠ 𝕋, P̂ is the parent; ch_i(P) is the set of the arcs of 𝒟 in P of length 2^{−i}|P|. For A ⊇ P in 𝒟, |P|/|A| is a power of 2. Let 𝒟′ = 𝒟^{ω′} be a second grid; 𝒟 is used for σ and 𝒟′ for w.

For I ∈ 𝒟 let Π_I f be the orthogonal projection of f ∈ L²(σ) onto {1_I(e₀+ζ̄e₁) : e₀,e₁ ∈ ℂʳ}, Π_j = Σ_{I∈𝒟_j}Π_I and Δ_I = Σ_{C∈ch_1(I)}Π_C − Π_I. For J ∈ 𝒟′ let Π′_J, Π′_j, Δ′_J be defined in the same way in L²(w) with {1_J(e₀+ξe₁)}. Since 1_Ip = Σ_{C∈ch_1(I)}1_Cp, we have Π_iΠ_j = Π_{min(i,j)}; the Δ_I are orthogonal projections, mutually orthogonal and orthogonal to ran Π₀, Δ_If = 1_IΔ_If, on each child C of I the function Δ_If is of the form 1_C(e₀+ζ̄e₁), and
  Δ_I(1_I(e₀+ζ̄e₁)) = 0, Δ′_J(1_J(e₀+ξe₁)) = 0.  (4.1)
For continuous f, ‖f−Π_jf‖_σ ≤ ‖f−Σ_{I∈𝒟_j}1_If(c_I)‖_σ ≤ (tr σ(𝕋))^{1/2} sup{|f(ζ)−f(ζ′)| : d(ζ,ζ′) ≤ 2^{−j}}. Continuous functions (hence trigonometric polynomials) are dense in L²(σ), because ‖f‖_σ² ≤ ∫|f|²d tr σ. So Π_jf → f in L²(σ) for every f, uniformly in ω; the same holds for w.

**4.2. Good arcs.** Fix γ = 1/6 and an integer κ ≥ 6, which will be an absolute constant; let U = 2^{−κ/2}. An arc J ∈ 𝒟′_{j+κ}, j ≥ 0, is *good* if for all 1 ≤ k ≤ j its distance (for d) to the set of the end points of the arcs of 𝒟_k is at least U2^{−γj−(1−γ)k}. All arcs of 𝒟′_i, i < κ, are called good. The good arcs of 𝒟 are defined in the same way with respect to 𝒟′. A good J ∈ 𝒟′_{j+κ} lies in exactly one arc P_k(J) of 𝒟_k, 0 ≤ k ≤ j; put Q(J) = P_j(J). So |Q(J)| = 2^κ|J|.

If ω is uniformly distributed and J ∈ 𝒟′_{j+κ} is fixed, the end points of 𝒟_k form a random translate of a set with spacing 2^{−k}; so
  P(J is not good) ≤ Σ_{k=1}^{j}2ᵏ(2^{−j−κ}+2U2^{−γj−(1−γ)k}) ≤ 2·2^{−κ}+2U/(1−2^{−γ}) =: δ_κ, and δ_κ → 0 as κ → ∞.  (4.2)

## 5. Poisson averages and two embedding lemmas

**5.1. Coordinates.** For c = (c₀,c₁) ∈ ℂʳ⊕ℂʳ = ℂ^{2r} let p_c(ζ) = c₀+ζ̄c₁ = V(ζ)c, and for Borel sets E let σ̂(E) = ∫_E V*dσV, a positive semidefinite 2r×2r matrix. Then
  σ̂(E)[c] = ‖1_Ep_c‖_σ², and ∫_E dσ p_c = ι*σ̂(E)c with ι: ℂʳ → ℂ^{2r}, ιe = (e,0),  (5.1)
because ι*V(ζ)* = 1. In particular ι*σ̂(E)ι = σ(E). Let 𝔛 = ran σ̂(𝕋) = (ker σ̂(𝕋))^⊥. As σ̂(E) ≤ σ̂(𝕋), all σ̂(E) vanish on ker σ̂(𝕋) and map into 𝔛; from now on they are regarded as operators on 𝔛, and all coefficient vectors c are taken in 𝔛 (every p_c coincides σ-a.e. with one p_{c′}, c′ ∈ 𝔛). Fix the grid 𝒟 and put for P ∈ 𝒟
  m̂_P = Σ_{A∈𝒟, A⊇P}(|P|/|A|)² σ̂(A), m̂_{𝕋̂} := 0.
Then m̂_P ≥ |P|²σ̂(𝕋) is invertible on 𝔛, and m̂_P = σ̂(P)+¼m̂_{P̂} for all P ∈ 𝒟. Put
  Y_P = 1 − m̂_P^{−1}σ̂(P) = ¼m̂_P^{−1}m̂_{P̂} (so Y_𝕋 = 0).  (5.2)

**5.2. Averages.** Fix P₀ ∈ 𝒟 and φ ∈ L²(σ) with φ = 0 off P₀. In this section P, S, Q, A denote arcs of 𝒟 contained in P₀ (unless we say A ⊇ P₀). Let φ_P ∈ 𝔛 be a vector with Π_Pφ = 1_Pp_{φ_P} (unique modulo ker σ̂(P); one choice is fixed). Then σ̂(P)φ_P = ∫_PV*dσφ, and for c ∈ 𝔛
  ‖1_P(φ−p_c)‖_σ² = ‖1_P(φ−p_{φ_P})‖_σ² + σ̂(P)[φ_P−c].  (5.3)
Let
  J_P(c) = Σ_{P⊆A⊆P₀}(|P|/|A|)²‖1_A(φ−p_c)‖_σ² + (|P|/|P̂₀|)² m̂_{P̂₀}[c],
where the last term is absent if P₀ = 𝕋. This is a quadratic function of c with the leading part m̂_P[c]. Its minimizer is
  g_P = m̂_P^{−1}Σ_{P⊆A⊆P₀}(|P|/|A|)²σ̂(A)φ_A;  (5.4)
put g_{P̂₀} := 0 and, for all P ⊆ P₀,
  δ_P = g_P − g_{P̂}, y_P = φ_P − g_P.
From (5.4), m̂_Pg_P = σ̂(P)φ_P+¼m̂_{P̂}g_{P̂}. Subtracting m̂_Pg_{P̂} = σ̂(P)g_{P̂}+¼m̂_{P̂}g_{P̂} we get
  m̂_Pδ_P = σ̂(P)(φ_P−g_{P̂}), y_P = (φ_P−g_{P̂})−δ_P = Y_P(φ_P−g_{P̂}).  (5.5)

**Lemma 1.** Σ_{P⊆P₀}m̂_P[δ_P] ≤ ‖φ‖_σ².

*Proof.* Let V(P) = min J_P = J_P(g_P); then J_P(c) = V(P)+m̂_P[c−g_P]. Let C be a child of P. By definition J_C(c) = ‖1_C(φ−p_c)‖²+¼J_P(c). Take c = g_P and sum over the two children:
  Σ_CV(C)+Σ_Cm̂_C[δ_C] = ‖1_P(φ−p_{g_P})‖²+½V(P).
Moreover V(P) = ‖1_P(φ−p_{g_P})‖²+Z(P), where Z(P) = ¼J_{P̂}(g_P) for P ≠ P₀ and Z(P₀) = ¼m̂_{P̂₀}[g_{P₀}] ≥ 0. So Σ_CV(C)+Σ_Cm̂_C[δ_C] = (3/2)V(P)−Z(P). Let 𝒱_j, 𝒵_j, 𝒮_j be the sums of V(P), Z(P), m̂_P[δ_P] over P ∈ ch_j(P₀). Then 𝒮_{j+1} = 𝒱_j−𝒱_{j+1}+(½𝒱_j−𝒵_j), and 𝒵_{j+1} ≥ ½𝒱_j, because Z(C) = ¼J_P(g_C) ≥ ¼V(P). Hence 𝒮_{j+1} ≤ (𝒱_j−𝒱_{j+1})+(𝒵_{j+1}−𝒵_j), and
  Σ_{j=1}^{n}𝒮_j ≤ 𝒱₀−𝒱_n+𝒵_n−𝒵₀ ≤ 𝒱₀, since 𝒵_n ≤ 𝒱_n.
Finally 𝒮₀ = m̂_{P₀}[g_{P₀}] = J_{P₀}(0)−V(P₀) = ‖φ‖²−𝒱₀. Add and let n → ∞. ∎

**5.3. An elementary fact on polynomials.** There is C_r such that for every polynomial G: [0,1] → 𝓗 of degree ≤ 2r−1 with values in a Hilbert space 𝓗
  ‖G(0)‖² ≤ C_r∫₀¹ s‖G(s)‖²ds.  (5.6)
For 𝓗 = ℂ this is the equivalence of norms on a finite-dimensional space; in general G has values in a finite-dimensional space, and one adds the inequalities for the coordinates.

*Consequence.* Let 𝔜 be a space with dim 𝔜 ≤ 2r, let X₀, X₁ be positive semidefinite operators on 𝔜, X₀ invertible, X₁ ≤ X₀, let u ∈ 𝔜, c(s) = (X₀+sX₁)^{−1}u for 0 ≤ s ≤ 1, and let R: 𝔜 → 𝓗 be linear. Then
  ‖Rc(0)‖² ≤ C_r∫₀¹ s‖Rc(s)‖²ds.  (5.7)
Indeed let D₀ = X₀^{−1/2}X₁X₀^{−1/2}, 0 ≤ D₀ ≤ 1. By Cramer's rule G(s) = det(1+sD₀)Rc(s) = det(1+sD₀)RX₀^{−1/2}(1+sD₀)^{−1}X₀^{−1/2}u is a polynomial of degree ≤ 2r−1, and 1 ≤ det(1+sD₀) ≤ 4^r. Apply (5.6). (This device is due to Culiuc and Treil.)

**Lemma 2 (embedding for the Poisson averages).** Let n ≥ 0, and let Λ_P, P ∈ ⋃_{j≤n}ch_j(P₀) =: 𝒫_n, be positive semidefinite operators on 𝔛. Let B > 0, and suppose that for all S ∈ 𝒫_n
  L_S := Σ_{P∈𝒫_n, P⊆S}Λ_P ≤ B Σ_{A∈𝒟, A⊇S}(|S|/|A|)³σ̂(A).
Then Σ_{P∈𝒫_n}Λ_P[g_P] ≤ C_rB‖φ‖_σ².

*Proof.* We may assume B = ½. For P ∈ 𝒫_n put 𝓛_P = Σ_{P⊆A⊆P₀}(|P|/|A|)²L_A. If A′ ⊇ A ⊇ P, then (|P|/|A|)²(|A|/|A′|)³ = (|P|/|A′|)²|A|/|A′|, and Σ_{A⊆A′}|A|/|A′| ≤ 2 for a chain of dyadic arcs. So
  𝓛_P ≤ ½Σ_{A′⊇P}(|P|/|A′|)²σ̂(A′)Σ_{P⊆A⊆A′}|A|/|A′| ≤ m̂_P.  (5.8)
Let 0 < s ≤ 1, L_C := 0 for C ∈ ch_{n+1}(P₀), and for P ∈ 𝒫_{n+1}
  J_P^s(c) = Σ_{P⊆A⊆P₀}(|P|/|A|)²(‖1_A(φ−p_c)‖²+sL_A[c])+(|P|/|P̂₀|)²m̂_{P̂₀}[c].
For P ∈ 𝒫_n its minimizer is c_P(s) = (m̂_P+s𝓛_P)^{−1}m̂_Pg_P. Let V(P) = min J_P^s. For a child C of P ∈ 𝒫_n we have J_C^s(c) = ‖1_C(φ−p_c)‖²+sL_C[c]+¼J_P^s(c), and Σ_CL_C = L_P−Λ_P. Take c = c_P(s):
  Σ_CV(C) ≤ ‖1_P(φ−p_{c_P(s)})‖²+sL_P[c_P(s)]−sΛ_P[c_P(s)]+½V(P) = (3/2)V(P)−Z(P)−sΛ_P[c_P(s)],
where Z(P) = ¼J^s_{P̂}(c_P(s)) ≥ ¼V(P̂) for P ≠ P₀ and Z(P₀) ≥ 0. With the notation of the proof of Lemma 1, sΣ_{P∈ch_j(P₀)}Λ_P[c_P(s)] ≤ (𝒱_j−𝒱_{j+1})+(½𝒱_j−𝒵_j) for j ≤ n, and 𝒵_{j+1} ≥ ½𝒱_j for j+1 ≤ n+1 (for C ∈ ch_{n+1}(P₀) let c_C(s) be the minimizer of J_C^s and Z(C) = ¼J_P^s(c_C(s))). Adding over 0 ≤ j ≤ n gives as before
  s Σ_{P∈𝒫_n}Λ_P[c_P(s)] ≤ 𝒱₀−𝒱_{n+1}+𝒵_{n+1}−𝒵₀ ≤ 𝒱₀ ≤ J^s_{P₀}(0) = ‖φ‖_σ².
By (5.8) we can apply (5.7) with X₀ = m̂_P, X₁ = 𝓛_P, u = m̂_Pg_P, R = Λ_P^{1/2}; note c_P(0) = g_P. Hence ΣΛ_P[g_P] ≤ C_r∫₀¹sΣΛ_P[c_P(s)]ds ≤ C_r‖φ‖_σ². ∎

**Lemma 3 (embedding for y_P = φ_P − g_P).** Let P₀ = 𝕋, φ ∈ L²(σ), n ≥ 0, 𝒫_n = ⋃_{j≤n}𝒟_j. Let Λ_P, P ∈ 𝒫_n, be positive semidefinite operators on 𝔛 with Λ_P[c] = 0 for c ∈ ker σ̂(P). For P ∈ 𝒫_n and z ∈ 𝔛 let
  𝕃_P[z] = Σ_{Q∈𝒫_n, Q⊆P} Λ_Q[Y_QY_{Q̂}⋯Y_Pz]
(the product runs over the arcs of 𝒟 between Q and P). Let B > 0 and suppose that 𝕃_P ≤ Bσ̂(P) for all P ∈ 𝒫_n. Then Σ_{P∈𝒫_n}Λ_P[y_P] ≤ C_rB‖φ‖_σ².

*Proof.* We may assume B = 1. Let 𝕃_C = 0 for C ∈ 𝒟_{n+1}. By definition, for P ∈ 𝒫_n,
  𝕃_P[z] = Λ_P[Y_Pz]+Σ_{C∈ch_1(P)}𝕃_C[Y_Pz].  (5.9)
For P ∈ 𝒫_{n+1} put u_P = φ_P−g_{P̂} (g_{𝕋̂} = 0) and φ^P = 1_P(φ−p_{g_{P̂}}). So Π_Pφ^P = 1_Pp_{u_P}, and by (5.5)
  δ_P = (1−Y_P)u_P, y_P = Y_Pu_P, and for a child C of P: φ^C = 1_C(φ^P−p_{δ_P}).  (5.10)
Let 0 < s ≤ 1 and
  𝒬_P = min_{z∈𝔛}{‖1_P(φ^P−p_z)‖_σ²+s𝕃_P[z]}, P ∈ 𝒫_{n+1}.
Let z_P = z_P(s) be a minimizer for P ∈ 𝒫_n. For a child C of P we use Y_Pz_P as a test vector in 𝒬_C. By (5.10), φ^C−p_{Y_Pz_P} = φ^P−p_{δ_P+Y_Pz_P} on C, so
  Σ_C𝒬_C ≤ ‖1_P(φ^P−p_{δ_P+Y_Pz_P})‖²+sΣ_C𝕃_C[Y_Pz_P].
Here u_P−(δ_P+Y_Pz_P) = Y_P(u_P−z_P). By (5.3) (for φ^P), the first term is ‖1_P(φ^P−p_{u_P})‖²+σ̂(P)[Y_P(u_P−z_P)]. We claim that
  σ̂(P)[Y_Px] ≤ σ̂(P)[x] for all x ∈ 𝔛.  (5.11)
With K = m̂_P^{−1/2}σ̂(P)m̂_P^{−1/2}, 0 ≤ K ≤ 1, and v = m̂_P^{1/2}x we have Y_Px = m̂_P^{−1/2}(1−K)v, so σ̂(P)[Y_Px] = ⟨K(1−K)²v,v⟩ ≤ ⟨Kv,v⟩ = σ̂(P)[x]. So the first term is at most ‖1_P(φ^P−p_{z_P})‖². With (5.9) we get
  Σ_C𝒬_C ≤ ‖1_P(φ^P−p_{z_P})‖²+s𝕃_P[z_P]−sΛ_P[Y_Pz_P] = 𝒬_P−sΛ_P[Y_Pz_P].
Summing over P ∈ 𝒫_n,
  sΣ_{P∈𝒫_n}Λ_P[Y_Pz_P(s)] ≤ 𝒬_𝕋 ≤ ‖φ‖_σ².  (5.12)
Fix P ∈ 𝒫_n and let 𝔜 = ran σ̂(P) ⊆ 𝔛, 𝔜^⊥ = ker σ̂(P) (in 𝔛). Since Λ_P[Y_Pz] ≤ 𝕃_P[z] ≤ σ̂(P)[z], both z ↦ Λ_P[Y_Pz] and 𝕃_P vanish on 𝔜^⊥; so these forms depend only on the component of z in 𝔜. By (5.3) the component of z_P(s) in 𝔜 is (σ̂(P)+s𝕃_P)^{−1}σ̂(P)u_P (inverse on 𝔜), and for s = 0 this is the component of u_P. Now (5.7), with X₀ = σ̂(P)|_𝔜, X₁ = 𝕃_P|_𝔜 ≤ X₀ and R = Λ_P^{1/2}Y_P|_𝔜, gives
  Λ_P[y_P] = Λ_P[Y_Pu_P] ≤ C_r∫₀¹sΛ_P[Y_Pz_P(s)]ds.
Sum over P and use (5.12). ∎

*Remark.* The hypothesis of Lemma 3 is the conclusion for the functions φ = 1_Sp_z, up to the values of φ off S: for φ = 1_{P₀}p_z in 5.2 (with general P₀) one has φ_P = z, and by (5.5) y_P = Y_Py_{P̂} for P ⊊ P₀, y_{P₀} = Y_{P₀}z. So
  𝕃_{P₀}[z] = Σ_{Q⊆P₀}Λ_Q[y_Q] for φ = 1_{P₀}p_z (y_Q formed with P₀).  (5.13)

**Lemma 4.** Let P₀, φ, y_P be as in 5.2 and i ≥ 1. For every P ⊆ P₀ let 𝒥_P be a finite family of disjoint Borel subsets of P, and let θ_{J,C} be complex numbers with |θ_{J,C}| ≤ 1, J ∈ 𝒥_P, C ∈ ch_i(P). Then
  Σ_{P⊆P₀}|P|^{−2}Σ_{J∈𝒥_P}|w(J)^{1/2}Σ_{C∈ch_i(P)}θ_{J,C}∫_Cdσ p_{y_P}|² ≤ C_r𝒜²(i+1)²‖φ‖_σ².

*Proof.* (a) *A general estimate.* Let N_C, C ∈ ch_i(P), be positive semidefinite operators on 𝔛, x_C ∈ 𝔛, and |θ_C| ≤ 1. The vector z = Σ_Cθ_CN_Cx_C satisfies |⟨z,e⟩| ≤ Σ_CN_C[x_C]^{1/2}N_C[e]^{1/2} ≤ (Σ_CN_C[x_C])^{1/2}(ΣN_C)[e]^{1/2} for e ∈ 𝔛, so z = (ΣN_C)^{1/2}z′ with |z′|² ≤ Σ_CN_C[x_C]. If ΣN_C ≤ 3m̂_P, then for every J, and with θ depending on J,
  |w(J)^{1/2}ι*z|² ≤ tr(w(J)ι*(ΣN_C)ι)·ΣN_C[x_C] ≤ 3tr(w(J)ι*m̂_Pι)·ΣN_C[x_C].
Now ι*m̂_Pι = Σ_{A⊇P}(|P|/|A|)²σ(A), and by (3.2)
  tr(w(P)ι*m̂_Pι) = |P|²tr(w(P)Σ_{A⊇P}|A|^{−2}σ(A)) ≤ C_r𝒜²|P|².  (5.14)
For the last step let ζ ∈ 𝕋 and let A(ζ) be the smallest arc of 𝒟 that contains P and ζ; then Σ_{A⊇P,A∋ζ}|A|^{−2} ≤ (4/3)|A(ζ)|^{−2} and |P|+d(ζ,c_P) ≤ 2|A(ζ)|, so Σ_{A⊇P}|A|^{−2}σ(A) ≤ (16/3)∫dσ(ζ)/(|P|+d(ζ,c_P))². Since the sets J ∈ 𝒥_P are disjoint, Σ_Jw(J) ≤ w(P), and
  |P|^{−2}Σ_{J∈𝒥_P}|w(J)^{1/2}ι*z_J|² ≤ C_r𝒜²Σ_{C∈ch_i(P)}N_C[x_C].  (5.15)

(b) *Decomposition.* By (5.1), Σ_Cθ_{J,C}∫_Cdσp_{y_P} = ι*Σ_Cθ_{J,C}σ̂(C)y_P. For C ∈ ch_i(P) let P = C₀ ⊃ C₁ ⊃ … ⊃ C_i = C be the arcs of 𝒟 between P and C. Then
  y_P = φ_P−g_P = (φ_C−g_{C_{i−1}})−(φ_C−φ_P)+Σ_{t=1}^{i−1}δ_{C_t},
and σ̂(C)(φ_C−g_{C_{i−1}}) = m̂_Cδ_C by (5.5). So σ̂(C)y_P = m̂_Cδ_C−σ̂(C)(φ_C−φ_P)+Σ_{t=1}^{i−1}σ̂(C)δ_{C_t}. We apply (5.15) to each of the i+1 terms.

*First term:* N_C = m̂_C, x_C = δ_C. Here m̂_C = Σ_{t=1}^{i}4^{−(i−t)}σ̂(C_t)+4^{−i}m̂_P. For fixed t each arc of ch_t(P) contains 2^{i−t} arcs C, so Σ_Cm̂_C ≤ Σ_{t=1}^{i}2^{−(i−t)}σ̂(P)+2^{−i}m̂_P ≤ 3m̂_P. By Lemma 1 the sum over P of the right sides of (5.15) is at most C_r𝒜²‖φ‖², since every C has only one ancestor P with C ∈ ch_i(P).

*Second term:* N_C = σ̂(C), x_C = φ_C−φ_P; ΣN_C = σ̂(P) ≤ m̂_P. If P ∈ ch_j(P₀), then Σ_Cσ̂(C)[φ_C−φ_P] = ‖Σ_CΠ_Cφ−Π_Pφ‖². With P₀ ∈ 𝒟_{j₀}, the sum over all P ⊆ P₀ is Σ_{j≥j₀}‖(Π_{j+i}−Π_j)φ‖² = Σ_jΣ_{t=1}^{i}‖(Π_{j+t}−Π_{j+t−1})φ‖² ≤ i‖φ‖².

*The other terms:* fix t, 1 ≤ t ≤ i−1; N_C = σ̂(C), x_C = δ_{C_t}. Then Σ_Cσ̂(C)[δ_{C_t}] = Σ_{A∈ch_t(P)}σ̂(A)[δ_A] ≤ Σ_{A∈ch_t(P)}m̂_A[δ_A], and by Lemma 1 the sum over P is at most ‖φ‖².

By the triangle inequality in ℓ² the square root of the left side in the lemma is at most C_r𝒜(1+√i+(i−1))‖φ‖. ∎

## 6. Kernel estimates

**6.1. Expansion.** Let J be an arc with centre c_J, and let E ⊂ 𝕋 be a Borel set with d(c_J,ζ) ≥ R for all ζ ∈ E, where R ≥ 2π|J|. For ζ ∈ 𝕋 we have |c_J−ζ| ≤ |c_J−ρζ|+(1−ρ) ≤ 2|c_J−ρζ|, so |c_J−ρζ| ≥ 2d(c_J,ζ) ≥ 2R on E, while |ξ−c_J| ≤ π|J| ≤ R/2 for ξ ∈ J. Hence for ξ ∈ J, ζ ∈ E
  1/(ξ−ρζ) = Σ_{l≥0}(−1)^l(ξ−c_J)^lψ_l(ζ), ψ_l(ζ) = (c_J−ρζ)^{−l−1}, |ψ_l(ζ)| ≤ (2d(c_J,ζ))^{−l−1} ≤ (2R)^{−l−1}.  (6.1)
So for u ∈ L²(σ) and v_l = ∫_Eψ_ldσ u: T(1_Eu)(ξ) = Σ_l(−1)^l(ξ−c_J)^lv_l on J, uniformly. If J ∈ 𝒟′, then Δ′_J annihilates the terms l = 0, 1 by (4.1), and ‖1_J(ξ−c_J)^lv‖_w ≤ (π|J|)^l|w(J)^{1/2}v|. Therefore
  ‖Δ′_JT(1_Eu)‖_w ≤ Σ_{l≥2}(π|J|)^l|w(J)^{1/2}v_l|.  (6.2)

**6.2. Coefficient operators.** Let J ∈ 𝒟′_{j+κ} be good, Q = Q(J) ∈ 𝒟_j. For Q ∈ 𝒟_j let B[Q] = Σ{Δ′_J : J ∈ 𝒟′_{j+κ} good, Q(J) = Q}. The B[Q], Q ∈ 𝒟, are mutually orthogonal projections in L²(w), and B[Q]v = B[Q](1_Qv). For arcs Q ⊆ S and Q ⊊ P of 𝒟 and c ∈ 𝔛 put
  b_{S,Q}c = B[Q]T(1_Sp_c), a_{Q,Q} = b_{Q,Q}, a_{P,Q}c = B[Q]T(1_{P∖P[Q]}p_c), where P[Q] is the child of P that contains Q.
Then b_{S,Q} = Σ_{Q⊆P⊆S}a_{P,Q}, and for every S ∈ 𝒟, c ∈ 𝔛
  Σ_{Q⊆S}‖b_{S,Q}c‖² ≤ ‖T(1_Sp_c)‖_w² ≤ 𝔗²σ̂(S)[c].  (6.3)

Let Q ∈ 𝒟_j, P ∈ 𝒟_k, Q ⊊ P, J as above with Q(J) = Q, and E = P∖P[Q], P[Q] = P_{k+1}(J). A point ζ ∈ E and c_J are separated by an end point of P_{k+1}(J), and J is good, so d(c_J,ζ) ≥ R := U2^{−γj−(1−γ)(k+1)} on E. Since |J| = 2^{−j−κ} and U = 2^{−κ/2},
  |J|/R = 2^{−κ/2}2^{−(1−γ)(j−k−1)} ≤ 2^{−κ/2} and |J|²/R³ = 2^{5/2}2^{−κ/2}|Q|^{3/2}|P|^{−5/2} (γ = 1/6).  (6.4)
From now on 2^{κ/2} ≥ 2π; then R ≥ 2π|J|, 6.1 applies, and π|J|/(2R) ≤ 1/4.

**Lemma 5.** Let S ⊆ P₀ be arcs of 𝒟 and e_{S,Q} = Σ_{S⊊P⊆P₀}a_{P,Q} for Q ⊆ S. For all n ≥ 0 and c ∈ 𝔛
  Σ_{Q∈ch_n(S)}‖e_{S,Q}c‖² ≤ C_r𝒜²2^{−3n}Σ_{A∈𝒟,A⊋S}(|S|/|A|)³σ̂(A)[c].

*Proof.* Let Q ∈ ch_n(S), P ⊋ S, J as in 6.2. By (3.4) with u = p_c, |w(J)^{1/2}v_l| ≤ (2R)^{−l−1}‖w(J)^{1/2}σ(P)^{1/2}‖σ̂(P)[c]^{1/2}. By (6.2) and (6.4)
  ‖Δ′_JT(1_Ep_c)‖ ≤ Σ_{l≥2}(π|J|)^l(2R)^{−l−1}‖w(J)^{1/2}σ(P)^{1/2}‖σ̂(P)[c]^{1/2} ≤ C|Q|^{3/2}|P|^{−5/2}tr(w(J)σ(P))^{1/2}σ̂(P)[c]^{1/2}.
Square and sum over J (disjoint subsets of Q): ‖a_{P,Q}c‖ ≤ C|Q|^{3/2}|P|^{−5/2}tr(w(Q)σ(P))^{1/2}σ̂(P)[c]^{1/2}. By the Cauchy-Schwarz inequality
  ‖e_{S,Q}c‖² ≤ C|Q|³(Σ_{P⊋S}|P|^{−2}tr(w(Q)σ(P)))(Σ_{P⊋S}|P|^{−3}σ̂(P)[c]).
Sum over Q ∈ ch_n(S): |Q|³ = 2^{−3n}|S|³, Σ_Qw(Q) = w(S), and tr(w(S)Σ_{P⊇S}|P|^{−2}σ(P)) ≤ C_r𝒜² by (5.14). ∎

**Lemma 6.** Let P₀, φ, y_P be as in 5.2. For every n ≥ 1
  Σ_{P⊆P₀}Σ_{Q∈ch_n(P)}‖a_{P,Q}y_P‖² ≤ C_r𝒜²(κ+n+4)²2^{−3n}‖φ‖_σ².

*Proof.* Let P ∈ 𝒟_k, Q ∈ ch_n(P), j = k+n, and let J, E, R be as in 6.2. By (6.2)
  ‖Δ′_JT(1_Ep_{y_P})‖ ≤ Σ_{l≥2}(π|J|)^l|w(J)^{1/2}v_{J,l}|, v_{J,l} = ∫_Eψ_ldσp_{y_P}.
*Discretization of ψ_l.* We have |P|/R = 2^{κ/2+γn+(1−γ)}; this number depends only on n (and κ). Let i₀ ≥ 1 be the smallest integer ≥ 1 with 2^{−i₀}|P| ≤ R; so i₀ ≤ κ+n+2. For i ≥ 1 the arc E ∈ ch_1(P) is a union of arcs C ∈ ch_i(P); let A_iψ_l = Σ_{C∈ch_i(P),C⊂E}ψ_l(c_C)1_C. On E we have |ψ_l| ≤ (2R)^{−l−1}, and for two points ζ, ζ′ of an arc C ⊂ E
  |ψ_l(ζ)−ψ_l(ζ′)| ≤ (l+1)(2R)^{−l−2}2πd(ζ,ζ′),
because the derivative of (c_J−ρζ)^{−l−1} is (l+1)ρ(c_J−ρζ)^{−l−2} and the arc between ζ and ζ′ lies in E. So A_iψ_l → ψ_l uniformly on E, and for i > i₀, since the centres of an arc of ch_i(P) and of its parent have the distance 2^{−i−1}|P| ≤ 2^{−(i−i₀)−1}R,
  |A_iψ_l−A_{i−1}ψ_l| ≤ 2(l+1)(2R)^{−l−1}2^{−(i−i₀)}.
Hence ψ_l1_E = 2(l+1)(2R)^{−l−1}Σ_{i≥i₀}2^{−(i−i₀)}Σ_{C∈ch_i(P)}θ^{(i)}_{J,l,C}1_C with |θ^{(i)}_{J,l,C}| ≤ 1 (for i = i₀ this is A_{i₀}ψ_l), and
  |w(J)^{1/2}v_{J,l}| ≤ 2(l+1)(2R)^{−l−1}Σ_{i≥i₀}2^{−(i−i₀)}|w(J)^{1/2}Σ_{C∈ch_i(P)}θ^{(i)}_{J,l,C}∫_Cdσp_{y_P}|.
*Summation.* By (6.4), |P|(π|J|)^l(2R)^{−l−1} = (|P|/2R)(π|J|/2R)^l depends only on n, l and κ, and
  Σ_{l≥2}2(l+1)|P|(π|J|)^l(2R)^{−l−1} ≤ C|P||J|²R^{−3} ≤ C2^{−3n/2}.
For fixed l and i the arcs J ⊂ P that belong to P and n are disjoint. So Lemma 4 and the triangle inequality in ℓ² (over all P ⊆ P₀ and all these J) give
  (Σ_PΣ_{Q∈ch_n(P)}Σ_J‖Δ′_JT(1_Ep_{y_P})‖²)^{1/2} ≤ C2^{−3n/2}Σ_{i≥i₀}2^{−(i−i₀)}C_r𝒜(i+1)‖φ‖ ≤ C_r𝒜2^{−3n/2}(i₀+2)‖φ‖. ∎

## 7. The main sum

**Proposition 7.** For all f ∈ L²(σ) and n ≥ 0, with f_P as in 5.2 (P₀ = 𝕋, φ = f),
  Σ_{Q∈𝒟_0∪…∪𝒟_n}‖Σ_{P∈𝒟,P⊇Q}a_{P,Q}f_P‖_w² ≤ C_r(κ+1)²(𝒜²+𝔗²)‖f‖_σ².

*Proof.* Let H = (κ+1)²(𝒜²+𝔗²); in this proof C_r may change from line to line. All sums over Q are over arcs of generation ≤ n. The operators a_{P,Q} and b_{S,Q} vanish on vectors c with p_c = 0 σ-a.e. on P, respectively on S.

*Step 1. All terms except a_{Q,Q}y_Q.* Let P₀ ∈ 𝒟 and φ = 1_{P₀}φ be as in 5.2. We claim
  Σ_{Q⊆P₀}‖Σ_{Q⊆P⊆P₀}a_{P,Q}φ_P−a_{Q,Q}y_Q‖² ≤ C_rH‖φ‖_σ².  (7.1)
Since φ_P = g_P+y_P, the vector in (7.1) is Σ_{Q⊆P⊆P₀}a_{P,Q}g_P+Σ_{Q⊊P⊆P₀}a_{P,Q}y_P. By Lemma 6 and the triangle inequality the second sum contributes at most C_r𝒜²(Σ_{n≥1}(κ+n+4)2^{−3n/2})²‖φ‖² ≤ C_rH‖φ‖². In the first sum we write g_P = g_Q−Σ_{Q⊆S⊊P}δ_S and get
  Σ_{Q⊆P⊆P₀}a_{P,Q}g_P = b_{P₀,Q}g_Q−Σ_{Q⊆S⊊P₀}e_{S,Q}δ_S.  (7.2)
By Lemma 5, Σ_{A⊋S}(|S|/|A|)³σ̂(A) ≤ m̂_S and Lemma 1,
  (Σ_Q‖Σ_{S}e_{S,Q}δ_S‖²)^{1/2} ≤ Σ_{n′≥0}(Σ_SΣ_{Q∈ch_{n′}(S)}‖e_{S,Q}δ_S‖²)^{1/2} ≤ C_r𝒜Σ_{n′}2^{−3n′/2}(Σ_Sm̂_S[δ_S])^{1/2} ≤ C_r𝒜‖φ‖.
For the term b_{P₀,Q}g_Q we use Lemma 2 with Λ_Q[c] = ‖b_{P₀,Q}c‖². Its hypothesis: for S ⊆ P₀ and Q ⊆ S we have b_{P₀,Q} = b_{S,Q}+e_{S,Q}, so by (6.3) and Lemma 5
  Σ_{Q⊆S}‖b_{P₀,Q}c‖² ≤ 2𝔗²σ̂(S)[c]+C_r𝒜²Σ_{n′}2^{−3n′}Σ_{A⊋S}(|S|/|A|)³σ̂(A)[c] ≤ C_rHΣ_{A⊇S}(|S|/|A|)³σ̂(A)[c].
So Σ_Q‖b_{P₀,Q}g_Q‖² ≤ C_rH‖φ‖², and (7.1) is proved.

*Step 2. The terms a_{Q,Q}y_Q.* Let P₀ = 𝕋, φ = f and Λ_Q[c] = ‖a_{Q,Q}c‖² = ‖B[Q]T(1_Qp_c)‖². We verify the hypothesis of Lemma 3. Let S ∈ 𝒟_0∪…∪𝒟_n and z ∈ 𝔛. We apply Step 1 with P₀ = S and φ = 1_Sp_z. Then φ_P = z for all P ⊆ S, so Σ_{Q⊆P⊆S}a_{P,Q}φ_P = b_{S,Q}z, and by (5.13) 𝕃_S[z] = Σ_{Q⊆S}‖a_{Q,Q}y_Q‖² with the vectors y_Q that belong to this φ. By (6.3) and (7.1)
  𝕃_S[z] ≤ 2Σ_{Q⊆S}‖b_{S,Q}z‖²+2C_rH‖1_Sp_z‖_σ² ≤ C_rHσ̂(S)[z].
So Lemma 3 gives Σ_Q‖a_{Q,Q}y_Q‖² ≤ C_rH‖f‖_σ² for the vectors y_Q that belong to f. Together with (7.1) for P₀ = 𝕋, φ = f this proves the proposition. ∎

**Proposition 8.** For all f ∈ L²(σ) and n ≥ 0
  Σ_{j=0}^{n}Σ_{J∈𝒟′_{j+κ}, J good}‖Δ′_JTΠ_jf‖_w² ≤ C_r(κ+1)²(𝒜²+𝔗²)‖f‖_σ².

*Proof.* Let d₀ = Π₀f, d_k = (Π_k−Π_{k−1})f for k ≥ 1, so Π_jf = Σ_{k≤j}d_k and Σ_k‖d_k‖² ≤ ‖f‖². For a good J ∈ 𝒟′_{j+κ} write
  Δ′_JTΠ_jf = Σ_{k=0}^{j}Δ′_JT(1_{P_k(J)}d_k)+Σ_{k=1}^{j}Δ′_JT(1_{𝕋∖P_k(J)}d_k).
*The first sum.* On P = P_k(J) we have d_k = p_{f_P}−p_{f_{P̂}} (d₀ = p_{f_𝕋}) σ-a.e. With Q = Q(J) the sum over all J with Q(J) = Q of the first sums is
  Σ_{P⊇Q}b_{P,Q}(f_P−f_{P̂}) = Σ_{P⊇Q}a_{P,Q}f_P (f_{𝕋̂} := 0),
because b_{P,Q} = Σ_{Q⊆P′⊆P}a_{P′,Q}. So its contribution is bounded by Proposition 7.
*The second sum.* Let V_{j,k} = Σ_JΔ′_JT(1_{𝕋∖P_k(J)}d_k), 1 ≤ k ≤ j. We show
  ‖V_{j,k}‖_w ≤ C_r𝒜2^{−(j−k)}‖d_k‖_σ.  (7.3)
For fixed j−k the functions V_{j,k} are mutually orthogonal, so (7.3) bounds the ℓ²-norm of the second sums by Σ_{i≥0}C_r𝒜2^{−i}(Σ_k‖d_k‖²)^{1/2} ≤ C_r𝒜‖f‖.
Proof of (7.3): Let J be good, E = 𝕋∖P_k(J). Then d(c_J,ζ) ≥ R := U2^{−γj−(1−γ)k} on E, |J|/R = 2^{−κ/2}2^{−(1−γ)(j−k)}, and 6.1 applies. For q ≥ 0 with 2^qR ≤ ½ let E_q = {ζ ∈ E : 2^qR ≤ d(c_J,ζ) < 2^{q+1}R} and B_{J,q} = {ζ : d(c_J,ζ) < 2^{q+1}R}. By (6.1), (6.2) and (3.4)
  ‖Δ′_JT(1_Ed_k)‖ ≤ Σ_{l≥2}(π|J|)^lΣ_q(2^{q+1}R)^{−l−1}‖w(J)^{1/2}σ(B_{J,q})^{1/2}‖‖1_{B_{J,q}}d_k‖_σ.
Fix q and divide 𝕋 into arcs G with 2^qR ≤ |G| ≤ 2^{q+1}R. If c_J ∈ G, then J and B_{J,q} lie in an arc G* ⊇ G of length ≤ 8·2^qR (or G* = 𝕋), and every point lies in at most C of the arcs G*. By (3.3), Σ_{J:c_J∈G}tr(w(J)σ(G*)) ≤ tr(w(G*)σ(G*)) ≤ C_r𝒜²(2^qR)². Hence
  Σ_J‖w(J)^{1/2}σ(B_{J,q})^{1/2}‖²‖1_{B_{J,q}}d_k‖² ≤ Σ_GC_r𝒜²(2^qR)²‖1_{G*}d_k‖² ≤ C_r𝒜²(2^qR)²‖d_k‖².
So ‖V_{j,k}‖ ≤ C_r𝒜Σ_{l≥2}Σ_{q≥0}(π|J|)^l(2^{q+1}R)^{−l−1}2^qR‖d_k‖ ≤ C_r𝒜Σ_{l≥2}(π|J|/(2R))^l‖d_k‖ ≤ C_r𝒜(|J|/R)²‖d_k‖, which gives (7.3) since 2(1−γ) ≥ 1. ∎

**7.1. The adjoint.** T* = T_ρ*: L²(w) → L²(σ) has the kernel 1/(ξ̄−ρζ̄). Let I be an arc with centre c_I and d(c_I,ξ) ≥ R ≥ 2π|I| for ξ ∈ E. For ζ ∈ I
  1/(ξ̄−ρζ̄) = Σ_{l≥0}(ζ̄−c̄_I)^lψ_l*(ξ), ψ_l*(ξ) = ρ^l(ξ̄−ρc̄_I)^{−l−1}, |ξ̄−ρc̄_I| = |ξ−ρc_I| ≥ 2d(c_I,ξ),
since |ξ−c_I| ≤ |ξ−ρc_I|+(1−ρ) ≤ 2|ξ−ρc_I|. The terms l = 0, 1 are annihilated by Δ_I, I ∈ 𝒟, by (4.1). The functions ψ_l* satisfy the bounds that were used for ψ_l (size (2d(c_I,ξ))^{−l−1}, derivative (l+1)(2R)^{−l−2}). The condition 𝒜 is symmetric in σ and w, and T* is tested on 1_Ip with p = e₀+ξe₁, the functions that define Π′. So everything in Sections 5-7 holds with (σ, 𝒟, Π, ζ̄, T, 𝔗) and (w, 𝒟′, Π′, ξ, T*, 𝔗*) interchanged; in 5.1 one takes V(ξ)c = c₀+ξc₁, and still ι*V(ξ)* = 1. In particular Proposition 8 holds for T* with 𝔗*.

## 8. Proof of Theorem 1

Let N = ‖T‖ < ∞ (ρ is fixed), f ∈ L²(σ), g ∈ L²(w), ‖f‖_σ = ‖g‖_w = 1, and let ω, ω′ be independent and uniformly distributed in [0,1). E is the expectation. Let M > κ be an integer. Put
  f^{good} = Σ{Δ_If : I ∈ 𝒟, |I| > 2^{−M}, I good}, f^{bad} = Σ{Δ_If : |I| > 2^{−M}, I not good},
so that Π_Mf = Π₀f+f^{good}+f^{bad}; g^{good}, g^{bad} are defined in the same way with Δ′_J. (For fixed M only finitely many arcs occur, and all quantities are Borel functions of (ω,ω′).)

*Bad arcs.* Whether I ∈ 𝒟^ω is good depends, for fixed ω, only on ω′. So by (4.2) and orthogonality E‖f^{bad}‖² ≤ δ_κ, and E‖g^{bad}‖² ≤ δ_κ. As ‖Π₀f+f^{good}‖ ≤ 1 and ‖Π′_Mg‖ ≤ 1,
  E|⟨TΠ_Mf,Π′_Mg⟩_w−⟨T(Π₀f+f^{good}),Π′₀g+g^{good}⟩_w| ≤ N(E‖f^{bad}‖+E‖g^{bad}‖) ≤ 2δ_κ^{1/2}N.  (8.1)

*Top arcs.* Π₀f = 1_𝕋p with p = e₀+ζ̄e₁, so ‖TΠ₀f‖ ≤ 𝔗, and ‖T*Π′₀g‖ ≤ 𝔗*. Hence
  |⟨T(Π₀f+f^{good}),Π′₀g+g^{good}⟩−⟨Tf^{good},g^{good}⟩| ≤ 𝔗+𝔗*.  (8.2)

*Good arcs.* ⟨Tf^{good},g^{good}⟩ = Σ_{I,J}⟨TΔ_If,Δ′_Jg⟩ over good I ∈ 𝒟, J ∈ 𝒟′ with |I|, |J| > 2^{−M}. Let I ∈ 𝒟_i, J ∈ 𝒟′_{i′}.

(I) *The pairs with |i−i′| ≤ κ.* Let s = max(|I|,|J|), D = d(c_I,c_J). If D ≤ 8s (near pairs), we use that on each child C of I the function Δ_If is 1_Cp with p = e₀+ζ̄e₁; so |⟨TΔ_If,Δ′_Jg⟩| ≤ Σ_C‖T(1_CΔ_If)‖‖Δ′_Jg‖ ≤ 2𝔗‖Δ_If‖‖Δ′_Jg‖. For fixed i, i′ each I has at most C_κ near partners J and conversely; so by the Cauchy-Schwarz inequality the sum over the near pairs with given i−i′ is at most C_κ𝔗(Σ‖Δ_If‖²)^{1/2}(Σ‖Δ′_Jg‖²)^{1/2} ≤ C_κ𝔗.
If D > 8s (far pairs), then for ζ ∈ I we have d(c_J,ζ) ≥ D−s/2 ≥ D/2 =: R, and π|J|/(2R) = π|J|/D ≤ π/8. So the expansion in 6.1 converges with the ratio π/8, (6.2) holds with E = I, and by (3.4) and (3.3) (I and J lie in an arc of length ≤ 2D, or in 𝕋 if 2D > 1)
  ‖Δ′_JTΔ_If‖ ≤ Σ_{l≥2}(π|J|)^lD^{−l−1}‖w(J)^{1/2}σ(I)^{1/2}‖‖Δ_If‖ ≤ C|J|²D^{−3}·C_r𝒜D‖Δ_If‖ ≤ C_r𝒜(s/D)²‖Δ_If‖.
For fixed i, i′, and q ≥ 3, each I has at most C_κ2^q partners J with 2^qs < D ≤ 2^{q+1}s, and conversely. So the sum over the far pairs with given i, i′ and q is at most C_r𝒜2^{−2q}C_κ2^q(Σ_{I∈𝒟_i}‖Δ_If‖²)^{1/2}(Σ_{J∈𝒟′_{i′}}‖Δ′_Jg‖²)^{1/2}. Sum over q, then over i for fixed i−i′ (Cauchy-Schwarz), then over the 2κ+1 values of i−i′. In total the pairs with |i−i′| ≤ κ contribute at most C_{r,κ}(𝒜+𝔗).

(II) *The pairs with i′ > i+κ.* Fix a good J ∈ 𝒟′_{j+κ}, 1 ≤ j ≤ M−1−κ. The arcs I with |I| > 2^κ|J| are those of 𝒟_i with i < j, and since Π₀f^{good} = 0,
  Σ_{i<j}Σ_{I∈𝒟_i}Δ_If^{good} = Σ_{i<j}(Π_{i+1}−Π_i)f^{good} = Π_jf^{good}.
(Here Δ_If^{good} = Δ_If if I is good and 0 otherwise.) So the sum of these pairs is Σ_jΣ_J⟨Δ′_JTΠ_jf^{good},g^{good}⟩. By the Cauchy-Schwarz inequality, the orthogonality of the Δ′_J and Proposition 8 (applied to f^{good}, for the given pair of grids) its modulus is at most C_r(κ+1)(𝒜+𝔗)‖f^{good}‖‖g^{good}‖ ≤ C_r(κ+1)(𝒜+𝔗).

(III) *The pairs with i > i′+κ.* Here ⟨TΔ_If,Δ′_Jg⟩ = ⟨Δ_If,T*Δ′_Jg⟩, and in the same way the sum is Σ_jΣ_{I∈𝒟_{j+κ} good}⟨f^{good},Δ_IT*Π′_jg^{good}⟩. By 7.1 its modulus is at most C_r(κ+1)(𝒜+𝔗*).

*End of the proof.* From (8.1), (8.2) and (I)-(III)
  E|⟨TΠ_Mf,Π′_Mg⟩_w| ≤ C_{r,κ}(𝒜+𝔗+𝔗*)+2δ_κ^{1/2}N.
By 4.1, |⟨TΠ_Mf,Π′_Mg⟩−⟨Tf,g⟩| ≤ N(‖f−Π_Mf‖+‖g−Π′_Mg‖) → 0 as M → ∞, uniformly in (ω,ω′). So |⟨Tf,g⟩_w| ≤ C_{r,κ}(𝒜+𝔗+𝔗*)+2δ_κ^{1/2}N for all unit vectors f, g, that is, N ≤ C_{r,κ}(𝒜+𝔗+𝔗*)+2δ_κ^{1/2}N. Fix κ (an absolute constant) with 2^{κ/2} ≥ 2π and 2δ_κ^{1/2} ≤ ½. As N < ∞, N ≤ 2C_{r,κ}(𝒜+𝔗+𝔗*). ∎

**Order of the constants.** γ = 1/6 and κ are absolute; then C_r (dimension 2r of the coefficient space: the traces in (3.1)-(3.3), and (5.6)); nothing depends on ρ, σ, w, on the grids, on M or n.

## 9. Atoms, the case r = 1, uniformity

**9.1. Atoms.** The proof uses half-open arcs and exact partitions; end points may carry mass, and atoms need no separate treatment. *Common atoms.* For z = tζ₀, t ↑ 1, P_z[σ] ≥ ((1+t)/(1−t))σ({ζ₀}), and the same for w; so by (3.1) 𝒜 ≥ ((1+t)/(1−t))‖σ({ζ₀})^{1/2}w({ζ₀})^{1/2}‖. Hence 𝒜 < ∞ implies w({ζ₀})σ({ζ₀}) = 0 for every ζ₀. This is the known necessary condition at the atoms: if XU₁−U₂X = BA*, then 1_{{ζ₀}}(U₂)BA*1_{{ζ₀}}(U₁) = 0, and therefore M_B({ζ₀})M_A({ζ₀}) = 0. If r = 1, there are no common atoms; if r ≥ 2, common atoms with orthogonal ranges are allowed. Example: σ = δ₁diag(1,0), w = δ₁diag(0,1): then T_ρ = 0. For σ = w = δ₁, r = 1, both 𝒜 and sup_ρ 𝔗_ρ are infinite, and indeed 0 = XU₁−U₂X ≠ BA* on H₁ = H₂ = ℂ.

**9.2. r = 1.** Then 𝒜² = sup_zP_z[σ]P_z[w], and the tests on 1_Ip contain those on 1_I. *The converse:* for r = 1, with 𝔗⁰ = sup_I‖T_ρ1_I‖_w/‖1_I‖_σ, we have 𝔗_ρ ≤ C(𝒜+𝔗⁰). So for r = 1 Theorem 2 is, after the Cayley transform, the theorem of Lacey, Sawyer, Shen, Uriarte-Tuero, Lacey and Hytönen (published), with the Poisson-A₂ condition without holes; there is no conflict, and nothing in this case is claimed as new. Proof of the converse. Let p(ζ) = e₁(ζ̄−ā), e₁ ≠ 0, let ζ₀ ∈ 𝕋 be a point nearest to a, Z = {ζ₀, the end points of I}, s(ξ) = min_{z∈Z}d(ξ,z). Then |ζ−ζ₀| ≤ 2|ζ−a| on 𝕋. (i) The part of the integral with d(ζ,ξ) ≥ θs(ξ), θ small: there d(ξ,z), d(ζ,z) ≤ C_θd(ξ,ζ) for some z ∈ Z, and the positive kernel min(1/d(ξ,z),1/d(ζ,z)) is bounded with norm ≤ C𝒜 by Hardy's inequality for the pair σ, w (consequence of (3.2) for the arcs centred at z; at ξ = ζ = z there is no mass, by 9.1). (ii) The part with d(ζ,ξ) < θs(ξ) is empty for ξ ∉ I; for ξ ∈ I with 2^{−m} ≤ s(ξ) < 2^{1−m} in an arc of length θ2^{−m} it lives on an arc J ⊂ I of length ≈ θ2^{−m} on which |p| is constant up to a factor 2 and |p(ζ)−p(ξ)| ≤ C|p(ξ)|d(ζ,ξ)/2^{−m}. So this part is p(ξ)T1_J(ξ) up to terms bounded by C sup_J|p|σ(J)/|J|, whose norm in L²(w|_J) is ≤ C𝒜 sup_J|p|σ(J)^{1/2} by (3.3), and sup_J|p|σ(J)^{1/2} ≤ 2‖1_Jp‖_σ. The arcs J have bounded overlap. ∎
For r ≥ 2 this argument fails, because |⟨σ̇(ζ)p(ζ),p(ζ)⟩| need not be comparable with |⟨σ̇(ζ)p(ξ),p(ξ)⟩| on J. Whether constant vectors suffice for r ≥ 2 is not claimed.

**9.3. Uniformity.** C(r) does not depend on ρ, and sup_ρ is really needed in (b): for fixed ρ all quantities 𝔗_ρ are finite. The constant depends on r. The proof gives C(r) ≤ e^{Cr}: the determinants in 5.3 cost 16^r in each of Lemmas 2 and 3, all other losses are powers of r. We do not know the true dependence.

## 10. What is quoted, and the literature

*Used in the proof:* the spectral theorem for unitary operators (matrix spectral measures), weak compactness of the balls of B(H₁,H₂), Cramer's rule. Nothing else is quoted; in particular no unrefereed result is used, and the embedding lemmas are proved here.

*Ideas taken from the literature.* (i) Random grids, good arcs, expansion in martingale differences: Nazarov, Treil and Volberg (Acta Math. 190 (2003); "Two weight estimate for the Hilbert transform and corona decomposition for non-doubling measures", arXiv:1003.1596). (ii) Cancellation against polynomials of degree ≤ 1, tests on them, and the scheme without energy conditions: J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, unrefereed), Sections 3-5; read, used as a source of ideas only. Weighted Alpert wavelets: Rahm, Sawyer and Wick. (iii) The device in 5.3 and the Carleson embedding with matrix weights: A. Culiuc and S. Treil, *The Carleson embedding theorem with matrix weights*, IMRN 2019 (refereed). (iv) The equation XU₁−U₂X = K and the sums Y_ρ: Rosenblum; Lin and Sine; Kapustin.
*What is new in the proof:* the Poisson averages g_P and Lemmas 1-4. They replace the stopping cubes of (ii), which compare the numbers σ(P) and m_P and have no analogue for matrices.

*Known results that the theorem contains or touches.* r = 1: Lacey, Sawyer, Shen, Uriarte-Tuero (Duke 163 (2014)), Lacey (Duke 163 (2014)), Hytönen (Proc. LMS 117 (2018)), refereed; tests on indicators. Well localized (dyadic) operators with matrix measures, testing conditions: K. Bickel, A. Culiuc, S. Treil, B. D. Wick, Trans. AMS 371 (2019), 6213-6240, arXiv:1611.06667. Existence of X for finite rank: V. Kapustin, Publ. Inst. Math. (Beograd) 97(111) (2015), Theorem 1.1 (uniform boundedness of regularized integral operators, no test). One matrix weight: Treil and Volberg 1997. *Searches* (29 December 2026, web and arXiv; "two weight", "Hilbert transform", "matrix weights/measures", "testing", "finite rank commutator"): no characterization of the two-weight inequality for the Hilbert or Cauchy transform with two matrix measures, and no testing criterion for commutators of rank ≥ 2 was found. Verdict: NEW AS FAR AS WE CAN TELL for r ≥ 2; for r = 1 KNOWN in substance.

## 11. What this says about N013

The source asks "what can be said about Z if it almost intertwines two singular unitary operators", names the case of rank one, and says that the question "leads again to two-weight Hilbert transform and to the critirea of its boundedness". Part A of the sheet describes all Z with a compact commutator. Theorem 2 gives for every finite rank the criterion of two-weight type: which commutators BA* occur is decided by the Poisson-A₂ condition and by tests on arcs for the two matrix spectral measures; for singular U₁, U₂ this is a condition on two singular matrix measures. This is item (a) of the list "Open" on the sheet, and the only item that the three status panels of 22 December named as missing. It remains open for which μ both averaged wave operators can exist and differ, and the question of Bessonov and Kapustin on symmetric kernels; both came up later and are not in the source. Infinite rank: no testing criterion is given (Part A (i) describes Z for compact commutators).

## 12. Points that an auditor should attack

1. Lemma 3: the test vector Y_Pz_P, the inequality (5.11), and the passage s → 0 when σ̂(P) is singular.
2. Lemma 1/2: the inequality 𝒵_{j+1} ≥ ½𝒱_j and the direction of the telescoping (nothing requires that m̂ be doubling).
3. (5.8): why the weight (|S|/|A|)³ in Lemma 5 (that is, γ < 1/3) is needed.
4. Lemma 4 (a): the numbers θ may depend on J; the trace replaces the norm.
5. Lemma 6: the discretization of ψ_l near the end points of P[Q]; i₀ depends only on n and κ.
6. Step 2 of Proposition 7: (7.1) is applied with P₀ = S and φ = 1_Sp_z, where g_P is formed with g_{Ŝ} = 0 but with the global matrices m̂_P.
7. Section 8 (I): near pairs use the global norm of T(1_Cp) (the tests are global, not only on the arc).

## 13. Proposed sheet text (LaTeX, for the section "Our progress" of N013, new part D)

```latex
\subsection*{D. Commutators of finite rank: testing conditions}
Let $U_1,U_2$ be unitary on $\mathcal H_1,\mathcal H_2$, $1\le r<\infty$, $A:\C^r\to\mathcal H_1$, $B:\C^r\to\mathcal H_2$ linear, with the matrix
spectral measures $M_A(E)=A^*\mathbf 1_E(U_1)A$ and $M_B(E)=B^*\mathbf 1_E(U_2)B$. For a matrix measure $M$ on $\mathbb T$ let $\|f\|_M^2=\int\langle dM f,f\rangle$. For $0<\varrho<1$ let
\[
T_\varrho f(\xi)=\int\frac{dM_A(\zeta)f(\zeta)}{\xi-\varrho\zeta},\qquad T_\varrho^*g(\zeta)=\int\frac{dM_B(\xi)g(\xi)}{\bar\xi-\varrho\bar\zeta}.
\]
\begin{quote}
\textbf{Theorem.} There is a bounded $X$ with $XU_1-U_2X=BA^*$ if and only if
\begin{itemize}
\item[(1)] $\sup_{|z|<1}\bigl\|P_z[M_A]^{1/2}P_z[M_B]^{1/2}\bigr\|<\infty$ \textup{(}matrix Poisson-$A_2$ condition\textup{)}, and
\item[(2)] there is $C$ with $\|T_\varrho(\mathbf 1_Ip)\|_{M_B}\le C\|\mathbf 1_Ip\|_{M_A}$ and $\|T_\varrho^*(\mathbf 1_Iq)\|_{M_A}\le C\|\mathbf 1_Iq\|_{M_B}$ for all $\varrho<1$, all arcs $I$ and all $p(\zeta)=e_0+\bar\zeta e_1$, $q(\xi)=e_0+\xi e_1$, $e_0,e_1\in\C^r$.
\end{itemize}
The least norm of these $X$ is comparable with the sum of the constants in \textup{(1)} and \textup{(2)}, up to factors that depend only on $r$.
\end{quote}
The spectral measures are arbitrary; (1) implies $M_B(\{\zeta\})M_A(\{\zeta\})=0$ for every $\zeta$. For $r=1$ the theorem is known in substance
(\cite{LSSUT,L,Hy}; there indicators suffice as test functions). For $r\ge2$ it is new as far as we can tell. The proof is self-contained. It follows the scheme without energy conditions of
Li, Shen, Volberg and Wick (arXiv:2612.32079, unrefereed; no result of it is used). Their stopping intervals, which compare $\sigma(P)$ with the Poisson-type sum
$m_P=\sum_{A\supseteq P}(|P|/|A|)^2\sigma(A)$, have no analogue for matrices. In their place we use the averages $g_P$ that minimize
$c\mapsto\sum_{A\supseteq P}(|P|/|A|)^2\|\mathbf 1_A(f-c)\|^2$. They satisfy $\sum_P\langle m_P(g_P-g_{\widehat P}),g_P-g_{\widehat P}\rangle\le\|f\|^2$, and two
embedding theorems of Carleson type hold for $g_P$ and for the difference of $g_P$ and the ordinary averages.
```
In "Open", item (a) is to be deleted or replaced by: "Do constant vectors ($e_1=0$) suffice as test functions if $r\ge2$?"
