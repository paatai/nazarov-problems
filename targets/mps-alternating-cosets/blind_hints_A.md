Curated by Paata Ivanisvili

# Hints for level 2 (N138, slug mps-alternating-cosets). Main idea and order of the lemmas, no proofs.

Main idea: look for the dual function in the form F = sum_k T_k G_k (damping factors G_k of McGehee-Pigno-Smith), where T_k is supported in
[-1/2,1/2] and is exactly biorthogonal: T_k^ = b on the dyadic rank block J_k, T_k^ = 0 on the rest of Lambda. Only FLAT data |b| <= 2^-k matter.

1. Normalize lambda_1 = 1. Fill the runs and the gaps by extra zeros, such that every junction p has an exponent alpha in [-1/4, 3/4).
2. Lemma 3: S_0(z) = sin(pi(z-p_s)) prod_i Gamma(z-p_i+1)/Gamma(z-p_i+1-alpha_i); |S_0(y)| ~ dist(y, zeros) prod_i (1+|y-p_i|)^{alpha_i}.
3. Lemma 4: displace the zeros -n on the negative half-axis to -(n + beta(n)) with beta' = sum_i alpha_i chi_{p_i} + 2 chi_{2^k},
   chi_P(s) = 1/(2 log 2 s) on [P/2, 2P]. Two-sided estimate of the quotient V of the products.
4. Lemma 5: |S_k(y)| ~ dist(y, zeros) w(y) (1 + 2^{-k}|y|)^{-2}, where w only sees the junction next to y.
5. Proposition 6: T_k^(y) = S_k(y) sum_{lambda in J_k} b_lambda/(S_k'(lambda)(y-lambda)): |T_k| <= C, ||T_k||_2 <= C 2^{-k/2}, decay above J_k.
6. The usual pairing argument.
