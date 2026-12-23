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

---

## Addendum (05:38 PT, after the main result; nothing here is used in `constructor_A2.md`)

**The ideal reference measure.** Let E = K∖W, W a neighbourhood of the base point x_0 in K, and let ω be the harmonic measure at x_0 of Ω_E, the unbounded component of ℂ∖E (assume x_0 ∈ Ω_E, E regular). Then for y ∈ E
 ∫ log|X − y| dω(X) − log|x_0 − y| = −g_{Ω_E}(x_0, ∞) < 0,
because z ↦ log|z−y| − ∫log|X−y| dω_z(X) is harmonic in Ω_E, vanishes on E and is log|z| + O(1) at ∞, so it equals g_{Ω_E}(z,∞) (check for the circle: log|z−y| − log|1−y/z| = log|z|). So a reference distributed like ω gains on every point outside W. On a line, two references with the weights of [AN] do the same job (the far field of ω is matched to first order, and the second-order term has the good sign); on flat convex arcs this is Theorem A. For turning > π/4, two references near x_0 have a second-order far field of the wrong sign in the cone around the normal, and references on the far side are needed.

**Is there a Key Lemma for large turning (boundary of a square)?** Open. Evidence (`code_A2/explore_large_turning.py`, exact minimization over all switching sequences, τ = 1): simulated annealing over 20–40 mutually Δ-separated points finds max log I_1 ≈ 2.1–3.0 for Δ = 0.02 and 0.005 on a segment, the circle, an L-shape and the boundary of a square alike; sequences with a dense block of far points in the bad cone, interleaved with points near x_0, give very negative log I_1 (−50 to −820), also on a non-convex Z-shaped arc: the reference moves into the block and gains on it. So no failing configuration was found; the searches are small and prove nothing.
Why one extra far reference does not suffice (L-shape [0,1] ∪ [0,i], x_0 = s): with the balanced pair at −a, b on the line of x_0, each point iρ costs at most ab/(2(s²+ρ²)) (from log(1+u) ≤ u), i.e. up to ≈ πab/(4sΔ) in total for Δ-separated points. Adding weight ε at a node iσ, σ > s, makes the first moment iεσ, so the first-order term becomes −εσ Im ζ/|ζ|² ≤ 0 (the convexity mechanism again) and beats the second-order cost for ρ ≳ ab/(εσ); but the same reference costs ≈ ε log(σ/r) at every point of the line at distance r from x_0, i.e. ≈ ε(s/Δ) in total, so ε ≲ Δ/s is forced, and then the gain is too small. The measure ω above avoids this because it also carries mass ≈ w/r at every scale r along the line; a deterministic strategy would have to keep such a multi-scale distribution on the nodes that happen to be available.
Heuristic: to lose, the player must be kept near x_0 by nearby points while many far points in the bad cone arrive; but far points close to each other let a reference inside their cluster gain, and an adversary cannot place many far points without clusters. This suggests the question: does the Key Lemma for mutually separated points hold on every Jordan curve and arc whose exterior is a John domain? (It fails for points of the closed disc, where the base point can be surrounded.) A positive answer would settle N162 for outer boundaries with corners (and for snowflakes) without any information on the distribution of Leja points; the natural strategy keeps the reference distribution close to ω.

**Smallest missing statements for corners** (either one would be decisive):
 (LL) the corner local law |D_m(s)| ≤ C log m of `constructor_A2.md`, Section 7.1 (for the energy method), or
 (KL) the Key Lemma for mutually separated points on the boundary of a square (for the deterministic method).
