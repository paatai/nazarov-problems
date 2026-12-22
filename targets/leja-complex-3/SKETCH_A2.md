Curated by Paata Ivanisvili

# N162, second attack: outer boundaries with corners, general uniformly perfect sets — sketch

Constructor A2. Started 02:35 PT, Tuesday 22 December 2026; this file written 04:45 PT.
Files of this attack: `SKETCH_A2.md`, `blind_statements_A2.md`, `constructor_A2.md`, `MAIN_READY_A2.txt` (or `NOTE_A2.md`). The files without the suffix belong to the first attack on this target and are not changed.

**Main problem.** N162: polynomial growth of the Lebesgue constants of Leja sequences on uniformly perfect K ⊂ ℂ. Known before today: K ⊂ ℝ (Andrievskii–Nazarov, "AN"), subsets of circles, discs (all τ), sets whose outer boundary is a finite union of disjoint C^∞ curves and arcs (`targets/leja-smooth-curves`). Open: corners, cusps, general uniformly perfect sets.

## Ideas tested (first hour) and what happened

**I1. The smooth-curve proof at a corner.** In the parameter θ with uniform equilibrium measure, the kernel log|z(x)−z(y)| − log c is log|e^{ix}−e^{iy}| plus a remainder 𝗄. At a corner of exterior angle απ, 𝗄 ≈ (α−1) log max(|x−θ_c|,|y−θ_c|) + (bounded, homogeneous of degree 0), because the exterior map behaves like w ↦ w^α there. Hence the corner part of the potential of the first m nodes at θ-distance t from the corner is −(α−1)∫_t^π D(s) ds/s, D(s) = (number of nodes within θ-distance s of the corner) − (expected number). Lemmas 4, 6, 8, 9 and 11 of the smooth proof all need |D(s)| ≤ C log n at every scale s. The Leja property gives only one-sided control: at the corner itself, ∫_0^π D(s) ds/s ≥ −C·(excess). An excess of nodes near the corner at small scales, balanced by a deficit at larger scales, is not excluded by any inequality we have. **Exact missing lemma: |D(s)| ≤ C log n for all s, at every corner.** Coercivity itself is not a problem: for quasicircles the energy form is ≥ (1−κ) Σ_l |S_l|²/l with S_l = Σ_j ζ_j^l (Grunsky inequality), so the energy part of the smooth proof survives at corners.

**I2. A deterministic Key Lemma for complex points.** AN's Key Lemma compares a product of distances from switched reference points with the product of distances from the base point x_k, and uses only separation. It fails for general complex points, because for two references Y^± with weights α, β the far-field expansion of α log|z−Y^−| + β log|z−Y^+| − log|z−x_k| has the first-order term −Re[(αY^−+βY^+−x_k)/(z−x_k)], which has both signs. Two observations rescue special geometries:
 (a) if the references are balanced in the direction of a supporting line at x_k (αa = βb for their distances a, b along this line), then αY^−+βY^+−x_k is orthogonal to the supporting line;
 (b) if all points lie on a convex arc, they are all on one side of the supporting line at x_k. Then the first-order term is ≤ 0 for every node.
The second-order term is ≈ −ab cos(2ψ)/(2|z−x_k|²), ψ = angle between z−x_k and the supporting line; it is ≤ 0 as long as the arc turns by less than π/4. So AN's inequality should hold on flat convex arcs, with arbitrary corners, and hence for every compact K on such an arc. A numerical test of the two-reference inequality (random points in convex position, chord slopes in [−T,T]) found no violation for T ≤ 0.7 and a small one for T = 1 (45°). **This is the main line.**

**I3. Transfer by maps.** (a) Folding: a set contained in two rays from x_k is unfolded onto a line by a map that keeps distances to x_k and does not decrease other distances, so AN's lemma applies; this only helps when x_k is the vertex. (b) Möbius maps with pole at the antipode of x_k settle circles; for a point on a flat side of a polygon no Möbius map has distortion ≤ 1. (c) Polynomial preimages: on K = P^{−1}(E) the pairing (x,−x) of nodes is not forced by the greedy rule. None of these gives corners in general.

**I4. Counterexample attempts (opposite direction).** By the deficit identity, a bad node x_k needs ∫_0^R D_{n,k}(r) dr/r ≫ log n: an excess of nodes around x_k at many scales. Mechanisms tried:
 - two far, symmetric pieces with equal potential: the greedy choice alternates, and the counts in the two pieces differ by O(excess);
 - inward cusps (horns): the depth of the possible excess is ~1/log n in capacity, and the extra cost is ~log log n;
 - outward cusps (spikes): the kernel has two regimes, and no accumulation was found;
 - an adversary with τ < 1 building a plateau of equal potential: needs excess ≫ log m at some stage, and total balance forbids it (the block inequalities of `NOTE.md`, Section 2, are compatible with it, but no mechanism produces it).
Every mechanism ends in excess at O(log n) scales with O(1) excess per scale, i.e. polynomial growth. No candidate for superpolynomial growth.

## Decision
Main line: I2, a Key Lemma for flat convex arcs, with a complete proof for every compact subset (corners, Cantor subsets, all τ ∈ (0,1], explicit exponent). After that, if time permits: record the exact obstruction for closed convex curves (square boundary) and for corners in general.
