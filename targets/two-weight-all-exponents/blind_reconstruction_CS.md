Curated by Paata Ivanisvili

# N017, Cotlar–Sadosky certificates, S1 to S5: blind reconstruction

STATUS: FINAL, 9:47 to 9:53 AM PT, 30 December 2026. Read: `blind_inputs/n017_CS_blind_statements.md` (md5 3202a62767eb0e530ec94c8e58f835ff) only.

## 0. Verdicts
| Statement | Verdict | Level |
|---|---|---|
| S1 | **PROVED** (Section 2) | 1 |
| S2 | **PROVED** (Section 2) | 1 |
| S3 | **PROVED** (Section 3), with the complete list of the annihilators | 1 |
| S4 | **PROVED** (Section 4) | 1 |
| S5 | **PROVED** (Section 5) | 1 |

## 1. Two lemmas
Notation: m_0 = 1, T_0 = id, f̂(ξ) = ∫f(x)e^{−ix·ξ}dx, B(f,g) = Σ_{j,k=0}^M∫N_{jk}T_jf·T_kg dx. N is a local annihilator, so the entries are tempered distributions; Ň_{jk}(ζ) := ∫N_{jk}(x)e^{ix·ζ}dx ∈ 𝒮'.
**(1.1)** *B(f,g) = 0 for all complex f, g with f̂, ĝ ∈ C_c^∞(ℝⁿ∖{0}).* For real f, g ∈ 𝒮₀ this is polarization (N is symmetric). As m_j(−ξ) = conj m_j(ξ), T_j maps real functions to real functions, T_jf̄ = conj(T_jf), and real and imaginary parts of f are in 𝒮₀; B is bilinear over ℂ.
**Lemma 1.** Let ζ_0 ≠ 0. Suppose that S = 0 is the only complex symmetric (M+1)×(M+1) matrix with Σ_{j,k}S_{jk}m_j(ξ)m_k(ζ_0−ξ) = 0 for all ξ ∈ ℝⁿ∖{0,ζ_0}. Then all Ň_{jk} vanish in a neighbourhood of ζ_0. If this holds for every ζ_0 ≠ 0, then N is (a.e. equal to) a matrix of polynomials.
*Proof.* With f̂ = φ, ĝ = ψ: T_jf·T_kg = (2π)^{−2n}∫e^{ix·ζ}[(m_jφ)∗(m_kψ)](ζ)dζ, so (1.1) says Σ_{j,k}⟨Ň_{jk},(m_jφ)∗(m_kψ)⟩ = 0 for all φ, ψ ∈ C_c^∞(ℝⁿ∖{0}). Let ξ_0 ≠ 0 and let φ run through an approximate identity at ξ_0. Then (m_jφ)∗(m_kψ) → m_j(ξ_0)(m_kψ)(·−ξ_0) in C_c^∞. So for every ξ_0 ≠ 0
(1.2) Σ_{j,k}m_j(ξ_0)m_k(ζ−ξ_0)Ň_{jk}(ζ) = 0 as a distribution of ζ ∈ ℝⁿ∖{ξ_0}.
For j ≤ k let e_{jk}(ξ,ζ) = m_j(ξ)m_k(ζ−ξ)+m_k(ξ)m_j(ζ−ξ) (j < k), e_{jj} = m_j(ξ)m_j(ζ−ξ). By the assumption the functions e_{jk}(·,ζ_0) are linearly independent on ℝⁿ∖{0,ζ_0}; so there are points ξ_i ≠ 0, ζ_0, as many as pairs j ≤ k, with det(e_{jk}(ξ_i,ζ_0)) ≠ 0. The matrix E(ζ) = (e_{jk}(ξ_i,ζ)) is smooth and invertible for ζ near ζ_0. By (1.2) with ξ_0 = ξ_i and N_{jk} = N_{kj}, E(ζ) applied to the vector (Ň_{jk})_{j≤k} is 0 near ζ_0; multiply by E(ζ)^{−1}. If all Ň_{jk} are supported in {0}, they are finite sums of derivatives of δ_0, and N_{jk} are polynomials. ∎
**Lemma 2.** Let the N_{jk} = N_{kj} be real polynomials. N is a local annihilator if and only if for all r = 0,1,2,…, all x ∈ ℝⁿ and all η ∈ ℝⁿ∖{0}
(E_r) Σ_{|κ|=r}(1/κ!)Σ_{j,k}conj(m_j(η))·∂^κm_k(η)·∂^κN_{jk}(x) = 0.
*Proof.* Let f̂ = φ, ĝ = ψ ∈ C_c^∞(ℝⁿ∖{0}). Multiplication by x_l becomes i∂_{η_l}, so by Plancherel's theorem B(f̄,g) = (2π)^{−n}∫conj(φ)𝒟ψ dη, 𝒟ψ = Σ_{j,k}conj(m_j)N_{jk}(i∂)(m_kψ) = Σ_κ(i^{|κ|}/κ!)Σ_{j,k}conj(m_j)∂^κm_k·(∂^κN_{jk})(i∂)ψ (Leibniz' rule). By (1.1) N is a local annihilator iff 𝒟ψ = 0 for all ψ. Apply 𝒟 to functions which are e^{−ix·η} near a given point: since (i∂)^κe^{−ix·η} = x^κe^{−ix·η}, 𝒟 = 0 is equivalent to Σ_ri^rσ_r(η,x) = 0 for all η ≠ 0, x, where σ_r is the left side of (E_r). As ∂^κm_k is homogeneous of degree −|κ|, σ_r(sη,x) = s^{−r}σ_r(η,x) for s > 0. So all σ_r vanish. ∎
In particular (r = 0): if N is a polynomial annihilator, then the constant matrix N(x) is an annihilator for each fixed x.

## 2. S2 and S1
Let n ≥ 2, M = 1, m = m_1 not constant, N = (α,β;β,γ), p = Re m (even), q = Im m (odd).
**Step 1: N is a polynomial.** Let ζ ≠ 0, a, b, c ∈ ℂ and a+b(m(ξ)+m(ζ−ξ))+c m(ξ)m(ζ−ξ) = 0 for all ξ ≠ 0, ζ. Put μ = m(ζ). For ξ = sω, |ω| = 1, s → 0+: (a+bμ)+(b+cμ)m(ω) = 0 for all ω. As m is not constant, b = −cμ, a = cμ². If c ≠ 0, then (m(ξ)−μ)(m(ζ−ξ)−μ) = 0 for all ξ ≠ 0, ζ. Let ω be a unit vector with m(ω) ≠ μ. Then m(ζ−sω) = μ for all large s, and s → ∞ gives m(−ω) = μ, that is m(ω) = conj μ. So m takes on the sphere S^{n−1} only the values μ and conj μ. S^{n−1} is connected (n ≥ 2), so m is constant, a contradiction. Hence a = b = c = 0, and Lemma 1 applies to every ζ ≠ 0.
**Step 2: the values of N.** (E_0): α(x)+2p(η)β(x)+|m(η)|²γ(x) = 0 for all x, η. Let W ⊂ ℝ³ be the span of the vectors (1,2p(η),|m(η)|²). *dim W ≥ 2:* otherwise p and |m|², hence q², are constant on S^{n−1}; q is odd and continuous on a connected sphere, so it has a zero, q ≡ 0, and m = p is constant. So W^⊥ is {0} or ℝ(a,b,c) with one vector (a,b,c) ≠ 0, and
(2.1) (α,β,γ)(x) = P(x)(a,b,c), P a real polynomial; a+2bp(η)+c|m(η)|² = 0 for all η.
**Step 3: P is constant.** (E_1): Σ_l∂_lm(η)(∂_lβ(x)+conj(m(η))∂_lγ(x)) = 0. With e = ∇P(x), x fixed: (b+c·conj m(η))·∂_em(η) = 0 for all η ≠ 0. Let O = {η ≠ 0: ∂_em(η) ≠ 0}, an open set. On O b+c·conj m = 0. If c ≠ 0, m is constant on O, so ∂_em = 0 on O; if c = 0, then b = 0 (if O ≠ ∅), and a = 0 by (2.1), a contradiction. So O = ∅. If e ≠ 0: for η ∉ ℝe the line η+se does not meet 0, so m(η) = m(η+se) = m(e+η/s) → m(e) (s → +∞); so m = m(e) outside the line ℝe, and by continuity m is constant (n ≥ 2), a contradiction. So ∇P ≡ 0. **Every local annihilator is constant.**
**Step 4: certificates.** Let diag(Cu,−v)+N ≥ 0 a.e., N constant. Then 0 ≤ v ≤ γ a.e.; put b_0 = γ ≥ 0. If γ = 0, then v = 0 a.e. and v ≤ 0 ≤ u. Let γ > 0. The determinant gives (Cu+α)(γ−v) ≥ β². If v(x) < γ: Cu ≥ −α+β²/(γ−v) ≥ −α+β²/γ. If v(x) = γ: β = 0 and Cu ≥ −α, the same bound. By (E_0) −α = 2pβ+|m|²γ for every η, so
−α+β²/γ = γ|m(η)+β/γ|² =: c_0 for every η.
c_0 is a constant and it is not 0, because m is not the constant −β/γ. So u ≥ c_0/C and v ≤ γ ≤ C'u a.e. with C' = γC/c_0. ∎ **S2: PROVED.**

**S1.** For m(ξ) = −iξ_j/|ξ|: p = 0, |m|² = ξ_j²/|ξ|² is not constant (n ≥ 2). By S2 N is constant, and (E_0) says α+γω_j² = 0 for all |ω| = 1, so α = γ = 0, N = b(0,1;1,0). Conversely ∫2b f·R_jf dx = 0 for real f, since R_j is antisymmetric. If diag(Cu,−v)+N ≥ 0, then −v ≥ 0, so v = 0 a.e. (and for v = 0 the matrix N = 0 is a certificate for every u). ∎ **S1: PROVED.**
(For n = 1 the sphere S^0 is not connected, and m(ξ) = −i sgn ξ takes only the two values μ, conj μ: Step 1 fails exactly for the Hilbert transform.)

## 3. S3
n ≥ 2, M = n, m_k(ξ) = −iξ_k/|ξ|. Write symmetric matrices as (s,bᵀ;b,B) with s a number, b a vector, B an n×n matrix; M(ω) = (1,−iω) ∈ ℂ^{n+1} for unit vectors ω.
**Step 1: N is a polynomial.** Let ζ ≠ 0, e = ζ/|ζ|, S = (s,bᵀ;b,B) complex symmetric with M(ξ/|ξ|)ᵀSM((ζ−ξ)/|ζ−ξ|) = 0 for all ξ ≠ 0, ζ. For ξ = tω, t → ∞: 0 = M(ω)ᵀSM(−ω) = s+ωᵀBω for all ω (the terms with b cancel), so B = −sI. For ξ = tω, t → 0+: M(ω)ᵀSM(e) = 0 for all ω; the vectors M(ω) span ℂ^{n+1} (sums and differences of M(ω), M(−ω)), so SM(e) = 0; its last n rows give b+ise = 0. So S = s(1,−ieᵀ;−ie,−I). As n ≥ 2, there are orthogonal unit vectors ω, θ with (ω+θ)/√2 = e. For ξ = |ζ|ω/√2, ζ−ξ = |ζ|θ/√2:
0 = M(ω)ᵀSM(θ) = s(1−e·ω−e·θ+ω·θ) = s(1−√2).
So s = 0 and S = 0. Lemma 1 applies to every ζ ≠ 0. **Every local annihilator is a polynomial.**
**Step 2: the form of N.** Let N(x) = (s(x),b(x)ᵀ;b(x),B(x)), real polynomials, ω = η/|η|.
(E_0): s(x)+ωᵀB(x)ω = 0 for all ω, so B(x) = −s(x)I.
(E_1): the terms with B give −Σ_l∂_ls·Σ_kω_k∂_{η_l}ω_k = 0, since |ω|² = 1. The terms with b give −iΣ_{k,l}∂_{η_l}ω_k·∂_lb_k = 0, where ∂_{η_l}ω_k = (δ_{kl}−ω_kω_l)/|η|. So div b(x) = ωᵀDb(x)ω for all ω: the symmetric part of Db is (div b)I. The trace gives div b = n·div b, so div b = 0 and ∂_lb_k+∂_kb_l = 0. Let c_{ilk} = ∂_i∂_lb_k. It is symmetric in i, l and antisymmetric in l, k, so c_{ilk} = −c_{ikl} = −c_{kil} = c_{kli} = c_{lki} = −c_{lik} = −c_{ilk}, that is c = 0, and b is affine.
(E_2): b does not contribute, so ½Σ_{l,l'}∂_l∂_{l'}s·Σ_kω_k∂_{η_l}∂_{η_{l'}}ω_k = 0. Differentiating Σ_kω_k∂_{η_l}ω_k = 0: Σ_kω_k∂_{η_l}∂_{η_{l'}}ω_k = −Σ_k∂_{η_l}ω_k∂_{η_{l'}}ω_k = −(δ_{ll'}−ω_lω_{l'})/|η|². So Δs = ωᵀD²s ω for all ω, D²s = (Δs)I, Δs = nΔs, D²s = 0: s is affine.
**Step 3: certificates.** Let diag(Cu,−v,…,−v)+N ≥ 0 a.e. The diagonal entries give Cu+s ≥ 0 and −v−s ≥ 0, that is v ≤ −s ≤ Cu a.e. The affine function −s is ≥ v ≥ 0 a.e., so it is constant. Take b = −s. Conversely, if v ≤ b ≤ Cu a.e. with a constant b, then N = b·diag(−1,1,…,1) is an annihilator, as ∫Σ_k|R_kf|² = ∫|f|², and diag(Cu,−v,…,−v)+N = diag(Cu−b,b−v,…,b−v) ≥ 0. ∎ **S3: PROVED.**
*Remark (complete list).* All (E_r) hold for N = (s,bᵀ;b,−sI) with s affine and b(x) = b_0+Ax, A antisymmetric; so these are exactly the local annihilators. For example ∫x_l(f²−Σ_k|R_kf|²)dx = 0 and ∫f(x_jR_kf−x_kR_jf)dx = 0. There are non-constant annihilators, but they do not give certificates.

## 4. S4
Write I_0 = [0,1), ε_0 = ε_{I_0}, N = (α,β;β,γ), α, β, γ ∈ L¹. h_I = |I|^{−1/2} on one half of I, −|I|^{−1/2} on the other half.
**Step 1.** By polarization (N is symmetric), the assumption is equivalent to: for all dyadic I, J ⊆ I_0
(4.1) ∫(α+(ε_I+ε_J)β+ε_Iε_Jγ)h_Ih_Jdx = 0.
For disjoint I, J this is trivial. For I = J: ∫_I(α+2ε_Iβ+γ)dx = 0. For J ⊊ I the function h_I is a non-zero constant on J, so
(4.2) ∫(α+(ε_I+ε_J)β+ε_Iε_Jγ)h_Jdx = 0 (J ⊊ I).
**Step 2.** For a.e. x there are infinitely many I ∋ x with ε_I = 1 and infinitely many with ε_I = −1, and the means over the intervals I ∋ x of α, β, γ converge to the values at x. So the case I = J gives α+2β+γ = 0 and α−2β+γ = 0 a.e.; hence β = 0, γ = −α, N = A·diag(1,−1), A = α ∈ L¹.
**Step 3.** For such N (4.1) is trivial if ε_I = ε_J, and (4.2) for ε_I ≠ ε_J says ∫Ah_J = 0. So N has the property iff
(4.3) ∫Ah_J = 0 for every J that has a dyadic I with J ⊊ I ⊆ I_0, ε_I ≠ ε_J.
Let K be a maximal dyadic interval with ε_K ≠ ε_0 (so K ≠ I_0) and J ⊆ K. If ε_J ≠ ε_0, take I = I_0; if ε_J = ε_0, then J ≠ K, take I = K. So (4.3) applies to all J ⊆ K, all Haar coefficients of A|_K vanish, and A is a.e. constant on K. Conversely, let A ∈ L¹ be constant on every maximal K. If J ⊊ I and ε_I ≠ ε_J, then one of I, J has a sign ≠ ε_0, so it lies in a maximal K, and J ⊆ K; so ∫Ah_J = 0. Thus (4.3) holds. ∎ **S4: PROVED.**
(The maximal intervals K are disjoint and cover a.e. point of I_0, because ε_I ≠ ε_0 for some I ∋ x for a.e. x. So A = Σ_Ka_K1_K with arbitrary a_K, Σ|a_K||K| < ∞.)

## 5. S5
A certificate for u = v = w and C > 0 is considered. T is bounded on L²(w) in all examples.
**R_j, n ≥ 2.** w = 1. R_j is bounded on L²(ℝⁿ), and by S1 a certificate would give v = 0 a.e.
**(R_1,…,R_n), n ≥ 2.** w(x) = |x|^{−1/2}. This is an A_2 weight (−n < −1/2 < n), so all R_k are bounded on L²(w) (Hunt–Muckenhoupt–Wheeden, Coifman–Fefferman). By S3 a certificate would give a constant b with w ≤ b a.e.; but w is unbounded.
**T_ε as in S4.** Let K be one of the maximal intervals of S4, K = K_0 ⊃ K_1 ⊃ …, K_{j+1} the left half of K_j, L_j = K_{j−1}∖K_j. Let w = 1 on I_0∖K and w = 2^{j/2} on L_j, j ≥ 1; w ∈ L¹ and w ≥ 1. *No certificate:* by S4 it would be N = A·diag(1,−1) with A constant on K, and −w−A ≥ 0; but w is unbounded on K. *T_ε is bounded on L²(w)* (w is a dyadic A_2 weight, so this is also a case of the known theorem on martingale transforms). Direct proof: let f be a finite sum Σc_Ih_I, g = T_εf. Then ‖g‖_{L²(dx)} = ‖f‖_{L²(dx)} ≤ ‖f‖_{L²(w)}, which settles I_0∖K. Let A_j, a_j be the means of f over K_j, L_j and B_j, b_j those of g. As g−b_j = Σ_{I⊆L_j}ε_Ic_Ih_I on L_j, ∫_{L_j}|g−b_j|² = ∫_{L_j}|f−a_j|². So it suffices to bound S(b) := Σ_{j≥1}2^{−j/2}b_j² = |K|^{−1}Σ_j2^{j/2}|L_j|b_j² by C|K|^{−1}‖f‖²_{L²(w)}; we know S(a) ≤ |K|^{−1}‖f‖²_{L²(w)}. Let d_j = A_j−A_{j−1} = −(a_j−A_{j−1}). These are the values of c_{K_{j−1}}h_{K_{j−1}} on K_j and on L_j (up to the sign), so B_j−B_{j−1} = ε_{K_{j−1}}d_j, b_j−B_{j−1} = −ε_{K_{j−1}}d_j, and |b_j| ≤ |B_0|+Σ_{i≤j}|d_i|. Here B_0² ≤ |K|^{−1}‖g‖²_{L²(dx)} ≤ |K|^{−1}‖f‖²_{L²(w)}. Further |d_i| = ½|A_i−a_i| and A_i = Σ_{l>i}2^{−(l−i)}a_l. With x_l = 2^{−l/4}|a_l|: 2^{−i/4}|A_i| ≤ Σ_{l>i}2^{−3(l−i)/4}x_l and 2^{−j/4}Σ_{i≤j}|d_i| ≤ Σ_{i≤j}2^{−(j−i)/4}·2^{−i/4}|d_i|. Both are convolutions with ℓ¹ sequences, so Σ_j(2^{−j/4}Σ_{i≤j}|d_i|)² ≤ CΣ_lx_l² = C·S(a), and S(b) ≤ C|K|^{−1}‖f‖²_{L²(w)}. ∎ **S5: PROVED.**

## 6. Remarks
1. The argument uses n ≥ 2 only through the connectedness of the sphere (S1, S2) and through the existence of two orthogonal directions and n·div b = div b ⟹ div b = 0 (S3). For n = 1 and the Hilbert transform Step 1 of Section 2 fails, as it must.
2. Cited, not proved: the A_2 theorem for the Riesz transforms and |x|^{−1/2} ∈ A_2 (only for the second example of S5).
3. Checks by computer (not a part of the proofs): (E_1) for the annihilators in the remark of Section 3, n = 2, 3 (symbolic); the two example identities for one random f, n = 2 (error < 10^{−15}); the same integral with x_1² instead of x_1 is not 0, as it should be.

End: 9:53 AM PT, 30 December 2026.
