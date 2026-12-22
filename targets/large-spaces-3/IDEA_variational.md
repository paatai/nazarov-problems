Curated by Paata Ivanisvili

# Key idea found 22 December, about 03:30 PT (to be written out)

X Banach in l^2 (coefficient sequences), finitely C-large: for every finite S and target h on S there is f in X, |f_j| >= h_j on S, |f|_X <= C|h|_2 (so |f|_2 <= C|h|_2).

Potential: Psi(v) = sum_j a_j^2 psi(v_j/a_j), psi even, psi'' = -1 on (-1,1), 0 <= psi'' <= kappa for |t| > 1, psi constant for |t| > 1 + 1/kappa, kappa C^2 < 1/2.
At v let S = {j : |v_j| < a_j} (failing set). Take f from finite largeness for the target a on S. Then
  Psi(v+f) + Psi(v-f) - 2 Psi(v) <= -(gain) c sum_S a_j^2 ,   because sum f_j^2 <= C^2 sum_S a_j^2 (loss at most kappa C^2 sum_S a_j^2).
So one of v+f, v-f has smaller Psi: decrease >= c (cost)^2, cost = |f|_X <= C |a_S|_2.
=> (i) exact minimizers have no failing index.  (ii) Ekeland: failing mass <= s at cost ~ s^{-1/2}.  Works for affine targets |z+u| >= a too, any z.

Many levels B^k, k = 0..n(j) (potential sum_k B^{2k} psi_k(v_j/(B^k a_j)), positive curvatures kappa_k summable): with G(v) = max_k B^k (mass{|v_j| < B^k a_j})^{1/2},
one stage reduces G from g to g' at cost <= C g^2/g' and uses up r levels. With g' = g^{2-beta} the costs are summable, and the number of stages for index j is
about log log(1/a_j).
=> (expected) THEOREM B: finite largeness implies solvability for all a with sum a_j^2 (log(1/a_j))^{C'} < oo, for every X (no structure). C' depends on C.
Removing the logarithm = N142.
