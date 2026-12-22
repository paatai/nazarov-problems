Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Problem N134, target semi-one-sided-maximizers

**Notation.** m is normalized Lebesgue measure on 𝕋 = {|z| = 1}, ‖·‖ is the norm of L²(m), H² is the Hardy space of the disc, f̂(k) are Taylor
(Fourier) coefficients. For a finite positive Borel measure μ on 𝕋 let μ̂(q) = ∫ζ̄^qdμ(ζ) and δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q) (then |δ_μ| ≤ e^{μ(𝕋)} in the disc
and δ_μ(0) = 1). For a finite nonempty set K ⊂ {1,2,3,…} let N = max K, |K| its number of elements, and

    cost_μ(K) = min{‖v‖ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for all k ∈ K}.

The minimizer v_{μ,K} is unique and is a polynomial of degree at most N. For M ≥ 0 let m_K(M) be the maximum of e^{2M}cost_μ(K)² over all finite positive
measures μ with μ(𝕋) = M, and 𝓜_K(M) the set of measures where it is attained. For μ ∈ 𝓜_K(M) let V(μ) = max_𝕋|v_{μ,K}| and U(μ) = V(μ)²/‖v_{μ,K}‖², and let V_K^+(M), V_K^−(M),
U_K^+(M) be the maximum of V, the minimum of V and the maximum of U over 𝓜_K(M). Let E_q(M) be the coefficient of z^q in exp(2Mz/(1−z)), Λ(M,n) = Σ_{q≤n}E_q(M) and
D(M,n) = (Σ_{q≤n}E_q(M)²)^{1/2}. For a trigonometric polynomial g let (|D|g)^(q) = |q|ĝ(q).

**May be used without proof** (proved in an earlier target): (F1) Let μ be as above and let ν be a finite real measure with μ+εν ≥ 0 for small ε ≥ 0. Then the
right derivative of ε ↦ log cost_{μ+εν}(K)² at ε = 0 is 2(∫|v|²dν/‖v‖² − ν(𝕋)), v = v_{μ,K}. (F2) The maximum in the definition of m_K is attained, and if μ ∈ 𝓜_K(M), then
|v_{μ,K}(ζ)| = max_𝕋|v_{μ,K}| for every ζ ∈ supp μ. (F3) With d(M) = D(M,n)², d(0) = 1 and d′ = 2(Λ(M,n)² − d). (F4) If there are 0 < β ≤ ½, A ≥ 0 with Aβ < 1−β, B ≥ 0 and
c_0 ≥ 1 such that cost_μ(K) ≤ c_0exp(B|K| + Aμ(𝕋)) for all μ = l·χ_E dm with l > 0, |E| = β and all finite K, then Nazarov's question (N134) has an affirmative
answer.

**Theorem 1.** (a) m_K is nondecreasing and locally Lipschitz on [0,∞), m_K(0) = 1, and it has one-sided derivatives everywhere:
m_K′(M+) = 2e^{2M}V_K^+(M)² for M ≥ 0 and m_K′(M−) = 2e^{2M}V_K^−(M)² for M > 0.
(b) For every M ≥ 0

    max_{μ(𝕋)=M} cost_μ(K)² = e^{−2M}(1 + 2∫_0^M e^{2t}V_K^+(t)²dt) = exp(2∫_0^M (U_K^+(t) − 1)dt).

**Proposition 2.** Let M > 0, μ ∈ 𝓜_K(M), v = v_{μ,K}, V = V(μ). Then cost_μ(K)² ≥ 1+4M². The function V² − |v|² is a nonnegative trigonometric polynomial of degree ≤ N
that is not identically 0 and vanishes on supp μ. So μ is a sum of at most N point masses, each at a point where |v| attains its maximum over 𝕋.

**Corollary 3.** (i) Fix K, n = |K|. The inequality cost_μ(K) ≤ D(μ(𝕋),n) holds for all finite positive μ if and only if
∫_0^M e^{2t}(V_K^+(t)² − Λ(t,n)²)dt ≤ 0 for every M ≥ 0. In particular it holds if V(μ) ≤ Λ(μ(𝕋),n) for every μ ∈ ⋃_M𝓜_K(M).
(ii) If there are A, B ≥ 0 and c_1 ≥ 1 with V(μ) ≤ c_1exp(B|K| + Aμ(𝕋)) for all finite nonempty K and all μ ∈ ⋃_M𝓜_K(M), then
cost_μ(K) ≤ (1+c_1²)^{1/2}exp(B|K| + Aμ(𝕋)) for all μ and K, and N134 has an affirmative answer.
(iii) If there are C ≥ 1 and 0 < ε ≤ 1 with U(μ) ≤ C(1 + (|K|/μ(𝕋))^{1−ε}) for all finite nonempty K and all μ ∈ ⋃_{M>0}𝓜_K(M), then
cost_μ(K) ≤ exp((C/ε)|K| + (2C−1)μ(𝕋)) for all μ and K, and N134 has an affirmative answer.

**Proposition 4.** For every finite positive measure μ on 𝕋 and every finite nonempty K, with v = v_{μ,K}: ∫_𝕋|D|(|v|²)dμ = Σ_{q=1}^Nq|v̂(q)|².

**Corollary 5.** Let M > 0, μ ∈ 𝓜_K(M) with atoms e^{it_j} of masses m_j, v = v_{μ,K}, V = V(μ), U = U(μ), f = Σ_qq|v̂(q)|²/‖v‖². Then
(i) Σ_qq|v̂(q)|² = ∫_𝕋(V² − |v|²)W_μdm with W_μ(e^{it}) = Σ_jm_j/(2sin²((t−t_j)/2)), and U ≤ 1 + 2f/M;
(ii) U ≤ max(2, (2πf/M)^{1/2}).
Consequently max_{μ(𝕋)=M}cost_μ(K)² ≤ exp(2M + 4(2πNM)^{1/2}).
