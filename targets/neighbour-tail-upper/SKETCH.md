Curated by Paata Ivanisvili

# N066, upper bound for P{N_z >= N}. Ideas (22 December 2026, started 05:06 PT)

Goal: P{N_z >= N} <= exp(-c N^p) with p > 1. Known: p = 1. Conjecture p = 7/5 (lower bound for the probability: `targets/neighbour-tail-lower`).

## Skeleton (all steps still to be proved)
1. TREE. The boundary of B(a) consists of ascending separatrices of saddles. For a boundary saddle s_k let s'(k) (parent) be the first lower boundary saddle that the strand of s_k passes. Each saddle is the parent of at most two others (one for each of its two ascending separatrices).
   So at least N/2 different parents: most parents are not deep (depth <= C cost/N =: C Y) and are far from a.
2. PRECISION. The strand of B(a) at s'(k) has area <= pi e^{-2T(s'(k))}: the ascending separatrix of s'(k) passes s_k at flux distance <= e^{-2T}. T >= c N^{2/3} Y^{-2/3}.
3. ASCENDING ROUTES. The route is followed upwards from s'(k): (a) the ascending flow contracts, so the route is determined by f up to a left/right decision at every close encounter with another saddle: small entropy, no problem with many strands on one ridge;
   (b) U >= U(s'(k)) on the whole route, so its depth is <= C Y.
4. RIGIDITY. f_x = f + sum x_j psi_j, psi_j a local phase rotation at s_j. Interpolate log|f_x|, log|f_x'| linearly (only Delta U = -2 is used). Exact formula: the flux coordinate q of a separatrix on a transversal satisfies dq/dtheta = int e^{-2t} d(phi), phi = arg(f_x'/f_x).
   If x, x' have the same data, then |x_k - x'_k| <= e^{-cT} for all k (maximum principle; other saddles influence the route k only at times >= C Y if the s_k have distances >= C Y).
5. So P <= e^{small} * prod e^{-cT} over N/(C Y^2) saddles. Balance: N T / Y^2 = N Y, T = N^{2/3} Y^{-2/3}: Y = N^{2/11}, p = 13/11.

Improvements to look for later: separation sqrt(Y) (p = 5/4), separation O(1) (p = 7/5).

## Part A (07:02 PT): the tree of parents
f in the full-measure set P_0 of `paper/gef-basins`. On B(a)\{a} use T(z) = travel time to a and the flux coordinate q in R/2piZ of the trajectory; dA = e^{-2T} dq dT (div(-grad U) = 2; all ascending trajectories live forever).
For a boundary saddle s_k (one descending separatrix delta(s_k) ends at a) let J_k be a short arc of the level curve {U = u_k}, u_k slightly below U(s_k), crossing delta(s_k) at p_k; J_k inside a small disc around s_k, these discs disjoint.
(A1) If T >= T_0 on J_k ∩ B(a), then the component (p-, p+) of J_k ∩ B(a) that contains p_k has flux <= 2pi e^{-2 T_0}. If this is less than the flux of each half of J_k, then p-, p+ are interior points of J_k; they lie on ascending separatrices of boundary saddles s'_-(k), s'_+(k) of B(a), both lower than u_k.
(A2) Parent s'(k) := the HIGHER one of s'_-(k), s'_+(k). The map k -> (s'(k), which ascending separatrix, which side of it) is INJECTIVE. So K saddles have at least K/4 different parents.
Proof of (A2). Let k_1, k_2 have the same image, J_{k_1} lower on sigma(s'). Follow the trajectories of the interval (p-(k_2), p+(k_2)) ⊂ B(a) down to J_{k_1}. They all arrive in (p_{k_1}, p+(k_1)) (they cannot meet p_{k_1}, whose trajectory starts at s_{k_1}; continuity can only fail at a point of an ascending separatrix, but the interval is in B(a)). So the trajectory of p-(k_2), which is not in B(a), cannot reach the level u_{k_1}: the saddle s'_-(k_2) is higher than u_{k_1} > U(s'). So s' is not the higher one. Contradiction.

## Part B: rigidity. The real difficulty is the SENSITIVITY of a near-connection (07:21 PT)
D_k = flux distance on J_k between delta(s_k) and the ascending separatrix of the parent. Along f_e = f(1 + e h), h = psi/f, psi entire: dD_k = Lambda_k(h) = Im int e^{-2r} dh(gamma_k(r)) (r = time on the path). Budget: P >= exp(-NY), Y = N^delta. Then T >= c N^{2/3} Y^{-2/3} is much larger than every power of Y, so losses exp(-Y^C) per saddle are allowed; losses exp(-exp(Y)) are not.
What fails:
- (F1) independence of discs of radius sqrt(T): gains only exp(-cN). (The estimate "Y >= T/Y^2" of the older sketch needs the maximum principle below; independence alone does not give it.)
- (F2) a peak function at s_k: if the path makes a loop around s_k, harmonic measure in the channel gives only exp(-exp(Y^C)).
- (F3) sign of Lambda_k for special h (h = u = f times gauge factor; translations; dilations): no sign in general. Slowly varying phase rotations have NO first-order effect (they act as symplectic maps).
- (F4) Lambda_k can really be tiny: time measure on a loop = harmonic measure seen from s_k. Expensive for the adversary, but this needs a proof.
What may work: SECOND VARIATION. If Lambda_k(h) is tiny for all h, then with V' = e^{-2r} d/dr h(gamma), averaged over h -> e^{i t} h, the second variation is int e^{2r}|X|^{-2} [ Im(conj(V) V') + (shear)*(|V|^2)'/2 ] dr. For h = exp(K conj(e)(z - p_e)), p_e an extreme point of the convex hull of the path, V turns with frequency K in one direction and is exponentially small on all other strands. So the first term has a sign, loss only exp(-C K Y).
Then: step 1 (degenerate saddles are rare, separation Y^{C2}), step 2 (non-degenerate saddles, separation Y^{C3}), gain N T / Y^{2 C3} >> N Y for small delta: p = 1 + delta.
STATUS: idea only. To check: shear term, two portions of the path near the same support line, route beyond the first encounters, continuity of the data.

## Decision (07:25 PT): two theorems
(B1) ROUTES ARE CHEAP. Most parents s'(k) have depth <= C Y (they are different saddles in few cells). So the drop on the route k is <= 2CY, its length up to time t is <= sqrt(2CY t) << t. A description of the route by its positions at resolution N^{-C} costs C log N sqrt(YT) << T. No tree, no left/right data, no problem with several strands on one ridge.
(B2) SOFT THEOREM (target 1): -log P{N_z >= N} / N -> infinity. For P >= exp(-AN) with fixed A: every property that holds almost surely and robustly holds, with uniform constants, at all but eps N of the visited cells (its failure has probability p_eta -> 0 per cell, almost independent cells, and p_eta^{eps N} e^{C n} << e^{-AN}). In particular the sensitivity sup_h |Lambda_k(h)| > 0 (Walsh; `paper/gef-basins`, Lemma "walsh") is bounded below at most saddles. The gain is T >= N^{0.6} per saddle, any constant loss per saddle is allowed.
(B3) POWER (target 2): needs an explicit lower bound exp(-Y^C) for the first or second variation at every saddle with local cost Y. Second variation (exact, if V(+-inf) = 0, V' = e^{-2r} d/dr h(gamma), h = chi + i phi, w = (f'/f)'):
  D'' = 4 int e^{2r}|X|^{-2} [ V_phi V_chi' - V_phi^2 Im(w X^2)/|X|^2 ] dr;  average over h -> e^{it}h: -2 int e^{2r}|X|^{-2}|V|^2 d(arg(V X)).
  Good near a smooth extreme point of the path; open for clusters of zeros or slow turns there.

## Check of (B2) (07:31 PT): NOT a proof as it stands
- Correct and useful: global depth bound M = C (sqrt(N) Y)^{2/3} (NSV Thm 4.3) gives length <= sqrt(2 M T) << T / log N for every path up to time T. So routes at resolution N^{-C} cost << T per saddle; no parents are needed for the entropy.
- Correct: with psi_j = P_{<=m_j}(f h_j), h_j bounded, and a cut-off circle that avoids deep visited points, the influence of saddle j on the path k is <= exp(-2t + small), t = time at which path k comes near s_j, and t >= c R / sqrt(Y) for separation R.
- GAP: the sensitivity |Lambda_k| must exceed the influences exp(-cR/sqrt(Y)). "Almost sure + budget" gives a lower bound s only if P(sensitivity <= s in a cell) <= exp(-C Y r^2) with r the radius that determines Lambda_k up to s, i.e. r ~ sqrt(Y) log(1/s). A bound of the form s^c is not enough. So (B2) needs a DETERMINISTIC lower bound of the first or second variation, as (B3).
- For FIXED points z_j in place of saddles the sensitivity is trivial (local translations are unitary, so they preserve the law, and they move the strands but not z_j). For saddles local translations move the saddle and the strand together. This is the exact place where saddles are harder than points.

## Outcome of the search (p > 1 not proved) and what can be proved
(C1) THEOREM (short, unconditional). For 1 <= Y <= cN, outside an event of probability <= C exp(-NY): if N_z >= N, then at least 3N/4 of the N boundary saddles s_k are T-thin, T = c N^{2/3} Y^{-2/3}: one of the two basins at s_k meets D(s_k,1) in a set of area <= pi exp(-2T).
     Ingredients: overcrowding (Jensen + NSV Lemma 4.2), depth of long curves (NSV Theorem 4.3), length^2 <= time * drop, area{travel time > t} = pi e^{-2t}.
     With Y = N^{2/5}: T = c N^{2/5}, exceptional probability exp(-N^{7/5}).
(C2) REDUCTION. If Psi(N,T) = P{>= N/2 T-thin saddles on one basin near 0} <= exp(-c N T^g), g in (0,1], then P{N_z >= N} <= exp(-c' N^p), p = 1 + 2g/(3+2g). g = 1 gives 7/5; every g > 0 gives p > 1. Independence of distant discs gives only g = 0.
(C3) Other tries for g > 0 that failed: analytic continuation in the position of a zero that is moved until it captures the path (gives one saddle, loss Y^C, but not the product over many saddles: a slice bound in every variable is weaker than a product bound); strong peak functions at the tips (two strands behind b_k follow the same ridge and close a pocket around the tip).

## Part D (07:52-08:10 PT): attempts at the hypothesis of Theorem 3 (any gamma > 0). All fail; exact obstruction in NOTE.md
D1. Gaussian determinants / Kac-Rice. The joint density of F = f' - conj(z) f at separated points bounds the m-point densities of saddles by C^m. But thinness is not a property of f near the saddle: it says that the ascending separatrix of the parent passes s at offset <= e^{-2T}, and this offset is determined by f along the whole edge (child -> parent). No local quantity (|F|, Hessian, nearby critical points) detects it.
D2. Moments of slow points. For POINTS: the average over (z_1..z_m) in A^m of P(tau_{z_j} > T for all j) is <= (C(1+m/|A|) e^{-2T})^m, since |{tau > T} cap A| <= pi e^{-2T} #(basins meeting A) deterministically. For SADDLES this fails: a slow saddle owns no area in {tau > T - C} (B(e) cap D(s,1) is contained in {tau > T}, but has no lower bound). Slow saddles are automatically thin, so there is no fat/thin dichotomy to exploit.
D3. Jacobian along the tree of Claim 3. Local coefficients eta_i at w_i ~ s_i; Melnikov: dD_j/d eta_i = Im int e^{-2tau} d(e_i/f)(gamma_j(tau)). Diagonal ~ nu_i e^{-U(s_i)}; off-diagonal after row scaling <~ exp(-2tau - d^2/2 + drop_j(tau))/nu_j (tau = time along edge j to the point nearest s_i).
   (a) ancestors: strong coupling (edge j runs through the strip of ancestor i at tiny offset) but triangular; Fubini from the leaves to the root is fine.
   (b) non-ancestors: negligible only at distance >~ local depth Y (edge j moves <= sqrt(tau * drop)). 2-cycles need |U(s_i) - U(s_j)| <~ L d^2 and distance <~ sqrt(L) Y: no gain over plain separation Y.
   With separation Y, nu_i >= e^{-o(T)} and a valid volume bound this would give p = 13/11. Missing: (i) a lower bound for nu_i (the local Melnikov functional h -> Im int e^{-2tau} d(h/f) can be tiny for all local h at once, and the adversary prefers such saddles because they lower the price of the precision); (ii) the volume bound needs the combinatorial structure to be stable on eta-boxes much larger than the windows e^{-2T}, and bounded multiplicity of eta -> D (bifurcations at close passages of other, unselected saddles); (iii) local depth <= Y along most edges (plausible: few points with U < -CY).
D4. Soft version (-log P / N -> infinity). Independence holds only at distance sqrt(T), one factor e^{-cT} per disc of radius sqrt(T): every independence argument is capped at cost O(N). Even the soft version needs the joint estimate for K -> infinity near-connections within distance sqrt(T).
CONCLUSION (08:10 PT): out of reach now. Nothing new for constructor_A.md.
