Curated by Paata Ivanisvili

# N066, upper bound: exact obstruction to γ > 0 in Theorem 3 of `constructor_A.md`

Written 22 December 2026, 08:12 PT. This note claims no theorem. It says what is missing between Claims 1–3 of `constructor_A.md` and an unconditional exponent p > 1. The attempts are in `SKETCH.md`, Part D.

**Goal.** For the event 𝒯(m,T) (one basin has m boundary saddles that are T-thin): P(𝒯(m,T)) ≤ exp(−c m T^γ) with some γ > 0. By Theorem 3, any γ > 0 gives p > 1 and γ = 1 gives 7/5. Known: γ = 0 (cost at least cm), from independence of separated discs or from chains of slow cells.

**Why γ = 0 is the limit of the known tools.** By Theorem 4 of `constructor_A.md`, a T-thin saddle s is a near-connection: the ascending separatrix of a lower saddle s' passes s at offset ≤ Ce^{−2T}. Whether this happens is decided by f along the whole edge from s to s'. Its only cost is the precision.
1. *Local methods see nothing.* Kac–Rice and Gaussian determinants for F = f'−z̄f at separated points bound the m-point densities of saddles by C^m. No local quantity at s (|F|, the Hessian, nearby critical points) detects thinness.
2. *Independence* up to precision e^{−T} needs distances ≳ √T. It gives one factor e^{−cT} per disc of radius √T, hence total cost O(m).
3. *Moments.* For fixed points, |{τ > T}| ≤ πe^{−2T}·(number of basins) gives the joint bound (Ce^{−2T})^m on average over positions. A slow saddle owns no area in {τ > T−C}, so this does not transfer to saddles.

**What is missing.**
(O1) *One saddle, with a rate.* P(some saddle in D(0,1) is nearly connected to another saddle with precision ε along a path of length ≤ L) ≤ C(L)ε^c for some c > 0. At present only "→ 0 as ε → 0" is available, softly, from the almost sure absence of saddle connections (`paper/gef-basins`, Theorem A1).
(O2) *Many saddles in one disc of radius C√T.* For m near-connections that form edges of the tree of Theorem 4 inside such a disc, probability ≤ exp(−c m T^γ), γ > 0, for m up to order T. Independent discs would then give the hypothesis of Theorem 3.

**The natural route to (O2), and where it stops.** Perturb f by local coefficients η_i at the saddles. The matrix ∂D_j/∂η_i (D_j = flux offset of near-connection j) is given by Melnikov integrals. Along the tree it is triangular for ancestors, and the other couplings are negligible once the saddles are separated by more than the local depth Y. With that separation, the following three facts would give p = 13/11. Without separation (discs of radius √T), they would give 7/5.
 (i) A quantitative lower bound for the diagonal, sup over local h of |Im∫e^{−2t}d(h/f)(γ(t))| ≥ e^{−o(T)}. This functional can be tiny for all local h at once: it happens when the path winds around the saddle and its time measure is close to harmonic measure. Such saddles make the precision cheaper, so an adversary prefers them.
 (ii) A volume bound for {η : |D_j(η)| ≤ e^{−2T} for all j} over the full Gaussian range of η. The combinatorial structure (which saddles, which parents) changes there, and the map η ↦ D has unbounded multiplicity a priori.
 (iii) Local depth ≤ Y along most edges. This looks provable by the argument of Theorem 1.
Items (i) and (ii) are quantitative transversality statements for the random flow. Neither is available, even for one saddle.
