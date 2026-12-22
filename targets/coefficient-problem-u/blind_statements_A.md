Curated by Paata Ivanisvili

# Blind statement, level 1: the coefficient problem for the space U(𝕋) and general Bessel systems

Task for the reader: prove or refute the statements below from this file alone. No other file is needed.

## 1. Definitions and notation

**The circle.** 𝕋 is the unit circle, m is normalized Lebesgue measure on 𝕋, f̂(n) = ∫ f(z) z^{−n} dm(z). For f ∈ L²(𝕋) put

‖f‖_U = sup { |Σ_{n=k}^{l} f̂(n) z^n| : z ∈ 𝕋, k, l ∈ ℤ, k ≤ l } ∈ [0, ∞].

U = U(𝕋) is the closure of the trigonometric polynomials in the norm ‖·‖_U, that is, the space of functions whose Fourier series converges uniformly
(the two one-sided series Σ_{n≥0} and Σ_{n<0} converge uniformly). U^∞ is the space of all f ∈ L²(𝕋) with ‖f‖_U < ∞.

**Systems.** (T, μ) is a probability space, L² = L²(T, μ) is the space of real functions, (F, ψ) = ∫_T Fψ dμ. J is a finite or countable index set and
{ψ_j}_{j∈J} ⊂ L² is a system of real functions. The two hypotheses are

(B)   ‖Σ_j c_jψ_j‖_2 ≤ (Σ_j c_j²)^{1/2} for all finitely supported real families (c_j);

(N_β)  ∫_T |ψ_j| dμ ≥ β for all j ∈ J, where 0 < β ≤ 1.

Nothing else is assumed about the system: it need not be orthogonal, the functions need not be bounded or uniformly bounded in any L^p with p > 2,
and for T = 𝕋 nothing is assumed about their spectra.

**Large spaces (F. Nazarov, 1997).** Let X ⊂ L² be a space with ‖f‖_2 ≤ ‖f‖_X. X is *large* with respect to {ψ_j} if for every family of positive
numbers a_j with Σ_j a_j² = 1 there is F ∈ X with |(F, ψ_j)| ≥ a_j for every j ∈ J.

## 2. The claims

**Theorem 1.** There is an absolute constant C_0 with the following property. Let T = 𝕋, μ = m, let {ψ_j}_{j∈J} be a finite or countable system of real
functions in L²(𝕋) that satisfies (B) and (N_β), and let a_j ≥ 0, Σ_j a_j² ≤ 1. Then there is a real function F ∈ U(𝕋) with

|(F, ψ_j)| ≥ a_j for every j ∈ J  and  ‖F‖_U ≤ C_0 β^{−3} log(2/β).

In particular, U(𝕋) is large with respect to every such system.

**Corollary.** For a finite or countable system of real functions in L²(𝕋) that satisfies (B) the following are equivalent:
(i) U(𝕋) is large with respect to {ψ_j}; (ii) inf_{j∈J} ∫_𝕋 |ψ_j| dm > 0.

**Theorem 2 (general spaces).** For every β ∈ (0, 1] and θ ∈ (0, 1) there is a constant C(β, θ) with the following property. Let (T, μ) be a probability space
and let X be a real Banach space that is a linear subspace of L² (real functions) with ‖f‖_2 ≤ ‖f‖_X for f ∈ X. Suppose that for some A ≥ 1

(A_θ)  for every real f with ‖f‖_∞ ≤ 1 and every δ ∈ (0, 1/2] there is g ∈ X with ‖f − g‖_2 ≤ δ and ‖g‖_X ≤ A δ^{−θ}.

Then for every finite or countable real system {ψ_j} with (B) and (N_β) and all a_j ≥ 0 with Σ_j a_j² ≤ 1 there is F ∈ X with |(F, ψ_j)| ≥ a_j for every j ∈ J
and ‖F‖_X ≤ C(β, θ) A.

**Complex version.** Theorems 1 and 2 remain true for complex-valued ψ_j, complex-valued F, f, g and a complex Banach space X ⊂ L²(T, μ; ℂ), if (B) is assumed for all finitely
supported complex families (c_j), with |c_j|² in place of c_j². (In this version (F, ψ) = ∫ Fψ dμ, without conjugation.)

## 3. Published theorems that may be used as black boxes

* S. V. Kisliakov, *A sharp correction theorem*, Studia Math. 113 (1995), no. 2, 177–196, Theorem 4: for every F ∈ L^∞(𝕋) with ‖F‖_∞ ≤ 1 and every 0 < ε ≤ 1
  there is G ∈ U^∞ with |G| + |F − G| = |F| a.e., m{F ≠ G} ≤ ε‖F‖_1 and ‖G‖_U ≤ C(1 + log ε^{−1}), where C is an absolute constant. (The norm there is the norm ‖·‖_U defined above.)
* The same theorem in the form quoted by Nazarov: if ‖f‖_∞ ≤ 1 and δ ∈ (0, 1/2), there is g ∈ U(𝕋) with ‖f − g‖_2 ≤ δ and ‖g‖_U ≤ C log(1/δ).
* F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287 (St. Petersburg Math. J. 9 (1998), 407–419): under (B) and (N_β),
  L^∞(T, μ) is large, with ‖F‖_∞ ≤ 5β^{−2}; C(𝕋) is large.

## 4. What is not claimed

* No claim about the best power of β in Theorem 1 or about the constant C_0.
* No claim about spaces that do not have a property like (A_θ), for example about general Banach spaces that satisfy the dual condition of Nazarov's paper, or about
  closed subspaces of L² such as the Hardy space H².
* No claim that F can be found with prescribed signs of (F, ψ_j).
