Curated by Paata Ivanisvili

# N028, fourth pass: the m-linear case (Lerner-Nazarov, Section 14, speaks about A_{S,m}, m >= 1) — sketch

Started 06:32 PT, Tuesday 22 December 2026. First version of this file 06:57 PT, second version 07:30 PT, third version (Idea 3) 08:15 PT.

Notation: m >= 2, N = max of the norms of the operators of the family, K = characteristic of the weights, R_j^{(i)} = m-linear Riesz transforms with the kernel (x_j - y_{i,j}) / |(x-y_1,...,x-y_m)|^{mn+1}.

## What is routine, what is false
* Whole class: no loss for every m (Theorem 1 of `sparse-information-loss`, already m-linear). Known.
* "The m-linear case is parallel to the linear one": FALSE in the most natural one-weight case. If only one of the m functions carries a weight, the other functions can be chosen freely, and this gives back the coherent sums that a linear operator cannot see.

## Idea 1 (m >= 3, two functions without weight): NOTHING is lost, even for two weights — proof found (short)
D = R_1^{(3)} - R_1^{(2)} has the kernel (y_2-y_3)_1/|...|^{mn+1}: its sign does not depend on x and y_1. Put the same random sign on 1_{G_R} (second slot, G_R in R) and on 1_{G'_R} (third slot, G'_R in the left neighbour of R), both families disjoint. The mean value over the signs is sum_R D(f,1_{G_R},1_{G'_R},...) >= c A_{S,m}(f,...) pointwise. Minkowski: ||A_{S,m}|| <= C N for all pairs of weights. One operator is enough.

## Idea 2 (m = 2, or one function without weight): only (log K)^{1/2} is lost — proof found
Random signs in one free slot give || (sum_R <f>_R^2 1_R)^{1/2} || <= C N ||f||, and the same for the dual side with R_1^{(2)} - R_1^{(1)} (kernel (y_1-y_2)_1/|...|). From l^2 to l^1 only the logarithm of the characteristic matters.
Sharpness for n >= 2, m = 2: weights of the variable x_2 only; at frequency 2^k in the other variables the operators are averages at one scale, and a bounded function has only an l^2 sum of lacunary pieces. To be written out with the weights of `sparse-information-loss`, 8.3.
For m = 1 a power (1/4, 1/3 or 1/2 for p = 2) is lost. So: m = 1 power, m = 2 root of a logarithm, m >= 3 nothing.

## Idea 3 (all functions carry weights, class A_P, diagonal case w in A_{mp}): a power is lost — proof found
Lower bound: core of sigma of mass 1 at 0, mass 1/J on each of J dyadic annuli, peaks of w at 2^{-i}u, where the kernels satisfy K(u,...,u) = 0. Norms J^m against J^{m+1}, characteristic J^{(m+1)p-1}: the power 1/((m+1)p-1) is lost.
Upper bound: Idea 2 with the free function replaced by averages of f_2; cost ||M|| on L^{mp}(w): power 1/(mp-1) and a root of a logarithm. So for p = 2 the exponent is between 1/(2m+1) and 1/(2m-1).
First attempt, replaced: sigma = |t|^{-1+eps}, t = x_2 (blind direction), gives only 1/(2(2m-1)); the bound through packing constants gives only 1/3 (m = 2) and 5/16 (m = 3).

## Idea 4 (two weights)
Operators with T(1,v_2,...,v_m) bounded (for example all R_j^{(1)}): infinite loss, directly from Theorem 3 of `sparse-information-loss`, because T(.,v_2,...,v_m) is a linear Calderon-Zygmund operator with bounded T1. The same for T^{*1}(1,...) bounded, for example the sums over i of R_j^{(i)}. For m = 2 also R_1^{(1)}, R_1^{(2)} together: glue the weights of Idea 2.

## Not settled
Exact power in the class A_P (gap between 1/((m+1)p-1) and 1/(mp-1)); for m = 2 the full family of all bilinear Riesz transforms (perhaps nothing is lost; this would follow from an L^1 inequality for the bilinear maximal function M(f,g), f,g >= 0).
