Curated by Paata Ivanisvili

# Thirteenth pass: candidate sub-questions (planner; started 11:08 PT, finished 11:37 PT, Monday 21 December 2026)

## Scope

- Planner for the thirteenth (last) pass of the hunt. This file proposes two ranked sub-questions:
  - rank 1 (N225) is grade A with a short proof (a few pages, almost entirely verified machinery);
  - rank 2 (N095(b)) is grade B, with a grade-A fallback that reuses a verified proof almost verbatim.
- Timetable assumed: constructors about 12:00–13:30 PT, then a hostile audit and a level-1 blind reconstruction (about
  1 h 45 min), recording before 17:30 PT. Rank 1 fits easily; rank 2 is a transplant of the size of
  `targets/algebraic-upper-tail/` (whose constructor took about one hour).
- Constraints respected:
  - exactly one file written (this one), and no git command;
  - third-party downloads only under `/tmp/thirteenth/`, with tool outputs copied there, never moved;
  - no candidate on N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213, and no constant chasing.
- In-flight targets (scope taken from the brief and from their `STATE.md` entries; folders not opened): `spike-lower-tail` (N095), `bandlimited-variance-upper`
  (N094), `algebraic-variance-limit` (N094), `dini-threshold` (N180).
- Overlap check:
  - Rank 1 concerns the level dependence of the mean component density, and the variance at explicit levels, for Euclidean
    white-noise fields (N225 item (9)). No in-flight target touches N225.
  - Rank 2 is an upper tail (counts above the mean) for band-limited ensembles on the round sphere and on flat tori.
    `spike-lower-tail` is a lower tail on ℝ^m, `bandlimited-variance-upper` concerns the variance (same ensembles, different
    question, different tools), and `algebraic-variance-limit` concerns real algebraic ensembles. No overlap.

## Pool (what was evaluated and why)

Results verified since 10:18 PT (evaluated first):

- **N095 item (22)** (`targets/algebraic-upper-tail/`), and **Reserve R4 of the twelfth pass** (upper tail for the
  band-limited ensembles of (19)), re-evaluated:
  - The proof of (22) needs the off-diagonal decay φ of the complexified kernel to be summable against (1+t)^{m+1}
    (table 5.5 of `targets/algebraic-upper-tail/constructor_A.md`: uses 1–13).
  - Band-limited kernels decay only like (1 + T·dist)^{−(m+1)/2}, and on the round sphere they refocus at antipodal points.
    So the route of (22) fails as it stands.
  - Item (14) (`targets/trig-upper-tail/constructor_A.md`) already removed every use of decay for trigonometric ensembles
    with sharp cutoffs, with three tools:
    - complex suprema through a Gaussian quadratic form that is diagonal in the Fourier basis (Lemma Q);
    - joint densities at separated points through an independent smooth spectral piece (Lemmas S(g) and D);
    - decoupling through a smooth spectral split, with the bulk written as a moving average of white noise cut to finite
      range (Lemma S).
  - On the round sphere all three tools exist:
    - Schur's lemma diagonalizes the complex-tube form over degrees;
    - smooth functions of the Laplacian have kernels that decay rapidly at scale 1/T, also near antipodal points;
    - white noise on S^m gives the moving average.
  - On a general closed manifold there is no complexification without analyticity of the metric, and no symmetry
    diagonalizes the tube form. Rejected there (item 2 of Rejected). **→ Rank 2.**
  - This answers the twelfth pass's objection (its Rejected 2: the upper tail "needs Lemma-U type joint tails or a
    complexification (Grauert tubes) that the band-limited ensembles do not provide") on the round sphere: S^m_ℂ is such a
    complexification, and a Lemma U is needed only for the natural speed of N^{≥δ} when m ≥ 3, which is not claimed.
- **N225 item (9)** (`targets/longrange-variance-order/`). The sheet lists as not covered: α ≥ 2; levels without a
  sign-definite one-sided Dini derivative of ν_⋆ (presumably including the nodal level of N_LS); explicit levels in d ≥ 3;
  balls.
  - *Explicit levels:* Morse inequalities between two levels, with Kac–Rice, give a negative upper right Dini derivative at
    every high level, in every dimension and for every field of (8). **→ Rank 1.**
  - *α ≥ 2:* see Rejected, item 4, and Reserve R2.
  - *Nodal level:* see Rejected, item 5.
  - *Balls:* folded into rank 1 as the optional part (e).
- **N196 item (8)** (verified 10:27 PT). What stays open:
  - Borel-matchability for generating sets whose odd elements generate a subgroup of finite index, for example
    {t^{±1}, (e₁t)^{±1}} in the tricosm and hexacosm groups;
  - BS(1,2) with {a^{±1}, t^{±1}}, the examples of (7)(c), and the n ≥ 4 analogues.
  - All rejected (item 7 of Rejected).
- **N094 item (8)** (verified 11:10 PT; its other half is in flight in `targets/algebraic-variance-limit/`): not used, to avoid
  overlap.

Attempt outside the random-nodal block:

- I re-read the "Still open" lines of N064, N066, N089 and N096, and Q5 of N225. Nothing has been verified on these sheets
  since the twelfth pass that changes its assessment: research-level cores, no short target.
- The open cores of N162, N191, N125, N100, N051/N052, N141/N142, N047, N144/N145, N129/N234 and N138 were assessed in the
  twelfth pass, and nothing has changed since. Rejected (item 12).
- Conclusion: both proposals sit in the nodal block. Rank 1 is the short, safe one.

## Sources read

- `targets/ROLES.md` (full); `targets/TWELFTH_PASS_CANDIDATES.md` (full: format, Rejected, Reserves R1–R4).
- `STATE.md` lines 1–200 (summary, verified list, start of the in-flight list) and the in-flight entries for the four targets
  above; `PROGRESS.md` lines 1940–2030 (entries from 09:57 PT to 11:10 PT, including the four verifications since 10:18 PT:
  N196 (8), N225 (9), N095 (22), N094 (8)).
- `problems.yaml` (ids, titles, literature and progress fields).
- Sheets:
  - `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`: items (14) and (22), the proof-in-brief of
    (14) (lines 493–503), the credit for (21)–(22), and the "Still open" paragraph (lines 800–830 of the 928-line version);
  - `problems/N225-large-components-and-component-count-variance-fo/problem.tex`: items (3), (8) and (9), the proof in brief
    of (9), its credit list, "Not covered" and "What remains" (lines 336–460);
  - `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`: "What remains" (two places);
  - `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex`: credit and "Still open" (lines 296–335);
  - the "Still open" lines of N064, N066, N089 and N096.
- Targets:
  - `targets/algebraic-upper-tail/constructor_A.md` §§4–7 (Lemma K_X, Lemma N_X, the decay table 5.5, Propositions E_X and
    J_X) and its section list;
  - `targets/trig-upper-tail/constructor_A.md` §§2–5 (Lemmas S, Q, P_T, D, B, M; Corollaries Q4, Q5) and §16 (transplanted
    versus new), and its section list;
  - the file lists of `targets/fiid-o2/`, `targets/longrange-variance-order/` and `targets/kostlan-upper-tail/`.
- Literature (copies in `/tmp/thirteenth/`):
  - Beliaev–McAuley–Muirhead [BMM18] (Theorem 1.9, Corollary 1.19 and their remark on higher dimensions);
  - [BMM20] (arXiv:1905.09759);
  - Gayet [Gay21] (arXiv:2104.05276: Theorems 1.2 and 1.11);
  - Muirhead–Wigman [MW26] (Theorems 1.4–1.6 and the discussion after them);
  - arXiv API listings for abstracts containing "excursion set" and "components" (40 results) and "nodal" and "band-limited"
    (all 10 results).

## Candidates, ranked

### Rank 1. N225: variance of order R^(2d−α) at every high level, in every dimension (explicit levels via Morse inequalities)

- **Problem and sheet.** N225, `problems/N225-large-components-and-component-count-variance-fo/problem.tex`: item (9), its
  "Not covered: ... explicit levels in d ≥ 3; balls", and "What remains" ("the remaining levels ...; and explicit levels in
  d ≥ 3").
- **Proposed folder:** `highlevel-variance-order`. **Sheet item:** N225 (10).

**Setting** (that of (8) and (9)).

- d ≥ 2 and F = q∗W, where q ∈ C³ is real, q ≢ 0, and |∂^γ q(x)| ≤ A(1+|x|)^{−β} for |γ| ≤ 3, with β > d/2.
- σ² := K(0) = ‖q‖₂², and Λ := Cov ∇F(0) = ∫∇q ∇qᵀ, which is positive definite since q ∈ L² and q ≢ 0.
- N_LS(R; ℓ) and N_ES(R; ℓ) are the counts of (3): the numbers of components of {F = ℓ}, resp. {F ≥ ℓ}, contained in the open
  cube Q = (−R, R)^d. ν_⋆(ℓ) := lim_{R→∞} (2R)^{−d} E N_⋆(R; ℓ), which exists by the mean-count step of (9).
- For k = 0, …, d let p_k be the Kac–Rice density of critical points of index k (number of negative Hessian eigenvalues) by
  height:
  - E #{x ∈ B : ∇F(x) = 0, ind ∇²F(x) = k, F(x) ∈ I} = |B| ∫_I p_k(u) du for boxes B and intervals I;
  - p_k(u) = φ_Λ(0) · E[|det ∇²F(0)| 1{ind = k} | F(0) = u, ∇F(0) = 0] · φ_σ(u), where φ_Λ and φ_σ are the centred Gaussian
    densities with covariance Λ and variance σ².

**Theorem M.**

- **(a) Morse inequalities for the densities.** For every ℓ ∈ ℝ and δ > 0:
  - ν_ES(ℓ) − ν_ES(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ} (p_d − p_{d−1})(u) du;
  - ν_LS(ℓ) − ν_LS(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ} (p_d − p_{d−1} − p_0)(u) du.
  - (For d = 2, d−1 = 1 is the saddle index.)
- **(b) High levels.** There are u₀ and c > 0 such that, for u ≥ u₀,
  p_d(u) ≥ c u^d φ_σ(u) and p_0(u) + p_{d−1}(u) ≤ c^{−1}(1+u)^d e^{−cu²} φ_σ(u).
  - Hence there is ℓ₀ = ℓ₀(q) such that, for every ℓ ≥ ℓ₀, D⁺ν_ES(ℓ) < 0 and D⁺ν_LS(ℓ) < 0 (upper right Dini derivatives).
    Indeed ν_⋆(ℓ+δ) − ν_⋆(ℓ) ≤ −c_ℓ δ for 0 < δ ≤ 1.
  - For ℓ ≤ −ℓ₀, D₋ν_LS(ℓ) > 0, because ν_LS(ℓ) = ν_LS(−ℓ) (F and −F have the same law).
  - In particular ν_ES and ν_LS are strictly decreasing on [ℓ₀, ∞). This is the analogue of [BMM18, Corollary 1.19] in every
    dimension and without isotropy.
- **(c) Variance at explicit levels.** Under the hypotheses of (9) (K(x) = |x|^{−α}L(|x|)(Θ(x/|x|) + o(1)) as |x| → ∞, with
  0 < α < min(2, d), L slowly varying, Θ continuous and positive on the unit sphere), there are c(ℓ) > 0 and R₀(ℓ) such that Var N_⋆(R; ℓ) ≥ c(ℓ)R^{2d−α}L(R) for R ≥ R₀(ℓ):
  - for N_ES at every ℓ ≥ ℓ₀, and for N_LS at every |ℓ| ≥ ℓ₀;
  - by F ↦ −F, the same holds for the components of {F ≤ ℓ}, ℓ ≤ −ℓ₀;
  - under the additional hypotheses of (9) (q ∈ C⁴ with the same decay, and an open set in the support of |q̂|²) the order
    is exact, Var N_⋆ ≍ R^{2d−α}L(R), by [BMM25, Theorem 4] with Karamata's theorem, as in (9);
  - for example, for q = (1+|x|²)^{−β/2} with d/2 < β < d/2 + 1, Var N_⋆ ≍ R^{3d−2β} at all these levels.
- **(d) Optional.** For isotropic fields, ℓ₀ as an explicit function of d and of the ratio of spectral moments, via the
  GOE-type representation of the conditional Hessian. No optimization: if this costs more than a page, skip it.
- **(e) Optional.** Balls B(0, R) in place of cubes, if the mean-count and sensitivity steps of (9) transfer (smooth
  boundary, boundary term O(R^{d−1})).

**Why new.**

- *The sheet.* "Explicit levels in d ≥ 3" and "balls" are listed as not covered in the credit for (9), and "explicit levels in
  d ≥ 3" is in "What remains". At present, in d ≥ 3, (9) gives the variance only on unspecified sets of levels of positive
  measure.
- *Closest known results, and how they differ:*
  - [BMM18, Theorem 1.9] gives the exact planar formula c_ES(ℓ) = ∫_ℓ^∞ (p_{m⁺} − p_{s⁻}), with "lower connected" saddles.
    [BMM18, Corollary 1.19] deduces, for isotropic planar fields, that c_ES and c_LS are strictly decreasing for ℓ > √2/λ
    (λ ∈ (0, √2] as defined there).
    This is what the N225 sheet uses for explicit planar levels: in the plane, (9) is essentially [BMM22, Theorem 2.7], with
    [BMM18, Corollary 1.19] for explicit levels of isotropic fields. So, in the plane, only parts (b) and (c) for
    non-isotropic fields are new.
  - [BMM18] write: "We also believe Theorems 1.2, 1.3 and 1.9 could be generalised to higher dimensions ... since some
    of the topological arguments in the proof increase in complexity in higher dimensions ... we do not pursue this
    generalisation here." Theorem M avoids the exact formula: the one-sided Morse inequality suffices for the Dini
    derivative.
  - [BMM20] (arXiv:1905.09759) proves smoothness and monotonicity of the excursion density, in the plane only.
  - [Gay21, Theorems 1.2 and 1.11] (arXiv:2104.05276) gives, by Morse theory, the asymptotics of the component density of
    level sets at level u as u → ∞, with relative error O(e^{−cu²}), in every dimension (and of excursion sets, where that
    density exists). An asymptotic with a relative error carries no information on differences ν(ℓ) − ν(ℓ+δ) for small δ,
    so it gives no monotonicity and no Dini bound. Remark 1.12(4) there even leaves the existence of the excursion constant
    open in higher dimensions.
  - [BMM24] (arXiv:2205.09085; a central limit theorem) and [McA26] (arXiv:2601.04002; quasi-association) contain no
    level-monotonicity statement.
  - [MM25] (arXiv:2501.14707) treat the lattice Gaussian free field (the analogue of α = d − 2), at levels with μ′(ℓ) ≠ 0.
- *Searches (21 December 2026, between 11:08 and 11:24 PT):*
  - Web search on monotonicity in the level, and on derivatives at high levels, of the density of excursion-set components
    in higher dimensions (with the keywords local maxima, saddle points, Morse). Among the results were [BMM18] and [BMM20];
    nothing in d ≥ 3.
  - Web search on excursion-set component densities in higher dimensions via critical points of index d−1 (with the
    authors' names and the years 2024–2025). Among the results were [BMM18] and [BMM24]; none gives a level-monotonicity
    statement in d ≥ 3.
  - arXiv API: abstracts containing "excursion set" and "components" (40 results, many from cosmology). Among the hits,
    [Gay21] was read (Theorems 1.2 and 1.11, Remark 1.12). The abstracts of [McA26], [BMM24], [MW26] and arXiv:2403.03033
    (central limit theorems for the unbounded excursion component) were checked. Nothing else is relevant.
  - OpenAlex works search on excursion-set component densities and monotonicity: no usable reply (recorded, not relied on).
- *Novelty claim.* The Morse inequality and Kac–Rice are standard, and so is the shift step of (9). As far as we can tell,
  new are: strict monotonicity with Dini bounds at all high levels, and hence the variance order R^{2d−α} at explicit
  levels, for d ≥ 3 and for non-isotropic planar fields.
- *Credit to state:* [BMM18, Corollary 1.19] (planar isotropic case, sharper threshold); [BMM22, Theorem 2.7] (planar
  variance); [Gay21] (Morse-theoretic counting at high levels).

**Proof plan.**

- *Step 1 (sign of the jumps, deterministic).*
  - Along the levels ℓ + t, 0 ≤ t ≤ δ, the count N_⋆(R; ℓ+t) changes only at values of stratified critical points (interior
    critical points, and critical points of F restricted to the open faces of the cube, vertices included). This is the
    sensitivity statement of (9) for the constant perturbations u_θ = −θδ.
  - Each boundary stratified critical point changes the count by at most 1 in absolute value: again (9), via (3)'s
    stratified Morse lemmas and multi-point jump lemma.
  - At an interior non-degenerate critical point of index k (as the level decreases), the superlevel set gains a cell of
    dimension d − k. Hence, for the convention of (3) (components contained in the open cube):
    - for N_ES: +1 at maxima (k = d); −1 or 0 at k = d−1; 0 at k ≤ d−2 (a cell of dimension ≥ 2 changes neither π₀ nor
      contact with ∂Q);
    - for N_LS (surgery S^{d−k−1}×D^k → D^{d−k}×S^{k−1} on the level set): +1 at k = d; −1 at k = 0; −1 or 0 at k = d−1;
      0 or +1 at k = 1 (d ≥ 3); 0 at 2 ≤ k ≤ d−2; for d = 2, a saddle gives −1, 0 or +1.
    - In each case, check the effect when one of the components involved touches ∂Q. The listed signs survive.
  - Ties (several critical points at one level) have probability 0 by a two-point Bulinskaya argument. Otherwise, attach the
    cells one at a time, or use the multi-point jump lemma of (3).
  - Consequence:
    - N_ES(ℓ) − N_ES(ℓ+δ) ≥ #max(ℓ, ℓ+δ] − #ind_{d−1}(ℓ, ℓ+δ] − #∂crit(ℓ, ℓ+δ];
    - and the same for N_LS with #ind₀ also subtracted.
- *Step 2 (Kac–Rice).*
  - Take expectations. The interior counts give (2R)^d ∫(p_d − p_{d−1}) (resp. with −p_0).
  - The boundary stratified critical points (all heights) number O(R^{d−1}) in expectation (Kac–Rice on faces, bounded
    densities of ∇_face F and Gaussian moments of the face Hessians).
  - Divide by (2R)^d and let R → ∞. This gives (a) for every δ > 0. No continuity of p_k is needed, since only integrals
    over [ℓ, ℓ+δ] enter.
- *Step 3 (conditional Hessian at high levels).*
  - Stationarity gives E[F ∇F] = 0, E[∂_{ij}F · F] = −Λ_{ij} and E[∂_{ij}F ∂_k F] = 0. Hence, given F(0) = u and ∇F(0) = 0,
    the Hessian is H = −(u/σ²)Λ + Z, where Z is a centred Gaussian symmetric matrix whose law does not depend on u.
  - On {‖Z‖ ≤ uλ_min(Λ)/(2σ²)}, H is negative definite with |det H| ≥ (uλ_min(Λ)/(2σ²))^d. This gives the lower bound for
    p_d.
  - Index 0 or d−1 forces ‖Z‖ ≥ uλ_min(Λ)/σ², which has probability ≤ e^{−cu²} (Gaussian tail of ‖Z‖). With Cauchy–Schwarz
    and E|det H|² ≤ C(1+u)^{2d}, this gives the upper bound in (b). Then (b) follows from (a).
- *Step 4.* Part (c) is item (9) applied at these levels: its hypothesis (D⁺ν_⋆(ℓ) < 0, or one of the other three
  one-sided Dini conditions) is exactly what (b) provides. Part (e): repeat the mean-count and sensitivity steps of (9) for balls.
- *Reused verified machinery:*
  - `targets/longrange-variance-order/constructor_A.md` (mean-count bounds with the R^{d−1} boundary term, the sensitivity
    bound, and the Dini-to-variance step) and its `AUDIT.md` (fixes F1–F3);
  - `targets/whitenoise-variance-lower/` (item (3): genericity, the stratified Morse lemmas of [BMM25], the multi-point jump
    lemma);
  - `targets/whitenoise-longrange/` (item (8): the white-noise class with β > d/2, positivity of ν_⋆).

**Main risk and grade-A fallback.**

- *Risk:*
  - The sign bookkeeping of Step 1 for components touching ∂Q, and the genericity needed for a.s. Morse functions on the
    strata. If q ∈ C³ is not enough for the latter, assume q ∈ C⁴, as in the second half of (9).
  - The result may be judged short. Its value is that it settles the sheet's "explicit levels in d ≥ 3" and replaces
    "positive-measure sets of levels" by "every level beyond ℓ₀".
- *Fallback (grade A):* (a)–(c) for N_ES only (the excursion count has the simplest jump structure), then N_LS.

**Notes for a level-1 blind reconstruction (claims only).**

- M1: along the levels ℓ + t the counts N_ES, N_LS of (3) jump only at stratified critical values. The signs at interior
  critical points are those of Step 1, and each boundary stratified critical point contributes at most 1 in absolute value.
- M2: E #{interior critical points of index k with heights in I} = (2R)^d ∫_I p_k; the expected number of boundary
  stratified critical points is O(R^{d−1}).
- M3: Theorem M(a).
- M4: the conditional law of the Hessian, H = −(u/σ²)Λ + Z, and the bounds of Theorem M(b) on p_d, p_{d−1}, p_0.
- M5: Theorem M(b): strict decrease with D⁺ν_⋆ < 0 on [ℓ₀, ∞), and the symmetric statement for N_LS.
- M6: Theorem M(c), including the example q = (1+|x|²)^{−β/2}.
- M7 (if attempted): Theorem M(e) (balls).

**Grade:** A.

---

### Rank 2. N095(b): the upper tail for band-limited ensembles on the round sphere (fallback: flat tori)

- **Problem and sheet.** N095, `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`: the "Still open"
  clause "for the band-limited ensembles of (19): the upper tail, ..." (line 815 of the 928-line version).
- **Proposed folder:** `bandlimited-upper-tail`. **Sheet item:** N095 (23).

**Setting.**

- m ≥ 2, S^m ⊂ ℝ^{m+1} the round unit sphere, V = 0, and 0 ≤ α < 1. H_ℓ is the space of spherical harmonics of degree ℓ
  (eigenvalue ℓ(ℓ+m−1)), with a real orthonormal basis (Y_{ℓ,k})_k.
- f_T := Σ_{α²T² ≤ ℓ(ℓ+m−1) ≤ T²} Σ_k ξ_{ℓ,k}Y_{ℓ,k}, with ξ_{ℓ,k} i.i.d. N(0,1). This is the band-limited ensemble of N095 (19)
  for (M, g) = S^m and V = 0. Let D_T be the number of terms; D_T ≍ T^m.
- N(f_T) is the number of components of Z(f_T), and N^{≥δ}(f_T) the number of those of diameter ≥ δ/T.
- ν_α is the Nazarov–Sodin constant of the limit field (spectral measure: normalized Lebesgue measure on {α ≤ |ξ| ≤ 1}), so
  E N(f_T) = (ν_α + o(1)) vol(S^m) T^m [NS16].

**Theorem B_S.** For every ε > 0 and δ ∈ (0, 1] there are c, C > 0 such that, for all T ≥ 1:

- P{N(f_T) > (ν_α + ε) vol(S^m) T^m} ≤ C e^{−cT};
- P{N^{≥δ}(f_T) > (ν_α + ε) vol(S^m) T^m} ≤ C e^{−cT^{m/(m−1)}} (the natural speed T² when m = 2).
- With (19) (lower tail at speed D_T ≍ T^m), N(f_T) concentrates at speed T in both directions. The same holds for nodal
  domains, since Ω = N + 1 on S^m (m ≥ 2).

**Theorem B_T (fallback).** Let 𝕋^m = ℝ^m/2πℤ^m, 0 < α < 1, and Λ_L = {k ∈ ℤ^m : αL ≤ |k| ≤ L}: the band-limited ensembles of
(19) on flat tori with V = 0 (annular cutoffs). Then the bounds of Theorem B_S hold with L in place of T and V_L = (2πL)^m in
place of vol(S^m)T^m. The proof is that of (14) with B = {α ≤ |ξ| ≤ 1}.

**Why new.**

- *The sheet.* The upper tail for the band-limited ensembles of (19) is listed as open. [NS16, §1.6.3] record that they
  "were unable to prove the exponential concentration for other ensembles", the difficulty being small components, which
  eigenfunctions do not have.
- *Closest known results, and how they differ:*
  - eigenfunctions: [NS09] (S²), Rozenshein [Roz] (arithmetic random waves on tori) and [Pri26] (including the planar random wave
    on growing balls); these rely on the absence of small components, which fails for band-limited ensembles;
  - item (10) (Kostlan on S^m: Gaussian kernel decay at scale n^{−1/2});
  - item (14) (trigonometric ensembles on 𝕋^m, cube and ball cutoffs only; the annulus is not covered as stated);
  - item (19) (lower tail only);
  - [MW26, Theorems 1.4–1.5]: volume concentration of the giant component of excursion sets for band-limited ensembles on S²
    (a different functional). Their §3.3 uses a moving-average representation of band-limited ensembles on S² with a
    truncated exact kernel, which decays slowly (as recorded in the credit for (13)); (S_S) below uses a smooth multiplier
    instead, as (13) and (14) do on tori;
  - [McA26]: Euclidean fields with fast decay.
  - None bounds the upper tail of the component count of band-limited ensembles on S^m, or on 𝕋^m with an annular cutoff.
- *Searches (21 December 2026, between 11:08 and 11:24 PT):*
  - Web search on exponential concentration, and upper tails, of the number of nodal components of band-limited Gaussian
    functions (spherical harmonics of degree at most T) on the sphere. Among the results were [Pri26], [NS09], [NS16] and
    [NS20]; none gives an upper tail for α < 1.
  - Web search on upper deviation probabilities of nodal component counts of band-limited functions on the sphere. Among the
    results were [NS09], [Pri26], [NS20] and [MW26].
  - arXiv API: abstracts containing "nodal" and "band-limited" (all 10 results, four from physics). The others concern nodal
    length and volume, directions of nodal components, the volume distribution of nodal domains (Beliaev–Wigman,
    arXiv:1606.05766) and topologies of nodal sets; no tail bound for the component count.
  - OpenAlex works search on concentration of nodal components of band-limited functions: no usable reply (recorded, not
    relied on).
- *Novelty claim.* Theorem B_S is new as far as we can tell. Theorem B_T is new as stated but close to (14); say so on the
  sheet. No new probabilistic method: it is the architecture of (10) with the decay-free tools of (14).

**Proof plan** (the proof of (10) on S^m, `targets/kostlan-upper-tail/constructor_A.md` ([KU]), with every use of covariance
decay replaced as in (14), `targets/trig-upper-tail/constructor_A.md`).

- *(S_S) Smooth split and finite range* (analogue of Lemma S).
  - Let A := (Δ + ((m−1)/2)²)^{1/2}, so A = ℓ + (m−1)/2 on H_ℓ. Fix an even ψ_ω ∈ C^∞ with 0 ≤ ψ_ω ≤ 1, ψ_ω = 1 on
    [α + 2ω, 1 − 2ω] (on [0, 1 − 2ω] if α = 0), and support in [α + ω, 1 − ω] (in [−1 + ω, 1 − ω] if α = 0).
  - Write f_T = f_b + S with f_b := ψ_ω(A/T)W (W white noise on S^m) and S an independent shell, both with independent
    coefficients in the basis (Y_{ℓ,k}). S has variance ≲ ω.
  - The kernel q_T of ψ_ω(A/T) satisfies |∂_x^a ∂_y^b q_T(x, y)| ≤ C_N T^{m+|a|+|b|}(1 + T d(x, y))^{−N}, uniformly up to the
    antipode. Proof route: ψ_ω(A/T) = (T/π)∫₀^∞ ψ̂_ω(Tt) cos(tA) dt, with finite propagation speed for cos(tA). The part
    |t| ≥ c is a function g_T(A) with |g_T(λ)| ≤ C_N T^{−N}(1+λ)^{−N}. So the antipodal refocusing of the wave group
    (e^{2πiA} = e^{iπ(m−1)}) costs O(T^{−N}).
  - Truncating q_T at distance ρ/T gives a finite-range field F_ρ, with a remainder that is small in C^k uniformly in T, as in
    Lemma S(d)–(e).
- *(Q_S) Complex suprema without decay* (analogue of Lemma Q).
  - f_T extends holomorphically to S^m_ℂ = {z ∈ ℂ^{m+1} : Σ z_j² = 1}. Let U_τ = {z ∈ S^m_ℂ : |Im z| ≤ τ}, with an
    SO(m+1)-invariant measure μ.
  - Each H_ℓ is absolutely irreducible for SO(m+1) (m ≥ 2). So, by Schur's lemma, Φ_U(f) = ∫_U |f|² dμ is diagonal over
    degrees in the coefficients, with entries c_ℓ(τ) = |S^m|^{−1}∫_{U_τ} G_ℓ(Σ_j|z_j|²) dμ, where G_ℓ is the Gegenbauer
    polynomial normalized by G_ℓ(1) = 1.
  - On U_τ, Σ|z_j|² = cosh 2s with sinh s ≤ τ, and G_ℓ(cosh θ) ≤ e^{ℓθ} by Laplace's integral. Hence
    c_ℓ(τ) ≤ e^{2ℓτ} μ(U_τ)/|S^m|. For τ = ρ/T and ℓ ≤ T, after normalizing the variance to 1 and rescaling charts by T, the
    entries are O_ρ(1) (because D_T ≍ T^m).
  - Then the Chernoff bound of Lemma Q and Corollaries Q4–Q5 follow in chart polydiscs, by sub-mean-value and the domination
    B_U ⪯ B_{U_τ} of the form over a union U of polydiscs by the tube form (traces O(#polydiscs), operator norm O(1)).
- *(D_S) Joint densities at separated points* (analogue of Lemma D). Use the fixed auxiliary split ω* = ¼; the diagonal
  blocks are uniform by rotation invariance, and the off-diagonal blocks are bounded with (S_S), the Schur test, packing on
  S^m at scale 1/T, and Weyl's inequality.
- *(M_S) Means and one-cell estimates.*
  - The means come from [NS16, Theorem 3], whose local-limit hypotheses hold by `targets/bandlimited-variance/constructor_A.md`
    Lemma 2.4, with the analogue of Lemma M of (14) (means of tile counts, by packing).
  - The one-cell estimates (analogue of Lemma B of (14), uniform Bulinskaya) use the same uniform C^k local limits and (D_S).
- *Charts and faces (m ≥ 3).* Use real-analytic charts of S^m, and the chart and recursion bookkeeping of (22)
  (`targets/algebraic-upper-tail/constructor_A.md` §§3, 13). Densities of restricted fields are sub-vectors of (F, ∇F) after the
  linear chart map (remark 2 after Lemma D of (14)).
- *Assembly.* Follow [KU] §§9–12 (the decomposition, Theorem A₊, Theorem B′_K, and Part III for m ≥ 3), with Q4, Q5 and
  (D_S) in place of Lemma N and Propositions E_K and J_K, as in the table of §16 of (14).
- *Fallback B_T.* Check (14) line by line with B the annulus:
  - ψ_ω = 1 on {α + 2ω ≤ |ξ| ≤ 1 − 2ω}, with support in {α + ω ≤ |ξ| ≤ 1 − ω}; Lemma S(f) for a difference of two balls;
  - Lemma D with ψ = 1 on an open set; Lemma Q unchanged; NS16 tameness for the annulus;
  - flat faces unchanged.

**Main risk and grade-A fallback.**

- *Risks:*
  - time: a transplant of three verified proofs within the constructor window;
  - the kernel bound of (S_S) uniformly near the antipode;
  - the m ≥ 3 face recursion in curved charts with the decay-free tools (in (14) the faces are flat).
- *Fallbacks:*
  - (A) Theorem B_T (annular cutoffs on flat tori), which is almost verbatim (14);
  - (A−) Theorem B_S for m = 2 only (Theorem A and B′ analogues; no faces).
  - The constructor should write B_T first (short), then B_S for m = 2, then m ≥ 3.

**Notes for a level-1 blind reconstruction (claims only).**

- B1: the split f_T = ψ_ω(A/T)W + S (independent; shell variance ≲ ω), with the kernel bound for ψ_ω(A/T) uniform up to the
  antipode, and the finite-range truncation.
- B2: the tube form ∫_{U_τ}|f|² dμ is diagonal over degrees, with entries ≤ e^{2ℓτ}μ(U_τ)/|S^m|; hence joint exponential
  tails for complex suprema on separated chart polydiscs of size ≍ 1/T.
- B3: a uniform lower bound on the smallest eigenvalue of the covariance of (F, ∇F) at points pairwise ≥ D_*/T apart.
- B4: the mean (ν_α + o(1)) vol(S^m)T^m and the one-cell estimates.
- B5: Theorem B_S for m = 2; B6: Theorem B_S for m ≥ 3; B7: Theorem B_T.

**Grade:** B for B_S in every dimension; A− for m = 2; A for the fallback B_T.

## Rejected (one line each)

1. N095 (22) clause, the natural speed d^{m/2} for large components of real algebraic ensembles (m ≥ 3): needs the missing
   Lemma U_X^{(k)} (`targets/algebraic-upper-tail/constructor_A.md` 13.10), which is open.
2. R4 on general closed manifolds: no complexification for smooth metrics and no symmetry to diagonalize the tube form; the
   route of (22) needs summable decay, which band-limited kernels lack.
3. N095 (19), optimality of D_T for 0 < α < 1: as in the twelfth pass (a stable low-count configuration at cost O(D_T) is
   needed, but every function in these ensembles changes sign). Windows of bounded width: not scoped.
4. N225 (9), α ≥ 2: the mean-count bounds are accurate only to O(R^{d−1}), and making the boundary term Lipschitz in the level
   with constant O(R^{d−1}) needs decay of arm events (sharpness at high levels for long-range fields; a path union bound fails
   for α < d). See Reserve R2.
5. N225 (9), nodal level of N_LS: ν_LS is even, so a first-order shift gives nothing. A second-order shift needs
   |ν_LS(δ) − ν_LS(0)| ≥ cδ², which is unknown, and would give only R^{2d−2α}, which beats R^d only for α < d/2.
6. N225 Q5, the order of Var N for the random plane wave, and its upper tail at ℓ ≠ 0: research-level (as on the sheet).
7. N196:
   - Borel matchings for {t^{±1}, (e₁t)^{±1}} need a new idea: item (8) covers only generating sets whose odd elements
     generate a subgroup of infinite index;
   - for BS(1,2) with {a^{±1}, t^{±1}}, the t-edges alone give no FIID matching (t shifts the line ⟨t⟩ by one step and swaps
     its two perfect matchings, while the Bernoulli shift is ergodic under t²), so a new mechanism is needed;
   - the n ≥ 4 analogues were not scoped in time.
8. N095 (20) clause for oscillating long-range kernels such as cos(η·x)(1+|x|²)^{−β/2}: this should follow from Theorem S(a)
   of the in-flight `spike-lower-tail` together with (20), once that target is verified. A sheet remark, not a target.
9. N095, the upper tail outside every Gevrey class:
   - without analyticity, per-cell exponential moments are unknown;
   - Cameron–Martin and small-ball constructions give lower bounds for the upper-tail probability only at volume speed,
     because their cost grows with the number of components created, so no heavy-tail counterexample either;
   - neither direction is short.
10. N092 and N095 (21), the upper tail for single clusters with non-constant V: no nodal-length or Faber–Krahn bounds, and
    the tube form of a cluster is not diagonal (no symmetry).
11. N094, a central limit theorem for N_d: needs a martingale or chaos CLT for non-local counts on manifolds; long.
12. Outside the block: N089, N096, N064, N066, N162, N191, N125, N100, N051/N052, N141/N142, N047, N144/N145, N129/N234,
    N138: research-level cores, as recorded in the twelfth pass; nothing verified since changes this.
13. Excluded by the brief: N032, N038, N063, N086, N122, N169, N186, N197, N200, N201, N213. In flight: `spike-lower-tail`,
    `bandlimited-variance-upper`, `algebraic-variance-limit`, `dini-threshold`.

## Reserves

- **R1.** If rank 2 is split between two constructors: constructor A on B_S (sphere), constructor B on B_T (torus annulus,
  short). The two are independent.
- **R2. N225 (9) for 2 ≤ α < d at very high levels (grade C).** It would follow from two inputs:
  - (i) exponential decay of connection probabilities of {F ≥ ℓ} for ℓ ≥ ℓ₁, for these long-range fields (multi-scale
    renormalization; a path union bound is not enough);
  - (ii) a Russo-type formula for the level derivative of boundary-exit events.
  - Together they make the boundary term of the mean count Lipschitz in ℓ with constant O(R^{d−1}), which removes α < 2 from
    the shift step of (9) at these levels.
- **R3.** Theorem M(d) (explicit thresholds for isotropic fields), only if rank 1 finishes early, without optimization.
- **R4.** The twelfth-pass reserve R3 (N145 gap case) remains grade C.

## References cited above

- [BMM18] D. Beliaev, M. McAuley, S. Muirhead, On the number of excursion sets of planar Gaussian fields, Probab. Theory
  Related Fields 178 (2020), 655–698; arXiv:1807.10209.
- [BMM20] D. Beliaev, M. McAuley, S. Muirhead, Smoothness and monotonicity of the excursion set density of planar Gaussian
  fields, Electron. J. Probab. 25 (2020); arXiv:1905.09759.
- [BMM22] D. Beliaev, M. McAuley, S. Muirhead, Fluctuations of the number of excursion sets of planar Gaussian fields,
  Probab. Math. Phys. 3 (2022), 105–144; arXiv:1908.10708.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, A central limit theorem for the number of excursion set components of Gaussian
  fields, Ann. Probab. 52 (2024), 882–922; arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, A covariance formula for the number of excursion set components of Gaussian
  fields and applications, Ann. Inst. H. Poincaré Probab. Statist. 61 (2025), 713–745; arXiv:2303.07823.
- [Gay21] D. Gayet, Asymptotic topology of excursion and nodal sets of Gaussian random fields, arXiv:2104.05276.
- [McA26] M. McAuley, Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association,
  arXiv:2601.04002.
- [MM25] M. McAuley, S. Muirhead, Limit theorems for the number of sign and level-set clusters of the Gaussian free field,
  arXiv:2501.14707 (v2, 2026).
- [MW26] S. Muirhead, I. Wigman, The giant component of excursion sets of spherical Gaussian ensembles: existence,
  uniqueness, and volume concentration, Probab. Theory Related Fields 194 (2026), 2099–2172; arXiv:2406.09659.
- [NS09] F. Nazarov, M. Sodin, On the number of nodal domains of random spherical harmonics, Amer. J. Math. 131 (2009),
  1337–1357; arXiv:0706.2409.
- [NS16] F. Nazarov, M. Sodin, Asymptotic laws for the spatial distribution and the number of connected components of zero
  sets of Gaussian random functions, J. Math. Phys. Anal. Geom. 12 (2016), 205–278; arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, Fluctuations in the number of nodal domains, J. Math. Phys. 61 (2020), 123302;
  arXiv:2006.07730.
- [Pri26] M. E. Lakshmi Priya, Concentration for the nodal component count of Gaussian Laplace eigenfunctions, Ann. Inst.
  Henri Poincaré Probab. Stat. 62 (2026), 1926–1968; arXiv:2012.10302.
- [Roz] Y. Rozenshein, The number of nodal components of arithmetic random waves (as cited on the N095 sheet).
- Downloaded material is in `/tmp/thirteenth/` (BMM18 and BMM20 page texts, Gayet's PDF and text, the [MW26] page text,
  arXiv API XML, empty OpenAlex replies); nothing was saved in the repository.
