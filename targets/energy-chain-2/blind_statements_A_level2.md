Curated by Paata Ivanisvili

# Level 2 statements, target energy-chain-2 (problem N235): only for use if a reconstruction from `blind_statements_A.md` fails

These are statements of intermediate results without proofs. Absolute constants are denoted by C, C_1, ...; "ℓ large" means ℓ ≥ ℓ_0 with ℓ_0 absolute.

## A. One-scale proposition (it implies Theorem 1)
There are absolute constants ℓ_0 ∈ ℕ and C_1 with the following property. Let ℓ ≥ ℓ_0 be an integer, t_0 ≥ 0, v_{−1} : [0, t_0] → [0, ∞) measurable,
and let v_k : [0, t_0] → [0, ∞), k ≥ 0, be absolutely continuous, sup_{k,s} v_k(s) < ∞, with v_k' = v_{k−1}² − v_k v_{k+1} a.e. for all k ≥ 0. Suppose
- (H1) v_k(0) ≤ 1 for all k ≥ 0;
- (H2) Σ_{k=i+1}^{i+n} v_k(s)² ≤ n for all integers n ≥ 2ℓ, i ≥ −1 and all s ∈ [0, t_0];
- (H3) v_{−1}(s)² ≤ 1/2 and v_0(s) ≤ 3/2 for all s ∈ [0, t_0].

Then Σ_{k=i+1}^{i+n} v_k(t_0)² ≤ n + C_1 ℓ^{99/100} for all integers i ≥ −1, ℓ ≤ n ≤ 2ℓ.

## B. Notation for the next statements
In the situation of A: Π_k = v_k² v_{k+1} (k ≥ −1), Q_{−1}(s) = −2∫_0^s Π_{−1}, Q_k = Q_{−1} + Σ_{j=0}^k v_j² (k ≥ 0). Then Q_k' = −2Π_k. Exact law:
v_k' = μ_{k−1} − μ_k + (1/2)(v_{k−1} − v_k)², μ_k = (1/2)v_k² + v_k v_{k+1}.

## C. Gradient estimate
Let I ⊂ [0, t_0] be an interval, p : I → ℝ Lipschitz with |p'| ≤ 5, m(r) = max{ v_k(r) : k ≥ −1, |k − p(r)| ≤ 7ℓ }. Then
∫_I Σ_{k ≥ 0, |k−p(r)| ≤ 10ℓ} (v_{k−1} − v_k)² dr ≤ C(ℓ + |I|) and ∫_I m⁴ 1_{m ≥ 4} dr ≤ Cℓ(ℓ + |I|).

## D. Cone estimate
Let ℓ be large, −1 ≤ y ≤ X integers, 0 ≤ s < t_0, τ = t_0 − s, ℓ^{9/10} ≤ τ ≤ ℓ^{51/50}, 2.9τ ≤ X − y ≤ 4τ. Then
Q_X(t_0) ≤ Q_y(s) + (X − y)³/(27τ²) + Cℓ^{82/100}.

## E. Pointwise inequality
For v ≥ 0 let S(v) = v, q(v) = v²/2, g(v) = (2/3)v³ − 3v² + 7/3 if v ≤ 2, and S(v) = 2 + 2 log(v/2), q(v) = 4v − 6, g(v) = −13/3 if v > 2.
For ξ ∈ {1, −9}, κ > 0, Λ ≥ 1, a, b ≥ 0 let e = exp(−(b² − ξ)/κ), 𝒦 = κ(1 − e) and

F_ξ(a,b) = Λ{ (2a²b − 2)(1 − S(a)) + κ[S'(a)ab − e S'(b)a²] + κ[q(a) − 3/2] − κe[q(b) − 3/2] } + { 2a²b − 2 − 3𝒦 + g(a) − e g(b) }.

There are absolute constants κ_0, Λ_0, C such that for κ ≥ κ_0, Λ_0 ≤ Λ ≤ κ^{1/2}, B = κ^{9/20} and all a, b ≥ 0
F_1(a,b) ≤ 200/Λ + 91 Λ 𝒦 b 1_{b ≥ B} and F_{−9}(a,b) ≤ CΛ + 91 Λ 𝒦 b 1_{b ≥ B}.
