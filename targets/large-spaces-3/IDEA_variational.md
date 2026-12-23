Curated by Paata Ivanisvili

# Key idea found 22 December 2026 (to be written out in constructor_A.md)

X Banach space of sequences, |v|_2 <= |v|_X. (D): for every b >= 0 there is f, |f|_X <= 1, sum b_j |f_j| >= c |b|_2.

Potential: Psi(v) = sum_j a_j^2 psi(v_j/a_j), psi even, psi'' = -1 on (-1,1), 0 <= psi'' <= kappa for |t| > 1, psi constant for |t| > 1 + 1/kappa.
At v let S = {j : |v_j| < a_j} (failing set). Take f from (D) for b = a 1_S. Then sum_S f_j^2 >= c^2 |f|_2^2 (Cauchy-Schwarz), and the part of S where |f_j| <= L a_j
carries the sum. With |f|_X = t |a_S|_2, t small depending on c:
  Psi(v+f) + Psi(v-f) - 2 Psi(v) <= - c' sum_S a_j^2 .
So one of v+f, v-f has smaller Psi; decrease >= c' (cost)^2, cost = |f|_X ~ |a_S|_2.  ONLY (D) IS USED (not finite largeness). Works for affine targets |z_j+u_j| >= a_j, any z.

Many levels B^k, 0 <= k <= n(j). G = B^n (mass{|v_j| < B^n a_j})^{1/2}. One stage: levels L -> L/B^r, G from g to g', total cost <= C g^2/g'.
g' = g^{2-beta}: costs summable; index j needs about loglog(1/a_j) stages, so B^{n(j)} = (log(1/a_j))^{C'}.

THEOREM B (expected). (D) with constant c => every a with sum a_j^2 (log(e/a_j))^{C'(c)} < oo is solvable in X, for EVERY Banach space X and Bessel system.
FD version: L(K) <= C(c) (1 + log m)^{C'(c)} for K in B_2^m with d(K) >= c.  So N141 and N142 are true up to a logarithm.

# What stands between this and N141/N142 (notes)
- Online game (repairer picks h, adversary answers f, |f|>=h, |f|_2 <= C|h|_2, adaptively): the adversary seems to force cost (log m)^{c}: levels B^k with masses M_k,
  M_{k+1} = c_* B^{-k-2} M_k^{1/2} (double exponential). So the potential method alone cannot remove the logarithm.
- For a fixed body the adversary is not adaptive. Tools: Elton-Pajor / Mendelson-Vershynin (large entropy => a proportional coordinate projection contains a cube),
  Kalton-Roberts (nearly additive functions on cubes are nearly linear), Bang for linear systems.  Possible counterexample: twisted sums (Ribe / Kalton-Peck functions, log m).
