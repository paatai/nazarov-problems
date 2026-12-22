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
Joint coincidences need no determinant. **Loomis–Whitney:** if G is a measurable subset of a product of m spaces with sigma-finite measures, then |G| <= prod_i sup |G ∩ (fibre in direction i)|. (From |G|^{m-1} <= prod |pi_i G| and |G| <= |pi_i G| * sup fibre.)
Write f = sum_w v_w + g, w in a lattice of large spacing, v_w in the block E_w = span of the first J+1 coherent monomials at w; the coordinates have a bounded joint density C^m. So P(all m leaves have travel time >= T) <= C^m prod_w sup_g |{v_w : the leaf near w has travel time >= T}|.
It remains to prove the **one-cell lemma**: with everything else fixed, the set of v in one block for which a saddle in the cell of w has a descending separatrix with travel time >= T has measure <= e^{-cT} (on the event that local norms are at most e^{cT}).
Tool: exact variation formula. For X = -grad U, div X = 2, the normal displacement y along a curve satisfies (v y)' = 2 v y + v (dX.n), v = |grad U|. So the derivative of the splitting between a descending separatrix of s and an ascending curve that it follows is
 L(psi) = 2 Im ∫ e^{-2t} [ (psi/f)(gamma(t)) - (psi/f)(s) ] dt.
Consequence: P{N_z >= N} <= exp(-c N^{7/5}) if the one-cell lemma holds.
