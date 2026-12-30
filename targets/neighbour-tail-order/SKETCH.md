Curated by Paata Ivanisvili

# SKETCH: N066, order of decay of P{N_z > N} (constructor A). Main (and only) problem: N066.

Started Tuesday 22 December 2026, 09:13 PT. First version 09:55 PT.

Known (sheet): exp(-C N^{7/5}) <= P{N_z >= N} <= C exp(-c N). Goal: the power of N in -log P (between 1 and 7/5), or
a matching pair for a natural part of the question. Earlier attempt for the upper bound: `targets/neighbour-tail-upper`
(Theorem 1 there: outside probability C exp(-NY), N neighbours force 3N/4 T-thin boundary saddles, T = c(N/Y)^{2/3}).

## A. Cost model (heuristic; each term has a rigorous counterpart in one direction)
Notation: a the zero of B_z, s_1..s_N its boundary saddles (each joined to a and to a different zero b_k), T_k travel time
from near s_k to a, M = depth reached by the paths.
- (D) Depth: a curve of diameter R at height U < -M costs R M^{3/2} [NSV Thm 4.3]. Rigorous.
- (S) Speed: length^2 <= time x drop, so T_k >= c |s_k - a|^2 / M. Rigorous.
- (Z) Density: N saddles with different zeros b_k are spread over area >= c N (else overcrowding, cost N^2). Rigorous.
- (F) Fine tuning: the points near s_k with travel time >= T_k have area <= pi exp(-2T_k) (rigorous); the separatrix of s_k
  must land in this set. Since div(-grad U) = 2, nearby descending curves separate along the path; so the landing point is
  spread by the local randomness at s_k, and P(s_k adjacent to a | rest) ~ exp(-2T_k). HEURISTIC, the crux.
Total cost: Sum_k 2T_k + sqrt(N) M^{3/2} >= c N^2/M + sqrt(N) M^{3/2}, minimal N^{7/5} at M = N^{3/5}. No geometry
(star, tree, trunks with feeders, channel) beats this: only (S) and (Z) are used for the first term.

## B. Opposite direction: could -log P be of order N^{1+o(1)} (or any power < 7/5)? Constructions tried
B1. *Long thin basin* (coordinator's idea 1). A strand of B(a) far from a is bounded by two ascending separatrices of lower
   saddles; along each of them the other side is ONE basin (fact (F1) of neighbour-tail-upper). So an arm of length L
   gives at most 2 neighbours along its length, at cost L (log L)^{3/2} (diameter tail). More neighbours along the arm
   need saddles on the arm, each fine-tuned (F). A channel with saddles at spacing 1: Sum_x x/g + depth: L^{11/5}, worse.
B2. *Hub with spread neighbours* = the tree of `neighbour-tail-lower`. Hub in a small disc: overcrowding N^2 log N.
B3. *Deep trunks with short feeders*: the travel time along the trunk is paid by every saddle that uses it; the balance
   is again N^{7/5} (the trunk needs a drop N/T along length sqrt N).
B4. *Symmetry* (reflection or k-fold rotation makes connections exact): forcing f to be symmetric up to precision e^{-T} on
   an area A costs A T (half of all Taylor coefficients), i.e. N T again.
B5. *Degenerate saddles*: if the time measure 2e^{-2r}dr of the separatrix winds around the saddle like harmonic measure,
   local perturbations do not move the offset, so precision would be cheap. But killing J moments of the path at precision k
   costs about J log(1/k) and saves at most log(1/k). So degeneracy does not pay (heuristic).
Conclusion: under (F) the exponent is 7/5, and I found no mechanism that violates (F).

## C. Upper bound for P (exponent p > 1): ideas and where they stop
C1. *Diameter or crowding* (coordinator's idea 2). N neighbours force diam >= c sqrt N or crowding; the diameter tail then
   gives only exp(-c sqrt N (log N)^{3/2}), weaker than the known exp(-cN). JLM-type overcrowding bounds do not help,
   because the excess is of the order of the area.
C2. *Small mean gradient in many cells* (log(1/eps) per cell). The paths are not slow cell by cell: by Cauchy-Schwarz the
   optimal path has constant slope g = N^{1/10}, and the drop can be concentrated in exclusive cells. No gain.
C3. *Perimeter of B_z* >= cN: the boundary is made of 2N ascending separatrices, most of them short; the chain theorem
   gives exp(-cN) and nothing more.
C4. *Gaussian large deviations (Borell-TIS)*: the event is at Cameron-Martin distance about sqrt(N) from typical functions
   (the construction has ||F||^2 = O(N^{1.03}); N offsets need corrections of size O(1) each). So Borell gives at most
   exp(-N^{1+o(1)}). The cost is of small-ball type, not of energy type.
C5. *Zeros as independent variables*: the zeros of the GEF are rigid (Ghosh-Peres: the outside determines number and sum of
   the zeros inside a disc), so one cannot resample a single zero; and moving a zero acts on far offsets like 1/dist^2
   (a Beurling-type kernel, bounded but not small on l^2), so no diagonal dominance.
C6. *Independence*: an event of precision e^{-T} depends on f in a disc of radius sqrt(2T); one gets cost O(1) per unit area
   for every precision. This barrier (gamma = 0 in neighbour-tail-upper) is structural.
C7. *Change of variables in local blocks* (beats C6). Let v_k be a local direction near s_k, t_k its coordinate, D_k the
   flux offset of the near-connection of s_k. The set {D_k in window_k for all k} has measure <= prod(window_k)/|det A|,
   A_kj = dD_k/dt_j, if A is diagonally dominant (or triangular up to small terms) on boxes of fixed size. Off-diagonal
   entries must be small compared with the DIAGONAL, not with the windows, so blocks at bounded (or sqrt(log N)) distance
   suffice, not at distance sqrt T. Along an edge the coupling is e^{-2 tau} (tau = time below s_k), so saddles near the
   fast early part of another edge must be avoided.
   Missing: (i) a uniform lower bound of the diagonal |dD_k/dt_k|; (ii) smoothness and bounded multiplicity on the boxes.
   Attempt for (i) by a local translation (project the translation generator -f'+zf onto the block at s_k): the translation
   moves s_k by t while the incoming curve is fixed where it enters the zone; but this effect and the error in the cut-off
   zone reach s_k with the same factor e^{-2 tau(entry)}, so the sign is not controlled. Not solved.

## D. Decision (09:55 PT)
No route to an unconditional theorem on the exponent. Next: try to turn C7 into a clean conditional theorem (one-saddle
hypothesis => p > 1); if this is not possible by 12:15 PT, write NOTE.md.

## E. 09:55-10:15 PT: the one-saddle problem, a model problem, and the final decision
E1. *Where the fine tuning sits.* For a child s_k with parent s' the condition "separatrix of s_k passes s' within
   e^{-t(s')}" and "separatrix of s_k lies in the strand of width e^{-2T_k} at s_k" are the same condition (flux of the
   angular interval). Its price is set at the CHILD: the local randomness at s_k spreads the landing point over the whole
   half-disc, because the descending flow along the edge separates neighbouring curves (area grows like e^{2t}, and the
   longitudinal stretching is at most polynomial). So the price is about 2T_k, as in the model of neighbour-tail-upper
   (gamma = 1 there is the natural conjecture; a single long curve does NOT give a thin saddle for free: the saddle at its
   end must hit the strand of the far zero).
E2. *Model problem with one saddle: the farthest neighbour.* D_z = max |b - a_z| over the zeros b of the neighbours of B_z.
   Cost of one far saddle: R^2/M (fine tuning) + R M^{3/2} (depth) -> exponent 8/5, the same balance as for the distance
   to the sink [NSV, Thm 1.5]. Known rigorously only: R (log R)^{3/2} <~ -log P{D_z >= R} <~ R^{14/5} (diameter tail
   above; the tree of neighbour-tail-lower below). Analogy: N_z is to X_z (sampled points, exact 7/5) what D_z is to
   |z - a_z| (one sampled point, exact 8/5). In both cases the only missing input is that saddles "sample" the fine
   structure of the basins as independent points do.
   *(Note of 30 December 2026, 08:55 PT: both bounds are improved in `targets/neighbour-tail-order-2`: R^{1+c} <~ -log P{D_z >= R} <~ R^{8/5}.)*
E3. *Route to the one-saddle lemma (not completed).* Kac-Rice for the zeros of F = f' - conj(z) f turns the saddle into
   a fixed point z (condition F(z) = 0). Perturbations psi with psi'(z) = conj(z) psi(z), e.g. psi = c (w-z)^2 k_z,
   keep z critical and rotate the separatrix about z. In the linear model U = (b y^2 - (b+2) x^2)/2 + eps Q, grad Q(0) = 0,
   the pinned separatrix and any free curve that follows it obey the same linearized equation, so their relative flux
   offset changes only through the pinning: the rate is a local Melnikov integral (for Q = Re(c (w-z)^2) it is
   -2 Im(c) * int e^{-2r} x(r) dr, nonzero unless the separatrix turns back within time O(1)). Averaging the Gaussian
   coordinate of psi over windows whose sweep exceeds the strand widths converts "the separatrix lies in a slow strand"
   into the expected slow area near the saddle, which is <= C e^{-(2-o(1))T} by stationarity. Gaps: (a) degeneracy of the
   local Melnikov integral, (b) stability of the strand structure inside a window when some parent lies near z,
   (c) Kac-Rice with a non-local mark. Each is a separate technical project; not feasible today.
   *(Note of 30 December 2026, 08:55 PT: carried out in another way in `targets/neighbour-tail-order-2`: a rotation of (f, g) for an independent copy g in place of Kac-Rice, and the second variation where the Melnikov integral is degenerate.)*
E4. *Why fixed points are easier* (comparison with N064, solved on 22 December: -log P{ell_z > R} is of order
   R^{3/2} (log R)^{1/4}). For a fixed point the "sampling price" is exact, P{tau_z > t} = e^{-2t} (Liouville and
   stationarity), and the rest is a packing estimate (Khavinson-Neumann). For saddles no such law is known; this is the
   whole difficulty.
E5. *Final decision (10:08 PT).* No theorem on the exponent of N_z, and the one-saddle lemma is out of reach for today.
   Written: NOTE.md (one page). No constructor_A.md, no MAIN_READY.
