Curated by Paata Ivanisvili

# N162, second step: what separates exp(C log^C n) from polynomial growth on the square — note

Constructor A2. Started 11:46 PT, Tuesday 22 December 2026 (after the checks of Theorem A, see `AUDIT.md`). Ideas: `SKETCH_A2.md`. Notation of `constructor_A.md` and `blind_reconstruction_A.md`: h_m = log‖w_m‖ + m g − log|w_m|, H its maximum at distance ≥ n^{−C} from the nodes, m ≤ n, M_m = log(‖w_m‖/c^m).

**STATUS: OBSTRUCTION.** No new bound for Λ_n. One small statement is proved (Section 1). The rest is an exact account of where the proof of Theorem A loses powers of log n, and of the obstacle for the square; heuristic steps are marked as such. No lower bound for Λ_n was found, and no candidate for one.

---

## 1. Proved: at a vertex the Key Lemma reduces to the line, for every angle

**Remark V.** Let R_1, R_2 be two segments with common end point x_0 = 0 (any angle between them). If x_1, …, x_q ∈ R_1 ∪ R_2, |x_j| ≤ D for 1 ≤ j ≤ q and |x_j| ≥ Δ for 1 ≤ j < q, then I_τ(0,x_1,…,x_q) satisfies the bound of the Key Lemma of [AN] with the same D and Δ.

*Proof.* Let t_j = |x_j| if x_j ∈ R_1 and t_j = −|x_j| if x_j ∈ R_2 (x_j ≠ 0; for t_0 = 0 there is no choice). Then |x_i − x_j| ≤ |t_i − t_j| for all i, j: with equality if x_i and x_j are on the same segment, and by the triangle inequality |x_i − x_j| ≤ |x_i| + |x_j| = |t_i − t_j| otherwise. In I_τ the numerators are products of distances |x_{n_{l+1}} − x_j| and the denominators are |x_j − x_0| = |t_j − t_0|. So I_τ(0,x_1,…,x_q) ≤ I_τ(0,t_1,…,t_q), and the Key Lemma for real points applies. ∎

So the difficulty of the square is not the corner as a base point. It is a base point x_0 in the interior of a side, at distance d_0 from the nearest vertex. For scales below d_0 the curve is a line near x_0. But nodes on the other sides, seen from x_0 under an angle ψ ∈ (π/4, 3π/4) with the side, cost up to ab|cos 2ψ|/(2|y−x_0|²) if the two references are at distances a, b (`leja-complex-3`, Section 7.1). For scales above d_0, x_0 is close to the vertex, but not equal to it, and replacing x_0 by the vertex changes the comparison by Σ_y log(|y−c|/|y−x_0|), which is of the size of the deficit itself.

---

## 2. Where the proof of Theorem A loses powers of log n

1. *Positive costs, summed with Cauchy–Schwarz.* The proof bounds the costs by the Green functions G_j(x_j) ≥ 0, and uses only Σ_jG_j(x_j)² ≤ C log²n (Robin constant). On the line the argument of [AN] gives O(1) per change of reference because the costs of all other nodes are ≤ 0, whatever their number.
2. *The local law enters linearly.* Counts of nodes are known only up to an error of order H. So any argument in which the number of near nodes is multiplied by a cost of order 1 gives a bound of the form H ≤ C·H·(number of scales), and only the square root coming from Cauchy–Schwarz makes the bootstrap close. A bound H = O(log n) cannot come from counting with an error O(H).
3. *Small near-maximum discs.* References may be moved only to points where |w_j| is within a constant factor of ‖w_j‖. The Leja property gives such points only in a disc around x_j whose radius is the spacing of the nodes at time j (localized separation, Pouchol, arXiv:2607.01836; Andrievskii, arXiv:1612.00519). In the descent the discs of the most recent nodes, of radius ≈ s_m (spacing at time m), have to screen blocks with the much coarser spacing s_{2^k}. Heuristically each such block costs about log(s_{2^k}/s_m) ≈ log(m/2^k), and the sum over the blocks is ≈ log²m. So, even with an ideal local law, the harmonic-measure method of Theorem A seems to stop at exp(C log²n). [heuristic]

---

## 3. The obstacle for the square

**Interior points of sides, scales ≤ εd_0: two references suffice.** [checked on paper, not written out in full] Let the references be nodes on the side of x_0, on both sides of x_0, at distances a, b ≤ εd_0, with the weights of [AN]. Nodes on the side have cost ≤ 0 outside the switching interval. All other nodes are at distance ≥ d_0 and cost at most C ab/|y−x_0|². By the window law (error L ≤ 3H), a window without a node in the switching interval has at most C(L+1)/μ(D(x_0,max(a,b))) nodes; so its far nodes cost at most C(L+1)·min(a,b)/d_0. The sum over all windows is at most CεL + C. This gives a modulus of continuity for the potential U_m = log|w_m| along a side, in the metric |dx|/d(x), d(x) the distance to the nearest vertex:
 U_m(x_*) ≤ U_m(x) + ω(s)H + C log n + C log(1/dist(x, nodes)) if x, x_* are on one side and |x − x_*| ≤ s d(x), with ω(s) → 0 as s → 0.
It is the analogue of Lemma 7 in `leja-smooth-curves` (there with s·λ in place of ω(s)H and with the Euclidean distance).

**The coarse phase and the corners.** Every use of the comparison starts with one reference point ζ at which |w_m| is maximal. If ζ is at distance R from x_0, the first windows, until nodes appear near x_0 on both sides at distance ≪ R, cost O(H) with a constant that is not small; this is not a loss of the method, since a single reference has first-order costs R/|y−x_0| without a sign. In `leja-smooth-curves` this is harmless: the comparison is needed only for points at small distance s, where the far reference has weight ≈ s, and the energy recursion does the rest. That argument needs the Lipschitz bound at Euclidean scale. On the square one has it only in the metric |dx|/d(x), and then the energy method fails for one reason:
- **Deep plateaus near a corner.** At a time when M_m is small, nothing in the argument excludes that U_m ≈ −H on a whole neighbourhood D(c,ρ) of a vertex c, while U_m ≈ 0 elsewhere: the transition takes a bounded length in the metric |dx|/d(x), and the set has μ-measure ≈ ρ^{2/3}, so it is not seen by the mean value ∫U_m dμ = 0. Its energy is ≈ H², which is as large as the energy that the recursion must exclude. In a smooth curve such a plateau of depth S needs length ≥ cS/λ, hence μ-measure ≥ cS/λ, and the energy method excludes it.

**Which statement is missing.** For the square (and for every convex polygon, by the same reasoning) it would be enough to exclude these plateaus:
> **(P)** There is K such that for all n and all m ≤ n with M_m ≤ H/K: the mean of U_m over D(c,ρ)∩Γ is at least −H/K for every vertex c and every ρ ≥ n^{−C}.

[heuristic: with (P) one can hope to run the energy argument of `leja-smooth-curves` in the metric |dx|/d(x)] By the corner kernel (α−1) log max(|x−c|,|y−c|) (exterior angle απ), U_m ≈ −H near c means that the nodes have an excess ≈ H/(α−1) near c, averaged over the scales between ρ and 1. For a convex corner α > 1, and an excess lowers the potential near c, so later nodes avoid c: the excess corrects itself. This restoring effect is not used by the energy recursion, which sees only the total energy. A proof of (P) would have to follow the evolution of the excess at the corner over time. For a re-entrant corner (α < 1) the effect has the opposite sign, so (P) is less plausible there.

**Deterministic Key Lemmas.** A Key Lemma for all configurations on the boundary of a square (only distances to the base point prescribed, as in [AN]) cannot be proved with two references near x_0, because the far nodes in the cone ψ ∈ (π/4, 3π/4) have positive costs and their number is not bounded. One can add references with small weights ≈ ab/d_0² elsewhere on the polygon so that all far costs become ≤ 0: this is a linear programme, and for base points at distance ≥ c from the vertices it is solvable. But these extra references must be nodes that are processed before (later in the sequence), and in an arbitrary configuration they need not exist. For Leja sequences, Theorem A.1 makes every point of K a reference point at the cost ≤ H, so a weight θ costs θH; near a vertex the required weight grows like 1/μ(D(x_0,d_0)) and exceeds 1. [heuristic calculation]

---

## 4. Opposite direction

No set was found for which a superpolynomial lower bound for Λ_n is plausible. The numerics for the square (`code_A/leja_square.py`, n ≤ 1000) show no growth of max_k log(‖w_n‖/|w_n′(x_k)|), which suggests polynomial growth. The plateau of Section 3 is an obstacle for the proof, not a construction. For re-entrant corners (α < 1), where the restoring effect at the corner has the wrong sign, a numerical test with an L-shaped polygon would be the natural first check for a possible failure.

---

## 5. What to do next

1. Write out the comparison along sides (Section 3, first paragraph) as a lemma; it is needed in every version of the argument.
2. Attack (P) for convex corners by following the excess D_m(s) of nodes within distance s of c: when D_m(s) is large and positive, U_m is low near c, and no node falls near c until the excess is gone.
3. Test an L-shaped polygon numerically (re-entrant corner) before trying to prove polynomial growth for all polygons.
