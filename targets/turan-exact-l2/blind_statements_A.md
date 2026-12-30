Curated by Paata Ivanisvili

# Statements for the blind reconstruction (target turan-exact-l2; statements only, no proofs, no hints)

**Notation.** For a list Λ = (λ_1, …, λ_n) ∈ ℂ^n (repetitions allowed) let H_Λ be the n-dimensional space spanned by the functions t^k e^{iλt}, λ ∈ Λ,
0 ≤ k < (multiplicity of λ in Λ). If the λ_j are distinct these are the sums Σ c_j e^{iλ_j t}; if all λ_j = 0, H_Λ = 𝒫_{n−1}, the polynomials of degree
≤ n − 1 with complex coefficients. P_k is the Legendre polynomial, P_k(1) = 1. For 0 ≤ a < b put

  κ_n(a, b) = sup{ |q(0)|² / ∫_a^b |q(t)|² dt : 0 ≠ q ∈ 𝒫_{n−1} } = (b − a)^{−1} Σ_{k<n} (2k + 1) P_k((b + a)/(b − a))².

**Theorem 1.** Let n ≥ 1, 0 ≤ a < b, and let λ_1, …, λ_n be complex numbers with Im λ_j ≤ 0 (for example real numbers), repetitions allowed. Then for
every p ∈ H_Λ
  |p(0)|² ≤ κ_n(a, b) ∫_a^b |p(t)|² dt.
The constant is attained for λ_1 = … = λ_n = 0, and it is the best possible one also for real distinct frequencies. If the λ_j are real and not all equal,
the inequality is strict for p ≠ 0. In particular, for real Λ and R ≥ 1: |p(R)|² ≤ Σ_{k<n} (k + ½) P_k(R)² ∫_{−1}^1 |p|² for all p ∈ H_Λ.

**Theorem 2.** Let n, Λ be as in Theorem 1 and b > 0. For every p ∈ H_Λ there is a polynomial q of degree ≤ n − 1 with q(0) = p(0) and
∫_a^b |q|² ≤ ∫_a^b |p|² for ALL a ∈ [0, b). Consequently ∫_0^b |q|² ϱ ≤ ∫_0^b |p|² ϱ for every nondecreasing weight ϱ ≥ 0 on (0, b).

**Theorem 3.** Let n ≥ 1, Λ ∈ ℂ^n, p ∈ H_Λ, B = max_j |Im λ_j|, let J ⊂ I be bounded intervals, |J| > 0, r = |I|/|J|. Then
  (1.1) sup_I |p|² ≤ e^{2B|I|} Σ_{k<n} (2k + 1) P_k(2r − 1)² · |J|^{−1} ∫_J |p|² dt,
and for n ≥ 2
  (1.2) sup_I |p| ≤ (49/60)^{1/2} (4|I|/|J|)^{n−1} e^{B|I|} sup_J |p|.
So let A_n be the smallest constant with sup_I |p| ≤ (A_n |I|/|J|)^{n−1} sup_J |p| for all sums p of n exponentials with real frequencies and all intervals
J ⊂ I. Then 4·2^{−1/(n−1)} ≤ A_n ≤ 4·(49/60)^{1/(2(n−1))} < 4 for every n ≥ 2, and sup_n A_n = lim_n A_n = 4.

**Corollary 4.** Real frequencies, p ∈ H_Λ: (a) ‖p‖²_{L^∞(J)} ≤ (n²/|J|) ‖p‖²_{L²(J)}, and n² is best possible. (b) With ρ(r) = 2r − 1 + 2√(r² − r):
sup_I |p| ≤ n ρ(r)^{n−1} sup_J |p|. (c) If f(x) = Σ_{j=1}^n b_j e^{μ_j x}, Re μ_j ≥ 0, then |f(0)| ≤ n e^{2(n−1)√a} max_{a≤x≤a+1} |f(x)| for every a > 0.

**Theorem 5.** Let z_1, …, z_n ∈ ℂ, |z_j| ≥ 1, S_k = Σ_j b_j z_j^k, and let m ≥ 0, N ≥ n be integers. Then |S_0|² ≤ κ Σ_{k=m+1}^{m+N} |S_k|², where
κ = max{ |q(0)|² / Σ_{k=m+1}^{m+N} |q(k)|² : 0 ≠ q ∈ 𝒫_{n−1} }, the value for z_1 = … = z_n = 1.

**Theorem 6 (measurable sets, special cases).** Let E ⊂ [0, T] be measurable, |E| = δ > 0, x ∈ [0, T], Λ ∈ ℝ^n, p ∈ H_Λ. Consider the inequality
  (X) |p(x)|² ≤ δ^{−1} Σ_{k<n} (2k + 1) P_k(2T/δ − 1)² ∫_E |p|².
(a) (X) holds for polynomials (Λ = (0, …, 0)) and every n. (b) (X) holds for n = 2. (c) For a given n, (X) holds for all Λ, E, T, x, p if it holds in the
case x = 0, |p(t)| < |p(0)| for 0 < t ≤ T. (d) For every n, if Im λ_j ≤ 0 and x = 0, the inequality holds with ∫_0^T |p|² ϱ in place of ∫_E |p|² for every
nondecreasing ϱ : (0, T) → [0, 1] with ∫_0^T ϱ = δ.

**Corollary 7.** For n = 2, real frequencies and measurable E ⊂ I, |E| > 0: sup_I |p| ≤ (2|I|/|E| − 1) sup_E |p|, and this is best possible.

**Not claimed:** (X) for n ≥ 3 and general measurable E.
