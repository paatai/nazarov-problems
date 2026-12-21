Curated by Paata Ivanisvili

# Twelfth pass: candidate sub-questions (planner; started 09:53 PT, finished 10:18 PT, Monday 21 December 2026)

## Scope

- Planner for the twelfth pass of the hunt. This file proposes two ranked sub-questions, each with a grade-A core, a
  proposed target folder, the sheet item it would become, and notes for a level-1 blind reconstruction. It also records the
  attempt outside the random-nodal block, a rejected list and reserves.
- Constraints respected: exactly one file written (this one); no git command; third-party downloads only under
  `/tmp/twelfth/`; no candidate on N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213; no constant chasing.
- In-flight targets (scope taken from `STATE.md`, folders not opened): `fiid-o2` (N196, tricosm/hexacosm generating sets),
  `algebraic-upper-tail` (N095 upper tail for real algebraic ensembles), `algebraic-variance-limit` (N094 limit on real
  projective manifolds), `longrange-variance-order` (N225, order R^{2d−α} in d ≥ 3). `longrange-lower-tail` (N095 item (20))
  and `potential-clusters` (N092, N095 item (21)) were recorded at 09:57 and 10:01 PT, during this pass.
- Overlap check. Rank 1 concerns spectral mass at high frequency (|λ| ≥ 1) for stationary fields. Item (20) and
  `longrange-lower-tail` concern spectral singularities at λ = 0 (long-range kernels), and item (18)(a) concerns mass near
  λ = 0. Rank 2 is an upper bound for the variance of band-limited ensembles on arbitrary closed manifolds. The in-flight
  `algebraic-variance-limit` concerns the limit of the variance for real algebraic ensembles, and `longrange-variance-order`
  concerns Euclidean long-range fields. Neither candidate overlaps an in-flight target.

## Pool (what was evaluated and why)

Results verified since 09:31 PT (evaluated first):

- **N095 items (16)–(18)** (`targets/ns09-lower-tail/`):
  - (16): NS09 lower-deviation step on ℝ^m under the Cameron–Martin restriction estimate (CM).
  - (17): Kostlan's ensemble at every level and on every open set.
  - (18)(a): if ρ(B_r(0))/(r^m log(1/r)) → ∞, then P{N_S(R;F) = 0} ≥ ¼ exp(−C log R/ρ(B_{c/R}(0))).
  - (18)(b): for m ≥ 2 and C² paths, a volume-speed lower tail forces a locally bounded density.
  - Open on the sheet: "the lower tail at speed R^m ... for locally bounded spectral densities that are unbounded at
    infinity (between (16) and (18))". **Rank 1 answers this in the negative direction, with a quantitative criterion.**
- **N095 item (19)** (`targets/bandlimited-lower-tail/`): lower tail at speed D_T for band-limited ensembles on closed
  manifolds (0 ≤ α < 1, and windows). Open: the upper tail, optimality of D_T, bounded windows. Optimality of D_T needs a
  sign-definite Cameron–Martin direction that the ensembles lack ("every function in these ensembles changes sign"), and
  the upper tail needs a complexification argument that the band-limited ensembles do not provide. Both rejected (see
  Rejected, items 1 and 2).
- **N094 item (7)** (`targets/bandlimited-variance/`): Var N(f_T) ≥ cT^m on every closed manifold. The sheet says "No upper
  bound of order T^m is known for these ensembles". Item (3) (trigonometric ensembles) gives an upper bound in terms of the
  L¹ norm of the kernel, and Propositions 4.3–4.5 of `targets/bandlimited-variance/constructor_A.md` give two-point
  non-degeneracy uniformly on every closed manifold. **Rank 2 combines the two into the first power-saving upper bound,
  T^{3m/2} instead of the trivial T^{2m}.**
- **N092** (window reading from N095 (19)); and the potential-clusters single-cluster result recorded as N095 (21) during
  this pass. What remains on N092 (single clusters for non-constant V: upper tail; reading (ii)) needs nodal-length and
  Faber–Krahn bounds that fail or are unknown for cluster functions. No short target found.

Attempt outside the random-nodal block (the "Our progress" and "Still open" parts of the sheets were read):

- **N145** (Bang degree under analytic diffeomorphisms). The remaining case is quasianalytic A with
  sup_k(M_k/k!)^{1/k} = ∞ but liminf A(j)/j < ∞.
  - I worked this case out in some detail; Reserve R3 records the analysis.
  - In short, on long plateaus of A (A constant on [j_i, j_{i+1}) with j_{i+1} ≫ A(j_i)²) every admissible class must have
    A′(j) of analytic size j/r there. This forces a linear relation on those windows.
  - Lemma 4.1(d) extends to all A with sup A(j)/j = ∞: threshold changes are unbounded along windows that start just
    before a jump.
  - The test functions of Lemma 4.12 leave the class C_A at the orders after a jump where A(j)/j returns to bounded values.
    So it is unclear whether a linear bound fails or holds there.
  - The answer is unknown, so this is grade C: not proposed.
- **N180** (Lipschitz version, open moduli). The weakest modulus of DG forcing Lipschitz solutions is open. A Dini
  sufficient condition looks reachable by a Campanato iteration with the L^∞ → BMO bound for the frozen operator-valued
  multiplier (Reserve R1, grade B, no grade-A fallback found). The gap c/p versus C/√p in (vi) was not scoped.
- **N144** (Bang-degree calculus). The open point is Theorem B of NSV in its stated normalization (exponent
  1/(C_γ(𝔫_f+1)) with the non-integer start log‖f‖^{−1}). This is a normalization-dependent Remez step of low value.
  Rejected.
- **N047** (Riesz maximum principle). The case of round m-spheres with 1 ≤ s < m−1 reduces, by the sheet's own remark, to
  C*(m,s) < ∞, i.e. to the open problem itself. Rejected.
- **N162, N191, N125, N100, N051/N052, N141, N067.** The open cores are research-level:
  - N162: Key Lemma on two circles and analytic curves.
  - N191: an explicit pair with irrational log-ratio (a single-orbit shrinking-target bound).
  - N125: uniform excess in discs of radius 1 (the Khovanskii–Yakovenko question).
  - N100: non-flat Lipschitz boundary sets of positive measure.
  - N051/N052: supports not bounding a UR domain, and codimension ≥ 2.
  - N141: FD-Q3 or N142.
  - N067: Palm-measure tail bounds; nothing proved on tails, and the conjectured e^{−Cm²} needs a hole construction for the
    Gaussian entire function.
  - None admits a short new partial result in 3.5 hours. Rejected.
- **N196** is in flight (`fiid-o2`). **N225** is in flight (`longrange-variance-order`).
- Red nodal-block sheets read: **N091** (M_α(n): only O(n^{1+α}); no critical-level tools) and **N093** (tails of vol(G_0):
  FKG goes the wrong way for the needed direction; not scoped). Rejected.

Conclusion of the pool: the two grade-A cores both sit in the nodal block; the best outside-block item is N180 (Dini),
kept as Reserve R1.

## Sources read

- `targets/ROLES.md` (full); `targets/ELEVENTH_PASS_CANDIDATES.md` (full: format, rejected list, reserve N180 Dini).
- `STATE.md` lines 1–470 and the in-flight lines 330–420; `PROGRESS.md` from line 1820 (entries from 09:31 PT on).
- `problems.yaml` (ids and statuses; status tally).
- Sheets:
  - `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`: items (16)–(21) and the "Still open"
    paragraph, lines 760–790 of the 877-line version.
  - `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`: items (1)–(7), the proof sketch of (3),
    and "What remains".
  - `problems/N092-.../problem.tex`, `problems/N091-.../problem.tex`, `problems/N093-.../problem.tex`.
  - N144 and N145 (from line 28 to the end).
  - N180 (from line 33 to the end).
  - The "Our progress" and "Still open" parts of N196, N162, N067, N047, N191, N100, N051, N052, N125, N141.
- Targets:
  - `targets/ns09-lower-tail/AUDIT.md` and `constructor_A.md` §8 (Theorem 4, Lemma 8.3) and §10 (open points).
  - `targets/bandlimited-lower-tail/AUDIT.md` and `constructor_A.md` §15.
  - `targets/bandlimited-variance/AUDIT.md` and `constructor_A.md` §§1–4 (Theorem C, Lemmas 2.2–2.5, Lemma 3.1,
    Propositions 4.1–4.5) and §§7–10 (Remarks 7.2, 7.3, 7.5; literature list).
  - `targets/bang-degree/constructor_A.md` §4 (Lemmas 4.1, 4.2, 4.5, 4.7, 4.12, Theorems 4.3, 4.8, 4.13) and
    `targets/bang-degree/audit_hostile_A.md` (by search).

## Candidates, ranked

### Rank 1. N095: high-frequency spectral spikes destroy the volume-speed lower tail

- **Problem and sheet.** N095,
  `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`; the "Still open" clause "the lower tail at
  speed R^m ... for locally bounded spectral densities that are unbounded at infinity (between (16) and (18))".
- **Proposed folder:** `spike-lower-tail`. **Sheet item:** N095 (22).

**Setting.**

- m ≥ 2.
- F is a centred stationary Gaussian field on ℝ^m with spectral measure ρ (a finite symmetric Borel measure).
- ρ satisfies (ρ1)–(ρ3) of NS16, and ∫|λ|^{2+2a} dρ(λ) < ∞ for some a > 0. So F has C¹ paths, and E sup_Q(|F| + |∇F|) < ∞
  for unit cubes Q.
- S ⊂ ℝ^m is a bounded open set, and N_S(R;F) is the number of components of Z(F) = F^{−1}(0) contained in RS.
- For r > 0 put ρ^♯(r) := sup_{|λ|≥1} ρ(B(λ, r)).

**Theorem S.**

- (a) There are c = c(S) > 0 and C, R_0 < ∞ (depending on ρ, a and S) such that, for R ≥ R_0,
  P{N_S(R;F) = 0} ≥ ⅛ exp(−C log R / ρ^♯(c/R)).
- (b) *Criterion.* If limsup_{r→0} ρ^♯(r)/(r^m log(1/r)) = ∞, then liminf_{R→∞} R^{−m}(−log P{N_S(R;F) = 0}) = 0. If the
  ratio tends to ∞, then R^{−m} log P{N_S(R;F) = 0} → 0.
  - Hence, for a field satisfying the NS16 law with ν > 0, a lower tail at speed R^m (for some κ ∈ (0, ν)) forces
    ρ(B(λ, r)) ≤ C r^m log(1/r) for all |λ| ≥ 1 and 0 < r ≤ r_0.
  - With (18)(b), the necessary conditions for speed R^m are then: a locally bounded density, plus this uniform bound at
    infinity. The sufficient condition (16), via (CM), implies a bounded density.
- (c) *Example.* For every ε ∈ (0, m) there is an even C^∞ spectral density p on ℝ^m with the following properties:
  - p is bounded on every bounded set and positive on a ball (so ν > 0 by NS16's positivity criterion; the constructor
    checks which criterion of NS16 applies);
  - all moments ∫|λ|^k p dλ are finite (C^∞ paths);
  - −log P{N_S(R;F) = 0} ≤ C R^ε log R for R ≥ R_0.

  Construction: p = p_0 + Σ_{k≥1} H_k[ψ((λ−λ_k)/w_k) + ψ((λ+λ_k)/w_k)], where p_0 is Gaussian, ψ is a bump with ψ = 1 on
  B(0, ½), |λ_k| = k, w_k = e^{−k}, and H_k = w_k^{−(m−ε)}. The mass is ≍ Σ e^{−εk} < ∞, and the moments are
  ≍ Σ k^j e^{−εk} < ∞. At R ≍ e^{k}/c, ρ^♯(c/R) ≳ H_k (c/R)^m ≍ R^{−ε}. So the lower tail is not at speed R^m, and not
  even at speed R^{ε′} for ε′ > ε, although the density is locally bounded.
- (d) *Corollary (planar monochromatic case).* Let ν be an atomless symmetric probability measure on the unit circle of
  ℝ², and put ω*_ν(δ) := sup_θ ν(arc of length δ centred at θ). Then P{N_R(F_ν) = 0} ≥ ⅛ exp(−C log R/ω*_ν(c/R)).
  - Lakshmi Priya [Pri, Theorem 1.6] gives P{|N_R/πR² − c_NS(ν)| > ε} ≤ A exp(−a ε^{16}/ω_ν(1/R)), where ω_ν is the
    modulus of continuity of the distribution function, comparable to ω*_ν.
  - So her speed 1/ω_ν(1/R) is sharp up to a factor log R **for every atomless ν**. She proves sharpness only for densities
    ψ > 0 with √ψ ∈ C⁵ [Pri, Theorem 1.8].
- (e) *Stretch (optional, grade B).* Replace log R by log(2+|λ|) for the lower-tail event at a fixed level κ > 0: under C²
  paths, P{N_S(R;F) < κ vol(RS)} ≥ c_κ exp(−C_κ log(2+|λ_0|)/ρ(B(λ_0, c/R))) for every |λ_0| ≥ 1.
  - This would give the necessary condition ρ(B(λ, r)) ≤ C r^m log(2+|λ|) for all λ, which contains (18)(b)
    quantitatively.
  - Route: bound the compact components of Z(W + G) (W a fixed plane wave of amplitude t, G independent) by the total
    curvature (m = 2), or by ∫|Gauss–Kronecker curvature| (m ≥ 3), through a Kac–Rice integral, as in (18)(b).
  - The plane-wave term contributes curvature density O(1/t) near its nodal hyperplanes, and O(t|λ_0|² e^{−ct²}) near its
    crests. A constant t² ≍ log(2+|λ_0|) + κ^{−2} suffices.

**Why new.**

- *The sheet.* The clause is listed as open on the current sheet (877-line version, lines 778–779).
- *Closest known results, and how they differ:*
  - (18)(a) shifts by a positive low-frequency bump (spectral mass at λ = 0); (18)(b) needs local unboundedness. Neither
    sees spikes escaping to infinity with locally bounded density.
  - Item (20) and Feldheim–Feldheim–Muirhead [FFM26, Theorems 3 and 5] concern persistence, governed by spectral mass near
    λ = 0.
  - Hegde [Heg, Theorem 1.1, §5] bounds critical-point holes by exp(−c/m_R), with m_R = sup_η ν(B(η, 1/R)) and the weight
    ν = |ξ|²(1+|ξ|²)^k μ. His lower bounds use gradient-dominating Cameron–Martin shifts. A plane wave has critical
    hyperplanes, so it cannot produce a critical-point hole; Theorem S uses an event with many critical points but no
    compact nodal component. High-frequency spikes make critical-point holes *less* likely and nodal holes *more* likely.
  - Lakshmi Priya [Pri] gives the upper bound (her Theorem 1.6), and the lower bound only for smooth positive densities on
    S¹ (her Theorem 1.8).
  - Kurlberg–Wigman [KW, arXiv:1406.7449] and Beliaev–McAuley–Muirhead [BMM19, arXiv:1901.09000] study c_NS and
    lower-concentration properties, not this tail.
- *Searches (run on 21 December 2026, 10:05–10:20 PT):*
  - Web search: "lower tail number of nodal components stationary Gaussian field spectral density unbounded spikes plane
    wave no compact components probability". Found [KW], [Pri], arXiv:1910.14622, [BMM19], and the Wigman survey (J. Appl.
    Comput. Topol. 2023); none has a spike or plane-wave lower bound.
  - Web search: "arXiv 2026 Gaussian field nodal components lower deviation spectral measure Cameron-Martin necessary
    condition bounded density concentration Nazarov-Sodin". Found [Pri], Beffara–Gayet (arXiv:1711.05009), Kurlberg–Wigman
    (arXiv:1707.00766) and [Heg]. [Heg] was searched for "m_R", "lower bound" and "Theorem 5"; its lower bounds are
    gradient shifts.
  - arXiv API listing: abstracts with the phrase "nodal components" in math.PR, newest first; only the known papers above.
  - OpenAlex: the query "nodal components Gaussian lower deviation spectral" failed (rate limit; noted).
- *Novelty claim.* (a)–(d) are new as far as we can tell. The splitting and Borell–TIS steps are standard, and the shift
  idea is that of (18)(a) and of Proposition D in `targets/rm-lower-tail/`.

**Proof plan.**

- *Step 1 (spectral split).*
  - Choose λ_0 with |λ_0| ≥ 1 and ρ(B(λ_0, r)) ≥ ½ρ^♯(r), where r = c/R; then B_± = B(±λ_0, r) are disjoint.
  - Write F = W + G with W and G independent stationary fields: W has spectral measure ρ|_{B_+∪B_−}, and G the rest.
  - Then W(x) = Re(A(x)e^{iλ_0·x}). Here A(x) = 2∫_{B(0,r)} e^{iξ·x} dZ(λ_0+ξ) is a circular complex Gaussian field with
    spectrum in B(0, r) and E|A(0)|² = 4ρ(B_+). Circularity holds because B_+ ∩ (−B_+) = ∅.
- *Step 2 (deterministic lemma).* Let u = λ_0/|λ_0|. Suppose that on cl(RS): |A| ≥ t, |∇A| ≤ t|λ_0|/8, |G| ≤ t/4 and
  |∇G| ≤ t|λ_0|/4.
  - Then ∂_u F ≠ 0 on Z(F) ∩ cl(RS). Where |cos θ| ≥ ½ (θ = λ_0·x + arg A), |Re(Ae^{iθ})| ≥ t/2 > |G|. Elsewhere
    |∂_u Re(Ae^{iθ})| ≥ (√3/2)t|λ_0| − |∇A| > |∂_u G|.
  - A component K ⊂ RS of Z(F) is then a compact smooth hypersurface transversal to u. So the projection π: K → u^⊥ is a
    local diffeomorphism, and π(K) is a non-empty open compact subset of u^⊥ ≅ ℝ^{m−1}. This is impossible for m ≥ 2, hence
    N_S(R;F) = 0.
  - No convexity of S is used.
- *Step 3 (cost of the amplitude event).*
  - Regress: A(x) = a(x)A(0) + B(x), with a(x) = E[A(x)conj A(0)]/E|A(0)|² and B independent of A(0).
  - Since A has spectrum in B(0, c/R): |1 − a| ≤ C(c diam S)² on RS, E sup_{RS}|B|² ≤ C c²(diam S)² E|A(0)|², and
    sup|∇A| ≲ (c/R)·(the sup of A) on an event of probability ≥ ¾ (Dudley over a set of diameter O(R) at correlation length
    R/c).
  - Work on the event 2t ≤ |A(0)| ≤ 3t, so that the term ∇a·A(0) stays below t/16. For c ≤ c(S) and t² ≥ ρ(B_+):
    P{inf_{RS}|A| ≥ t, sup_{RS}|∇A| ≤ t/8} ≥ ¼ P{|A(0)| ≥ 2t} = ¼ exp(−t²/ρ(B_+)), since E|A(0)|² = 4ρ(B_+).
- *Step 4 (the rest is small).*
  - The spectral measure of G is ≤ ρ, so the canonical metrics of G and ∇G are dominated by those of F and ∇F, uniformly
    in the removed balls.
  - Dudley/Fernique on unit cubes, Borell–TIS and a union bound over O(R^m) cubes give
    P{sup_{cl(RS)}(|G| + |∇G|) ≤ C_1√log R} ≥ 1 − R^{−1}.
  - Take t = 4C_1√log R, and use |λ_0| ≥ 1.
- *Step 5.* Multiply (independence): P{N_S = 0} ≥ ⅛ exp(−16C_1² log R/ρ(B_+)) ≥ ⅛ exp(−32C_1² log R/ρ^♯(c/R)). Then (b) and (c) are computations, and (d)
  is (a) for measures on S¹ (|λ| = 1, (ρ1)–(ρ3) hold for atomless symmetric ν).
- *Reused verified machinery:*
  - `targets/ns09-lower-tail/constructor_A.md` §8: Theorem 4 and Lemma 8.3, the (18)(a) shift with Borell–TIS for
    sup_{RS̄}|F|; and the (18)(b) curvature count, for the stretch (e).
  - `targets/rm-lower-tail/`: Proposition D (sharpness shift).
  - `targets/ns09-lower-tail/AUDIT.md` (fixes to reuse).

**Main risk and grade-A fallback.**

- The core (a)–(d) is short, and its only delicate points are the regression in Step 3 and the uniformity in Step 4. The
  main risk is that it is judged too short. The stretch (e) is the substantive extension; its risk is the curvature
  Kac–Rice bound near the crests.
- *Fallback (grade A):* (a)–(d) alone. If Step 4's uniformity in the removed balls causes trouble, assume
  ∫|λ|^{2+2a}dρ < ∞ and apply Dudley with the dominated metric explicitly.

**Notes for a level-1 blind reconstruction (claims only).**

- S1: the decomposition F = Re(Ae^{iλ_0·x}) + G, with A circular and band-limited to B(0, c/R), G independent, and
  E|A(0)|² = 4ρ(B(λ_0, c/R)).
- S2: the deterministic lemma of Step 2 (with any fixed admissible constants), for every bounded open S and m ≥ 2.
- S3: P{inf_{RS}|A| ≥ t, sup_{RS}|∇A| ≤ t/8} ≥ ¼ exp(−t²/ρ(B(λ_0, c/R))) for c ≤ c(S) and t² ≥ ρ(B(λ_0, c/R)).
- S4: P{sup_{cl(RS)}(|G| + |∇G|) ≤ C_1√log R} ≥ 1 − R^{−1}, with C_1 independent of λ_0 and of the removed balls.
- S5: Theorem S(a), (b) and (c), with the explicit example.
- S6: Theorem S(d) for atomless measures on S¹, and its comparison with [Pri, Theorem 1.6].
- S7 (if attempted): Theorem S(e).

**Grade:** A for (a)–(d); B for the stretch (e).

---

### Rank 2. N094: a power-saving variance upper bound for band-limited ensembles on every closed manifold

- **Problem and sheet.** N094, `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`. The sheet says
  "No upper bound of order T^m is known for these ensembles", and "What remains" lists "For band-limited ensembles on
  compact manifolds: an upper bound of order T^m for Var N(f_T)".
- **Proposed folder:** `bandlimited-variance-upper`. **Sheet item:** N094 (8).

**Setting** (as in N094 (7) and N095 (19)).

- (M, g) is a closed connected Riemannian manifold of dimension m ≥ 2, and V ∈ C^∞(M) is real.
- (φ_j) is a real orthonormal eigenbasis of −Δ_g + V, with eigenvalues λ_j, and 0 ≤ α < 1.
- f_T = Σ ξ_jφ_j, summed over α²T² ≤ λ_j ≤ T² (over all λ_j ≤ T² if α = 0), with ξ_j i.i.d. N(0, 1). D_T is the number of
  terms, and N(f_T) the number of components of Z(f_T).
- K_T(x, y) = Σ φ_j(x)φ_j(y), and K̃_T(x, y) = K_T(x, y)/(K_T(x, x)K_T(y, y))^{1/2}.

**Theorem V.** There are C, T_0 (depending on M, g, V, α; not necessarily effective) such that, for T ≥ T_0:

- (V1) *Reduction.* Var N(f_T) ≤ C T^m (1 + T^m ∫∫_{M×M} |K̃_T(x, y)| dV(x)dV(y)).
- (V2) *Universal kernel bound.* ∫∫_{M×M} |K̃_T| ≤ C T^{−m/2}. Hence **Var N(f_T) ≤ C T^{3m/2}**, and the same holds for the
  number of nodal domains Ω(f_T), since Ω − 1 ≤ N ≤ Ω − 1 + b_1(M; ℚ).
- (V3) *Optional refinement.* If moreover ∫∫_{M×M}|K̃_T| ≤ C T^{−(m+1)/2} (the average decay that the local kernel
  (1 + T d)^{−(m+1)/2} would give), then Var N(f_T) ≤ C T^{(3m−1)/2}.
  - The flat torus with the ball cutoff satisfies this by the spherical Lebesgue constants, recovering the ball case of
    item (3); so do annular cutoffs on the flat torus.
  - The constructor may look for further examples, e.g. S^m with 0 < α < 1, where the antipodal region has small volume.

The trivial bound, from E N² ≤ C T^{2m} via critical points, is T^{2m}. So (V2) is the first power saving on general
manifolds. The lower bound cT^m is item (7).

**Why new.**

- *The sheet* states that no upper bound of order T^m is known, and lists the question.
- *Closest known results:*
  - Beliaev–McAuley–Muirhead [BMM23, arXiv:2303.07823, Ann. IHP 61 (2025), Corollary 1.9 and Theorem 1.10]: a covariance
    formula, and Var ≤ cR^d ∫ K̃ for *stationary* fields on ℝ^d.
  - Item (3) of N094: the torus analogue, Var ≤ C L^m(1 + L^m‖K_L‖_1).
  - Stecconi–Todino [ST, arXiv:2607.09946, Theorem A]: variance of the *nodal volume* of band-limited waves, Θ(ℓ^{−n}) for
    α < 1 on any compact manifold. This concerns volume, not component counts.
  - Nazarov–Sodin [NS20, arXiv:2006.07730]: lower bounds L^σ on S², and upper bounds n^{4−σ} from concentration, for
    spherical harmonics.
  - Lakshmi Priya: R^{4−1/8} for the random plane wave.
  - None gives an upper bound for the component count of band-limited ensembles on a general manifold.
- *Searches:*
  - Web search: "variance number of nodal components band-limited Gaussian ensemble compact Riemannian manifold upper
    bound 2026 arXiv". Found [ST], [BMM23], [Pri], [NS20].
  - OpenAlex (works since 2022): the query "variance nodal components band-limited manifold" gave 509 hits; the top 15 were
    inspected (nodal length/volume results, surveys, [ST], [Pri]), and none bounds the component-count variance on manifolds.
  - The literature list in `targets/bandlimited-variance/constructor_A.md` §10.
- *Novelty claim.* (V1)–(V2) are new as far as we can tell. The method transplants item (3) and [BMM23].

**Proof plan.**

1. *Variance identity.* Interpolate the coefficient vector with an independent copy. The heat equation for Gaussian
   densities writes Var N as a time integral of covariances of the jumps of N across the discriminant Δ_T ⊂ ℝ^{D_T}, as in
   N094 (1) and (3).
   - Files: `targets/trig-variance/constructor_A.md` (identity, jumps, far range, near diagonal) and
     `targets/kostlan-variance/constructor_A.md` (time-integral lemma with the second-smallest eigenvalue).
   - The [BMM23] form: bound pivotal intensities by two-point critical-point intensities p_t(x, y), weighted by |K̃_T(x, y)|.
2. *Discriminant.* For T ≥ T_0 the regular part of Δ_T has exactly one singular zero, which is non-degenerate, so the jump
   is ≤ 1; the rest of Δ_T is null. This needs:
   - single-point 2-jet non-degeneracy: (H1)–(H3), `targets/bandlimited-variance/constructor_A.md` Proposition 4.1;
   - two-point full rank of (f, ∇f)(x), (f, ∇f)(y) for all x ≠ y: (H4) for rescaled distance ≥ r (Propositions 4.3–4.5),
     and a Taylor/jet argument with the uniform local limits (Lemma 2.4) for smaller distances.
3. *Two-point densities.*
   - At rescaled distance ≥ r they are bounded by C T^{2m}, using det Cov ≥ c(r) (Proposition 4.5) and Gaussian moments.
   - Near the diagonal: the second-smallest eigenvalue of the normalized conditional covariance is ≥ c min(|w|, 1)². This
     comes from a fourth-order Taylor computation with the uniform C^k local scaling limits (Lemma 2.4) and the limit field's
     jet non-degeneracy (Lemma 3.1), with the time-integral lemma of N094 (1).
4. *Far range.* The contribution is ≤ C T^{2m} ∫∫ |K̃_T| dV dV, and the near range is ≤ C T^m. This gives (V1).
5. *Cauchy–Schwarz.* K_T(x, x) ≥ c T^m (local Weyl law) and ∫∫ K_T² = D_T ≤ C T^m give
   ∫∫|K̃_T| ≤ vol(M)(∫∫ K̃_T²)^{1/2} ≤ C T^{−m/2}. This gives (V2). For (V3), integrate the decay bound.

**Main risk and grade-A fallback.**

- *Risk:* uniformity of the near-diagonal step over M (step 3), and whether the near-diagonal part of the two-point full
  rank (step 2) holds for every T ≥ T_0, rather than only for rescaled distances in a fixed range.
- *Fallback (grade A):*
  - (i) The round sphere S^m with V = 0 and 0 ≤ α < 1. Here isotropy reduces steps 2–3 to one-variable Gegenbauer
    computations, and both parities are present, so there is no antipodal symmetry.
  - (ii) Annular cutoffs on the flat torus (α ∈ (0, 1)), where item (3)'s reduction applies verbatim and the L¹ norm of a
    difference of two ball kernels is O(L^{−(m+1)/2}).
  - Each gives a verified sheet item even if the general manifold case stalls.

**Notes for a level-1 blind reconstruction (claims only).**

- V-a: the variance identity for N(f_T) on a closed manifold (time interpolation), with the jump bound ≤ 1 on the regular
  part of the discriminant and the null singular part, for T ≥ T_0.
- V-b: uniform two-point density bounds at rescaled distance ≥ r, from (H4).
- V-c: near-diagonal integrability, uniform in T and in the base point.
- V-d: Theorem V (V1).
- V-e: ∫∫|K̃_T| ≤ C T^{−m/2}; hence Var N(f_T) ≤ C T^{3m/2}, and the same for Ω(f_T).
- V-f (if attempted): (V3) and its examples.

**Grade:** A− (core V1–V2); A for the fallbacks.

## Rejected (one line each)

1. N095 (19), optimality of the speed D_T for 0 < α < 1: needs a stable low-count configuration at cost O(D_T), but every
   function in the ensembles changes sign; no Cameron–Martin direction is available.
2. N095 (19), the upper tail for band-limited ensembles: needs Lemma-U type joint tails or a complexification (Grauert tubes)
   that the band-limited ensembles do not provide; grade B at best, and near the in-flight `algebraic-upper-tail`.
3. N094, monochromatic windows (α = 1): no smooth multiplier fits in the band, and antipodal-type correlations need not
   decay; research-level.
4. N094, the order of Var N for spherical harmonics: long-range; the bump decomposition fails (sheet).
5. N095, bounded spectral densities outside (CM): it is not even clear which bounded densities violate (CM); not scoped.
6. N093, tails of vol(G_0): FKG gives the wrong direction for the needed bound; possibly known; not scoped.
7. N091, the order of M_α(n): no tools at the critical level.
8. N145, the gap case (A(j)/j unbounded, liminf finite): answer unknown (see R3); grade C.
9. N144, Theorem B of NSV in its stated normalization: a technical Remez step of low value.
10. N047, round m-spheres for 1 ≤ s < m−1: reduces to C*(m,s) < ∞, the open problem itself.
11. N162, the Key Lemma on two circles or analytic curves: unscoped; no mechanism identified.
12. N191, an explicit pair such as a = 1/8, b = 8^{−(1+√5)/2}: a single-orbit shrinking-target bound; research-level.
13. N125, uniform excess in discs of radius 1: the Khovanskii–Yakovenko question; research-level.
14. N100, N051/N052, N141: open cores (non-flat Lipschitz sets of positive measure; non-UR supports and codimension ≥ 2;
    FD-Q3 or N142) are research-level.
15. N067, tails of M (Palm measure): needs a Gaussian-entire-function hole construction with explicit Palm conditioning;
    not scoped in time.
16. Excluded by the brief: N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213; and the in-flight targets
    (N196 `fiid-o2`, N225 `longrange-variance-order`, `algebraic-upper-tail`, `algebraic-variance-limit`).

## Reserves

- **R1. N180, a Dini threshold (grade B, outside the nodal block).**
  - *Claim:* if DG is Dini continuous on bounded sets (∫_0 ω(r)dr/r < ∞) and sup‖DG‖ ≤ γ < 1, then every bounded weak
    solution is C¹ on (0, ∞), for every bounded self-adjoint A.
  - *Plan:* y = x′ solves (Ay)′ = −y + P(t)y, with P(t) = DG(x(t)). Item (vii) gives x′ ∈ L^p_loc for all p < ∞, so P has
    modulus ω(C|t−s|^{1−1/p}), which is Dini.
    - The frozen symbol (iωA + I − P(t_1))^{−1} satisfies Mikhlin bounds uniformly in A (proof of (vii)). Hence the
      Hilbert-valued kernel satisfies Hörmander's condition, and the frozen operator maps L^∞ → BMO.
    - A Campanato iteration on dyadic windows then gives oscillation bounds summable by Dini.
  - *Context:* the sharp condition is conjectured to be square-Dini (`targets/nonsmooth-decay/constructor_B.md` §8,
    conjecture B6). Example (v) has a logarithmic modulus along the curve, and |x(1±h) − x(1)| ≳ h√(log(1/h)), consistent
    with BMO-type unboundedness at log moduli.
  - No grade-A fallback was found: a log-Hölder special case is not easier.
- **R2. Theorem S(e) as a separate target,** if rank 1's core verifies early and a second constructor is free: the
  necessary condition ρ(B(λ, r)) ≤ C r^m log(2+|λ|) via the curvature Kac–Rice count of (18)(b), with a strong plane wave.
- **R3. N145 gap case (grade C).** Analysis from this pass:
  - (i) Lemma 4.1(d) extends to every non-decreasing A with sup A(j)/j = ∞:
    - if A(j_0)/j_0 is large, then A(j)/j ≥ K on [j_0, A(j_0)/K], since A is non-decreasing;
    - the map L ↦ N^{(θ)}_A(e^{−L}) moves by about A(N)/A(L+1) per unit step, so N^{(θ)}_A(e^{−L}) + 1 lands in that
      interval for suitable L;
    - hence limsup_{ε→0} N^{(θ′)}_A/N^{(θ)}_A = ∞ for θ′ > θ.
  - (ii) On a plateau A ≡ λ of length ≫ λ², the composition a·e^{iλφ} of the extremal exponential forces A′(j) ≍ j/r for
    every admissible class. So the windows inside long plateaus satisfy a linear relation.
  - (iii) After a jump, the window of N^{(θ)} extends into orders where A(j)/j is bounded. There the test functions of
    Lemma 4.12 leave C_A (their derivatives of order k ∈ (ηλ/2C_θ, θλ] exceed M_k).
  - So whether a linear bound fails (the expected extension of the dichotomy) or can hold for some oscillating classes is
    open. A future target should first decide this with explicit two-scale examples.
- **R4. N095 (19), upper tail for band-limited ensembles (grade B):** only after `algebraic-upper-tail` reports, to see
  whether its complexification step has a band-limited analogue (heat-flow complexification for 0 ≤ α < 1).

## References cited above

- [NS16] F. Nazarov, M. Sodin, Asymptotic laws for the spatial distribution and the number of connected components of zero
  sets of Gaussian random functions, J. Math. Phys. Anal. Geom. 12 (2016), 205–278.
- [Pri] M. E. Lakshmi Priya, Concentration for the nodal component count of Gaussian Laplace eigenfunctions, arXiv:2012.10302
  (Ann. Inst. H. Poincaré Probab. Statist., 2026).
- [Heg] A. Hegde, Critical point holes in smooth Gaussian fields, arXiv:2612.12353 (2026).
- [FFM26] N. Feldheim, O. Feldheim, S. Muirhead, persistence and entropic repulsion of stationary Gaussian fields, arXiv:2605.20587
  (2026), as cited on the N095 sheet.
- [KW] P. Kurlberg, I. Wigman, Non-universality of the Nazarov–Sodin constant, arXiv:1406.7449.
- [BMM19] D. Beliaev, M. McAuley, S. Muirhead, Mean conservation of nodal volume and connectivity measures for Gaussian
  ensembles, arXiv:1901.09000.
- [BMM23] D. Beliaev, M. McAuley, S. Muirhead, A covariance formula for the number of excursion set components of Gaussian
  fields and applications, arXiv:2303.07823; Ann. Inst. H. Poincaré Probab. Statist. 61 (2025), 713–745.
- [ST] M. Stecconi, A. P. Todino, Statistics on Yau's conjecture: variance asymptotics, arXiv:2607.09946 (2026).
- [NS20] F. Nazarov, M. Sodin, Fluctuations in the number of nodal domains, arXiv:2006.07730.
- Downloaded query results are in `/tmp/twelfth/` (OpenAlex JSON, arXiv API XML); nothing was saved in the repository.
