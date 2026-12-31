Curated by Paata Ivanisvili

# Statements for a blind reader: text R13 (no nonzero reflectionless measure in R^3 for all s in (1,1.471])

Please prove (F1), check (F2) with your own program, prove (F3). Setting, notation (K, H, h_0, h_1, Q[m], x, P, r = |P|, chi, k, q, A, a, alpha, b, beta, g, G) and definitions as in `EX/blind_inputs/n047_R12.md` (there g denotes the coefficient of c^2; here it is called g_c). Do not open the folder `targets/riesz-reflectionless-middle-range/`; the data file is `EX/blind_inputs/n047_R1213_data/certK_1450_1471.txt`. Allowed facts: Theorem R (`EX/blind_inputs/n047_R11_blind_statements.md`) and the known cases 1 < s <= 1.45.

## Additional notation
a_1 = p.e_1, b_1 = |p-a_1e_1|, N = s'+1. For functions f of (a_1,b_1) let grad, Lap be formed with div_a (so Lap f = f_{a_1a_1}+f_{b_1b_1}+(s'-1)f_{b_1}/b_1). j_1 = (s'-2)/2, n_1 = (s'-2)/(s'+2).
Besides F_a, F_b let F be a further finite sum of fields f P and f p, and let ghat be a function of (r,|p|), smooth for p != 0, x; G_m = b_1^2 ghat ("multiplier"). Put
b^ = b+(1/2)j_1grad G_m,  g^ = g_c+j_1grad G_m.grad chi,  t_0 = beta-A^{-1}a.b^,
beta_1 = div_aF-(1/2)(Lap G_m-2s' ghat),  G_1 = G+2s'H/b_1^2,  t_1 = beta_1-A^{-1}a.F,
lam^ = g^-A^{-1}b^.b^-t_0^2/G-n_1[A^{-1}F.F+t_1^2/G_1].

## (F1) Criterion with one mode
Growth conditions as in (D1) of `EX/blind_inputs/n047_R12.md`, and in addition: at x: G_m = O(r^{0.8-s}), F = O(r^{-s-1}); at 0: G_m = O(|p|^{-0.4}), F = O(|p|^{-1.6}); at infinity: G_m = O(|p|^{1-(N+m)/2-0.05}), F = O(|p|^{-(N+m)/2-0.05}); derivatives correspondingly.
Claim: if H > 0 and G > 0 for all (a_1,b_1), b_1 >= 0, different from (0,0), (1,0), if int int |lam^| b_1^{s'-1}da_1db_1 < infinity and E := int int_{b_1>0} lam^ b_1^{s'-1}da_1db_1 > 0, then there is gamma_0 > 0 with Q[m] >= gamma_0u(e_1)^2 for all m = |y|^{-e}rho(y)dy, rho in C_c(R^3 minus {0,e_1}).

## (F2) The data
File certK_1450_1471.txt: J = [1.45,1.471], s' = 2.523, e = 0.2155 (m = 1.493, j_0 = s-0.7605, j_d = s-0.7085). Line 2: 10^5 s_m, 10^5 s', 10^5 e; line 3: 10^6 s_m, 10^6 h_m, number of terms. Every further line: type (H, A, B, G, F for H, F_a, F_b, ghat, F), digit c, 10^5 l, 10^5 j, 10^5 g, k, c0, c1; it stands for
10^{-9}(c0+c1 (s-s_m)/h_m) (r|p|/G_0)^{-(s-s_m)} r^l|p|^jG_0^{g/2}(|p|^2-1)^k,  G_0 = (1+|p|^2)/2,
as a summand of H or ghat, respectively times P (c = 1) or times p (c = 0) as a summand of the vector field.
Claim: for every s in J the growth conditions hold, H > 0, G > 0, and E(s) > 0. (Numerical values of E at 1.45, 1.4605, 1.471: about 0.0040, 0.0034, 0.0025.)

## (F3) The theorem
Claim: there is eps_0 > 0 such that for all s with 1 < s < 1.471+eps_0 the only reflectionless mu >= 0 on R^3 with mu(B(x,r)) <= r^s for all x, r is 0.
