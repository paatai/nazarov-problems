Curated by Paata Ivanisvili

# N066, order of decay of P{N_z > N}: obstruction note (constructor A, 22 December 2026, 10:40 PT)

**No theorem.** The power of N in -log P{N_z >= N} stays between 1 and 7/5. Conjecture: -log P{N_z >= N} = N^{7/5+o(1)}.
Details, failed ideas and heuristics: `SKETCH.md`. Previous note: `targets/neighbour-tail-upper/NOTE.md`.

**1. Can the lower bound exp(-C N^{7/5}) be beaten? (opposite direction)** Three costs are proved: depth (R M^{3/2} for a
curve of diameter R at height below -M), speed (travel time >= |s_k - a|^2/(c M)), density of the N saddles. They force
Sum_k T_k >= c N^2/M in every geometry (star, tree, trunks with feeders). A long thin basin has at most two neighbours along
each arm, since an ascending separatrix separates it from one basin; more neighbours need saddles on the arm. So a cheaper
construction needs saddles whose separatrix hits the strand of width e^{-2T_k} at a price o(T_k). Not possible by
symmetry (precision e^{-T} on area A costs A T), nor, as it seems, by degenerate saddles (killing J moments of the path at
precision k costs about J log(1/k) and saves log(1/k)). So 7/5 is the natural answer.

**2. Why the upper bound stays at exp(-cN).** Diameter or crowding gives only exp(-c sqrt(N) (log N)^{3/2}); small
gradient cell by cell fails (constant slope is optimal by Cauchy-Schwarz); Gaussian large deviations (Borell) cannot give
more than exp(-C N^{1.03}), because the known construction puts the event within Cameron-Martin distance O(N^{0.52}) of
typical functions (its cost is of small-ball type); the zeros of the GEF are rigid (Ghosh-Peres), so one zero cannot be
resampled; independence of distant places costs O(1) per unit area at every precision.

**3. Smallest missing lemma.** *Saddles sample the fine structure of the basins like independent points*: for one saddle,
P(its separatrix lands in a basin that has area <= e^{-2T} near it) <= e^{-cT}, and a joint version for N saddles.
A change of variables in local blocks would give the joint version if the flux offset of each near-connection had a
derivative bounded below in its own block; couplings need to be small only compared with this diagonal, not with the
windows e^{-2T}, so (heuristically) blocks at logarithmic distance would suffice, while independence needs distance
sqrt(T). The obstruction is a uniform lower bound for that derivative (degenerate, winding separatrices), and bounded
multiplicity on the blocks.

**4. A cleaner test case.** The distance D_z from the zero of B_z to its farthest neighbouring zero needs the lemma for ONE
saddle only. Heuristics give P{D_z >= R} = exp(-R^{8/5+o(1)}), as for the distance to the sink; rigorous are only
exp(-C R^{14/5}) <= P{D_z >= R} <= C exp(-c R (log R)^{3/2}). (N_z : X_z = D_z : |z - a_z|; for the sampled quantities
X_z and |z - a_z| the exponents 7/5 and 8/5 are proved, because there the sampling is independent by construction.)
Most promising route to the one-saddle lemma: fix the saddle by the Kac-Rice formula, use a Gaussian coordinate that
keeps it critical (psi'(z) = conj(z) psi(z)) and rotates its separatrix, and average over windows, which reduces the
event to the expected area of slow points near a saddle. Open there: degeneracy of the local Melnikov integral, and
stability of the strands near z inside a window.

**Evidence.** For 7/5: the cost model holds in every geometry tried, and the sampled analogue X_z has exactly 7/5. Against:
none found. Simulations cannot decide it (at most 6 neighbours are observed).
