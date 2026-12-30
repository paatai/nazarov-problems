Curated by Paata Ivanisvili

# N027, C(Q) from finite tables: setting and claims without proofs (constructor A)

**Setting.** d = 1, |ε_J| ≤ 1, Q > 1; U(z,s), z = (a,b), x = (b−a)/2, 1 ≤ s ≤ Q, and C(Q) as in `blind_statements_A.md`. A vector v = (v_a,v_b) is admissible if v_av_b ≤ 0.

*May be used without proof.* W_p(z) = max_{1≤s≤Q}(U(z,s)−ps), p ≤ 1. 𝔉 = the families (F_p)_{0≤p≤1} of functions on ℝ² with (i) F_p concave on admissible segments; (ii) F_p ≥ Q(1−p)−|x| if min(a,b) ≤ 0, F_p ≥ −p if a = b > 0; (iii) F_p(P)+pQ ≥ qQ+½[F_q(P₊)+F_q(P₋)] if 0 ≤ p < q ≤ 1, P = ½(P₊+P₋), P₊−P₋ is admissible and F_q(P₊) ≥ 0.
(W1) (W_p) is the least element of 𝔉; (iii) holds for W also if p < 0; W_p+pQ = U(·,Q) for p ≤ 0.
(W2) W_p is continuous; −|x|−p ≤ W_p ≤ Q(1−p)−|x|, with equality on the right if min(a,b) ≤ 0.
(W3) Let ℓ_p(a,b) = ℓ_p(b,a) = (1−a/b)(Q(1−p)−b/2)−(a/b)p for 0 ≤ a ≤ b, b > 0. If a,b ≥ 0, max(a,b) ≥ 8Q², 0 ≤ p ≤ 1, then W_p(a,b) ≤ ℓ_p(a,b)+8Q²(Q−1)/max(a,b). Also C(Q) ≤ 8Q².

**Scheme.** K ≥ 10Q an integer, h = 1/K, p_k = 1−kh, N = K+⌈2Q⌉, B = 32KQ², 0 < η ≤ 10^{−9}h⁷B^{−6}, B/η ∈ ℕ, Λ = ηℤ²∩[−4B,4B]². For k = 0, …, N let w_k be the least function on Λ with
(L1) 2w_k(z) ≥ w_k(z+H)+w_k(z−H) if z, z±H ∈ Λ, H admissible;
(L2) w_k ≥ Q(1−p_k)−|x| if min(a,b) ≤ 0, w_k ≥ −p_k if a = b > 0;
(L3) w_k(P)+p_kQ ≥ p_jQ+½[w_j(P+H)+w_j(P−H)] if j < k, P, P±H ∈ Λ, H admissible, w_j(P+H) ≥ 0.

**Claim 1.** 0 ≤ U(z,Q)−[w_N(z)+p_NQ] ≤ 2Q²/K for z ∈ Λ∩[−B,B]².

**Claim 2.** Let C^#_K be the largest multiple c ≤ B of η with w_N(c′,c′)+p_NQ > 0 for all multiples 0 ≤ c′ ≤ c of η. Then C^#_K < C(Q) ≤ (C^#_K+η)/(1−2(Q/K)^{1/2})². (Claim 3 of `blind_statements_A.md` may be used.)
