Curated by Paata Ivanisvili

# Hints of level 2 for the negative part (open only when stuck)

1. *Two steps.* First construct, in any dimension, an operator T_0 with a large norm and functions b_Q^0 with mean 1 such that b_Q^0 **and** T_0 b_Q^0 are bounded in L^s-average for a fixed s < 2 (for p,q < 2; no local integrability of products is needed then). A martingale model is enough: an additive functional W of a walk which becomes large with probability close to 1, and a pair (g, A) consisting of a density g and of its companion A = "sum of g dW", both of which have bounded L^s-norm for s < 2 for a suitable stopped walk.
2. Then change T_0 and b_Q^0 at much finer scales so that T b_Q becomes bounded **on Q**: the surplus T_0 b_Q^0 is carried out of Q along chains of very small balls which leave Q. Large values of b^1 in L^p and of b^2 in L^q along a curve cost little exactly because a curve has codimension d-1; this is where 1/p+1/q > d/(d-1) is used. Outside Q the function T b_Q is huge near the exits, which is allowed since nothing is assumed there.
3. The pieces of the correction are smooth kernels of finite rank with prescribed values T f_a = beta_a, T* f'_b = beta'_b; such a kernel exists with good bounds iff the obvious compatibility conditions <beta_a, f'_b> = <f_a, beta'_b> hold. The surplus of T b_Q^1 and the surplus of T* b_Q^2 must fit together at each exit.
4. For exponents p < 2 <= q the two sides need different companions; the walk of step 1 has to be made asymmetric.
