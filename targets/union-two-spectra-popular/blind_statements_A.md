Curated by Paata Ivanisvili

# Zygmund's theorem for the union of two spectra: statements for a blind reconstruction (level 1)

These statements belong to the sheet `problems/N132-*`. Do not open: this sheet, `catalog/recheck/sweep_2026_12_29_older/`, `older_texts/` in the exchange folder, `targets/union-two-spectra*`, or any other file on this problem.

**Setting.** 𝕋 = ℝ/ℤ with the normalized Lebesgue measure μ. For f ∈ L²(𝕋) let spec f = {k ∈ ℤ : f̂(k) ≠ 0}. For Λ ⊂ ℤ (finite or infinite) let
R(Λ) = sup_{r≠0} #{(λ,λ′) ∈ Λ×Λ : λ−λ′ = r} ∈ [0,∞].
For a measurable E ⊂ 𝕋 with μ(E) > 0 let C(E,Λ) ∈ [1,∞] be the smallest constant C with
∫_𝕋|f|²dμ ≤ C∫_E|f|²dμ for all f ∈ L²(𝕋) with spec f ⊂ Λ.
Below, R, K, Q, J ≥ 1 are integers. A statement "C(E,A∪B) ≤ F(μ(E)), F depending only on …" means: there is a function F: (0,1] → [1,∞), which depends only on the data named, such that the inequality holds for all A, B with the properties required and for every measurable E with μ(E) > 0. In all theorems A, B ⊂ ℤ are disjoint and R(A), R(B) ≤ R. For finite C′, D′ ⊂ ℤ and r ∈ ℤ let ν_r(C′,D′) = #{(c,d) ∈ C′×D′ : c−d = r}.

**Definition (thin on one side).** Let C, D ⊂ ℤ be disjoint and σ ∈ {+1,−1}. The pair (C,D) is *thin on the side σ* with the constants K, Q if there is a set 𝒫 ⊂ C×D such that
(T1) #(𝒫∩(C′×D′)) ≤ Q(#C′+#D′) for all finite C′ ⊂ C, D′ ⊂ D;
(T2) every r ∈ ℤ with σr > 0 has at most K representations r = c−d with (c,d) ∈ (C×D)∖𝒫.
Nothing is assumed about the differences c−d with the other sign.

**Consecutive blocks.** A finite set Λ′ ⊂ ℤ *consists of consecutive blocks* I_1, …, I_t if it is their disjoint union and every element of I_i is smaller than every element of I_{i+1}, 1 ≤ i < t. Two blocks with neighbouring indices are called neighbouring. (Different sets Λ_y below may interleave in any way.)

**Theorem X.** Let A∪B = C_1∪…∪C_J be a partition such that every C_j is contained in A or in B. For each j let D_j be the union of those C_i with i > j that lie in the other one of the two sets A, B than C_j. Suppose that for every j there is a side σ_j (it may depend on j) on which the pair (C_j,D_j) is thin with the constants K, Q. Then C(E,A∪B) ≤ F(μ(E)), F depending only on R, K, Q, J.

*Special case.* Let A∪B be a disjoint union of finite sets Λ_y ("clusters", any number), such that every Λ_y consists of at most J consecutive blocks, alternately contained in A and in B, and every r ∈ ℤ has at most K representations r = a−b with a ∈ A, b ∈ B in different clusters. Then C(E,A∪B) ≤ F(μ(E)), F depending only on R, K, J. (Nothing is assumed about the multiplicities inside the clusters.)

**Theorem W.** Suppose that there are a set 𝒬 ⊂ A×B and functions p: A → ℤ, q: B → ℤ (not assumed bounded) such that
(W1) every r ∈ ℤ has at most K representations r = a−b with (a,b) ∈ (A×B)∖𝒬;
(W2) for all (a,b) ∈ 𝒬: p(a)−q(b) = 1 if a > b, and p(a)−q(b) = 0 if a < b.
Then C(E,A∪B) ≤ F(μ(E)), F depending only on R and K.

*Special case.* Let A∪B be a disjoint union of finite sets Λ_y (any number), every Λ_y a sequence of consecutive blocks, alternately contained in A and in B, of any number and any lengths. Suppose that every r ∈ ℤ has at most K representations r = a−b with a ∈ A, b ∈ B other than those with a, b in neighbouring blocks of one Λ_y. Then C(E,A∪B) ≤ F(μ(E)), F depending only on R and K.

**Definition (energy condition).** Let C, D ⊂ ℤ be disjoint, 𝓡 ⊂ ℤ, K ≥ 2 an integer and ε ≥ 0. The pair (C,D) *satisfies E(𝓡,K,ε)* if for all finite C′ ⊂ C, D′ ⊂ D, with n = max(#C′,#D′),
Σ_{r∈𝓡, K ≤ ν_r(C′,D′) ≤ n/K} ν_r(C′,D′)² ≤ εn².

**Theorem Z.**
(a) For every R and every m ∈ (0,1) there are ε₀ = ε₀(R,m) > 0 and finite numbers F(R,m,K), K = 2, 3, …, such that: if (A,B) satisfies E(ℤ,K,ε₀) for one integer K ≥ 2, then C(E,A∪B) ≤ F(R,m,K) for all E with μ(E) ≥ m.
(b) Let D₀ ≥ 0 be an integer and let ε(K) ≥ 0, K = 2, 3, …, be numbers with ε(K) → 0 as K → ∞. Suppose that for every K ≥ 2 there is a union 𝓘_K of at most D₀ intervals of the form [2^s,2^{s+1}), s ∈ {0,1,2,…}, such that (A,B) satisfies E(𝓡_K,K,ε(K)) with 𝓡_K = {r ∈ ℤ : r < 0, |r| ∉ 𝓘_K}. Then C(E,A∪B) ≤ F(μ(E)), F depending only on R, D₀ and the function ε(·). The same holds with r > 0 in place of r < 0 in the definition of 𝓡_K. (Nothing is assumed about the r on the other side of 0.)
(c) Let A∪B = C_1∪…∪C_J be a partition with the sets D_j as in Theorem X. Suppose that every pair (C_j,D_j) satisfies the hypothesis of (b), with the same D₀ and ε(·), on one side of 0 that may depend on j. Then C(E,A∪B) ≤ F(μ(E)), F depending only on R, D₀, ε(·) and J.

No explicit functions F and no value of ε₀ are claimed.

**Known, and what may be used.** For one set Λ with R(Λ) < ∞ the bound C(E,Λ) ≤ F_R(μ(E)) is the theorem of Zygmund in the quantitative form of Nazarov (F. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type*, 1993); for the union of two such sets it is known if μ(E) > ½. Both may be quoted. For general unions and μ(E) ≤ ½ the question is open. Published theorems may be used if they are cited with their exact statements.

**Task.** Decide whether Theorems X, W and Z are true, and prove or refute them independently. They can be treated separately. If only a part can be proved (for example J = 2 in Theorem X, or D₀ = 0 in Theorem Z), say exactly which one.
