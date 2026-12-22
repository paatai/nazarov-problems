Curated by Paata Ivanisvili

# N028, fourth pass: the m-linear case (Lerner-Nazarov, Section 14, speaks about A_{S,m}, m >= 1) — sketch

Started 06:32 PT, Tuesday 22 December 2026. First version of this file 07:05 PT.

Notation: m >= 2, N = max of the norms of the operators of the family, K = characteristic of the weights, R_j^{(i)} = m-linear Riesz transforms with the kernel (x_j - y_{i,j}) / |(x-y_1,...,x-y_m)|^{mn+1}.

## What is routine, what is false
* Whole class: no loss for every m (Theorem 1 of `sparse-information-loss`, already m-linear). Routine, known.
* "The m-linear case is parallel to the linear one": FALSE in the most natural one-weight case. If only one of the m functions carries a weight, the other functions can be chosen freely, and one gets back the coherent sums that a linear operator cannot see.

## Idea 1 (one weight on one function): no power is lost — proof found
(x-y_2)_1 has a constant sign for x in R, y_2 in the left neighbour R^- of R, whatever y_1 is. Random signs on disjoint parts G_R of R^- in the second slot (no cost, no overlap):
|| (sum_R <f>_R^2 1_R)^{1/2} || <= C N ||f||. For the dual side use R_1^{(2)} - R_1^{(1)}, kernel (y_1-y_2)_1/|...|: the sign does not depend on x.
From l^2 to l^1 only the logarithm of the characteristic matters: factor (log)^{1/2}. So gamma = 0. For m = 1 a power (1/4, 1/3 or 1/2 for p = 2) is lost.
Works for L^{p_1}(w) x L^{p_2}(dx) x ... x L^{p_m}(dx), 1 < p_i <= infinity (i >= 2).

## Idea 2 (all functions carry weights, class A_P): a power is lost — proof found
Diagonal case w_i = w in A_{2m}, p_i = 2m, p = 2. Weights of one variable t = x.e with e orthogonal to e_1: sigma = |t|^{-1+eps}. At frequency lambda in the other variables R_1^{(i)} is an m-linear average at one scale. N ~ eps^{-m+1/2}, sparse ~ eps^{-m},
K ~ eps^{-(2m-1)}: at least K^{1/(2(2m-1))} is lost (m = 1: 1/2).
High x high -> low interactions make coherent sums possible again; this is why the dual power weight w = |t|^{-1+eps} gives no loss for m >= 2. For sigma = |t|^{-1+eps} the averages grow geometrically and the coherent sums do not help.

## Idea 3 (two weights): infinite loss for the same family by gluing the weights of Idea 2.

## Not settled
Exact power in the class A_P; whether (log)^{1/2} in Idea 1 is needed (paraproducts T(.,v), v bounded, suggest that perhaps it is not); two weights for all cancellative m-linear operators at once.
