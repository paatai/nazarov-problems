Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): lacunary series and the power of the logarithm

Work started 21 December 2026, 23:24 PT. Written from `blind_statements_A.md` alone. FIRST VERSION (verdicts provisional).

## 0. Verdict table (provisional)

| Claim | Verdict | Comment |
|---|---|---|
| Theorem 1 | IN PROGRESS | proved when E contains an arc of length ≥ |E|^A (Section 3); general measurable E under work |
| Corollary 2 | VALID as a consequence of Theorem 1 | in fact equivalent to Theorem 1 up to constants (Section 2) |
| Remark 3 | VALID, proved | explicit divided-difference example on the arc of length 2^{-N} (Section 1) |
| Proposition 4 | not yet examined | optional |

Prior knowledge: I know the theorem of F. Nazarov, A. Nishry, M. Sodin for Rademacher Fourier series with the power 6 (St. Petersburg Math. J. 2014, arXiv:1301.0529). I do not know a power-2 version of it from earlier work.

## 1. Remark 3 (proved)

Let N ≥ 1, x_k = 2^k for k = 1,…,N+1 and c_k = Π_{l≠k}(x_k − x_l)^{−1}. For a polynomial P of degree ≤ N, Σ_k c_kP(x_k) is the divided difference P[x_1,…,x_{N+1}], that is, the coefficient of x^N in P. So Σ_k c_kx_k^j = 0 for 0 ≤ j < N, and Σ_k c_kx_k^j = h_{j−N}(x_1,…,x_{N+1}) for j ≥ N, where h_m is the complete homogeneous symmetric polynomial; it has C(m+N,N) monomials, so 0 ≤ h_m ≤ C(m+N,N)x_{N+1}^m.

The function p(θ) = Σ_k c_ke(x_kθ) has its spectrum in {2^k : k ≥ 1}. Expanding the exponentials, for |θ| ≤ δ,

  |p(θ)| = |Σ_{j≥N}(2πiθ)^jh_{j−N}/j!| ≤ Σ_{m≥0}(2πδ)^{N+m}x_{N+1}^m/(N! m!) = (2πδ)^Ne^{2πδx_{N+1}}/N!.

Let δ = 1/x_{N+1} = 2^{−N−1} and I = [−δ,δ], so |I| = 2^{−N}. Then |p| ≤ e^{2π}(2π)^N2^{−N(N+1)}/N! on I. On the other hand ‖p‖² ≥ |c_1|², and |c_1| = Π_{l=2}^{N+1}(2^l − 2)^{−1} ≥ 2^{−(N+1)(N+2)/2+1}. Since (2π)^{2N}/(N!)² ≤ e^{4π},

  ∫_I|p|² ≤ |I| sup_I|p|² ≤ e^{8π}2^{−N²}‖p‖².

As log(2/|I|) = (N+1) log 2, the quotient ‖p‖²/∫_I|p|² is at least e^{−8π}exp(log²(2/|I|)/(4 log 2)) for N ≥ 1. For every γ < 2 and every C this exceeds exp(C log^γ(2/|I|)) if N is large. So the power 2 in Theorem 1 cannot be lowered, even for arcs. ∎

(The same example shows that the power 2 is needed in the sup-norm version, too.)

## 2. Corollary 2 and its equivalence with Theorem 1

**Theorem 1 ⇒ Corollary 2.** Let ‖f‖ = 1, 0 < t < 1, E_t = {|f| < t}, a = |E_t| > 0. Theorem 1 gives 1 ≤ exp(C log²(2/a))∫_{E_t}|f|² ≤ exp(C log²(2/a)) t², so log(2/a) ≥ (2 log(1/t)/C)^{1/2}. Hence

  |{|f| < t}| ≤ 2 exp(−c(log(1/t))^{1/2}), c = (2/C)^{1/2}. (2.1)

In particular f ≠ 0 almost everywhere. For p ≥ 1 split ∫|log|f||^p at |f| = 1. For x ≥ 1, (log x)^p ≤ (p/(2e))^px², so the part |f| ≥ 1 is at most (p/(2e))^p. For the part |f| < 1, by (2.1) with t = e^{−s},

  ∫_{|f|<1}(log(1/|f|))^p = ∫_0^∞ps^{p−1}|{|f| < e^{−s}}|ds ≤ 2p∫_0^∞s^{p−1}e^{−cs^{1/2}}ds = 4pc^{−2p}Γ(2p) ≤ 4p(2p/c)^{2p}.

As 4p ≤ 4^p, the sum is ≤ (C′p)^{2p} for all p ≥ 1, with C′ depending on C only. ∎

**Corollary 2 ⇒ Theorem 1.** By Chebyshev's inequality |{|f| < t}| ≤ (C′p)^{2p}(log(1/t))^{−p}. With p = (log(1/t))^{1/2}/(eC′) (if this is ≥ 1) the right-hand side is e^{−2p}. So (2.1) holds, up to constants, for small t; for |E| = ε choose t = exp(−C″log²(4/ε)) such that |{|f| < t}| ≤ ε/2. Then ∫_E|f|² ≥ t²ε/2 ≥ exp(−C‴log²(2/ε))‖f‖². ∎

So Theorem 1 and Corollary 2 are the same statement up to the constants, and both say that a lacunary series with norm 1 is smaller than t only on a set of measure exp(−c(log(1/t))^{1/2}).

## 3. Theorem 1 when E contains an arc (proved)

**Proposition 3.1.** For every q > 1 there is C(q) such that ∫_E|f|² ≥ exp(−C(q)log²(2/ℓ))‖f‖² for every f ∈ X and every measurable E that contains an arc of length ℓ ∈ (0,1).

Here X = {f ∈ L²(𝕋) : spec f ⊂ Λ₀}. In particular Theorem 1 holds for arcs.

**Tools.** (T) F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, Theorem 1.4 (checked in the source, p. 14): if p(z) = Σ_{k=1}^nc_kz^{m_k} with distinct integers m_k and E ⊂ 𝕋 is measurable, then Σ|c_k| ≤ (14/|E|)^{n−1}sup_E|p|. Consequence (T₂): for every measurable F with |F| > 0, ∫_F|p|² ≥ (|F|/2)(|F|/28)^{2n−2}‖p‖². Indeed, the set F′ = {θ ∈ F : |p|² ≤ 2|F|^{−1}∫_F|p|²} has |F′| ≥ |F|/2 by Chebyshev's inequality, and ‖p‖ ≤ Σ|c_k| ≤ (28/|F|)^{n−1}(2|F|^{−1}∫_F|p|²)^{1/2}.

(A) Elementary facts on Λ₀, with κ = 1 − 1/q. (a) |m − m′| ≥ κ max(|m|,|m′|) for distinct m, m′ ∈ Λ₀: if 0 < m < m′, then m ≤ m′/q; if the signs differ (or one of them is 0), |m − m′| ≥ max. (b) #{m ∈ Λ₀ : |m| ≤ x} ≤ 3 + 2 log_q x for x ≥ 1. (c) If φ ≥ 0 is non-increasing and M ≥ 1, then Σ_{m∈Λ₀,|m|>M}φ(|m|) ≤ 2Σ_{j≥0}φ(Mq^j), because the j-th positive element above M is > Mq^{j−1}, and the same for the negative ones.

**The weight.** Let I = [θ₀ − ℓ/2, θ₀ + ℓ/2] ⊂ E, k ≥ 1 an integer, a = ℓ/(8k), ρ = (2a)^{−1}1_{[−a,a]}, J = [θ₀ − 3ℓ/8, θ₀ + 3ℓ/8] and β = 1_J ∗ ρ^{∗k}. Then 0 ≤ β ≤ 1_I, β = 1 on I′ = [θ₀ − ℓ/4, θ₀ + ℓ/4], and for d ≠ 0

  |β̂(d)| = |1̂_J(d)|·|sin(2πad)/(2πad)|^k ≤ b(|d|), b(x) := (πx)^{−1}(4k/(πℓx))^k.

Let M = 8ek/(πκℓ) and S = {m ∈ Λ₀ : |m| ≤ M}, n = #S ≤ 3 + 2log_qM. For x ≥ M one has 4k/(πℓκx) ≤ (2e)^{−1}M/x, hence b(κx) ≤ (πκx)^{−1}(2e)^{−k}(M/x)^k.

**Proof.** Write f = p + g with spec p ⊂ S and spec g ⊂ N = Λ₀∖S, and Q(h) = ∫β|h|² ≤ ∫_E|h|². With ∫βe_m\bar e_{m′} = β̂(m′ − m):

(i) By (T₂) on I′: Q(p) ≥ ∫_{I′}|p|² ≥ τ‖p‖², τ = (ℓ/4)(ℓ/56)^{2n−2}.

(ii) Q(g) = (∫β)‖g‖² + Σ_{m≠m′∈N}ĝ(m)\overline{ĝ(m′)}β̂(m′−m), and ∫β = 3ℓ/4. By Cauchy–Schwarz the double sum is at most H₁‖g‖², H₁² = Σ_{m≠m′∈N}|β̂(m′−m)|². By (a), |m′ − m| ≥ κ max(|m|,|m′|) ≥ κM; by (b), (c) and the bound for b,

  H₁² ≤ 2Σ_{m′∈N}(3 + 2log_q|m′|)b(κ|m′|)² ≤ C₁(q)(1 + log M)e^{−2k}M^{−2}.

(iii) |∫βp\bar g| ≤ H₂‖p‖‖g‖ with H₂² = Σ_{m∈S,m′∈N}|β̂(m′−m)|² ≤ n·2Σ_{j≥0}b(κMq^j)² ≤ C₂(q)n e^{−2k}M^{−2}.

If H₁ ≤ ℓ/4 and H₂² ≤ τℓ/8, then Q(g) ≥ (ℓ/2)‖g‖² and 2H₂‖p‖‖g‖ ≤ (τ/2)‖p‖² + (ℓ/4)‖g‖², so

  ∫_E|f|² ≥ Q(f) ≥ (τ/2)‖p‖² + (ℓ/4)‖g‖² ≥ (τ/2)‖f‖².

Since M ≥ 1/ℓ, both conditions follow from 2k ≥ (2n − 2)log(56/ℓ) + log(C₃(q)n(1 + log M)). With L = log(2/ℓ) and k = ⌈C₄(q)L²⌉ we have log M ≤ L + O_q(log(1 + L)), hence n ≤ C₅(q)L, and the condition holds if C₄ is large. Then τ/2 ≥ exp(−C(q)L²). ∎

*Where the argument uses the arc.* Only in the weight β: β ≤ 1_E and β̂ is super-polynomially small at all differences m′ − m with |m′| > M ≈ L²/ℓ. This makes the cross terms between the n = O(L) low frequencies, which are paid for by Turán's lemma, and the high frequencies smaller than the Turán constant. The same proof works if E contains a union U of arcs of lengths ≥ ℓ with |U| ≥ |E|/2 and ℓ ≥ |E|^A (the constant then depends on A).
