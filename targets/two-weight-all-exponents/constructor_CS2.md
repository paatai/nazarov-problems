Curated by Paata Ivanisvili

# N017, Part CS2: the most general forms of a Cotlar–Sadosky criterion that are excluded in ℝⁿ, n ≥ 2

Constructor A. Wednesday 30 December 2026. Self-contained. [CS] = `constructor_CS_v2.md` (Theorems C1–C4, Corollary C5).

## CS2.0. What is excluded

*The form of the criterion* (see [CS], CS.0). For the Hilbert transform H and p = 2: ∫|Hf|²v ≤ C∫|f|²u for all f if and only if there is a real symmetric 2×2 matrix function N with ∫⟨NF,F⟩dx = 0 for F = (f,Hf) and all f, and diag(Cu,−v)+N ≥ 0 a.e. There are two natural ways to make the form more general: more operators in F, and expressions in F that are not quadratic (then also p ≠ 2 makes sense). We exclude both, in every dimension n ≥ 2.

**Notation.** (T_jf)^ = m_jf̂, m_j bounded, measurable, homogeneous of degree 0, m_j(−ξ) = \overline{m_j(ξ)} (T_jf is real for real f); m₀ = 1. V ⊂ S^{n−1} is a small open set, V∩(−V) = ∅, on which all m_j are C^∞. 𝒮_V = the real Schwartz functions f with f̂ ∈ C_c^∞(ℝⁿ∖{0}) supported in the cone over V∪(−V). For f ∈ 𝒮_V all components of F = (f,T₁f,…,T_Mf) are Schwartz functions.
*Certificate with auxiliary operators* for T = T₁ and u, v ≥ 0: a measurable function N on ℝⁿ with values in the real symmetric (M+1)×(M+1) matrices, ∫|N|(1+|x|)^{−L}dx < ∞ for some L, such that
  (a) ∫⟨NF,F⟩dx = 0 for all f ∈ 𝒮_V; (b) diag(Cu,−v,0,…,0)+N ≥ 0 a.e., for some C < ∞. (0.1)
T₂, …, T_M are the auxiliary operators; there is no condition on them in (b). (0.1) implies ∫|Tf|²v ≤ C∫|f|²u for f ∈ 𝒮_V. (A certificate for all f, with symbols that are smooth on S^{n−1}, is a certificate in this sense for every V. So the following theorem excludes more than the original form.)

> **Theorem C6 (no finite number of auxiliary operators helps).** Let n ≥ 2, T = T₁, and suppose that the tangential gradient of m₁ is ≠ 0 at a point ω₀ ∈ V. Let T₂, …, T_M be ANY auxiliary operators as above (M arbitrary). Then the weights
>   u = v = |x|^{−a}, n−2 < a < n (0 < a < 2 if n = 2),
> have no certificate. They are A₂ weights, so T is bounded on L²(|x|^{−a}) if m₁ ∈ C^∞(S^{n−1}).
> More precisely: let Π ∋ ω₀ be a 2-plane such that the derivative of m₁ along the circle Π∩S^{n−1} at ω₀ is ≠ 0, and write x = (x′,x″), x′ ∈ Π, x″ ∈ Π^⊥. If ∫u(x)(1+|x′|)^{−L}dx < ∞ for some L and there is a certificate, then ∫_{Π^⊥}v(x′,x″)dx″ is bounded by a polynomial in x′ (n = 2: v itself is bounded by a polynomial).

So for no operator T ≠ cI with a smooth homogeneous symbol in ℝⁿ, n ≥ 2, the existence of a certificate is equivalent to boundedness, whatever finite set of singular integrals is added: Riesz transforms of all orders, directional Hilbert transforms (their symbols are smooth away from a hyperplane), smooth or sharp projections to finitely many cones, and so on. For n = 1 the proof breaks down at one point only: S⁰ has no tangential direction.

> **Theorem C7 (one operator, every p, every local expression).** Let n ≥ 2, m = m₁ ∈ C^∞(S^{n−1}) not constant, Γ = m(S^{n−1}), and suppose that Γ lies on no circle with centre on the real axis (for example T = a single Riesz transform). Let A(x,s), B(x,t) ≥ 0 be measurable in x, continuous and even in s, t, A(x,0) = 0 (for example Cu(x)|s|^p and v(x)|t|^p, 0 < p < ∞), and let Φ: ℝⁿ×ℝ² → ℝ be measurable in x, continuous in z, |Φ(x,z)| ≤ c(x)(|z|^{κ}+|z|^{L}), 0 < κ < L, ∫c(x)(1+|x|)^{−L}dx < ∞, with
>   (a′) ∫Φ(x,f(x),Tf(x))dx = 0 for all f ∈ 𝒮₀; (b′) A(x,s)−B(x,t)+Φ(x,s,t) ≥ 0 for a.e. x and all s, t.
> Then B = 0. So for no p there is a criterion of the form "there is a local expression Φ(x,f,Tf) with integral zero and Cu|f|^p−v|Tf|^p+Φ(x,f,Tf) ≥ 0".

(𝒮₀ = real Schwartz functions with f̂ ∈ C_c^∞(ℝⁿ∖{0}). For quadratic Φ and p = 2 this is Theorem C1 (i), (ii) of [CS].)

*Not excluded.* (1) Local expressions Φ that are not quadratic AND contain auxiliary operators. (2) Infinitely many auxiliary operators. (3) Conditions that contain an inequality ∫Φ(x,F)dx ≤ 0 instead of an identity: then Φ = v|Tf|²−Cu|f|² is allowed and the condition is empty. (4) Certificates as *sufficient* conditions: for n ≥ 3 there are nontrivial ones for unbounded weights ([CS], CS.6 (2)); Theorem C6 limits them.

## CS2.1. Proof of Theorem C6

**Step 1 (independence, a priori bound).** On V the functions 1, m₁ are linearly independent over ℝ (m₁ is not constant). Choose a maximal subset of {1,m₁,…,m_M}, linearly independent over ℝ on V, that contains 1 and m₁; then F = AF̃ for f ∈ 𝒮_V, with a constant real matrix A and the vector F̃ of the chosen components (on −V use m_j(−ω) = \overline{m_j(ω)}). A^TNA satisfies (a) for F̃, and since the rows 0 and 1 of A are unit vectors, (b) for A^TNA is (b) multiplied by A^T, A. So we may assume that 1, m₁, …, m_M are linearly independent over ℝ on V. *Then for every x the vectors F(x), f ∈ 𝒮_V, span ℝ^{M+1}:* F(x) = c·Re∫e^{ix·ξ}μ(ξ)f̂(ξ)dξ over the cone of V, μ = (1,m₁,…,m_M), f̂ an arbitrary function; if a real vector α is orthogonal to all F(x), then Σα_jm_j = 0 on V, α = 0. By compactness there are finitely many f^{(i)} ∈ 𝒮_V such that G = Σ_iF^{(i)}(F^{(i)})^T ≥ 1 (unit matrix) on {|x| ≤ 1}. By translation and dilation (𝒮_V is invariant) (a) gives ∫tr(N(x)G((x−z)/r))dx = 0. Let P = diag(Cu,−v,0,…,0)+N ≥ 0. Then
  ∫tr(P(x)G((x−z)/r))dx+∫vG₁₁((x−z)/r)dx = C∫uG₀₀((x−z)/r)dx.
Both terms on the left are ≥ 0, G ≥ 1 on the unit ball, G₀₀ is a Schwartz function, and |N| ≤ tr P+Cu+v. So for every A there is C_A with
  ∫_{B(z,r)}(|N|+v)dx ≤ C_A∫u(x)(1+|x−z|/r)^{−A}dx for all balls. (1.1)
Take r = √n, z ∈ ℤⁿ, multiply by (1+|z′|)^{−L} and sum over z; for A > L+n
  ∫(|N(x)|+v(x))(1+|x′|)^{−L}dx ≤ C∫u(x)(1+|x′|)^{−L}dx < ∞. (1.2)
So N_Π(x′) = ∫N(x′,x″)dx″, v_Π, u_Π exist for a.e. x′, with the corresponding integrability, and diag(Cu_Π,−v_Π,0,…,0)+N_Π ≥ 0. (n = 2: nothing has to be done.)

**Step 2 (restriction to the plane).** *N_Π satisfies (a) for the operators T_j^Π on ℝ² = Π with the symbols m_j|_Π and the arc V_Π = V∩Π.* Let f₂ ∈ 𝒮_{V_Π}(ℝ²), χ ∈ 𝒮(ℝ^{n−2}) real, χ̂ ∈ C_c^∞, χ(0) = 1, f(x) = f₂(x′)χ(x″/R). For large R f̂ is supported in the cone over V∪(−V). On this support m_j(ξ′,ξ″)−m_j(ξ′,0) = Σ_lξ″_lg_{jl}(ξ′,ξ″) with smooth g_{jl}. So
  T_jf(x) = (T_j^Πf₂)(x′)χ(x″/R)+R^{−1}E_R(x′,x″/R),
E_R bounded in 𝒮(ℝⁿ) uniformly in R. With (1.2), 0 = ∫⟨NF,F⟩dx = ∫⟨N(x)F₂(x′),F₂(x′)⟩χ(x″/R)²dx+O(R^{−1}) → ∫⟨N_ΠF₂,F₂⟩dx′ (dominated convergence). ∎

**Step 3 (the plane).** Let n = 2, V an open arc, ω(φ) = (cos φ, sin φ) ∈ V for φ ∈ I, τ(φ) = ω′(φ), μ(φ) = (m_j(ω(φ)))_{0≤j≤M}, and let N satisfy (a). For complex vectors a, b let B_η(a,b) = Σ_{j,k}N̂_{jk}(η)a_j\overline{b_k}, a distribution in η ∈ ℝ².
> **Lemma.** *For every φ ∈ I the function A_φ(x) = Σ_{j,k}N_{jk}(x)m_j′(φ)\overline{m_k′(φ)}, m_j′(φ) = (d/dφ)m_j(ω(φ)), is a polynomial in x.*

*Proof.* By polarization and complexification Σ_{j,k}∫N_{jk}T_jf\overline{T_kg}dx = 0 for complex f, g with f̂, ĝ ∈ C_c^∞ supported in the cone over V. As in [CS], CS.1, this means Σ_{j,k}N̂_{jk}(η)m_j(ξ)\overline{m_k(ξ+η)} = 0 as a distribution on {(ξ,η) : ξ, ξ+η ∈ cone(V)}; the coefficients are smooth there, so for every fixed ξ it is an identity of distributions in η. Let φ ∈ I, η₀ ≠ 0, ξ = λω(φ), λ → ∞. For η near η₀, ξ+η has the angle φ+δ with δ = δ(λ,η) = (η·τ(φ))/λ+O(λ^{−2}), in C^∞ with respect to η. So
  0 = B_η(μ(φ),μ(φ+δ)) = B_η(μ,μ)+δB_η(μ,μ′)+½δ²B_η(μ,μ″)+O(λ^{−3}) (at φ).
The limits λ → ∞ give one after another, on {η : η·τ(φ) ≠ 0}: B_η(μ,μ) = 0, B_η(μ,μ′) = 0, B_η(μ,μ″) = 0. This holds for all φ ∈ I. Differentiate B_η(μ(φ),μ′(φ)) = 0 with respect to φ (locally in η, η·τ(φ) ≠ 0): B_η(μ′,μ′)+B_η(μ,μ″) = 0. So
  B_η(μ′(φ),μ′(φ)) = 0 on {η : η·τ(φ) ≠ 0}, for all φ ∈ I. (1.3)
*It holds near every η₀ ≠ 0.* Let η₀·τ(φ₀) = 0. For φ ≠ φ₀ near φ₀ η₀·τ(φ) ≠ 0, so (1.3) holds near η₀ (in a neighbourhood that depends on φ). The matrices μ′(φ)\overline{μ′(φ)}^T depend continuously on φ, and the span of those with φ ≠ φ₀, φ near φ₀, is closed, because it has finite dimension; so it contains μ′(φ₀)\overline{μ′(φ₀)}^T, which is a linear combination of finitely many of them. So B_η(μ′(φ₀),μ′(φ₀)) = 0 near η₀. Hence Â_φ is supported in {0}, and A_φ is a polynomial. ∎

*End of the proof.* Apply the Lemma to N_Π and φ₀ with ω(φ₀) = ω₀, and test diag(Cu_Π,−v_Π,0,…,0)+N_Π ≥ 0 with the vector c = μ′(φ₀) ∈ ℂ^{M+1}: c₀ = 0, because m₀ = 1, and c₁ = m₁′(φ₀) ≠ 0. This gives v_Π(x′)|m₁′(φ₀)|² ≤ A_{φ₀}(x′) for a.e. x′. For v = u = |x|^{−a}, n−2 < a < n, the hypothesis ∫u(1+|x′|)^{−L}dx < ∞ holds for large L, since u_Π(x′) = c|x′|^{n−2−a} and n−2−a > −2; but v_Π = u_Π is not bounded near 0. ∎

*Remark.* The proof uses only ω near one direction ω₀. In words: along a direction in which the symbol of T is not constant, the vector (f,Tf,…) is, infinitesimally, free in the component Tf while f = 0; a local annihilator is polynomial on this vector.

## CS2.2. Proof of Theorem C7

**Step 1 (oscillating functions).** Let ω₁, …, ω_K ∈ S^{n−1}, s_k ∈ ℝ, ϱ_k > 0 such that the vectors ϱ_kω_k are linearly independent over ℚ, χ real with χ̂ ∈ C_c^∞(ℝⁿ), and
  f_λ(x) = χ(x)Σ_ks_k cos(λϱ_kω_k·x), λ → ∞.
For large λ f_λ ∈ 𝒮₀, and Tf_λ(x) = χ(x)Σ_ks_kRe(m(ω_k)e^{iλϱ_kω_k·x})+λ^{−1}E_λ, E_λ bounded in 𝒮(ℝⁿ). Let θ₁, …, θ_K be independent and uniformly distributed on [0,2π], ζ = Σ_ks_k(cos θ_k,Re(m(ω_k)e^{iθ_k})) ∈ ℝ², Ψ(x,r) = 𝔼Φ(x,rζ). By (a′), the growth condition and equidistribution ∫Ψ(x,χ(x))dx = 0. (Equidistribution: for g(x,θ) measurable in x, continuous in θ ∈ 𝕋^K, with sup_θ|g(x,θ)| ∈ L¹(dx), ∫g(x,λϱ₁ω₁·x,…,λϱ_Kω_K·x)dx → ∫𝔼g(x,θ)dx: approximate g by trigonometric polynomials in θ with coefficients in L¹(dx) and use the Riemann–Lebesgue lemma; Σk_lϱ_lω_l ≠ 0 for k ∈ ℤ^K∖{0}. The error term λ^{−1}E_λ is harmless by dominated convergence.) By approximation this holds for all χ ∈ C_c^∞, then for all bounded measurable χ with compact support. So for a.e. x Ψ(x,r) = 0 for all r. Taking countable dense sets of parameters and continuity in z we get: for a.e. x
  𝔼Φ(x,Σ_ks_k(cos θ_k,Re(m(ω_k)e^{iθ_k}))) = 0 for all K, s_k, ω_k. (2.1)
(Equal directions ω_k are allowed, with different ϱ_k.) Repeat each pair (s_k,ω_k) R times with s_k/√R and let R → ∞. By the central limit theorem (all moments are bounded), for a.e. x
  𝔼Φ(x,g_Σ) = 0, g_Σ a centred Gaussian vector in ℝ² with covariance Σ ∈ 𝒬, (2.2)
𝒬 = the convex cone generated by the matrices Q(ω) = (1, Re m(ω); Re m(ω), |m(ω)|²), ω ∈ S^{n−1}.

**Step 2 (completeness).** *Case 1: Γ lies on no line Re z = s₀.* As Γ lies also on no circle with centre on the real axis, no relation α+2βRe z+δ|z|² = 0 with (α,β,δ) ∈ ℝ³∖{0} holds on Γ; so the Q(ω) span the space of symmetric 2×2 matrices, and 𝒬 has interior points. For fixed x, ∫Φ(x,z)e^{−½⟨Hz,z⟩}dz = 0 for H = Σ^{−1} in an open set of positive matrices, hence, by analyticity in H, for all H > 0. This is the Laplace transform of the image of Φ(x,z)dz under z ↦ zz^T; so Φ(x,z)+Φ(x,−z) = 0. By (b′) for ±z, A(x,s)−B(x,t) ≥ 0 for all s, t. With s = 0: B = 0.
*Case 2: Γ lies on the line Re z = s₀.* T−s₀ has a purely imaginary symbol iq, q(−ω) = −q(ω), q ≢ 0 continuous. As S^{n−1} is connected, q has a zero, so |q| is not constant. For Φ̃(x,s,t) = Φ(x,s,s₀s+t), (2.2) says that 𝔼Φ̃(x,αg₁,βg₂) = 0 for independent standard Gaussian g₁, g₂ and all (α²,β²) in an open cone (β²/α² between the minimum and the maximum of q²). As before, by the Laplace transform in (s²,t²), Φ̃(x,s,t)+Φ̃(x,−s,t)+Φ̃(x,s,−t)+Φ̃(x,−s,−t) = 0. Add (b′) for the four points (±s,s₀(±s)±t) and use that A, B are even: 4A(x,s)−2B(x,s₀s+t)−2B(x,s₀s−t) ≥ 0. With s = 0: B(x,t) ≤ A(x,0) = 0. ∎

*Remark.* For the Hilbert transform (n = 1) Γ = {−i,i}, 𝒬 contains only multiples of the unit matrix, and every Φ whose mean over circles vanishes satisfies (2.2); this is the room for the theorem of Cotlar and Sadosky. If |m| is constant and m is not (Beurling–Ahlfors), then Φ = b(|t|²−|s|²), b constant, is not excluded for p = 2.

## CS2.3. Text for the panel (proposal)

"*What is excluded.* Let n ≥ 2 and let T ≠ cI have a smooth homogeneous symbol. (i) For p = 2 the condition 'there is a matrix function N with ∫⟨NF,F⟩ = 0 for all f, where F = (f,Tf,S₂f,…,S_Mf), and diag(Cu,−v,0,…,0)+N ≥ 0 a.e.' does not characterize the pairs u, v for which T: L²(u) → L²(v) is bounded, for any finite number of auxiliary homogeneous multiplier operators S_j that are smooth near one direction in which the symbol of T is not constant: it fails for the A₂ weights u = v = |x|^{−a}, n−2 < a < n. (ii) For one Riesz transform and every p no local expression Φ(x,f,Tf) with ∫Φ(x,f,Tf)dx = 0 for all f satisfies Cu|f|^p−v|Tf|^p+Φ ≥ 0, unless v = 0. This is not a statement about every conceivable criterion; for n ≥ 3 certificates with auxiliary operators are useful sufficient conditions."

## CS2.4. Ledger, points to attack

| Claim | Status |
|---|---|
| Theorem C6 | proved; quoted only: T is bounded on L²(A₂ weight) |
| Theorem C7 | proved |
| Remarks | not used |

*Points to attack.* (1) C6, Step 1: linear independence over ℝ, not over ℂ; the identity for tr(PG); (1.1) for all A. (2) C6, Step 2: the error term with (1.2). (3) C6, Step 3: the expansion in 1/λ in C^∞ of η, and the closure argument at η₀ ∥ ω(φ₀). (4) C7, Step 1: equidistribution for a function that is only measurable in x. (5) C7, Case 2: |q| is not constant.
