Curated by Paata Ivanisvili

# N066, order of decay of P{N_z > N}: obstruction note (constructor A, 22 December 2026, 10:08 PT)

**No theorem.** The power of N in -log P{N_z >= N} stays between 1 and 7/5. Conjecture: -log P{N_z >= N} = N^{7/5+o(1)}.
Ideas and heuristics in detail: `SKETCH.md`. Earlier note for the upper bound: `targets/neighbour-tail-upper/NOTE.md`.

**1. Can the lower bound exp(-C N^{7/5}) be beaten? (opposite direction)** Three costs are proved: depth (R M^{3/2} for a
curve of diameter R at height below -M), speed (travel time >= c |s_k - a|^2/M), and that the N saddles are spread out.
They force Sum_k T_k >= c N^2/M in every geometry (star, tree, trunks with feeders). A long thin basin has at most two
    10|neighbours along each arm, because an ascending separatrix separates it from one basin only; more neighbours need saddles on
the arm. So a cheaper construction would need far saddles whose separatrix hits the strand of the basin (width e^{-2T_k})
at a price o(T_k). Symmetry does not help (forcing it to precision e^{-T} on area A costs about A T), and degenerate
saddles seem not to pay (killing J moments of the path at precision k costs about J log(1/k), saves log(1/k)).
So 7/5 is the natural answer, and exponent 1 (a long basin) is not possible by any mechanism found.

**2. Why the upper bound stays at exp(-cN).** Diameter or crowding gives only exp(-c sqrt(N) (log N)^{3/2}); small
gradient cell by cell fails (constant slope is optimal by Cauchy-Schwarz); Gaussian large deviations (Borell) cannot give
more than exp(-C N^{1.03}), because the known construction puts the event within Cameron-Martin distance O(N^{0.52}) of
typical functions (its cost is of small-ball type); the zeros of the GEF are rigid (Ghosh-Peres), so one zero cannot be
    20|resampled; independence of distant places costs O(1) per unit area at every precision.

**3. The missing ingredient.** For a fixed point z the flow has the exact law P{tau_z > t} = e^{-2t} (Liouville and
stationarity). This is what makes ell_z (N064) and the sampled count X_z solvable. *No such law is known for the separatrices
of saddles.* Smallest missing lemma: for one saddle, P(its separatrix lands in a basin of area <= e^{-2T} near it) <= e^{-cT}
("saddles sample the basins like points"), and a joint version for N saddles. *(Note of 30 December 2026, 08:55 PT: for one saddle this is proved with the bound C exp(-T/3) for separatrices that are after the time T above the level -T^c and have a rest of diameter at least 1/2, and with C exp(-T^c) for all separatrices with a macroscopic rest; `targets/neighbour-tail-order-2`. The joint version is open.)* A change of variables in local blocks would
give the joint version if the flux offset of each near-connection had a derivative bounded below in its own block:
couplings need to be small only compared with this diagonal, not with the windows e^{-2T}, so (heuristically) blocks at
logarithmic distance suffice, while independence needs distance sqrt(T). Open: a uniform lower bound for that
derivative (degenerate, winding separatrices) and bounded multiplicity on the blocks.

    30|**4. A cleaner test case: one saddle.** The distance D_z from a_z to its farthest neighbouring zero needs the lemma for ONE
saddle only. Heuristics: P{D_z >= R} = exp(-R^{8/5+o(1)}), as for |z - a_z|. Known results give only
exp(-C R^{14/5}) <= P{D_z >= R} <= C exp(-c R (log R)^{3/2}) (tree of `neighbour-tail-lower`; diameter tail of [NSV]).
*(Note of 30 December 2026, 08:55 PT: now exp(-C R^{8/5}) <= P{D_z >= R} <= C exp(-R^{1+c}) for all R >= 1, with a very small c > 0; `targets/neighbour-tail-order-2/AUDIT.md`. The exponent 8/5 of the upper bound is still open.)*
(N_z is to X_z what D_z is to |z - a_z|; for the sampled quantities the exponents 7/5 and 8/5 are proved.) Most promising
route: fix the saddle by the Kac-Rice formula, use a Gaussian coordinate that keeps it critical (psi'(z) = conj(z) psi(z))
and rotates its separatrix, and average over windows; this reduces the event to the expected area of slow points near a
saddle, which is small by stationarity. Open there: degeneracy of the local Melnikov integral (the rate of the
rotation relative to the strands), and stability of the strands near z inside a window.

**Evidence.** For 7/5: the cost model holds in every geometry tried, and the sampled analogue X_z has exactly 7/5.
    40|Against: none found. Simulations cannot decide it (at most 6 neighbours are observed).
