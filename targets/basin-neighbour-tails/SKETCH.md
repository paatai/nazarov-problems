Curated by Paata Ivanisvili

# N066 (tail of the number of neighbours): ideas, started 22 December 2026, 02:35 PT

Main problem: N066. N067(b) (the factor log m) only if N066 is blocked.

## Cost model
Notation: a = zero of the basin, s_k (k=1..N) = saddles on its boundary with distinct opposite zeros b_k. T_k, T'_k = travel times along the descending separatrices s_k -> a, s_k -> b_k outside a unit neighbourhood of s_k.
- (Z) N zeros in a disc of radius r << sqrt N cost N^2. So |a-b_k| >= c sqrt N for most k.
- (D) Depth: a connected set of diameter R with U <= -M costs R M^{3/2} (M <= R^2) [NSV, Theorem 4.3].
- (S) Speed: a curve of length R travelled in time T has drop >= R^2/T (Cauchy-Schwarz).
- (F) Fine tuning: the area of B(a) is pi and div(-grad U) = 2. So the Morse-Smale cell of B(a) at s_k has area <= pi e^{-2T_k}: s_k lies within e^{-cT_k} of a saddle connection. This should cost T_k for each k.
Balance: N T + R M^{3/2} with R = sqrt N, M = R^2/T. Minimum at T = N^{2/5}, M = N^{3/5}: cost N^{7/5}.

**Conjecture: -log P{N_z >= N} = N^{7/5+o(1)}.** (The naive guesses N^2 and N are both wrong.)

## Lower bound for the probability (construction)
Pin f in the disc of radius C sqrt N to a fixed function g with precision e^{-CT}, and near the deep trunk with precision e^{-C(M+T)}. g must have a zero whose basin is a thin tree with N saddles, each leaf at a bounded (or logarithmic) number of junctions from the root (H-tree). A path through many saddles is not possible: passing a saddle at distance eps turns eps into eps^{beta/alpha}, alpha = beta+2.

## Upper bound for the probability
(Z), (D), (S) are rigorous. (F) for N saddles at unit density is the crux.

## Added 03:55 PT. How to prove (F) for N saddles at unit density
(WRONG, see the correction below.) Joint coincidences need no determinant. **Loomis–Whitney:** if G is a measurable subset of a product of m spaces with sigma-finite measures, then |G| <= prod_i sup |G ∩ (fibre in direction i)|. (From |G|^{m-1} <= prod |pi_i G| and |G| <= |pi_i G| * sup fibre.)
Write f = sum_w v_w + g, w in a lattice of large spacing, v_w in the block E_w = span of the first J+1 coherent monomials at w; the coordinates have a bounded joint density C^m. So P(all m leaves have travel time >= T) <= C^m prod_w sup_g |{v_w : the leaf near w has travel time >= T}|.
It remains to prove the **one-cell lemma**: with everything else fixed, the set of v in one block for which a saddle in the cell of w has a descending separatrix with travel time >= T has measure <= e^{-cT} (on the event that local norms are at most e^{cT}).
Tool: exact variation formula. For X = -grad U, div X = 2, the normal displacement y along a curve satisfies (v y)' = 2 v y + v (dX.n), v = |grad U|. So the derivative of the splitting between a descending separatrix of s and an ascending curve that it follows is
 L(psi) = 2 Im ∫ e^{-2t} [ (psi/f)(gamma(t)) - (psi/f)(s) ] dt.
Consequence: P{N_z >= N} <= exp(-c N^{7/5}) if the one-cell lemma holds.

**Correction (same night).** Loomis-Whitney gives the opposite inequality (|G| >= product of the average fibre lengths); two coincidences that depend on the same difference t_1-t_2 are a counterexample. So (F) needs a triangular structure: an order of the leaves such that later blocks do not move the earlier strands. In the shallow case (U >= -K log N near most leaves) influences are local at distance sqrt(log N) and die out like e^{-2t} downstream, so a subset of N/polylog leaves is independent and (F) holds up to logarithms. For local depth Y per leaf the range is sqrt(Y), and one gets only cost >= N max(Y, T/Y^{3/2}). This still gives a power larger than 1.

## Construction for the lower bound (plan)
H-tree of straight crests ("bars"). A bar along the real axis is F(z) = ∫ e^{h(s)} e^{zs-s^2/2} ds, so U = h(x) - y^2 near the axis; h has its minimum at the centre of the bar (saddle s_j, curvature beta along the bar) and slope v_l away from it. At each end of a bar sits the centre of a perpendicular child bar; the valley direction of the child's saddle is the axis of the parent bar. So the descending separatrix of the child runs onto the parent bar and follows it to the parent's saddle. On the other side of each saddle a negative coherent state puts a zero b_j.
Level l: slope v_l = max(1, l/T'), T' = N^{2/5}; depth of the bars of length l: max(l, l^2/T'); corridor around them of width sqrt(depth).
Arrival offsets delta_k = exp(-C T_k) > 0 are arranged by the Poincare-Miranda theorem (one parameter per bar), then f is pinned near this function with precision e^{-CT}.
Loss per generation: factor alpha/beta = 1+2/beta in log(1/delta); with log_2 N generations this is N^{log_2(1+2/beta)}, harmless for large beta.
Target: P{N_z >= N} >= exp(-N^{7/5+eps}) for every eps > 0.

## Added after 03:40 PT. Two decisions
**(1) Construction is elementary.** For a bar F(z) = ∫ e^{h(s)} e^{zs-s^2/2} ds with real h: on the axis U_x = E_x[h'(s)] and U_yy = -1 - Var_x(s) <= -1 (P_x has density ~ e^{h(s)-(s-x)^2/2}). So the axis is always a crest. At a junction the function is C + P - B: C = bar of the child seen from the side (Gaussian in x), P = start of the parent bar, B = coherent state; all real on the axis, so the axis is invariant and U is monotone there. Errors of the other pieces are N^{-K}. Offsets by Poincare-Miranda. Stability by Gronwall. Probability by Cameron-Martin and the Gaussian correlation inequality.
Result: P{N_z >= N} >= exp(-N^{7/5+eps}).

**(2) Upper bound: coincidences are LOCAL.** The coincidence for s_k is not "the separatrix of s_k has long travel time" but "the separatrix of s_k comes within e^{-cT} of the saddle s_{j(k)} where it joins the tree". This happens at distance l_k (length of the tree edge), and the sum of the l_k is at most C times the number of visited cells, which is at most C * cost. So for half of the leaves l_k <= C * cost/N, the event depends on f in a disc of radius C l_k only, and events of a sparse subset are almost independent. One-point estimate: P(near connection of precision e in a disc of radius l) <= poly * e^c.
With S = cost = N Y: Y >= T/Y^2 (discs) gives a power 1 + 2/11 or better; with tubes instead of discs 5/4 seems possible. In any case the exponent is strictly larger than 1.
