Curated by Paata Ivanisvili

# Extended hints for the negative part (level 2; statements of the main steps, no proofs)

Open this file only after a serious attempt with `blind_statements_B.md`, and say in the report when it was opened. Everything below has to be proved (or refuted) by the reader.

Notation: s = max(p,q) < 2; Q_0 = [0,1)^d; D_n = dyadic cubes of side 2^{-n}.

## 1. A stopped walk with two companions (gives an operator T_0 with a large norm)

Parameters: pi = 2^{-nu} small (depends on s only), r = 4/pi, L = 2^N with N arbitrary, delta(j,n) = 2^{N-n} r^{-j}. A state is (a, sigma, j, n; W) with sigma = +-1 and the target w = a + sigma delta(j,n). Start: a = 0, sigma = +1, j = n = 0, W = 0.

* Run: W moves to the target in steps of modulus at most 1.
* Branching, when W = w and delta > 1: with probability 1 - pi ("toward") (j,n) -> (j+1,n+1); with probability pi ("away") (j,n) -> (j-1,n+1) if j >= 1, and, if j = 0, "exit": a -> W, sigma -> -sigma, n -> n+1.
* Stop, when W = w and delta <= 1.

A pair (g,A) follows the walk: in a run g is constant and A changes by g times the change of W; at a branching A is constant and g -> g_- = A/(W-a) (toward), g -> g_+ = (g - (1-pi)g_-)/pi (away). So g is a martingale, and after a "toward" move A = g(W-a).

*Statement to prove.* If s < 2 and pi is small enough, then E(|g_end|^s + |A_end|^s) <= C(s), independent of N, for the pair started with g = 1, |A| <= 1 at **any** state that can be reached (also inside a run). A Lyapunov function of the form |v|^s + B|w|^s with w = -sigma A/delta(0,n), v = g - w at the moments when a new (a,sigma) starts, with B a suitable power of pi, is useful.

*Transfer to an operator.* Take scales 0 = n_0 < m_1 < n_1 < m_2 < ... ; a cube of D_{n_{k-1}} carries a state of the walk. A step c of a run is realized by a smooth localized averaging kernel at scale 2^{-m_k} with coefficient c on the cube; a branching is realized by dividing the small cubes into two classes with proportions 1 - pi and pi. T_0 = sum of these kernels is symmetric, has uniform standard estimates, and ||T_0|| >= cL. With b_Q^0 = final values of g for the pair started on Q with g = 1 one gets T_0 b_Q^0 = A_Q + O(1) on Q, and both functions are bounded in L^s-average.

## 2. The correction T_1 (makes T b_Q bounded on Q)

Work with tiny cubes P of side ell = 2^{-m_*}, m_* larger than all scales of T_0. On each P the functions b_Q^1 = g_Q e_1 + A_Q e_2 and b_Q^2 = g_Q e_1' + A_Q e_2' (the same coefficients in both, because T_0 is symmetric), where e_1, e_1' have mean one and e_2, e_2' have mean zero.

*Finite rank kernels.* Given functions f_a, f'_b on a set U of diameter ~ rho and smooth targets beta_a, beta'_b, there is a kernel K on U x U of size rho^{-d}, gradient rho^{-d-1}, with T_K f_a = beta_a and T_K^* f'_b = beta'_b, provided that <beta_a, f'_b> = <f_a, beta'_b> for all a, b and that dual smooth functions with the right sizes exist.

*Chains.* The amount A_Q|P| sits first on P. It is moved into a small ball in P, from there through a sequence of shrinking balls (radius 2^{-i} ell, values of e_2 of size 2^{i alpha} with alpha < d/p, resp. alpha' < d/q for e_2') to balls of radius rho_0 ell, and then along a necklace of such balls on a curve Gamma_P that leaves all cubes Q containing P one after the other. On the necklace e_1, e_2 have the size E = rho_0^{-(d-1)/p+eps} and e_1', e_2' the size E' = rho_0^{-(d-1)/q+eps}. The cost in L^p and L^q tends to 0 as rho_0 -> 0, because a curve has about 1/rho_0 balls; and the transport from ball to ball is possible with bounded kernels because E E' rho_0^d >= 1, which is the condition 1/p + 1/q > d/(d-1). For d >= 3 the curves can be chosen disjoint.

*Exit.* b_Q is cut off at the boundary of Q; so at the pair of balls where Gamma_P leaves Q one needs a third pair of functions (the part of g e_1 + A e_2 on the outer ball) with a further target; the compatibility condition of this pair holds because the coefficients (g_Q, A_Q) of b_Q^1 and b_Q^2 are the same.

*Statement to prove.* T = T_0 + T_1 has uniform standard estimates, ||T|| >= cL - C, and T b_Q^1 = O(1) on Q outside a very small set, for every dyadic Q; the same for T^* and b_Q^2.

## 3. All exponents (Claim B)

If p < 2 <= q, the two sides need different companions (g,A) and (h,B) of the same walk. Add extra steps with small symmetric increments so that the second companion can be handled in L^q, and transport the difference hA - gB along horizontal necklaces between neighbouring cubes.
