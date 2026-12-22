Curated by Paata Ivanisvili

# N127, third pass (wave 2): sketch of the ideas

Started 02:14 PT, Tuesday 22 December 2026. **Main problem: N127.** Backup: N132 (only if N127 is blocked).
Notation of the sheet: lambda_p(F), K_p(F), (b)_p, (c)_p; T^r-model: F in {0,1}^r (or {0,…,n−1}^r), functions f(z) = sum_{m in F} c_m z^m on T^r with Haar probability P;
the digit map m -> sum m_j N_j with fast growing N_j turns F into a set of integers and changes lambda_p and K_p as little as we wish (sheet, item (5)).

Open parts: (i) (b)_p => (c)_q for 2 < q < p; (ii) (c)_p => (b)_q for 2 < q <= 4, q < p.

## Idea 1 (answer in the direction opposite to the conjecture, part (ii)): dense random subsets of the cube
F_r = random subset of {0,1}^r, each point with probability 2^{−eps r}, eps small. Known (sheet (5)): lambda_q(F_r) -> infinity exponentially for
q > p(eps), where eps = 2 log_2(||1+z||_{p(eps)}/sqrt2); near p = 2 this is p(eps) − 2 ~ 4.5 eps, and p(eps) = 4 for eps = log_4(3/2) = 0.2925.
If the functions with spectrum in F_r satisfy a uniform small-ball estimate P(|f| <= e^{−u}) <= C u^{−s} with s > (p(eps)−2)/2 (about 2.3 eps: a very weak
decay is enough), then direction (ii) fails for q slightly above p(eps); doing this for all eps in (0, 0.2925) would refute (ii) for all q in (2,4], that is, for every p > 2.
Status: see below.

## Idea 2 (part (i), negative): the same family below the Lambda(p) threshold
For eps slightly larger than eps(p) the sets F_r have bounded lambda_p (random sets below the threshold, Talagrand/Bourgain; endpoint p = 4 on the sheet). If the small-ball
estimate FAILS there for some q < p, then (i) fails for p < 4. So the small-ball behaviour of dense random subsets of the cube decides something in both directions,
unless K_q(F_r) is bounded exactly for q < p(eps) (which is what the conjecture predicts for this family).

## Idea 3 (part (i), positive): contained in N132
By the finite form of the sheet, (b)_p => (c)_q for ONE pair (p,q) implies C(E, D_1 u D_2) <= F(mu(E)) for all pairs of dissociate sets (and, for p <= 4, for all pairs
of sets with R <= R_0). This is the test case of N132 that two passes could not settle. No positive proof of (i) can avoid it.

## Idea 4 (reformulation): Mahler measure
(c)_4 holds if and only if inf{ exp(int log|f|) : ||f||_2 = 1, spec f in Lambda } > 0 ("Lambda(0)": the L^2 norm is bounded by the geometric mean), because
log(1+1/|f|) and log_-|f| differ by at most log 2 and 0 <= E log_+|f| <= 1. In the T^r-model Jensen's formula in one variable gives an EXACT chain: integrating the
coordinates in any order, log||f||_2 − E log|f| = sum_j E[l_j], where l_j = -(1/2) log((1+sqrt(1−tau_j^2))/2) and tau_j = 2|<A_j,B_j>|/(|A_j|^2+|B_j|^2) measures the
alignment of the two halves (z_j-coefficient 0 and 1) of the vector of partial coefficients; tau_j^2/8 <= l_j <= (log 2/2) tau_j^2.
For the full cube function prod(1+z_j) every tau_j is 1. For a dense random F alignment at k steps needs a common spectrum of density 2^{−eps r 2^k}, which exists only for
k <= log_2(1/eps).

## Idea 5 (N132 with the knowledge from N133): not started.
