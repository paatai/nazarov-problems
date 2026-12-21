# Fourth-pass candidates (planning note, 2026-12-21, continuation run)

**Scope.** Attack candidates for the next ~18 hours, chosen among the 65 half and 87 red entries of `problems.yaml`
(half = `progress: partial`; red = no `progress` and `literature_status` not SOLVED). N186 and N196 are excluded (in flight).
Unlike the second and third passes, red entries with `literature_status` UNCLEAR or PARTIALLY SOLVED are now eligible.

**Sources read (60-minute budget; ranking reflects only what was read).**
- `problems.yaml` (status fields) for all 152 half/red entries.
- Sheets (`problems/<id>-*/problem.tex`, precise restatement and previous results) for the non-famous red entries:
  N002, N012, N013, N016, N019–N021, N023, N026, N040, N044, N052, N054, N063, N073, N079, N081, N084, N091–N094, N100,
  N113, N118, N127, N128, N143–N145, N149, N160, N177, N188, N193, N194, N199–N201, N206, N207, N212, N214, N225, N227.
- `targets/THIRD_PASS_CANDIDATES.md`, `targets/SECOND_PASS_CANDIDATES.md`, `STATE.md` (header and wave index), and
  targeted reads of NOTE.md or AUDIT.md for N032, N069, N095, N099, N180 and N191.
- Not read in full: the per-target constructor files for the half entries ranked below rank 9. Check them before launch.

**Not ranked (famous, no realistic progress):** N015, N017, N038, N041, N045, N046, N050, N051, N086, N088, N097, N098,
N101, N106, N122, N153, N155–N159, N164, N169, N183, N189, N197, N202, N203, N219. Also N093(a) and N225 Q5, which are both
the random-plane-wave nodal percolation question. Vague or methodological red entries with no precise target are not ranked
either: N002, N012, N013, N016, N019, N028, N044, N058, N148, N150.

**Difficulty.** A = a strong mathematician could do it in about 3 hours; B = about a day; C = longer.

## Ranked list

| rank | id | sub-question (short) | disk move if it works | difficulty |
|---|---|---|---|---|
| 1 | N100 | Lin's boundary uniqueness for stratified uniformly Dini-conical Lipschitz domains, using the N099 doubling bound | red → half | A |
| 2 | N191 | positive packing measure of C_a + C_b for every pair with log b/log a badly approximable (explicit pairs) | half, stronger | B |
| 3 | N213 | dimension-dependent Bernstein inequality (prob:L1) at p = 4 or some p ∈ (2,3], not of the form p/2 odd | half, stronger | B |
| 4 | N069 | N = 3: no saddle connection on the rest of Ω (audit constructor C, then the fold region) | half → closes N = 3 | B |
| 5 | N145 (+N143, N144) | Bang degree: it is a function of ‖f‖ only; settle the natural readings (linear bound for analytic-type classes, failure for slowly divergent ones) | red → half | A |
| 6 | N180 | the literal bilinear model: a non-Lipschitz bounded decaying solution of (Ax)′ = −x + B(x,x) | half, stronger | B |
| 7 | N177 | Gelfand problem with strong advection: the bound u*_α(0) ≤ cA, f′(A) = C log α, for every admissible f (or a counterexample) | red → half/green | B |
| 8 | N227 | m_N ≥ N^{−o(1)} for axisymmetric (zonal) harmonic polynomials in R³ | red → half | B |
| 9 | N032 | Q-pw: does scalar pointwise sparse domination imply pointwise convex-body domination (constant allowed to depend on n)? | half → green | C |
| 10 | N095 | Lemma U: upper tail of the nodal component count at speed R² | half, stronger | C |
| 11 | N110 | Lemma V: a smooth odd φ with V_φ constant is linear | half, stronger | C |
| 12 | N138 | C(1) > 0 through the junction estimate q:junction at jump ½ | half → green | C |
| 13 | N162 | the separated complex Key Lemma (Leja points on uniformly perfect sets) | half → green | C |
| 14 | N116 | an exact counterexample near the disc of radius √2 (Nash–Moser with the certified near-counterexample) | half → green | C |
| 15 | N194 | independent proof, or refutation, of the claimed counterexample (invariant chromatic number 4 > χ = 3) | red → green or correction | A |

Launch order: ranks 1, 2, 3, 5 and 15 in the first batch (rank 15 only if the literature team has not already settled
N194). Ranks 4, 6, 7 and 8 go in the second batch. Ranks 9–14 only with a new idea; each has stalled before at the lemma named.

---

## 1. N100 — Boundary uniqueness conjecture (Lin) for harmonic functions in Lipschitz domains (red, PARTIALLY SOLVED)

- **Sub-question.** Let Ω ⊂ R^d, d ≥ 3, be a Lipschitz domain, and let U ⊂ ∂Ω be relatively open. Near U, assume Ω is in the
  class for which `paper/boundary-doubling-cones` (N099) proves a uniformly bounded boundary doubling index: stratified
  uniformly Dini-conical domains, for example C^{1,Dini} perturbations of possibly non-convex polyhedral cones, or cones in
  R³ over curvilinear polygons. Let h be bounded and harmonic in Ω with h = 0 on U, and suppose the non-tangential limit of
  ∇h vanishes on a set E ⊂ U of positive surface measure. Prove h ≡ 0.
- **Previous work.** No attack on N100. N099 (`targets/boundary-doubling-lipschitz/NOTE.md`, line 69 names Lin's problem
  as related; paper `paper/boundary-doubling-cones/main.tex`) proved uniform doubling and conical almost monotonicity, but
  never drew the consequence for N100. Known cases (sheet): C^{1,1}, convex, C^{1,Dini}, C¹ and small Lipschitz constant
  (Tolsa), quasiconvex (Cai 2025), planar. Non-convex polyhedral cones in d ≥ 3 have re-entrant edges, so they are
  neither C¹ nor quasiconvex, and none of these cases covers them.
- **Route.** This is the Adolfsson–Escauriaza–Kenig scheme for convex domains. First, a doubling inequality for h at
  every boundary point of U, uniform in the point and the scale, gives a reverse Hölder (A_∞) property of |∇h| with respect to
  surface measure on U. This uses the Dahlberg and Jerison–Kenig theory on Lipschitz domains, with h vanishing on U. An A_∞
  weight cannot vanish on a set of positive measure. The first step is to state exactly what N099 proves: uniformity in the
  base point and scale, for one fixed h, in the form that AEK and Adolfsson–Escauriaza need. Then check that their
  A_∞ lemma uses no convexity beyond the doubling.
- **Risks.** (a) The N099 bound may be for a normalized class of h rather than uniform along U for a given h; then a
  covering argument is needed. (b) Novelty: Kenig–Zhao and Zhu–Zhuge (2026) might already state boundary uniqueness under a
  doubling hypothesis, in which case the new input is only the N099 class. Check before writing. (c) It is a class of
  domains, not the conjecture, so half, not green.

## 2. N191 — Packing measure of C_a + C_b in the subcritical case (half)

- **Sub-question.** Let d_a + d_b < 1 and suppose α = log a/log b is badly approximable, for example b = a^φ with φ the
  golden ratio (take a = 1/8: d_a = 1/3, d_b ≈ 0.206). Prove that C_a + C_b has positive packing measure in its dimension.
- **Previous work.** The almost-every-b theorem is verified. `targets/packing-cantor-sums/NOTE.md` line 109 (S3: "explicit
  pairs or Diophantine θ. Open. Reduced exactly to a weighted shrinking-target sum along the rotation orbit"). Line 142,
  L10 [proved]: for Liouville-type α the correlation ratio is unbounded, while for badly approximable α the
  corner-window visit count is O(1 + log* n). Constructor B's lemma SNR was never audited (third-pass table).
- **Route.** Feed L10's bounded visit count into the second-moment (Paley–Zygmund / energy) argument of the packing lower
  bound along a subsequence of scales. Bounded partial quotients give three-distance control of the orbit, so the weighted
  shrinking-target sum is comparable to its mean on every block of scales. First hour: audit lemma SNR against L10.
- **Risks.** The log* n factor may need to be removed, not just bounded. The result is a measure-zero set of new pairs, but
  it includes explicit pairs, which is the stated open item. It is not a constant question.

## 3. N213 — Heat smoothing conjecture (Mendel–Naor), real-valued case (half)

- **Sub-question.** Problem prob:L1 at one new exponent. For p = 4 (or for some p ∈ (2,3]), find ε, c > 0 such that
  ‖Δg‖_p ≤ (1 − c) n ‖g‖_p for every polynomial g of degree ≤ εn on {−1,1}^n. By the verified transfer (Bernstein at q
  implies Bernstein at every odd multiple of q), p = 4 gives 12, 20, …, and p = 3 gives 9, 15, ….
- **Previous work.** The third-pass A3 target (symmetric case) is superseded. The verified identity
  Σ_i ‖D_i g‖_p^p ≤ (p/2) k ‖g‖_p^p holds for p/2 odd (`problems.yaml` N213 status;
  `paper/heat-smoothing-real/main.tex`, prob:L1, prob:sym). The parity used there fails when p/2 is even. The status also
  records an unrefereed note claiming that the conjecture fails for 1 < p < 2, so the target range is p > 2.
- **Route.** For p = 4, expand ‖D_i g‖_4^4 through the Fourier–Walsh convolution (g ∗ g products). The p/2-odd proof is an
  exact sign identity; look for a version at p = 4 with a positive remainder (a sum-of-squares certificate in the
  Krawtchouk basis at small n, then a pattern). Alternative: interpolate the verified p = 2 (trivial) and p = 6 bounds on
  the low-degree subspace. Complex interpolation does not keep degree restrictions, so use instead the
  Riesz-projection bound on ℓ^p from §5.5.
- **Risks.** Interpolation may lose the factor (1 − c). The claimed failure for p < 2 suggests the answer may flip at some
  p; a disproof at p = 4 would also be a valid outcome (red flag: check the note's examples at p = 4 first).

## 4. N069 — Skeletons realized for N uniform points on the sphere (half)

- **Sub-question.** Statement B: for every parameter c in the explicit connected two-maxima region Ω, the descending
  separatrices of the saddle s′ end at the zeros 1 and ω (equivalently, no saddle connection). This gives exactly the
  figure-eight and the theta for N = 3.
- **Previous work.** `targets/sphere-skeletons/constructor_B.md` §8–§10 (six failed routes, the blow-up model at the ideal
  point of Ω). `constructor_C.md` claims B on 2514 certified boxes, about 78% of Ω, and was never audited
  (`AUDIT.md` line 115). What is left is the fold region and neighbourhoods of the walls, where barrier arcs degenerate.
- **Route.** (1) Audit constructor C with the interval code; this is cheap. (2) Near the ideal point, make the passage from the
  blow-up model F(u) = −Re(u³ + 3κu) − (3/2)|u|² to Ω quantitative (the barrier family exists for α > −1/4). (3) Near the
  fold, use the Morse–Smale stability already proved (K4): a saddle connection is a codimension-one event, so it suffices
  to certify the sign of a single splitting function on a curve, not a region.
- **Risks.** Computer-assisted; the fold may need a new argument. Qualitative (not a constant); N ≥ 4 stays open, so the
  disk stays half.

## 5. N145, N143, N144 — Bang degree: invariance, bounds, calculus (red, UNCLEAR)

- **Observation that drives the attack.** By the sheet's definition, 𝔫_f is the largest N with
  Σ_{log(1/‖f‖) < j ≤ N} M_{j−1}/M_j < e, so 𝔫_f = N_A(‖f‖_{[0,1]}) depends only on the norm of f and on the class A. The
  cancellation examples in the N144 sheet ("Why the status is UNCLEAR") are instances of this.
- **Sub-questions.**
  - (N145) For a real-analytic diffeomorphism φ of [0,1] onto itself, ‖f∘φ‖ = ‖f‖, so the question becomes a comparison of
    N_{A_φ} with N_A. Prove: (i) if M_{j−1}/M_j ≍ r/j (analytic-type classes), then 𝔫_{f∘φ} ≤ C(φ,r)·𝔫_f, with
    C = e^{e(κ−1)/r}, where κ is the geometric factor forced by max φ′ > 1; (ii) if M_{j−1}/M_j = 1/(j log j) (say), then
    any log-convex class containing C_A∘φ has N_{A_φ}(ε) ≥ N_A(ε)^{1+δ}, so no linear bound holds. The
    lower bound must come from functions of C_A that are extremal at a point where φ′ is maximal.
  - (N143) In the normalization ‖f‖_G ≤ 1, Cauchy estimates put f in a Cauchy class, and 𝔫_f ≤ C(r)·𝔅_f(K,G) + C follows in
    one line. Without normalization, no bound exists (f ≡ ε). Write both.
  - (N144) Products: by Theorem B (the Remez-type inequality), ‖fg‖ is bounded below by ‖f‖, ‖g‖ and the Bang degrees, which
    gives 𝔫_{fg} ≤ C(𝔫_f + 𝔫_g) in a product class.
- **Previous work.** None: no target; openness remarks only (sheets of N143–N145).
- **Risks.** Ill-posed: the answers depend on the reading, so this is a clarification. The realistic outcome is half
  for N145 ("answered in the natural reading") and perhaps green for N143 if the audit accepts the reading. Part (ii)
  needs care, because geometric factors C^j from extremal functions may compete with κ^j.

## 6. N180 — Bounded decaying solutions of (Ax)′ = −x + 𝒢(x) that are not small in H¹ (half)

- **Sub-question.** NZ's literal model: find a bounded self-adjoint A with non-closed range and some positive spectrum, and a
  bounded symmetric bilinear B with 𝒢(x) = B(x,x) satisfying (1.2), with a bounded, exponentially decaying solution that is
  not Lipschitz in time.
- **Previous work.** `targets/nonsmooth-decay/NOTE.md` line 38 (the literal bilinear question is out of scope of pass 1) and
  line 106 (O4). Verified: non-Lipschitz solutions for every Lipschitz constant γ > 0 with a general (even C¹) 𝒢, using
  non-closed range.
- **Route.** Embed the verified construction in a bilinear system with one auxiliary coordinate y. Choose A and B so that
  y solves a scalar equation with a known decaying solution y(t) = y₀e^{−t/a}, and B(x,y) acts on x as the
  (time-dependent) linear perturbation of the verified example. Then check (1.2) for B, which is quadratic, so smallness
  holds near 0. Since bounded decaying solutions enter a small ball, the key point is that non-Lipschitz behaviour of the
  verified example already happens at arbitrarily small amplitude.
- **Risks.** With a given Boltzmann-type B the question is different and harder; if the owner reads the question that
  way, this gives only a model answer. The verified example's nonlinearity may not be reproducible by a bilinear term
  with time-dependent coefficients.

## 7. N177 — Uniform upper bound for the extremal solution of the Gelfand problem with strong advection (red, UNCLEAR)

- **Sub-question.** For every admissible f (C¹, convex, non-decreasing, ∫^∞ ds/f < ∞), with no growth-regularity
  hypothesis, decide whether u*_α(0) ≤ cA for α ≥ α₀, where f′(A) = C log α. Also decide whether a matching lower bound
  holds.
- **Previous work.** None (no target). The source proves it under the growth-regularity hypothesis of its Theorem 1.3 and
  λ*(α) ∼ 2Kα/log α (sheet).
- **Route.** Everything is radial. Counterexample first: take f convex with slope f′ jumping by huge factors at sparse
  levels A_k (piecewise linear, then smoothed), so that f′(A) = C log α is reached at an A far below the level where the
  semi-stability constraint actually binds. Compute u*(0) through the radial stability inequality (the Crandall–Rabinowitz
  type estimate tested with radial test functions). If no counterexample appears, the same computation gives the bound
  with f′ replaced by a regularized slope.
- **Risks.** The problem asks for "a reasonable upper bound", so a counterexample to the specific form may be answered by
  a modified form. The source group may have follow-ups; the literature team should check before launch.

## 8. N227 — The positivity set of a harmonic polynomial in R³ is not polynomially small (red, UNCLEAR; twin of N084)

- **Sub-question.** Named special case: axisymmetric (zonal) harmonic polynomials P(x) = Σ_{k≤N} a_k r^k P_k(cos θ) with
  P(0) > 0. Prove |{P > 0} ∩ B| ≥ N^{−o(1)}, ideally ≥ c/log N. The case of polynomials independent of x₃ follows from the
  planar theorem of Nazarov–Polterovich–Sodin by integration in x₃; record it as a remark.
- **Previous work.** None on N227. The related work on N083 (`targets/quasisymmetry-scale/`) builds zonal-type examples with
  1/log n positivity at the wavelength scale. Those are on spheres with u vanishing at a point, not with P(0) > 0 in the
  ball.
- **Route.** In the meridian half-plane an axisymmetric harmonic function solves u_rr + u_r/r + u_zz = 0. Map it to a
  holomorphic function through the generalized analytic function (Bers–Vekua) theory for the axisymmetric Laplacian, then
  repeat the NPS argument (harmonic measure plus Jensen). Test first at N ≤ 200 whether the zonal minimum of the volume
  decays like 1/log N or like a power.
- **Risks.** The Bers–Vekua transfer may lose a power near the axis. It is a special case, so half at best. The general
  question is the hard NPS problem.

## 9. N032 — Does scalar sparse domination imply convex-body domination? (half)

- **Sub-question.** Q-pw (`targets/convex-body-domination/NOTE.md` line 40; ledger C7, line 78). If a linear operator T
  satisfies pointwise scalar sparse domination, does it satisfy pointwise convex-body domination of C^n-valued functions,
  with a constant C(n)?
- **Previous work.** The n-dependence is settled up to logarithms for CZOs and for sparse forms. Hytönen's John-ellipsoid
  lifting gives only the bilinear (form) version, with constant n^{3/2}.
- **Route.** Look for a counterexample. The difficulty is that the sparse family must be the same for all directions e; for
  linear T, ⟨Tf(x), e⟩ = T⟨f, e⟩(x) has its own family S_e. Build a dyadic operator of the form Σ_Q a_Q(x)⟨f⟩_Q 1_Q in which
  every scalar input activates a sparse subfamily, but two directions activate incompatible subfamilies. A finite net of
  directions costs only a factor e^{Cn}, which is allowed, so the counterexample must defeat every n-dependent constant.
  Otherwise prove it by a stopping time on the John ellipsoids of ⟨⟨f⟩⟩_Q.
- **Risks.** It may be folklore in either direction. The reading (pointwise or bilinear) must stay fixed as in the note.

## 10. N095 — Exponential concentration of the number of nodal components (half)

- **Sub-question.** Lemma U (`targets/nodal-concentration-bf/NOTE.md` line 37): for Bargmann–Fock,
  P{N_S(R;F) > (ν + ε) vol S(R)} ≤ C(ε) e^{−c(ε)R²}.
- **Previous work.** The lower tail at speed R² is verified. Line 77: the upper tail needs two-sided stability of
  components created near near-critical points. Line 89: any argument that uses only second moments of local counts hits
  a Cramér obstruction.
- **Route.** Bound the number of components by the number of critical points of F (each bounded component of Z(F) surrounds
  an extremum). The critical-point count is a smooth linear-type statistic of the Gaussian field, so it may admit
  exponential moments at speed R² by Gaussian concentration applied to a Lipschitz truncation. Then a stability lemma is
  needed: small perturbations create at most ε R² components in total.
- **Risks.** The critical-point count has a larger mean than the component count, so this gives only a non-sharp upper
  tail unless the excess is also concentrated. Probably C.

## 11. N110 — Constant maximal sections together with constant projections (half)

- **Sub-question.** Lemma V: a smooth odd function φ on S² with V_φ constant is linear
  (`paper/bonnesen-sections/main.tex`, Lemma V; `targets/bonnesen-constant-sections/`).
- **Previous work.** Proved for spherical polynomials of bounded degree and for analytic families with polynomial leading
  term. N109's analogous missing step (no zero divisors for smooth odd functions) is also open.
- **Route.** Use a unique-continuation or maximum-principle argument on the quadratic form: V_φ is a quadratic form in φ,
  diagonal in spherical harmonics with explicit Funk–Hecke multipliers. Look for a weighted positivity (a Bochner-type
  identity) that forces the nonlinear part to vanish, instead of degree bounds.
- **Risks.** Two passes stopped here (third-pass tier C). Needs a genuinely new idea.

## 12. N138 — Littlewood-type L¹ inequality for 1-separated real frequencies on an interval of length exactly 1 (half)

- **Sub-question.** Question q:junction: the L¹ junction estimate at jump ½. It would give C(1) > 0 for the next structural
  class beyond lattice runs (`targets/mps-inequality/`, third-round results).
- **Previous work.** Three passes. Two-block sets and unions of k runs (constant 1/(260k)) are verified; a negative answer
  needs unboundedly many non-integer gaps.
- **Route.** Search numerically for a negative answer: sets with many half-integer gaps, optimized by gradient ascent on
  the ratio. If the ratio stays bounded, extract the junction inequality from the extremizers.
- **Risks.** Low tractability; the qualitative question (is C(1) > 0?) is the real target, not the constant.

## 13. N162 — Lebesgue constants of Leja points in the complex plane (half)

- **Sub-question.** The separated complex Key Lemma (`targets/leja-complex/`, `paper/leja-complex/main.tex`). It gives
  polynomial growth of Lebesgue constants of Leja sequences on every uniformly perfect compact set.
- **Previous work.** Verified on circles, arcs, unions of arcs, uniformly perfect subsets of a circle, and the disc. The
  unseparated Key Lemma fails in C (Sudler products).
- **Route.** Use separation to replace the Möbius reduction with a capacity-density argument (uniform perfectness gives
  Pommerenke's lower bound on capacity at every scale).
- **Risks.** Not read in depth this pass; difficulty C until the constructor file is checked.

## 14. N116 — The planar Barker–Larman problem (half)

- **Sub-question.** Exact counterexample: two distinct centrally symmetric strictly convex bodies with equal tangent-chord
  functions near the disc of radius √2. Start from the certified near-counterexample (agreement to 2.44·10⁻⁹⁰).
- **Previous work.** Constructor E failed (unaudited); a Nash–Moser argument with explicit constants is needed
  (third-pass table).
- **Route.** Use Newton–Kantorovich in an analytic (Gevrey) strip norm instead of Nash–Moser. The error 10⁻⁹⁰ is far
  smaller than any plausible small-divisor loss at the available degree, so a finite-loss Newton step may suffice.
- **Risks.** The explicit constants here are essential to the truth of the result, so the owner's rule allows them.
  Heavy computation; C.

## 15. N194 — Invariant random χ-colourings of Cayley graphs (red, UNCLEAR)

- **Sub-question.** For Γ = (C₅ ∗ (C₂ × C₂)) × C₂ with S = {a^{±1}, a^{±1}t, bt, ct, bct}, prove or refute that χ = 3 and
  that there is no Γ-invariant random proper 3-colouring.
- **Previous work.** None by us. An unrefereed, AI-assisted preprint (Ferudun, 12 Oct 2026) claims this; the sheet records the
  two local counting claims (at least 4 of 5 pairs monochromatic in a blown-up 5-cycle, at most 1 of 4 pairs in K_{4,4}
  minus a matching).
- **Route.** Check the two counts by exhaustive enumeration. Then prove the contradiction by mass transport: the invariant
  density of monochromatic pairs {g, gt} is at least 4/5 from the ⟨a,t⟩-cosets and at most 1/4 from the ⟨b,c,t⟩-cosets,
  which is impossible. Also check that a proper 3-colouring exists, so that χ = 3.
- **Risks.** If the literature team accepts the preprint, the disk becomes yellow and an attack adds little; run this only
  if they want an independent check. It is cheap (A) either way.

## Notes for the coordinator

- **Claims to hand to the literature team (not attacks).** N040 (a public code repository claims beating n^{−1/4}), N044
  (direct proof A₂ ⇒ Helson–Szegő, unrefereed 2026 preprint), N194 (above), N206 (a self-archived proof of the √(2/π)
  constant with a Lean development). Each of these sheets already records the claim.
- **Possible sheet corrections spotted.**
  - N143 and N144 should say that 𝔫_f depends only on ‖f‖_{[0,1]} and the class. This explains the cancellation examples
    in their "Why UNCLEAR" remarks.
  - N100's "What remains" should mention that C^{1,Dini} perturbations of non-convex polyhedral cones are not covered by
    the listed cases (they are neither C¹ nor quasiconvex); this is candidate 1.
  - No wrong "open" claim of the N196 kind was found among the sheets read.
- **Constant-only entries avoided.** N029 (covering constant), N033/N034, N129 (is A_∞ = 4?), N131 (π/2), N205 (κ_p = 1),
  N207, N089, N165 and N026 (exact equality C_{[−1,1]}(Q) = C_±(Q)). The comparability in N026 is already in the
  literature: the Stein–Weiss lemma gives C_{[−1,1]} ≤ 4(1 + log 2)C_±.
