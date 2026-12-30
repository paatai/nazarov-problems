Curated by Paata Ivanisvili

# N017, Part CS: the Cotlar–Sadosky criterion has no analogue of the same kind for homogeneous Calderón–Zygmund operators in ℝⁿ, n ≥ 2, nor for individual Haar multipliers

Constructor A. Written Wednesday 30 December 2026. Self-contained; nothing from [A], [B], [B2] is used.

## CS.0. The question and the answer

*Source* (footnote 1 of the first source of N017): H: L²(u) → L²(v) is bounded if and only if there are h ∈ H¹ and C > 0 such that the matrix with the rows (Cu−v, Cu+v−h), (Cu+v−h̄, Cu−v) is positive semidefinite a.e. "No generalization of this condition to other Calderón–Zygmund operators is known."

**What the condition is.** Let f be real, f_± = (f ± iHf)/2 (spectrum in ±ξ > 0). Then ∫Cu|f|²−v|Hf|² = ∫(Cu−v)(|f_+|²+|f_−|²)+2Re∫(Cu+v)f_+\overline{f_−}, and ∫hf_+\overline{f_−} = 0 for analytic h. Since 2Re(hf_+\overline{f_−}) = ½Re h (f²−(Hf)²)−Im h fHf, the condition says: *there is a real symmetric 2×2 matrix function N(x) such that*
  (a) ∫⟨N(x)F(x),F(x)⟩dx = 0 for F = (f,Hf) and all f; (b) diag(Cu(x),−v(x))+N(x) ≥ 0 for a.e. x. (1)
(N = −½(Re h, −Im h; −Im h, −Re h).) (a) and (b) imply trivially ∫|Hf|²v ≤ C∫|f|²u; the theorem of Cotlar and Sadosky is the converse. (1) makes sense for every operator T. We show that for the operators in the title the set of the N with (a) is so small that (b) holds only for trivial weights, although T is bounded for many others. So in dimension n ≥ 2 there is no criterion of this kind. The reason is that S⁰ = {−1,1} is not connected, while S^{n−1} is.

**Definitions.** n ≥ 1. T₁, …, T_M are Fourier multiplier operators, (T_jf)^ = m_j f̂, m_j ∈ C^∞(ℝⁿ∖{0}) homogeneous of degree 0, m_j(−ξ) = \overline{m_j(ξ)} (so T_jf is real for real f); T₀ = I, m₀ = 1. 𝒮₀ = the real Schwartz functions f with f̂ ∈ C_c^∞(ℝⁿ∖{0}); then T_jf ∈ 𝒮₀. F = (f,T₁f,…,T_Mf), |Tf|² = Σ_{j≥1}|T_jf|².
*Local annihilator* of (I,T): a measurable function N on ℝⁿ with values in the real symmetric (M+1)×(M+1) matrices, ∫|N(x)|(1+|x|)^{−L}dx < ∞ for some L, with ∫⟨NF,F⟩dx = 0 for all f ∈ 𝒮₀.
*Certificate* for T, C and the weights u, v ≥ 0: a local annihilator N with diag(Cu,−v,…,−v)+N ≥ 0 a.e. If there is one, then ∫|Tf|²v ≤ C∫|f|²u for f ∈ 𝒮₀. (Complex Hermitian N give nothing new: with N also Re N has the same properties.)

> **Theorem C1 (one operator).** Let n ≥ 2, M = 1, m = m₁ not constant. Then every local annihilator is constant. More precisely, let Γ = m(S^{n−1}) ⊂ ℂ.
> (i) If Γ lies on no circle with centre on the real axis and on no line Re z = s, then N = 0 is the only local annihilator.
> (ii) If Γ lies on the line Re z = s, the local annihilators are b(−2s, 1; 1, 0), b ∈ ℝ. This is the case of a single Riesz transform (s = 0).
> (iii) If Γ lies on the circle |z−s| = ρ, s ∈ ℝ, they are b(s²−ρ², −s; −s, 1), b ∈ ℝ.
> Hence a certificate exists only if v = 0 a.e. in the cases (i), (ii), and only if v ≤ b ≤ Cρ^{−2}u a.e. for a constant b in the case (iii).

> **Theorem C2 (the vector of Riesz transforms, M. Riesz systems).** Let n ≥ 2, T = (R₁,…,R_n). Every local annihilator is a polynomial, of the form N = α(x)diag(1,−1,…,−1)+Σ_kβ_k(x)(E_{0k}+E_{k0}). A certificate exists if and only if there is a constant b with v ≤ b ≤ Cu a.e.

> **Theorem C3 (larger systems in the plane).** Let n = 2, let m₀ = 1, m₁, …, m_M be linearly independent and real-analytic on S¹ (for example finitely many different iterated Riesz transforms, modulo linear relations). Then every local annihilator is a polynomial, and a certificate can exist only if v is locally bounded.

> **Theorem C4 (individual Haar multipliers).** Let T_εh_I = ε_Ih_I, ε_I = ±1, on [0,1), and let ε_I (I ∋ x) change its sign infinitely often for a.e. x. Let 𝒦 be the set of the maximal dyadic I with ε_I ≠ ε_{[0,1)}. With integrable N and finite Haar sums f the local annihilators are exactly N = A(x)diag(1,−1), A integrable and constant on each K ∈ 𝒦. A certificate exists if and only if v ≤ A ≤ Cu for such an A.

> **Corollary C5.** For none of the operators in C1-C4 (m not constant) boundedness from L²(u) to L²(v) is equivalent to the existence of a certificate. For example T is bounded on L²(|x|^{−a}), 0 < a < n (Muckenhoupt weights; Coifman-Fefferman), but |x|^{−a} is not locally bounded; for C4 take a dyadic A₂ weight that is unbounded on every K ∈ 𝒦.

*Not claimed:* the impossibility of every conceivable generalization. Operators with discontinuous symbols on S^{n−1} (for example the directional Hilbert transform, where analytic functions with respect to a half space exist) and systems of more operators for n ≥ 3 are not covered; for these there are nontrivial local annihilators (Section CS.6).

## CS.1. The equation for the Fourier transform of N

Let N be a local annihilator. By polarization the symmetric bilinear form ∫⟨NF,G⟩ vanishes on 𝒮₀, and its sesquilinear extension vanishes for all complex f, g with f̂, ĝ ∈ C_c^∞(ℝⁿ∖{0}). N defines a tempered distribution, N̂ its Fourier transform. As ∫N_{jk}T_jf\overline{T_kg}dx = c∫∫f̂(ξ)\overline{ĝ(ζ)}m_j(ξ)\overline{m_k(ζ)}N̂_{jk}(ζ−ξ)dξdζ, we get, as distributions on {(ξ,η): ξ ≠ 0, ξ+η ≠ 0},
  Σ_{j,k=0}^MN̂_{jk}(η)m_j(ξ)\overline{m_k(ξ+η)} = 0. (2)
**Lemma 1.** *Suppose that for every η₀ ≠ 0 the only complex symmetric matrix Z with*
  Σ_{j,k}Z_{jk}m_j(ξ)\overline{m_k(ξ+η₀)} = 0 for all ξ ≠ 0, −η₀ (3)
*is Z = 0. Then every local annihilator is a polynomial.*
*Proof.* Let φ_{jk}(ξ,η) = m_j(ξ)\overline{m_k(ξ+η)}+m_k(ξ)\overline{m_j(ξ+η)} (j < k), φ_{jj} = m_j(ξ)\overline{m_j(ξ+η)}; L of them. By hypothesis they are linearly independent as functions of ξ for η = η₀, so there are points ξ₁, …, ξ_L with an invertible matrix (φ_{jk}(ξ_i,η₀)). Let a_i ≥ 0 be smooth functions with small supports near ξ_i and integral 1. Test (2) with a_i(ξ): Σ_{j≤k}M_{i,jk}(η)N̂_{jk}(η) = 0 near η₀, with the smooth functions M_{i,jk}(η) = ∫a_i(ξ)φ_{jk}(ξ,η)dξ, and the matrix M(η) is invertible near η₀. So N̂ = 0 near η₀. Hence supp N̂ ⊂ {0}. ∎

**Lemma 2.** *If a polynomial N is a local annihilator, then so are its homogeneous parts and all its partial derivatives. A constant matrix N is a local annihilator if and only if Σ_{j,k}N_{jk}m_j(ω)\overline{m_k(ω)} = 0 for all ω ∈ S^{n−1}.*
*Proof.* The T_j commute with translations and dilations, and 𝒮₀ is invariant. So N(·+h) and N(λ·) are local annihilators for h ∈ ℝⁿ, λ > 0; differentiate in h, and compare the powers of λ. The last claim is Plancherel's theorem: ∫|f̂|²Σ_{jk}N_{jk}m_j\overline{m_k}dξ = 0 for all f ∈ 𝒮₀, and the symbol is even in ξ (N is real and symmetric). ∎

**Lemma 3 (two directions).** (3) *for ξ = rω, r → ∞, gives* Σ_{j,k}Z_{jk}m_j(ω)\overline{m_k(ω)} = 0 *for all* ω ∈ S^{n−1}. (4)

## CS.2. Proof of Theorem C1

*N is a polynomial.* Let Z = (A, B; B, D) satisfy (3), that is A+B(m(ξ)+\overline{m(ξ+η₀)})+Dm(ξ)\overline{m(ξ+η₀)} = 0. By (4)
  A+2B Re z+D|z|² = 0 for all z ∈ Γ. (5)
Γ is connected (n ≥ 2) and has more than one point; so it is infinite. The real and the imaginary part of (5) are equations α+2βRe z+δ|z|² = 0 with real coefficients. If such an equation is not trivial and has infinitely many solutions, its solution set is a line Re z = s or a circle with centre s ∈ ℝ, and two different sets of this kind have at most two common points. So, if Z ≠ 0, then Γ lies on exactly one such set 𝒞, and Z = λ(α, β; β, δ), λ ∈ ℂ∖{0}, where α+2βRe z+δ|z|² = 0 is the equation of 𝒞. Let E(z,w) = α+β(z+w̄)+δzw̄. *If z, w ∈ 𝒞 and E(z,w) = 0, then z = w.* For the line (α, β, δ) = (−2s, 1, 0): E = i(Im z−Im w). For the circle (α,β,δ) = (s²−ρ²,−s,1): E = (z−s)\overline{(w−s)}−ρ², and |z−s| = |w−s| = ρ. So (3) gives m(ξ) = m(ξ+η₀) for all ξ ≠ 0, −η₀. Then m(ξ) = m(ξ+kη₀) → m(η₀/|η₀|) as k → ∞ if ξ ∉ ℝη₀, so m is constant; a contradiction. By Lemma 1 N is a polynomial.
*N is constant.* By Lemma 2 and (5) the constant local annihilators are those listed in (i)-(iii). In case (i) all polynomials vanish by Lemma 2. In the cases (ii), (iii) every polynomial N is of the form b(x)N⁰, N⁰ the matrix in (ii) or (iii): apply this to the derivatives of order i of the homogeneous part of degree i. Suppose b has a homogeneous part of degree i ≥ 1. A suitable derivative of order i−1 is a linear form l(x) = c·x, c ≠ 0, and l(x)N⁰ is a local annihilator. In case (iii) this says ∫l(x)(|(T−s)f|²−ρ²f²)dx = 0. With μ = (m−s)/ρ, |μ| = 1, and x = i∇_ξ on the Fourier side, ∫l|(T−s)f|²−ρ²lf² = c′∫(ic·∇μ)\bar μ|f̂|²dξ, and (ic·∇μ)\bar μ is real (|μ| = 1) and even, so it vanishes. In case (ii) it says ∫l(x)f(T−s)f dx = 0; T−s has the symbol iq, q real and odd, and ∫l f(T−s)f = c′∫i(∇f̂·c)\overline{iqf̂}dξ; its real part is −½c′∫(c·∇q)|f̂|²dξ up to sign, c·∇q is even, so c·∇q = 0. In both cases m(ξ+tc) is constant in t on lines that avoid 0, hence m(ξ) = lim_{t→∞}m(ξ+tc) = m(c/|c|) for ξ ∉ ℝc, and m is constant; a contradiction. So b is constant.
*Certificates.* (i), (ii): the last diagonal entry of diag(Cu,−v)+N is −v, so v = 0. (iii): the matrix with the rows (Cu+b(s²−ρ²), −sb), (−sb, b−v) is ≥ 0. So 0 ≤ v ≤ b. If b = 0, then v = 0. If b > 0: for s = 0 we get Cu ≥ ρ²b; for s ≠ 0 we get v < b and Cu ≥ b(ρ²−s²)+s²b²/(b−v) ≥ ρ²b. ∎

## CS.3. Proof of Theorem C2

Here m_j(ξ) = −iω_j, ω = ξ/|ξ|. Write Z = (A, B^T; B, D), D symmetric, B ∈ ℂⁿ; with ω′ = (ξ+η₀)/|ξ+η₀| (3) becomes
  A−iB·(ω−ω′)+ω^TDω′ = 0. (6)
By (4) A+ω^TDω = 0 for all ω, so D = −A·1 and A(1−ω·ω′) = iB·(ω−ω′). Let e = η₀/|η₀|, ν ⊥ e a unit vector. For all 0 < φ′ < φ < π there is ξ in the plane of e, ν with ω = cos φ e+sin φ ν, ω′ = cos φ′ e+sin φ′ ν (adding a multiple of e turns the direction towards e, by any amount). With δ = (φ−φ′)/2, τ = (φ+φ′)/2 and after division by 2 sin δ
  A sin δ = i(−(B·e) sin τ+(B·ν) cos τ) for all (δ,τ) in an open set.
So A = 0, B·e = B·ν = 0; as ν is arbitrary, B = 0, Z = 0. By Lemma 1 N is a polynomial. The constant local annihilators are, by Lemma 2 and the same computation with ω = ω′, exactly those with D = −A·1, B arbitrary. By Lemma 2 (derivatives of order i of the part of degree i) every polynomial N has the stated form with polynomials α, β_k.
*Certificates.* Let N be a certificate and q = −α. The diagonal entries give v ≤ q, q ≤ Cu. So q ≥ 0. *q is constant.* Suppose not. The part of highest degree of q is nonnegative and not 0, so its degree is even, 2e ≥ 2. By Lemma 2 this part of N is a local annihilator. If g ∈ O(n), then (α∘g, g^{−1}β∘g) belongs again to a local annihilator, since R(f∘g) = g^{−1}(Rf)∘g. Average over O(n): we get a local annihilator with α = −c|x|^{2e}, c > 0, and a vector field β̃ with polynomial components, homogeneous of even degree, with β̃(gx) = gβ̃(x). For g = −1 this gives β̃(x) = β̃(−x) = −β̃(x), so β̃ = 0. Hence
  ∫|x|^{2e}(f²−|Rf|²)dx = 0 for all f ∈ 𝒮₀. (7)
Let f̂(ξ) = φ(|ξ|), φ ∈ C_c^∞(0,∞) real. On the Fourier side |x|^{2e} is (−Δ)^e, and −Δ(ω_kφ(r)) = ω_k𝓛₁φ, −Δφ = 𝓛₀φ, 𝓛₀ = −∂_r²−(n−1)r^{−1}∂_r, 𝓛₁ = 𝓛₀+(n−1)r^{−2}. With Σω_k² = 1, (7) says ⟨(𝓛₁^e−𝓛₀^e)φ,φ⟩ = 0 in L²(r^{n−1}dr) for all φ. Both operators are symmetric, so 𝓛₁^e = 𝓛₀^e on C_c^∞(0,∞). But 𝓛₁^e−𝓛₀^e is a differential operator with the leading term e(n−1)r^{−2}(−1)^{e−1}∂_r^{2e−2} ≠ 0. A contradiction. So q = b is constant and v ≤ b ≤ Cu. Conversely, if v ≤ b ≤ Cu, then N = b diag(−1,1,…,1) is a certificate, because ∫|Rf|² = ∫f². ∎
*Remark.* There are local annihilators of degree 1, for example N = x_j diag(1,−1,…,−1) (since Σ_kω_k∂_jω_k = 0). Geometrically: F is the boundary value of the gradient of a harmonic function in ℝ^{n+1}_+, its stress-energy tensor is divergence free, and conformal fields X would give local annihilators; for n+1 = 2 these are the analytic functions, for n+1 ≥ 3 only finitely many fields (Killing fields) work.

## CS.4. Proof of Theorem C3

Let Z satisfy (3), e = η₀/|η₀| = (cos θ₀, sin θ₀), and write m_j(φ) for m_j at the angle θ₀+φ. As in CS.3, Σ_{jk}Z_{jk}m_j(φ)\overline{m_k(φ′)} = 0 for all 0 < φ′ < φ < π. The left side is real-analytic in (φ,φ′) ∈ ℝ², so it vanishes for all φ, φ′. As the m_j are linearly independent (then so are the \overline{m_k}), Z = 0. By Lemma 1 N is a polynomial, and v ≤ N_{11}. ∎

## CS.5. Proof of Theorem C4 and of Corollary C5

Let N = (A, B; B, D) be integrable. By polarization N is a local annihilator if and only if for all dyadic I, J ⊆ [0,1)
  ∫[A+(ε_I+ε_J)B+ε_Iε_JD]h_Ih_J dx = 0. (8)
For disjoint I, J this is trivial. I = J: with Σ = A+D, averages ⟨·⟩_I,
  ⟨Σ⟩_I = −2ε_I⟨B⟩_I. (9)
J ⊊ I: h_I is a nonzero constant on J, so ⟨A+(ε_I+ε_J)B+ε_Iε_JD, h_J⟩ = 0 (scalar product in L²). (10)
*B = 0 and D = −A.* Let 𝒥 be the set of the J that have strict ancestors of both signs. For J ∈ 𝒥 (10) with ε_I = ε_J gives ⟨Σ,h_J⟩ = −2ε_J⟨B,h_J⟩. Together with (9) for J: ⟨Σ⟩_{J′} = −2ε_J⟨B⟩_{J′} for the two halves J′ of J. By (9) for J′, ⟨Σ⟩_{J′} = −2ε_{J′}⟨B⟩_{J′}. So ⟨B⟩_{J′} = ⟨Σ⟩_{J′} = 0 if ε_{J′} ≠ ε_J. For a.e. x this happens for infinitely many J′ ∋ x. By Lebesgue's theorem B = Σ = 0 a.e.
*The form of A.* Now (10) says (1−ε_Iε_J)⟨A,h_J⟩ = 0 for all I ⊋ J: ⟨A,h_J⟩ = 0 for every J that has a strict ancestor of the opposite sign, and (8) contains no other condition. If K ∈ 𝒦, then K and all J ⊊ K have such an ancestor ([0,1) or K). So A is constant on K. Conversely, if J is not contained in any K ∈ 𝒦, then J and all its ancestors have the sign ε_{[0,1)}, and nothing is required. The K ∈ 𝒦 cover [0,1) up to a null set.
*Certificates.* diag(Cu,−v)+A diag(1,−1) ≥ 0 means −A ≤ Cu and v ≤ −A. Replace A by −A. ∎
*Corollary C5.* C1-C3: the T_j are bounded on L²(|x|^{−a}), 0 < a < n, because |x|^{−a} is an A₂ weight, but by C1-C3 a certificate for u = v = |x|^{−a} would make v locally bounded. C4: T_ε is bounded on L²(u) for every dyadic A₂ weight u. Let u₀(x) = ½x^{−1/2} on [0,1), a dyadic A₂ weight with ⟨u₀⟩ = 1, ⟨u₀^{−1}⟩ = 4/3, and let u be the copy of u₀ on each K ∈ 𝒦. For dyadic I ⊆ K the A₂ product is that of u₀; every other dyadic I is, up to a null set, a union of intervals K ∈ 𝒦, so ⟨u⟩_I⟨u^{−1}⟩_I = 4/3. So u is a dyadic A₂ weight, unbounded on every K. A certificate would make v = u bounded on K. ∎

## CS.6. What is behind it, and what is not excluded

*Duality.* Let 𝓛 be the closed linear span, in L¹, of the matrix functions F(x)F(x)^T, f ∈ 𝒮₀, and 𝓛_+ the closed convex cone generated by them. Boundedness with the constant C means ∫tr(diag(Cu,−v)G)dx ≥ 0 for G ∈ 𝓛_+; the existence of a certificate is (up to closure questions) the same inequality for all G ∈ 𝓛 with G(x) ≥ 0 a.e. So a Cotlar–Sadosky theorem holds if every pointwise positive G ∈ 𝓛 is a limit of sums ΣF_iF_i^T. For H this is the factorization of nonnegative trigonometric polynomials and of H¹ functions (Fejér, F. Riesz). By C1, C2 for n ≥ 2 the span 𝓛 contains, up to finitely many linear conditions, ALL integrable symmetric matrix functions, so this property fails completely.
*Not excluded.* (1) Symbols that are discontinuous on S^{n−1}. For the directional Hilbert transform H_θ (symbol −i sgn(ξ·θ)) every h with spectrum in the half space ξ·θ ≥ 0 gives a local annihilator as for n = 1. (2) For n ≥ 3 larger systems have nontrivial integrable local annihilators: if f̂ = |ξ|²ĝ, then R_jR_kf = −∂_j∂_kg up to sign, and ∫Σa_{jklm}(x)∂_j∂_lg ∂_k∂_mg dx = 0 for all g if a is antisymmetric in (j,k) and in (l,m), symmetric under the exchange of the pairs, and Σ_{j,l}∂_j∂_la_{jklm} = 0. We do not know whether they are of any use for weights. (3) Conditions that are not of the form "a pointwise inequality for a matrix function from a linear space".

## CS.7. Ledger, points to attack

| Claim | Status |
|---|---|
| Theorems C1, C2, C3, C4 | proved |
| Corollary C5 (no criterion of this kind) | proved; quoted: Calderón-Zygmund operators are bounded on L²(A₂ weight), martingale transforms on L²(dyadic A₂ weight) |
| the theorem of Cotlar and Sadosky for n = 1 | quoted (source), not used |
| remarks in CS.6 (1), (2) | heuristic, not used |

*Points to attack.* (1) Section CS.1: (2) is an identity of distributions on ξ ≠ 0, ξ+η ≠ 0; m_j is smooth there. (2) C1: (5) for complex A, B, D. (3) C2: every pair 0 < φ′ < φ < π occurs. (4) C2: averaging over O(n), parity of β̃. (5) C4: only a.e. x with infinitely many sign changes.
*Numerical sanity check* (n = 2, one random f): ∫α(f²−|Rf|²) = 0 up to 10⁻⁶ for α = 1, x₁, x₂, but −1.7, 0.11, 0.12 for α = |x|², x₁²−x₂², x₁x₂ (scale 5 to 15).
*Literature* (short search, 30 December 2026). The proof of the theorem of Cotlar and Sadosky uses the shift and the splitting into analytic and antianalytic functions (survey: C. Sadosky, Liftings of kernels shift-invariant in scattering systems, MSRI Publ. 33); extensions known to us concern L^p, product domains and ordered groups, not Riesz transforms. The necessary condition (4) for quadratic expressions of Riesz transforms is the one of compensated compactness (Coifman, Lions, Meyer and Semmes, 1993). The rigidity statements C1-C4 were not found; they may be known in another language (null Lagrangians).
