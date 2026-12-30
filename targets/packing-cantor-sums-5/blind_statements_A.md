Curated by Paata Ivanisvili

# N191: statements for a blind reconstruction (packing-cantor-sums-5, constructor A)

Setting. 0 < a, b < 1/2, d_a = log 2/log(1/a), d_b = log 2/log(1/b), s = d_a + d_b < 1, θ = log(1/a)/log(1/b) ∉ Q, λ > 0. C_a = {(1-a)Σ_{i≥0} w_i a^i :
w ∈ {0,1}^N} with natural measure μ_a; μ = μ_a × μ_b on K = C_a × C_b; π(x,y) = x + λy; ν^λ = π_*μ. A point p ∈ K has independent fair digits
w_i(p), w'_i(p). k(n) = ⌈nθ⌉. Level-n cylinders: fix the first n digits w_i and the first k(n) digits w'_i. M_n(p) = number of level-n cylinders Q
with dist(π(Q), π(p)) ≤ a^n. U = (1-a)(1 + Σ_{i≥1} δ_i a^i), V = (1-b)(1 + Σ_{i≥1} δ'_i b^i), with independent δ_i, δ'_i ∈ {-1,0,1}, P(0) = 1/2,
P(±1) = 1/4. λ_{JK} = λb^K/a^J, W = [(1-2a)/2, 2/(1-2b)], KK(J) = {K ≥ 0 : λ_{JK} ∈ W}, J_λ = min{J ≥ 0 : λa^{-J} > 2b/(1-2b)}, ξ_J = frac(Jθ + log_{1/b} λ),
φ_m(x) = Σ_{i∈Z, b^{-x-i} ∈ W} (1/4)(b^{-x-i}/λ)^{d_b} a^{-ms} P(|U - b^{-x-i}V| ≤ (2+λ)a^m).
A configuration c of depth m is a pair of strings (δ_1..δ_m), (δ'_1..δ'_{m'}), m' = ⌈mθ⌉, entries in {-1,0,1}; t_U(c), t_V(c) = numbers of non-zero
entries, t(c) = t_U + t_V; its cylinder = the points (U,V) with these first entries. c is near-coincident at (J,K) if its cylinder contains a point
with |U - λ_{JK}V| ≤ (2+λ)a^m; c is M-sparse if t_U, t_V ≤ M. (J,K) is an M-birth of depth m if an M-sparse configuration of depth m is
near-coincident at (J,K); D(J) = the largest such m over K ∈ KK(J) (possibly ∞); J is alive at n if D(J) ≥ n - J.

1. (Lemma 1, every pair) There are c_1, N_0 and random variables N_{JK}(p,n) ≥ 0 with M_n(p) ≤ N_0 + Σ_{J<n-c_1} Σ_{K∈KK(J)} N_{JK}(p,n),
   N_{JK}(p,n) = 0 unless w_J(p) ≠ w'_K(p), Σ_{K∈KK(J)} E_p N_{JK}(p,n) ≤ φ_{n-J}(ξ_J); ∫_0^1 φ_m ≤ C a^{m(1-s)}; and, for J ≥ J_λ, φ_m(ξ_J) ≤ C_λ Σ_{K∈KK(J)}
   Σ_c 2^{-t(c)} over the configurations c of depth m near-coincident at (J,K).
2. (Theorem P, every pair) If H(n) ⊂ {0,...,n-c_1-1}, |H(n)| ≤ H and Σ_{J<n-c_1, J∉H(n)} φ_{n-J}(ξ_J) ≤ Λ for infinitely many n, then P^s(C_a + λC_b) > 0.
3. (Lemma 2, a and b algebraic) For every M and Λ_0 > 0 there are E_M, C_M such that for every λ ∈ (0, Λ_0]: if J_1 < J_2 are both alive at n, then J_2 - J_1 ≤ E_M or
   n - J_2 < (C_M log(2(J_2 - J_1)))^{4M+1}.
4. (Lemma 3, a and b algebraic) There are η > 0 and, for every M and Λ_0 > 0, C'_M with #{0 ≤ J < N : D(J) ≥ L} ≤
   C'_M L^{2M}(N a^L + N^{1-η}) for all λ ∈ (0, Λ_0], N, L ≥ 1.
5. (Theorem H, a and b algebraic) For every M, ε ∈ (0,1) and λ > 0 there are μ_*, H such that for every N ≥ 1, the set
   H_M(n) = {0 ≤ J < n-c_1 : J < J_λ or J ≥ n-c_1-μ_* or J alive at n} has at most H elements for all n ∈ (N,2N] except at most εN of them.
6. (Corollary C, a and b algebraic) If, for some M, liminf_N N^{-1} Σ_{N<n≤2N} Σ_{J<n-c_1, J∉H_M(n)} φ_{n-J}(ξ_J) < ∞ (H_M from 5 with ε = 1/4),
   then P^s(C_a + λC_b) > 0.
7. (Corollary D, a and b algebraic, 0 < a, b < 1/3) Let Med(J,m) = Σ_{K∈KK(J)} Σ_c 2^{-t(c)} over the configurations c of depth m near-coincident at
   (J,K) with max(t_U,t_V) > M and t(c) < ρ(m+m'). If liminf_N N^{-1} Σ_{J<2N} Σ_{m≥1} Med(J,m) < ∞ for some M, ρ > 0, then P^s(C_a + λC_b) > 0.
7b. (Proposition G, ||qθ|| ≥ c q^{-τ} for q ≥ 1, e.g. a, b algebraic) With η = 1/(1+τ), c_G = η/(2s log(1/a)): for every λ > 0 there is C such that for every N ≥ 2,
   Σ_{N<n≤2N} Σ_{J<n-c_1, n-J ≤ c_G log N} φ_{n-J}(ξ_J) ≤ C N.
7c. (Corollary G, 0 < a, b < 1/3) (i) a, b algebraic: if liminf_N N^{-1} Σ_{J<2N} Σ_{m > c_G log N} Med(J,m) < ∞ for some M, ρ, then P^s(C_a+λC_b) > 0.
   (ii) θ of finite type: the same with Med replaced by Non(J,m) (configurations with t(c) < ρ(m+m'), no restriction t_U, t_V > M).
8. (Theorem E, every pair with 0 < a, b < 1/3, s < 1 and θ ∉ Q; e.g. every pair with s < log 2/log 3) The set {λ > 0 : P^s(C_a + λC_b) = 0} has
   Hausdorff dimension 0.
8b. (Theorem F) Let 0 < a < 1/3, I = [b_1,b_2] ⊂ (0,1/3) with d_a + d_{b_2} < 1, and ρ a finite Borel measure on I that is Ahlfors
   β-regular on its support for some β > 0. Then P^{d_a+d_b}(C_a + C_b) > 0 for ρ-almost every b.
9. The printed question (is P^s(C_a + C_b) > 0 whenever s ≤ 1 and log b/log a ∉ Q?) is not answered by 1-8: for s = 1 the answer is no (known), and for
   s < 1 no explicit pair is decided.
Allowed known facts: the density theorem for packing measures; Matveev's theorem; Northcott; Erdős–Turán; Koksma's inequality; Frostman's lemma; Shmerkin's L^q theorem
for dynamically driven self-similar measures (Ann. of Math. 2019); the results of the paper cantor-sums-algebraic (Lemma 3.3).
