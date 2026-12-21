# Sixth-pass candidates (planning note, 2026-12-21 00:02–00:28 PST)

**Scope.** Up to six new attack candidates for the rest of the continuation run (the run ends at 19:05 PT on Mon Dec 21,
2026). A constructor must finish in about 4–5 hours, leaving time for a hostile audit and a blind reconstruction, so the
target is grade A (about 3 hours for a strong constructor). A candidate is a precise sub-question whose proof would be a
genuine, new partial result:
- a natural special case;
- a weaker but nontrivial bound;
- one direction of an equivalence;
- a sharp counterexample to a natural strengthening;
- a reduction with real proved content;
- for a half-disk problem: the next natural step beyond our verified partial result.

Precedents (STATE.md): N100 (localizing a known theorem); N196 (wallpaper groups, then the (Z/2)²-quotient criterion);
N095 and N096 (transplanting a verified proof to a neighbouring ensemble).

**Pool.** Every half or red entry of `problems.yaml` (half = `progress: partial`, 67 entries; red = no `progress` and
`literature_status` not SOLVED, 81 entries, plus N023 with `progress: none`), excluding:
- in flight: N052, N094, N225, N143, N144, N145, N116, N162;
- the famous list of `FOURTH_PASS_CANDIDATES.md`;
- problems whose only solution claim is an unrefereed AI-assisted manuscript (`catalog/recheck/LOG.md` and the batch
  files): N020, N021, N032 (pointwise question), N038, N040, N063, N084, N086, N122, N169, N186, N194, N197, N199, N200,
  N201, N202, N206, N212, N213, N227 (and N230 and N215, see the rejections);
- constant-only questions (owner directive);
- the fifth pass's rejections, unless a concrete new angle is named.

The half-disk entries were not covered by the fifth pass and are the main new ground.

**Sources read (budget about 60 minutes; skimmed; nothing below is proved).**
- `targets/ROLES.md`, `STATE.md` (top section), `targets/FIFTH_PASS_CANDIDATES.md`, `targets/FOURTH_PASS_CANDIDATES.md`.
- `problems.yaml` (status fields of every entry) and `catalog/recheck/LOG.md`.
- The "Our progress" section of every half sheet (all 67, skimmed). Closer reads of N023, N029, N047, N053, N055, N060,
  N062, N066, N067, N069, N095, N108, N114, N130, N134, N147, N180, N187, N196. The open paragraphs of N064, N068, N076,
  N080, N082, N083, N099, N100, N112, N125, N141, N161, N210, N215, N218, N223, N230, N233, N235.
- For the top candidates only: `targets/basin-tails/NOTE.md`; `targets/gef-basins/NOTE.md`, plus a search of its
  constructor files for any tail result on M; `targets/fiid-matchings/constructor_C.md` §9 and a search of
  `targets/fiid-matchings/AUDIT.md`; `targets/nonsmooth-decay/NOTE.md` and a search of its constructor and audit files;
  the file list of `targets/nodal-concentration-bf/`.
- The open-problem sections of `paper/gef-basins/main.tex`, `paper/nodal-concentration-bf/main.tex` and
  `paper/riesz-max-principle/main.tex` (for ranks 1–3). They confirm all three candidates; the findings are folded into
  the sections below.
- Not read: most `AUDIT.md` files in full, the paper abstracts and open-problem sections for the other half entries, and
  no external paper. Every "open" claim below therefore means "open according to our sheet, paper and target files", not
  "checked against the current literature". Each candidate names the papers the constructor must read first.

**Honest summary.** The half-disk pool is thinner than its size suggests. Most "Still open" items on half sheets are one
of three things: the original question (hard), a sharp-constant question (excluded), or an item that our own passes have
already called research-level. Five candidates survive.
- Two are genuine grade-A transplants of verified repository proofs: N067(b) reuses the verified N066 tail bounds, and
  N095(b) reuses the verified planar lower-tail theorem (1) of N095.
- One (N047 on round spheres, 1 < s < 2) is a conformal reduction to a published theorem (ENV14). Its growth lemma seems
  to follow from a short fractional-Laplacian duality argument, sketched in its section and still to be checked. The
  remaining risk is the measure class in ENV14.
- Two are grade B with a real chance of stalling: N196 (the two smallest open groups named by our own constructor) and
  N180 (the C^{1,α} threshold that our own audit named).

The red pool gave nothing better. The red entries not already excluded are famous, AI-claim-only, constant-only, or were
rejected by the fifth pass, and I found no new angle on those rejections. I stop at five rather than pad the list. If only
two constructors are free, launch ranks 1 and 2.

**Difficulty.** A = about 3 hours for a strong constructor (a transplant, or a short new argument on top of verified or
published results); B = about a day (a new idea is needed at one identified step); C = longer, or unclear.

## Ranked list

| rank | id | sub-question (short) | disk move if it works | difficulty |
|---|---|---|---|---|
| 1 | N067(b) | Tails of M (number of basins at a typical maximum of the GEF potential): exp(−½N² log N − CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N (log N)^{3/2}), transplanting the verified N066 bounds | half → half, stronger (first result on part (b)) | A |
| 2 | N095(b) | Kostlan's ensemble on S^m: P{N(f_n) < (ν_BF − ε) vol(S^m) n^{m/2}} ≤ C e^{−c n^{m/2}}, the lower tail at the optimal speed, transplanting the verified planar theorem (1) | half → half, stronger (first result on part (b)) | A/B |
| 3 | N047 | Maximum principle for μ = f dσ on a round sphere in R³ for 1 < s < 2 (and on round m-spheres for m−1 < s < m), by stereographic projection, ENV14 and the normal-component identity | half → half, stronger (extends (D) from s = 1 to 1 < s < 2) | A/B |
| 4 | N196 | FIID perfect matching of Cay(Γ, {t^{±1}, e₁^{±1}}) for the tricosm and hexacosm groups Γ = Z² ⋊_ρ Z (then all their Cayley graphs), completing the closed flat 3-manifold groups | half → half, stronger | B |
| 5 | N180 | The C^{1,α} threshold: a non-Lipschitz bounded decaying solution with 𝒢 ∈ C^{1,α}, or Lipschitz regularity of every bounded solution when 𝒢 ∈ C^{1,α} | half → half, stronger | B |

## 1. N067(b): tails of the number of basins at a typical local maximum

**Sub-question.** Let f be the Gaussian entire function, U = log|f| − |z|²/2, and M the number of basins of zeros (for the
gradient flow of U) whose closures contain a typical local maximum of U (Palm measure P⁰ at the local maxima, intensity
1/(3π)). Prove that there are absolute c, C > 0 with

  exp(−½N² log N − CN²) ≤ P⁰{M ≥ N} ≤ C exp(−c√N (log N)^{3/2})   for all N ≥ 3

(constants not chased; any two-sided bound of this shape is the target).

**Why open (and not covered).**
- Sheet `problems/N067-*/problem.tex`: part (b), the source's remark "It is also interesting to look at the decay of the
  tails of M", "remains open; nothing is proved there". Only numerics exist: E⁰M ≈ 7.922 and P(M > 20) = 7.1e-4
  (`targets/gef-basins/NOTE.md`, line 111).
- `targets/gef-basins/NOTE.md` lists tails only as optional item C6, for N_z, which became N066. A search of
  `targets/gef-basins/constructor_*.md` finds no tail result for M.
- The sister question for N_z (N066) is verified two-sided: exp(−½N² log N − 4N²) ≤ P(N₀ ≥ N) ≤ C exp(−c√N (log N)^{3/2})
  (`targets/basin-tails/NOTE.md`, lines 72–87). The same two mechanisms should transfer.
- `paper/gef-basins/main.tex`, §"Open problems", subsection "Tails": "For M, Nazarov, Sodin and Volberg suggest that a
  lower bound may come from perturbations of z^n − 1, and the simulated tail of M is indeed much heavier than that of N."
  So the source itself points to the star configuration below. The heavier simulated tail also means that the star's
  lower bound is probably far from the truth; it is still the first rigorous bound.

**Route.**
- *Upper bound.* If M(p) ≥ N, then N disjoint basins, each of area exactly π (NSV07, Theorem 1.2), have p in their
  closures. If all had diameter < √N/2, they would lie in B(p, √N/2), of area πN/4 < Nπ. So some basin whose closure meets
  the unit square Q around p has diameter ≥ √N/2. The long-gradient-curve theorem (NSV07, Theorem 1.4) bounds the
  probability of this by C exp(−c√N (log N)^{3/2}), exactly as in N066's Theorem U (`targets/basin-tails/constructor_A.md`
  §2). Palm conversion: P⁰{M ≥ N} = 3π E #{maxima p ∈ Q : M(p) ≥ N} ≤ 3π (E[#maxima in Q]²)^{1/2} P(A)^{1/2}, where A is
  the long-basin event. This needs a finite second moment for the number of critical points in Q (Kac–Rice; cite or
  prove).
- *Lower bound.* Use a robust "star": g(w) = w^N − r^N with r ≍ 1/2. At w = 0, U_g = log|g| − |w|²/2 has a nondegenerate
  maximum for N ≥ 3 (Hessian −I). By symmetry, there are N saddles on the rays arg w = (2k+1)π/N; my estimate puts them at
  radius r(r²/N)^{1/(N−2)} = r(1 − O(log N/N)). Each saddle is joined to 0 by an ascending separatrix, and the N sectors at
  0 lie in the basins of the N distinct zeros r e^{2πik/N}. So M(0) ≥ N. Then:
  - certify the structure with a margin, as was done for N066's flower g = w(w^N − 2^{−N}) (perturbation radius
    2^{−N−1}/(100N));
  - prove robustness under sup-norm-small perturbations on a disc;
  - apply the audited GEF small-ball estimate (cost exp(−½N² log N − O(N²)) for a degree-N polynomial);
  - Palm: P⁰{M ≥ N} ≥ 3π P(some maximum in Q has M ≥ N).
- *Reuse.* `targets/basin-tails/constructor_A.md` (Theorem U, the flower certification, the small-ball estimate) and the
  Palm and measurability framework for M in `targets/gef-basins/constructor_A2.md` (S9) and Theorem B. The certification
  methods of `paper/gef-basins` (section "robust") apply to any configuration certified on {sup_{|z|≤R}|f − g| ≤ ε}.

**Risks.**
- Robustness of "this sector at 0 lies in the basin of zero k": it needs uniform control of the descending flow from a
  neighbourhood of 0 to the zero. N066 certified the analogous statement for the flower's saddles; adapt that, do not
  redo it.
- The saddles sit at distance about r·log N/N from the ring of zeros, which is comparable to the zero spacing 2πr/N. The
  certification margins must be checked, not assumed; the flower faced the same geometry.
- Novelty: low risk. Read NSV07 (§1 remarks), Douglas–Shiffman–Zelditch on critical points of Gaussian holomorphic
  sections, Abreu 2022 (Remark 6), and the literature notes in `targets/basin-tails/` and `targets/gef-basins/`
  (`literature.md`) for any tail statement on M.
- Value: modest (a transplant), but it answers the source's remark at the same level as our N066 answer.

**Grade.** A. The upper bound is about a page given N066. The lower bound is a re-certification of one polynomial
configuration with the N066 machinery.

## 2. N095(b): Kostlan's ensemble, lower tail at the optimal speed

**Sub-question.** Let f_n be Kostlan's ensemble of degree n on S^m (centred Gaussian, E f_n(x)f_n(y) = (x·y)^n), N(f_n)
the number of connected components of its zero set, and ν_BF the Nazarov–Sodin constant of the Bargmann–Fock field on R^m
with covariance e^{−|u−v|²/2}, normalized so that E N(f_n) = (ν_BF + o(1)) vol(S^m) n^{m/2} (NS16; check the normalization).
Prove: for every ε > 0 there are c, C > 0, depending on m and ε, with

  P{N(f_n) < (ν_BF − ε) vol(S^m) n^{m/2}} ≤ C exp(−c n^{m/2}).

Do m = 2 first if the general case is slow; the planar ingredients are dimension-free.

**Why open (and not covered).**
- Sheet `problems/N095-*/problem.tex`: the verified theorem (1) gives the lower tail at the optimal speed (area) for planar
  fields F = q*W under (W1)–(W3). Part (b) is "not addressed": "Kostlan's ensemble on S^m (natural rate e^{−cn^{m/2}})
  and the trigonometric ensemble on the torus, for which even the lower tail at this rate is open".
- The second pass on N095 (`targets/nodal-concentration-bf/constructor_B.md`, Dec 21) worked on the planar upper tail and
  large components, not on part (b).
- McAuley (arXiv:2601.04002), quoted on the sheet, records only weaker rates for ensembles other than eigenfunctions.
- `paper/nodal-concentration-bf/main.tex`, §"Open problems" (2):
  - the best known Kostlan lower tail is c₁ exp(−c₂ n^{m/(m+2)}) (BMR20, for super-additive topological counts, among them
    the number of nodal components). The target exp(−c n^{m/2}) improves the exponent; for m = 2 it goes from √n to n;
  - "The white-noise representation with a finite-range truncation used in Section [lower] is not available for these
    ensembles in the same form." This is exactly the step that steps 1–2 below supply.

**Route.** Transplant the proof of (1) (`targets/nodal-concentration-bf/constructor_A.md`).
1. White-noise representation. f(x) = ∫_{C^{m+1}} (x·z̄)^n dW_C(z), against the complex white noise of the Gaussian
   measure, gives E f(x) f̄(y) = n!(x·y)^n and E f(x)f(y) = 0, so √(2/n!) Re f is Kostlan. Alternatively take the
   Funk–Hecke square root of the covariance: a zonal kernel with Gaussian decay at angular scale n^{−1/2}.
2. Finite-range truncation at angular scale r/√n. In the complex representation, write z = a + ib, M = aaᵀ + bbᵀ (so
   |x·z̄|² = xᵀMx), let ℓ(z) be the top eigenvector of M, and keep the part with dist(x, ±ℓ(z)) ≤ r/√n. Points x and y
   with dist(x, ±y) > 2r/√n then use disjoint sets of z, so the truncated field has finite range, and its real part
   inherits this. The remainder must have variance, and the derivative norms needed for Morrey's inequality, at most
   e^{−cr²}, uniformly in n.
   - Heuristic for the remainder bound (to be made rigorous). The variance n! at x comes from the tilted law
     |x·z̄|^{2n}e^{−|z|²}, under which z = wx + ζ with |w|² ≈ n and ζ ⊥ x a standard Gaussian of size O(1).
   - Then M has one eigenvalue ≈ |w|² ≍ n and the other O(1). So ℓ(z) is within O(|ζ|/√n) of x, and the excluded part
     has tilted mass about P(|ζ| ≳ r) ≈ e^{−cr²}.
   - The degenerate z with nearly equal eigenvalues, where xᵀMx concentrates on a great circle instead of at ±ℓ(z), carry
     negligible tilted mass. Check this.
3. Work on RP^m: the antipodal symmetry f(−x) = (−1)^n f(x) makes the zero set symmetric. Or work on hemispheres.
4. Expected truncated count per cell: the local limit to Bargmann–Fock (NS16), plus the Kostlan-to-BF local-limit lemmas
   being written for N094 in `targets/kostlan-variance/`.
5. Tile S^m by cells of diameter ≍ R₀/√n with a bounded colouring, so that same-colour cells are at distance at least
   2r/√n. The flow-box stability lemma carries over verbatim (on a cell with no point where |F_r| ≤ μ and |∇F_r| ≤ μ, and
   with sup|G_r| < μ, distinct components of the truncated zero set stay distinct). So do Hoeffding over colour classes
   and Borell–TIS for the number of cells with a large remainder. All three are local and dimension-free.
- *By-product.* For m ≥ 3 the constructor needs the R^m version of (1) anyway: speed R^m for q*W with enough derivatives
  of q in L² and |q(x)| ≤ A(1 + |x|)^{−β}, β > m. That is open problem (3) of `paper/nodal-concentration-bf` ("we expect
  ... we have not written out these extensions"). Record it if it is written out along the way.
- *Stretch (grade B, a separate launch).* The upper tail, by transplanting (5): Jensen's formula along edges, low-degree
  approximation (native to Kostlan), Borell–TIS for the complexified field. The natural speed is to be determined (√n for
  m = 2, by analogy with speed R for area R²).

**Risks.**
- Novelty: moderate. Our own paper's open-problem list (2) already surveyed this and records BMR20's n^{m/(m+2)} as the
  best rate, but a 2025–26 paper could have closed the gap. Before writing anything, read the Kostlan sections of
  Beliaev–Muirhead–Rivera (Ann. Probab. 48 (2020)), Nazarov–Sodin (2009, spherical harmonics; 2016), Gayet–Welschinger (barrier method), Diatta–Lerario (low-degree
  approximation of Kostlan polynomials), Ancona, Letendre, Rivera–Vanneuville and Muirhead–Vanneuville (Bargmann–Fock
  percolation), and McAuley 2026.
  - If an e^{−cn^{m/2}} lower tail for Kostlan is already stated, drop the candidate.
  - If it is stated only for m = 2, keep m ≥ 3.
- Uniformity in n of the remainder bounds (Gaussian decay of the localized kernel, and the derivative norms for Morrey).
  This is the only step with real work.
- Boundary effects of counting components inside cells: handled in the planar proof by counting components contained in a
  cell. The same works on S^m, but re-check the bookkeeping for the global count N(f_n).

**Grade.** A/B: A if the white-noise truncation estimates are routine, B if the localization of the complex representation
needs real effort.

## 3. N047: the maximum principle on round spheres for 1 < s < 2

**Sub-question.** Let S ⊂ R³ be a round sphere, 1 < s < 2, f ≥ 0 continuous on S with f ≢ 0, and μ = f dσ. Prove that
sup_{R³}|R^sμ| ≤ C(s) sup_{supp μ}|R^sμ|. The natural generalization: round m-spheres in R^d (2 ≤ m ≤ d−1) with
m−1 < s < m.

**Why open (and not covered).** Sheet `problems/N047-*/problem.tex` has three verified items:
- (A) planar measures for m−1 ≤ s < m, via ENV14 in the plane and the Caffarelli–Silvestre extension off the plane;
- (D) round spheres for s = 1 only (constant 19.2; the normal component is constant on S; θ_μ ≤ 4 sup);
- (E) the density form: sup_{R^d}|R^sμ| ≤ sup_{supp μ}|R^sμ| + C₁θ_μ.

The sheet's open list includes "the maximum principle on round spheres for 1 < s < 2". It is the paper's own Question
(`paper/riesz-max-principle/main.tex`, §"Open problems and missing lemmas", the question labelled q:sphere), which also
records the identity x·R^sμ(x) = −½∫|y − x|^{1−s} dμ(y) on the unit sphere. No continuation-run activity in
`targets/riesz-max-principle/`.

**Route.** By (E), it suffices to prove θ_μ ≤ C Λ, where Λ = sup_{supp μ}|R^sμ|. Normalize S to the unit sphere.
1. *Normal component.* For x, y ∈ S, (y − x)·x = −|x − y|²/2, so the normal component of R^sμ(x) is
   −½U(x), with U(x) = ∫|x − y|^{1−s} dμ(y). Hence U ≤ 2Λ on supp μ. Since |x − y| ≤ 2, this gives μ(S) ≤ 2^s Λ, which
   handles the scales r ≳ 1. For s = 1 this is the constancy used in (D).
2. *Stereographic projection.* Projection Ψ from a pole p is the restriction of an inversion, so
   |Ψx − Ψy| = 2|x − y|/(|x − p||y − p|). Hence U(x) = 2^{s−1}|x − p|^{1−s} V(Ψx), where V is the planar s-potential
   ∫|ξ − η|^{1−s} dν(η) of ν = Ψ_*(|y − p|^{1−s} μ). The tangential field is (s − 1)^{−1}∇_T U. So ∇V on supp ν is a
   combination, with smooth weights, of ∇_T U and U, both bounded by CΛ there. The weights are favourable near p:
   |∇V(Ψx)| ≲ |x − p|^s Λ. So |∇V| ≤ CΛ on supp ν.
3. *ENV14 in the plane.* ∇V = (s − 1)R^s_2 ν is the planar s-Riesz field of ν, and 1 < s < 2 is the range d−1 < s < d for
   d = 2. So the ENV14 maximum principle (constant 1), the same theorem used in (A), gives |R^s_2 ν| ≤ CΛ on all of R². A
   growth lemma (a bounded s-Riesz field on all of R^d implies s-growth) then gives θ_ν ≲ Λ.
   - Sketch of the growth lemma, by duality, for d−1 < s < d. Put α = d + 1 − s ∈ (1, 2) and u = ∫|x − y|^{1−s} dν(y),
     a multiple of the Riesz potential I_α ν. Then ∇u = (s − 1)R^s ν, so u is (s − 1)L-Lipschitz if |R^s ν| ≤ L on
     R^d.
   - Take φ_B = φ((· − x)/r), with 0 ≤ φ ≤ 1, φ = 1 on B(0, 1) and supp φ ⊂ B(0, 2). Since (−Δ)^{α/2} u = c ν and
     ∫(−Δ)^{α/2}φ_B = 0:
     ν(B(x, r)) ≤ ∫φ_B dν = c⁻¹∫(u − u(x))(−Δ)^{α/2}φ_B ≤ C L r^{d+1−α} ∫|z| |(−Δ)^{α/2}φ(z)| dz = C′ L r^s.
   - The last integral converges because |(−Δ)^{α/2}φ(z)| ≲ (1 + |z|)^{−d−α} and α > 1. To check: the duality for
     non-compactly supported ν, and the constant.
4. *Pull back.* Pull back to the hemisphere far from p, where Ψ and the weight have bounded distortion. Use the antipodal
   pole for the other hemisphere.
- *Reuse.* (A), (D), (E) and `paper/riesz-max-principle`. For the inversion identities, Landkof's book on potential
  theory (Kelvin transform for Riesz potentials).

**Risks.**
- The growth lemma is the step I first took for the crux. The duality sketch in step 3 seems to settle it; our flux lemma
  (E) cannot, because its constant d·2^{s+1}/(d − s − 1) changes sign at s = d−1. Have the constructor verify the sketch
  first (15 minutes).
- The remaining crux is the hypothesis class of the ENV14 maximum principle. If supp μ = S, the pole lies in the support
  and ν has non-compact support, with density ≍ |ξ|^{s−5} at infinity. Truncating ν to B(0, R) changes its field by
  O(R^{−3}) on B(0, R), which should be enough to approximate. Check the measure class ENV14 actually assumes (our (A)
  applies it to continuous compactly supported densities).
- The constant may blow up as s → 1 or s → 2, as Theorem B says it must near integers. That is consistent, not a bug.
- Value: a modest special case. The general problem for 0 < s < d−1 is untouched. Novelty: low risk, since this is the
  sheet's own open item. Read ENV14 and the papers citing it on Riesz transforms of measures on spheres or curved surfaces.

**Grade.** A/B, leaning A. Each of the six steps (normal component, stereographic identity, ENV14, growth lemma, pull
back, (E)) is at most a page if the sketches hold.

## 4. N196: the tricosm and hexacosm groups

**Sub-question.** Let Γ = Z² ⋊_ρ Z with ρ ∈ GL₂(Z) of order 3 (tricosm) or 6 (hexacosm), let t generate the Z factor, and
let e₁ ∈ Z². Prove that Cay(Γ, {t^{±1}, e₁^{±1}}) has an FIID perfect matching. Then extend to every finite symmetric
generating set, which would complete "all Cayley graphs of all ten closed flat 3-manifold groups".

**Why open (and not covered).**
- Sheet item (4)(a) and `targets/fiid-matchings/constructor_C.md`, C2.1(6): eight of the ten closed flat 3-manifold groups
  are done, "all but tricosm and hexacosm".
- Section 9, item 2 of the same file names Cay(Γ, {t^{±1}, e₁^{±1}}) for these two groups as the smallest open examples:
  - Γ is torsion-free, so C4 gives nothing;
  - H₁(Γ; F₂) = F₂, the only nonzero homomorphism to Z/2 kills e₁, and the graph is non-bipartite (an odd 7-cycle from
    e₁ + ρe₁ + ρ²e₁ = 0 in the order-3 case);
  - proper symmetric subsets generate Z.
- `targets/fiid-matchings/AUDIT.md` (lines 192–193) records the same smallest examples, together with BS(1,2).

**Route (a sketch; the new idea is not in hand).**
- The graph is Z² × Z. Layer k is the union of the lines of direction ρ^k e₁, and vertical t-edges join consecutive layers.
- Every two-layer slab Z² × {k, k+1} is bipartite: ρ^k e₁ and ρ^{k+1} e₁ form a basis of Z² for both ρ, so a linear φ
  with φ = 1 on both gives a proper 2-colouring. Each slab is also 3-regular, connected, one-ended, amenable and
  Z²-invariant, so it has a Z²-FIID perfect matching (BKS for bipartite one-ended hyperfinite graphings).
- A global FIID pairing of the layers is impossible, because a Z²-invariant function of the labels of one layer is a.s.
  constant. So pair the layers locally instead: choose a pairing on large random Z²-regions, then repair along the
  interfaces using the planar room. This is in the spirit of constructor B's slab criterion (Prop. 4.3, two-ended case)
  and of Remark R in §9: an FIID perfect fractional matching without odd cycles or two-ended support components suffices.
- The order-6 case changes only the list of line directions.

**Risks.**
- It needs a genuinely new mechanism, the interface repair, and may stall like BS(1,2) did.
- First check that the two-layer slab matching and the interface repair are not already excluded by an argument in
  `constructor_C.md` §9 or in constructor B's file.
- Read Weilacher (Israel J. Math. 2024), BKS (Question 1.5, Prop. 5.2), Bencs–Hrušková–Tóth (Discrete Math. 2024), and
  the constructor B slab criterion.
- If only the specific generating set works, record it as a modest item.

**Grade.** B.

## 5. N180: the C^{1,α} threshold

**Sub-question.** In the setting of the sheet's Lipschitz version ((Ax)′ = −x + 𝒢(x) with A bounded self-adjoint,
𝒢(0) = 0, and sup‖D𝒢‖ ≤ γ small), decide whether 𝒢 ∈ C^{1,α} for some α ∈ (0, 1] (or 𝒢 ∈ C^{1,1}) forces every bounded
decaying weak solution to be locally Lipschitz. Either direction counts:
- (i) a non-Lipschitz bounded decaying solution with 𝒢 ∈ C^{1,α}, for instance for A = diag(2^{−n});
- (ii) a Lipschitz (or C¹) regularity theorem for 𝒢 ∈ C^{1,α}, which would make the verified C¹ example (v) sharp.

**Why open (and not covered).**
- Sheet `problems/N180-*/problem.tex`: "Also open: non-Lipschitz examples with 𝒢 ∈ C^{1,α}".
- `targets/nonsmooth-decay/NOTE.md` (line 103, item O1′), `constructor_A.md` (lines 620–621) and `audit_hostile.md`
  (line 276) record why the verified construction cannot reach C^{1,α}: its jet has only a logarithmic modulus along the
  curve (‖D𝒢(x(t))‖ ≍ (log 1/|t−1|)^{−1/2} while ‖x(t) − x(1)‖ ≍ |t−1|√log).

**Route.**
- *Towards (ii).* Near a time t₁, write P(t) = D𝒢(x(t)). It is Hölder in t, since x ∈ C^{1−1/p} by (vi). The equation is
  then a small Hölder-in-time perturbation of the linear equation (Ay)′ = −(I − P(t₁))y + (affine forcing). Derivatives
  of solutions of the constant-coefficient linear problem must be controlled when P(t₁) does not commute with A. This is
  the non-self-adjoint coupling that blocks N181's linear backward-uniqueness question, so expect difficulty there.
- *Towards (i).* Replace the bump scheduling of Theorem 1 (every mode reaches the same velocity at t = 1) by a scheduling
  whose jet has a Hölder modulus. Then use the C^{1,α} Whitney extension in Hilbert space (Wells; Le Gruyer for C^{1,1})
  in place of Johanis–Zajíček.
- *A computation first.* For mode n, active on a time interval of length 2^{−n} near t = 1, compare the forcing needed
  (≈ 2^{−n}) with the C^{1,α} remainder ‖x(s) − x(t)‖^{1+α}. A quick estimate suggests that the forcing must come mostly
  from the linear part of 𝒢 at small scales, which points towards (ii) if A and P commute and leaves the general case open.
  This computation should decide the direction within an hour.

**Risks.**
- Both directions may need a new idea: (ii) hits the non-self-adjoint linear problem, and (i) needs a new scheduling
  mechanism.
- Read NZ (Theorem 1.3, steps 1–2), Pogan–Zumbrun, Wells (C^{1,α} extension in Hilbert space), Le Gruyer (C^{1,1}),
  Johanis–Zajíček, and our N181 sheet for the linear problem.
- Value: modest. The source's question (the bilinear model) is untouched.

**Grade.** B.

## Rejected (one line each)

Half entries:
- N023: n = 1, 2 are solved in the literature (Zbarsky; Pérez Lázaro; Ivanisvili–Zbarsky); for n ≥ 3 and λ = 0 the
  coverage argument breaks (γ_n(0) = 0), and no modest step was found.
- N029: the open items are sharp values, or cubes at fixed λ < 1 with large p, which needs a new mechanism; (b) is tied to
  N023.
- N033, N034, N076, N087 (p* = 3), N089, N121, N129, N131, N205: the remaining items are constant-only or constant-like.
- N053: non-uniform separation, twist-averaging and self-conformal sets are each B/C.
- N055: the dichotomy (11) is research-level.
- N060: the absolutely continuous full-support case is near-trivial by (10); the singular case is hard.
- N062: the barrier at ε ≤ 83.7° is the constant C₀₀ (constant-only); the half-plane is already covered.
- N064, N066: only exponent improvements remain, and they are research-level.
- N068: the definitions (isthmus, degree-2 vertices) are not pinned down well enough to scope a 4-hour attempt, and its
  feasibility is unknown.
- N069: for N ≥ 4, Lemma P has only a 2N-dimensional parameter family, so there is no Melnikov density argument;
  Statement B is computer-assisted.
- N078, N082, N083, N099 (the plane is done; d ≥ 3 is the hard case), N100: research-level beyond what we have.
- N080: a log log factor (constant-like).
- N104, N105: the radial case likely reduces to one dimension (no real content).
- N108: the reverse log inequality; six passes already.
- N109, N110: stalled twice.
- N112: odd n ≥ 5 needs a nonlocal inversion; five passes already.
- N114, N115: the linearization loses a derivative (B/C).
- N123, N125, N130, N132, N133, N138, N141, N142, N147, N151, N161, N165, N181, N210, N223, N233, N234, N235: no modest
  step found in the time.
- N134: the lacunary head is as hard as the log loss (C).
- N187: the two-cluster case D ≍ n needs operator-norm almost-orthogonality with n² edge effects (B/C).
- N191: the explicit golden pair (log* obstacle).
- N218: thin, or a log-factor question.

Red entries and exclusions:
- N215: the only claim is an unrefereed, machine-generated preprint; hard.
- N230: claimed in an unrefereed manuscript with proof-assistant checks; SAT-heavy.
- N032 (pointwise question), N084, N186, N200, N201, N212, N213: AI-claim-only (excluded).
- N026: constant-type; comparability is already known via Stein–Weiss.
- N094 follow-up (trigonometric ensemble on T^m): excluded while N094 is in flight; see the notes.
- Fifth-pass rejections, which stand with no new angle: N010, N027, N037, N040, N049, N054, N056, N073, N081, N091, N092,
  N093(b), N113, N118, N127, N128, N139, N149, N160, N174, N188, N190, N193, N206, N207, N214.

## Notes for the coordinator

1. Launch ranks 1 and 2 in parallel. They are independent, both transplant verified proofs, and both are grade A or close
   to it.
   - The N067(b) constructor should start from `targets/basin-tails/constructor_A.md` (Theorem U, the flower
     certification, the small-ball estimate) and from the Palm framework in `targets/gef-basins/constructor_A2.md`.
   - The N095(b) constructor should start from `targets/nodal-concentration-bf/constructor_A.md`. Its first 30 minutes
     must be the novelty check listed in its section (Beliaev–Muirhead–Rivera 2020 first).
2. Rank 2 overlaps with N094 (Kostlan variance, in flight) only through the Kostlan-to-Bargmann–Fock local-limit lemmas.
   Point the constructor to `targets/kostlan-variance/` read-only, and do not let it write there.
3. Rank 3 (N047) is the best third launch, and it is cheap to kill. The constructor's first hour should check two things:
   the duality sketch of the growth lemma (step 3 of its route), and that the ENV14 maximum principle applies to the
   projected measure ν (or to its truncations). If either fails, stop.
4. Ranks 4 and 5 are grade B. Launch them only if a constructor would otherwise be idle, with an explicit instruction to
   report a precise obstruction rather than a partial proof if the new idea does not appear.
   - For N196, the constructor must read `targets/fiid-matchings/constructor_C.md` §9 (Remark R) and constructor B's
     slab criterion first.
   - For N180, it must do the one-hour computation in its route before choosing a direction.
5. Follow-ups, not launched now:
   - the N095(b) upper tail (grade B), after rank 2 is verified;
   - the trigonometric ensemble on T^m for N094, after N094 is verified. The expected variance is Var N ≲ n^m (log n)^m,
     since ∫|Dirichlet kernel| ≍ (log n/n)^m.
6. No candidate touches a famous problem, an AI-claim-only problem, or a constant-only question.
