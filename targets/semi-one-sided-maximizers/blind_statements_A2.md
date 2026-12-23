Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction). Problem N134, target semi-one-sided-maximizers, second report

**Notation.** m is normalized Lebesgue measure on 𝕋 = {|z| = 1}, ‖·‖ is the norm of L²(m), H² is the Hardy space of the disc, f̂(k) are Taylor
(Fourier) coefficients. For a finite positive Borel measure μ on 𝕋 let μ̂(q) = ∫ζ̄^qdμ(ζ) and δ_μ(z) = exp(−2Σ_{q≥1}μ̂(q)z^q), so δ̂_μ(0) = 1. For a finite
nonempty set K ⊂ {1,2,3,…} let cost_μ(K) = min{‖v‖ : v ∈ H², v(0) = 1, (δ_μv)^(k) = 0 for all k ∈ K}; the minimizer v_{μ,K} is unique and is a polynomial. For
M ≥ 0 let c_K(M) = max{cost_μ(K)² : μ(𝕋) = M}, let 𝓜_K(M) be the set of measures of mass M where this maximum is attained, and let
V_K^+(M) = max{max_𝕋|v_{μ,K}| : μ ∈ 𝓜_K(M)}. Let E_q(M) be the coefficient of z^q in exp(2Mz/(1−z)), and for n ≥ 1 let D(M,n) = (Σ_{q≤n}E_q(M)²)^{1/2} and let
Ψ_n : [1,∞) → [1,∞) be the function with Ψ_n(Σ_{q≤n}E_q(t)²) = (Σ_{q≤n}E_q(t))² for t ≥ 0. Conjecture X for K is the statement cost_μ(K) ≤ D(μ(𝕋),|K|) for all finite
positive measures μ. "N134" is a question of Nazarov.

**May be used without proof** (proved in earlier reports):
(F1) c_K is locally Lipschitz on [0,∞), c_K(0) = 1, c_K ≥ 1, and it has the right derivative c_K′(M+) = 2(V_K^+(M)² − c_K(M)) at every M ≥ 0.
(F2) If M > 0 and μ ∈ 𝓜_K(M), then |v_{μ,K}(ζ)| = max_𝕋|v_{μ,K}| for every ζ ∈ supp μ, and ‖v_{μ,K}‖² = c_K(M).
(F3) Ψ_n is continuous. The function f(s) = 2(Ψ_n(s) − s) is continuous on [1,∞) and positive on (1,∞), and d(M) = D(M,n)² satisfies d(0) = 1, d′ = f(d); d is a strictly
increasing bijection of [0,∞) onto [1,∞), so Γ = d^{−1} is continuous with Γ(1) = 0 and Γ′ = 1/f on (1,∞).
(F4) If there are C ≥ 1 and 0 < ε ≤ 1 with max_𝕋|v_{μ,K}|² ≤ C(1 + (|K|/μ(𝕋))^{1−ε})‖v_{μ,K}‖² for all finite nonempty K and all μ ∈ ⋃_{M>0}𝓜_K(M), then N134 has an
affirmative answer.
(F5) For a finite positive measure μ and i ≥ 0: v_{μ,{k}} = x/‖x‖², where x is the component of the constant 1 orthogonal to
C_k = Σ_{i≤k}conj(δ̂_μ(k−i))z^i in H²; and D(M,1)² = 1 + 4M².

**Proposition 6.** (a) Let K be a finite nonempty set of positive integers and n = |K|. Suppose that for every finite positive measure μ ≠ 0
min_{ζ∈supp μ}|v_{μ,K}(ζ)|² ≤ Ψ_n(‖v_{μ,K}‖²). Then Conjecture X holds for K. It is enough to assume the inequality for all μ ∈ ⋃_{M>0}𝓜_K(M).
(b) Suppose there are C ≥ 1 and 0 < ε ≤ 1 with min_{supp μ}|v_{μ,K}|² ≤ C(1 + (|K|/μ(𝕋))^{1−ε})‖v_{μ,K}‖² for every finite nonempty K and every finite positive measure
μ ≠ 0. Then N134 has an affirmative answer.

**Proposition 7.** Let k ≥ 1, let μ be a finite positive measure on 𝕋, p_k = Σ_{i<k}δ̂_μ(i)z^i and G = Σ_{i<k}|δ̂_μ(i)|². With v = v_{μ,{k}}:
|v| ≤ 1 + (|δ̂_μ(k)|/G)|p_k| on 𝕋, and ‖v‖² = 1 + |δ̂_μ(k)|²/G. If |p_k(ζ)|² ≤ G at a point ζ ∈ supp μ, then |v(ζ)|² ≤ Ψ_1(‖v‖²). Consequently, if for every finite positive
measure μ ≠ 0 there is ζ ∈ supp μ with |p_k(ζ)|² ≤ Σ_{i<k}|δ̂_μ(i)|², then |δ̂_μ(k)|² ≤ 4μ(𝕋)²Σ_{i<k}|δ̂_μ(i)|² for every finite positive measure μ.

**Remark 8.** (a) For k = 1 and k = 2 every finite positive measure μ ≠ 0 has a point ζ ∈ supp μ with |p_k(ζ)|² ≤ Σ_{i<k}|δ̂_μ(i)|²; for k = 2 even
∫|p_2|²dμ ≤ μ(𝕋)Σ_{i<2}|δ̂_μ(i)|². (b) For k = 3 and the measure with masses 6 + √2 at 1 and 6 − √2 at −1, Σ_{i<3}|δ̂_μ(i)|² = 97, the average of |p_3|² over μ is
299/3 > 97, and the minimum of |p_3|² over supp μ is 81 − 56√2 < 2.

**Proposition 9.** Let L_n^{(α)} be the Laguerre polynomials (generating function Σ_nL_n^{(α)}(x)z^n = (1−z)^{−α−1}exp(−xz/(1−z))), L_n = L_n^{(0)}, and x ≥ 0. For k ≥ 2

    Σ_{i<k}L_i^{(−1)}(x)² − L_{k−1}(x)² = x[ Σ_{n=0}^{k−2} L_n(x)²/(n+1) + L_{k−2}^{(1)}(x)²/(k−1) + Σ_{n=0}^{k−3} L_n^{(1)}(x)²/((n+1)(n+2)) ],

and for k = 1 the left side is 0. Consequently, for every point mass μ = Mδ_ζ (ζ ∈ 𝕋, M ≥ 0) and every k ≥ 1, with p_k = Σ_{i<k}δ̂_μ(i)z^i: |p_k(ζ)|² ≤ Σ_{i<k}|δ̂_μ(i)|² and
|δ̂_μ(k)|² ≤ 4M²Σ_{i<k}|δ̂_μ(i)|². Equivalently L_k^{(−1)}(x)² ≤ x²Σ_{i<k}L_i^{(−1)}(x)² for all x ≥ 0, k ≥ 1.

**Remark 10.** Let μ ≠ 0 be a finite positive measure on 𝕋, k ≥ 1, p_k = Σ_{i<k}δ̂_μ(i)z^i, and G(t) = Σ_{i<k}|δ̂_{tμ}(i)|² for t ≥ 0. (a) G′(1) = 2∫(G(1) − |p_k|²)dμ, and there is
t ∈ (0,1] such that some ζ ∈ supp μ satisfies |Σ_{i<k}δ̂_{tμ}(i)ζ^i|² ≤ G(t). (b) ∫_𝕋|D|(|p_k|²)dμ = −Σ_{i<k}i|δ̂_μ(i)|², where (|D|g)^(q) = |q|ĝ(q) for trigonometric polynomials g.
