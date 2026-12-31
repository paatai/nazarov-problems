Curated by Paata Ivanisvili

# N017, Part B3, level 2b: statements for the step "S3 implies S2" (no proofs)

This answers the LEVEL 2 REQUEST of Section 7 of the blind report. Notation as in the first level 2 file; N = n here is written N in the kernel bounds |K(x,y)| about |x-y|^{-N}; f_P in the space of the functions b^T c on P is the projection of f in L^2(1_P sigma), b(y) = (1,y_1)^T; Sigma(P) = int_P b b^T dsigma; J in the good family for w with the cube Q(J) of the grid for sigma. N_0 = N+2 is the degree of the Taylor polynomials.

**Idea of the organisation (statement only).** The Taylor polynomials of the outside fields are not estimated directly. One proves boundedness for a whole CLASS of operators by a downward induction on the number of polynomial directions that the functionals v_l still see. In each step one direction x^e is split off, and only the numbers m_P(l) (the coefficient of (x-x_Q)^e) have to be estimated; this is where S3 is used.

## (1) The class
**3.1. Base points.** For S ∈ 𝒟 and L ∈ 𝒳 let W_S[L] = Σ_{J∈𝒥,Q(J)⊆S}2^{−ε₀d(J,S)}∫_J|L|²dw, |S|_* = W_S[1], w_S[L] = ∫_S|L|²dw. A point lies in at most one J ∈ 𝒥 of each generation; so W_S ≤ Σ_{d≥0}2^{−ε₀d}w_S ≤ 4w_S. Moreover Σ_{S∈ch_d(P)}W_S ≤ 2^{ε₀d}W_P, ch_d(P) = {S ⊆ P : d(S,P) = d}. Let t_S = |S|_*^{−1}Σ_{Q(J)⊆S}2^{−ε₀d(J,S)}∫_Jx₁dw, x_S = (t_S,(c_S)₂,…,(c_S)_n) (x_S = c_S if |S|_* = 0). x_S lies in the closed cube S, and by orthogonality
  W_S[L] = |S|_*|L(x_S)|²+|L′|²W_S[x₁−t_S], L′ = ∂₁L. (3.1)

**3.2. Functionals.** All polynomials below belong to 𝒫 = span{L·x^h : L ∈ 𝒳, |h| ≤ N₀}; this space is invariant under translations. Write h₁ for the first component of a multi-index h and 𝟏 = (1,0,…,0), so x^𝟏 = x₁. Let k₁, …, k_D be the multi-indices k ≠ 𝟏 with 1 ≤ |k| ≤ N₀, or with |k| = N₀+1 and first component ≥ 1, ordered so that |k_i| does not decrease; 1, x₁ and the x^{k_i} are a basis of 𝒫. 𝒬*_m is the space of the linear functionals v on 𝒫 with v(1) = v(x₁) = 0 and v(x^{k_i}) = 0 for i ≤ m; 𝒬*_D = {0}. *If v ∈ 𝒬*_m and e = k_{m+1}, then v((x−c)^e) = v(x^e) for all c, and if e₁ ≥ 1, then also v((x₁−s)(x−c)^{e−𝟏}) = v(x^e) for all s, c* (the other monomials that occur have a smaller degree or are 1, x₁). (3.2)

**3.3. Taylor polynomials.** S ⊊ P in 𝒟 are *inside* if dist(S,P∖P[S]) ≥ 2^{−γ′d(S,P)}ℓ(P). If S₁ ⊂ S and (S,P) is inside, then so is (S₁,P). For inside pairs let 𝒯_S(x,y) = Σ_{|h|≤N₀}(x−x_S)^hD_x^hK(x_S,y)/h!, y ∈ P∖P[S], and for c ∈ ℂ²
  p_{P,S}[c](x) = ∫_{P∖P[S]}(x₁−y₁)𝒯_S(x,y)b(y)^Tc dσ(y); p_{P,S} := 0 if (S,P) is not inside.

**3.4. Definition.** A *stopped tree* 𝒮 ⊂ 𝒟 with top T: all cubes S ⊆ T of 𝒟 that are not strictly contained in one of certain disjoint cubes; finite. Let 0 ≤ m ≤ D, K ≥ 1. 𝒞_m(K,𝒮) is the set of the following data: a finite set of *leaves* ℓ, each with a location Q(ℓ) ∈ 𝒮, a mass r_ℓ > 0, v_ℓ ∈ 𝒬*_m, κ_ℓ ∈ (ℂ²)*, and for P ∈ 𝒮, P ⊋ Q(ℓ), a Borel function ξ_ℓ^P: P → ℂ² with ξ_ℓ^P = 0 on P[Q(ℓ)]. We write ℓ ∈ S for Q(ℓ) ⊆ S, d(ℓ,S) = d(Q(ℓ),S), and for c ∈ ℂ²
  X^r_ℓ(P)c = ∫_Pξ_ℓ^P(y)·b(y) b(y)^Tc dσ(y), X_ℓ(P)c = v_ℓ(p_{P,Q(ℓ)}[c])+X^r_ℓ(P)c, y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P).
Conditions, for all S ∈ 𝒮, L ∈ 𝒳, 1 ≤ |h| ≤ N₀, c ∈ ℂ²:
 (K1) Σ_{ℓ∈S}2^{d(ℓ,S)}r_ℓ|v_ℓ(L·(x−x_S)^h)|² ≤ Kℓ(S)^{2|h|}W_S[L];
 (K2) there are quadratic forms τ_ℓ^P ≥ 0 on ℂ² with |ξ_ℓ^P(y)·η|² ≤ τ_ℓ^P[η], |(ξ_ℓ^P(y)−ξ_ℓ^P(y′))·η|² ≤ (|y−y′|/ℓ(P))τ_ℓ^P[η] for all η ∈ ℂ², y, y′ in the same child of P, and for S ⊊ P ∈ 𝒮, i ≥ d(S,P)
   Σ_{ℓ∈S,d(ℓ,P)=i}r_ℓτ_ℓ^P[η] ≤ K2^{−2N₁i}ℓ(P)^{−2N}w_S[L_η];
 (K3) Σ_{ℓ∈S}r_ℓ|y^S_ℓc|² ≤ KΣ(S)[c].
The operator is Vf(ℓ) = κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}X_ℓ(P)f_P = Σ_{S⊇Q(ℓ)}y^S_ℓδ_S, δ_S = f_S−f_{Ŝ}, δ_T = f_T.
(By (K3) and X_ℓ(P) = y^P_ℓ−y^{P[Q]}_ℓ all these functionals vanish on the c with b^Tc = 0 σ-a.e. on the cube in question; so the choice of f_P does not matter.)

> **Theorem 3.1 (core).** Under the standing assumptions of B3.1 (𝒜+𝒯 ≤ 1; the tests are those of the operator T with the kernel (x₁−y₁)K): (Σ_ℓr_ℓ|Vf(ℓ)|²)^{1/2} ≤ C_κ(K)‖f1_T‖_σ for all data in 𝒞_m(K,𝒮), 0 ≤ m ≤ D, all stopped trees 𝒮.

The operator of (2.3) belongs to the class with m = 0. For m = D (no polynomial part) the theorem is the known case. Induction from m+1 to m.

## (2) The step, and the place where S3 is used
Let m < D, e = k_{m+1}, g_l = v_l(x^e) (not 0), a_l = r_l|g_l|^2, a(S) = sum of a_l over l in S; for P strictly larger than Q = Q(l) let m_P(l)c = the coefficient of (x-x_Q)^e in p_{P,Q}[c].

> **Proposition 5.2.** There are numbers ρ_P ≥ 0 (P ∈ 𝒮) and C₂ = C₂(K) ≥ 1 with
>   Σ_{P∈𝒮,P⊆S}a(P)ρ_P ≤ C₂a(S) for all S ∈ 𝒮, (5.1)
> and with the following property. Let ℛ ⊂ 𝒮 be a set of cubes with a largest element S₀ such that P ∈ ℛ, P ⊆ P′ ⊆ S₀ imply P′ ∈ ℛ, and Σ_{P∈ℛ,P∋y}ρ_P ≤ 3C₂ for all y. Then for all f ∈ L²(σ)
>   Σ_{ℓ∈S₀}a_ℓ(Σ_{P∈ℛ,P⊋Q(ℓ)}|m_P(ℓ)f_P|)² ≤ C_κ(K)‖f1_{S₀}‖_σ². (5.2)

**Choice of the numbers for S3 (case e_1 = 0, mu = |e|).** a_Q = sum of a_l over Q(l) = Q; eta_P^2 = (l(P)^{2mu}w(P))^{-1} sum_{l in P}2^{eps_1 d(l,P)}a_l, rho_P = eta_P^theta + a_P/(l(P)^{2mu}|P|_*). The cubes B(x) are the cubes B(l) = P_min[Q(l)], P_min the smallest P in R that is strictly larger than Q(l); alpha_B(x) = l(B)^{-2mu} sum_Q 2^{eps_1 d(Q,B)}a_Q|Q|_*^{-1}2^{-eps_0 d(J,Q)} over Q(J) in Q in B with Q = Q(l), B(l) = B; j(x) = d(J,B). The hypothesis "sum of the eta^theta over a chain <= const" of S3 is exactly the hypothesis on R in Proposition 5.2, and it can be reached with stopping cubes because of (5.1). (In the case e_1 >= 1 S3 is not needed; there one has a power gain from the condition on int int (x_1-y_1)^2 dsigma dw.)

## (3) The two steps that use Proposition 5.2 to reduce m to m+1
(A) *Dual test with g:* for beta_S = sum_{l in S} r_l conj(g_l) y^S_l one has |sum_{S strictly in S_0} beta_S delta_S| <= C||f|| a(S_0)^{1/2}. (Stopping cubes; subtract g_l times the coefficient functional; the rest is of class m+1.)
(B) *Change of the base:* V = V_1+V_2, V_1f(l) = g_l sum_{S containing l} n_S delta_S with n_S = beta_S/a(S), and V_2 is an operator of class m+1 on new leaves (differences of means). V_1 is bounded by (A) and the Carleson embedding theorem for the measure a.
