Curated by Paata Ivanisvili

# Hints for level 2, second result (N138, slug mps-alternating-cosets). Main idea and order of the lemmas, no proofs.

Main idea: the dual function is F = sum_k T_k G_k (damping factors G_k of McGehee-Pigno-Smith), with T_k in L^2(-1/2,1/2) EXACTLY biorthogonal
(T_k^ = b on the rank block J_k, 0 on the rest of Lambda). L^2 bounds for all data come from Kadec's theorem on the whole interval; the decay of
T_k^ above J_k comes from the free frequencies below lambda_1.

1. Translate so that lambda_1 = 1. Complete Lambda to a sequence (z_m), m in Z, with |z_m - m - c| <= eta/2 < 1/4 and z_m = m for m <= 1.
2. Kadec: for every b in l^2 there is T in L^2(-1/2,1/2) with int T e(z_m t) dt = b_m for all m and ||T|| <= C(eta) ||b||.
3. V_k: displace the points -n near -2^k slowly by 2 units in total; V_k(y) ~ (2^k + y)^(-2) for y >= 0, with simple poles only at points -n.
4. T_k^ = V_k F with F the Kadec interpolation of b/V_k on J_k and of 0 at all other z_m (F vanishes at the poles of V_k).
5. Bounds for T_k: L^2 norm C|b|, sup norm C 2^(k/2)|b|, decay C 4^k y^(-2)|b| of the values T_k^(y+l), l >= 0.
6. The usual pairing argument.
