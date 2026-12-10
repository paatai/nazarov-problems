# Third-pass candidates (planning note, 2026-12-10)

**Scope.** This note ranks candidates for the thirtieth wave of constructor passes. It covers the 50 entries of `problems.yaml` with `literature_status: STILL OPEN` and `progress: partial`, which live in 47 target folders: N033 and N034 share `cww-constant`, N114 and N115 share `central-section-perimeters`, and N141 and N142 share `large-spaces`. It also covers five STILL OPEN entries whose attempt failed, was paused or was closed, and which name, or fail to name, a missing lemma: N056, N139, N174, N190 and N230.

Excluded:
- N108 (`projection-body-fixed-points`) and N112 (`busemann-petty-5-8`), which are in flight; N113 shares the N112 folder and stays with it.
- Entries that are SOLVED, PARTIALLY SOLVED or UNCLEAR.
- STILL OPEN entries with `progress: full`, for example N146, N211 and N231.

No never-attempted STILL OPEN entry is ranked. They are mostly well-known hard problems:
- N086, the upper bound in Yau's conjecture;
- N164 and N169, regularity and blow-up for SQG;
- N041 and N045, the Riesz transform for non-integer s;
- N122, the Blaschke–Lebesgue problem in dimension 3 and higher;
- N219, endpoint local smoothing.

For the few with a computational flavour (N155 and N156, the Bernstein extremal function and constant; N189, Cantor convolutions) we found no angle that would make a 3-hour run productive.

**Sources read.**
- For every candidate: the coordinator verdicts in `AUDIT.md`, the status line of `problems.yaml` (the "open:" clause), and the open-problems, "what remains open" or "missing lemma" section of the latest final paper in `paper/<slug>/main.tex`.
- For the tier-A and tier-B candidates, also: the missing-lemma and ledger sections of the latest constructor file, and `NOTE.md`.
- From `STATE.md`: the wave sections from the seventh to the twenty-ninth wave, and the paragraph launching this planner (line 3).

**Conventions.** As in `targets/SECOND_PASS_CANDIDATES.md`.
- *Payoff:*
  - **full** answers the catalogue question as recorded in `our_status`;
  - **strong** is a substantially stronger partial result;
  - **moderate** is a clean new case or regime;
  - **minor** is a small improvement or a prerequisite.
- *Tractability* is the chance that ONE constructor run of about 3 hours produces an auditable proof (or an auditable counterexample).
- *Passes* counts the constructor runs so far on the entry; "unaudited" marks a run that was never audited.
- *Tier:*
  - **A**: launch now;
  - **B**: launch when an A slot frees up;
  - **C**: no further pass without a new idea.

**Budget.** The deadline is Fri 2026-12-11 11:00 PT, and final assembly starts about 05:00 PT. That leaves about 24 hours. One pass takes 6–7 hours:
- a constructor (about 3 h);
- a hostile audit and a blind reconstruction in parallel (about 1 h);
- a paper version (2–3 h).

So 6–8 passes fit in two or three parallel batches. Tier A has 5 entries and tier B has 3. The last constructor should start no later than about 18:00 PT on Dec 10, so that its audits and paper version finish before assembly.

## Ranked table

| rank | id | slug | passes so far | next statement (one line) | payoff | tractability | tier |
|---|---|---|---|---|---|---|---|
| 1 | N178 | chemotaxis-bound | 2 | Prove the Bessel bounds (F2a) for x > 2(μ+1) and (F2b), with any absolute constants; this gives Conjecture F. Then prove Conjecture L(ii),(iii). Together they give sup_{t≥1} ‖P_t‖^rad_{1→∞} ≲ γ^{1/4} | moderate | medium-high | A |
| 2 | N205 | poincare-cube-lp | 1 | Problem prob:gauss: ∫\|φ\|^p dγ_n − \|∫φ dγ_n\|^p ≤ ∫\|∇φ\|^p dγ_n for every n and every p ∈ [p₀, 2). First reduce to n = 1 and monotone φ by Ehrhard symmetrization | moderate | medium | A |
| 3 | N213 | heat-smoothing-real | 1 | Problem prob:sym: ‖Δg‖_p ≤ (1−c) n ‖g‖_p for every symmetric g of degree ≤ εn, 1 < p < ∞. This is a discrete Freud-type inequality for the binomial weight | moderate | medium-low | A |
| 4 | N123 | flotation-homothety | 4 | Lemma (T2a′) of constructor_D.md (a tame C³ bound on the remainder N_λ, constant independent of λ), plus written proofs of (T1) and (T2b). This gives uniform C³ local rigidity for D ∈ (7/18, ½) | minor | medium | A |
| 5 | N060 | reflectionless-products | 3 | Half-line analogue of Proposition M: a k-reflectionless ν with (H1), supp ν = [0,∞) and Lebesgue measure ≪ ν on [0,∞) equals c·t_+^{β/2} dt. Then allow finitely many gaps | minor (moderate with gaps) | medium-high | A |
| 6 | N082 | bilipschitz-factorization | 1 | Lower bound λ_δ ≥ c₀ > 0 for the local scale factor of Remark rem:missing, uniform in N, γ and δ. This answers Problem prob:lip negatively | minor | medium | B |
| 7 | N029 | uncentered-maximal-dimension | 2 | Open problem 1 of the paper: is the covering constant C^cov_n bounded independently of n? Either a subexponential upper bound or a lower bound that grows with n | strong if bounded, moderate if not | low-medium | B |
| 8 | N105 | dilation-transport | 2 | Problem prob:K2: Proposition K2 without the monotonicity hypothesis (b), via a two-dimensional analogue of Lemma transfer | moderate | medium-low | B |
| 9 | N234 | turan-small-sets | 2 | Problem Q for the quadratic frequencies j(j+1)/2, the simplest configuration without separation of scales | moderate | low | C |
| 10 | N080 | rademacher-exponent | 4 | Problem prob:worst (the worst-rotation Turán lemma), which is equivalent to twisted products with b = 0 in power-2 form | moderate | low-medium | C |
| 11 | N138 | mps-inequality | 3 | Question q:junction: the L¹ junction estimate at jump ½ | moderate | low-medium | C |
| 12 | N069 | sphere-skeletons | 3 (C unaudited) | Audit constructor C first (Statement B on about 78% of the region Ω). The fold region needs an argument other than finite barriers | moderate | low | C |
| 13 | N109 | bonnesen-klee-uniqueness | 1 | No zero divisors for smooth odd functions (Lemmas U_m and R, paper lines 480–488). Remark rem:onepoly suggests the problem is not elliptic | moderate | low | C |
| 14 | N110 | bonnesen-constant-sections | 1 | Lemma V: a smooth odd φ with V_φ constant is linear | moderate | low | C |
| 15 | N130 | one-sided-distribution-uncertainty | 1 | Statement (LOC) (paper line 584) or (LOC′) (lines 590–596) | strong | low | C |
| 16 | N053 | ad-regular-zbar-kernel | 3 (A unaudited) | Twist averaging (L4) on aperiodic Moran sets; Huovinen-type sets | moderate | low | C |
| 17 | N099 | boundary-doubling-lipschitz | 3 | Lemma M (completeness of the pencil at large twist); C¹ domains in dimension ≥ 3 | moderate | low | C |
| 18 | N187 | bounded-onb-exponentials | 4 | Two clusters of comparable large sizes at distance comparable to their size (prob:two). The numerical constants grow | strong | low | C |
| 19 | N116 | barker-larman-planar | 3 (E unaudited) | An exact counterexample; this needs Nash–Moser with explicit constants | full | low | C |
| 20 | N062 | bergman-angular-mass | 1 | Problem prob:L (the half-plane lemma). Linear-moment arguments cannot reach 30° | strong | low | C |
| 21 | N055 | reflectionless-growth | 2 | Problems prob:LAL and prob:exponents | moderate | low | C |
| 22 | N083 | quasisymmetry-scale | 2 | Question (a) with a fixed constant at radii much larger than the wavelength (prob:lower) | moderate | low | C |
| 23 | N181 | smooth-backward-uniqueness | 2 | Quasi-analytic classes | moderate | low | C |
| 24 | N064 | gradient-curve-tail | 2 | Exact order of the length tail (conjecturally R^{3/2+o(1)}) | moderate | low | C |
| 25 | N078 | gef-deviations | 2 | The exact rate function for t ≍ r, and the fixed-c limit at t = cr³ | moderate | low | C |
| 26 | N068 | skeleton-topology | 2 | Question 12.5 of the source; no reduction to a lemma | moderate | low | C |
| 27 | N210 | saw-maximal-paths | 3 | (Sat) for confined clusters (the exponential count) | strong | low | C |
| 28 | N223 | lattice-lebesgue | 3 | The planar lattice statement for protrusions of positive density near every corner (prob:density) | moderate | low | C |
| 29 | N233 | random-sparse-zygmund | 2 | General (adaptive) sets | moderate | low | C |
| 30 | N161 | density-zero-spectrum | 2 | The question itself; no reduction | full | low | C |
| 31 | N132 | zygmund-union | 2 | The assembly lemma (equivalent to the question) | moderate | low | C |
| 32 | N134 | semi-one-sided | 2 | The general case | strong | low | C |
| 33 | N133 | zygmund-exponent | 2 | β* < 2 for general sets (multi-scale dust) | strong | low | C |
| 34 | N089 | spherical-harmonic-components | 2 (B unaudited) | An upper bound below 0.691 for components. The two-scale method is exhausted | minor | low | C |
| 35 | N191 | packing-cantor-sums | 2 (B unaudited) | Positivity for one given pair, a shrinking-target statement (lemma SNR) | moderate | low | C |
| 36 | N114, N115 | central-section-perimeters | 1 | The Hausdorff-local problem for convex bodies | moderate | low | C |
| 37 | N047 | riesz-max-principle | 1 | d = 3 and 1 ≤ s < 2; (ML₁), stability of lines | moderate | low | C |
| 38 | N151 | bm-energy-real-variable | 1 | A quantized replacement for the majorant step (Lemma QN) | moderate | low | C |
| 39 | N129 | turan-constant | 1 | Is A_∞ = 4? (Questions q:O, q:Z, q:EC) | moderate | low | C |
| 40 | N131 | abn-constant | 2 | Sharp exponent for two general sets | full | low | C |
| 41 | N033, N034 | cww-constant | 1 | Exact value of the constant (numerically c ≈ 1.2861124774) | minor | low | C |
| 42 | N066 | basin-tails | 1 | Exact order of the tail | moderate | low | C |
| 43 | N087 | nodal-concentration | 1 | The critical exponent | moderate | low | C |
| 44 | N096 | nodal-variance | 1 | The order of Var N(f_n), below n^{10/3} | moderate | low | C |
| 45 | N141, N142 | large-spaces | 1 | The question in the reading that is not refuted | full | low | C |
| 46 | N180 | nonsmooth-decay | 1 | The case of intermediate regularity | moderate | low | C |
| 47 | N235 | energy-chain | 4 | The uniform bound | strong | low | C |
| 48 | N056 | homogeneous-czo-wolff | 1 (unaudited, paused) | Lemmas ML and BC of constructor_A §7 (they would give RH_hom, hence the Wolff energy bound) | full | low | C |
| 49 | N174 | conditional-gauge-proof | 2 (closed) | ML1: the boundary conditional gauge of the unit ball from its centre; constructor B failed | strong | low | C |
| 50 | N139 | u-large-bessel | 1 (closed) | The non-concentration lemma (B_⊥), which is numerically false for the natural lifted functionals | strong | low | C |
| 51 | N230 | triangle-dissection | 1 (paused) | A new admissible n (for example 7); only finite impossibility certificates exist | full | low | C |
| 52 | N190 | cantor-sums-measure | 1 (verified, novelty insufficient) | No concrete next statement; the first result is known in kind (Pourbarat 2015) | minor | low | C |

## Tier A

### A1. N178 `chemotaxis-bound`: Problem prob:radial
- **Statement.** Notation from `paper/chemotaxis-bound/main.tex`, lines 963–1038: μ = γ/8, and p₁(x,y) = ½ (x/y)^{μ/2} e^{−(x+y)/2} I_μ(√(xy)) is the time-one density of the squared Bessel process of dimension 2 − 2μ, started at x and killed at 0 (line 974; I_μ is the modified Bessel function).
  - Prove (F2a), p₁(x,y) ≤ C₂ μ^{−1/2} for x > 2(μ+1), and (F2b), p₁(x,y) ≤ C₂′ y^{−1/2} for all x, y > 0, with any absolute constants. By Proposition prop:Freduction (line 982) this is Conjecture conj:F (line 966).
  - Then prove Conjecture conj:L (ii) and (iii) (line 1020). By Remark rem:conditional (line 1030) these give sup_{t≥1} ‖P_t‖^rad_{1→∞} ≲ γ^{1/4}, the exact order by Corollary cor:B (line 179).
- **Why this statement.** These are the only missing inputs for the global radial bound. They are explicit and numerically confirmed with margin: √μ · sup_{x>2(μ+1)} p₁ ≤ 0.19946 < (2√(2π))^{−1} = 0.199471, and sup √y · p₁ ≤ 0.1962 (line 1001); any constants suffice. Part F is a special-function exercise, and part L is "of the same kind" as the verified Lemmas H and E (line 1028).
- **Read first.** Paper lines 963–1038; `targets/chemotaxis-bound/constructor_B.md` §8.3 (lines 338–421) and ledger rows B-F to B-F2b (lines 473–476).
- **Obstructions and forbidden routes** (all at line 964). The resolution δ₀ ≈ 16γ^{−3/2} of Lemma W suffices only for a − r₁ ≲ γ^{−1/4}. The ground-state bound V ≥ −(γ/2+1) loses e^{γ(a−r₁)²/2} outside the boundary layer, so item (ii) must use the full potential V = b²/4 + b′/2. The passage from radius 1 to a is nearly deterministic, so it does not smooth τ₁.
- **First 30 minutes.** Prove (F2b), and (F2a) on x > 2(μ+1), from an integral representation of I_μ or from Olver's uniform expansion of I_μ(μw) with explicit error bounds (line 1038). Check the constants at μ = 12.5 and 12500 with a short script. Record F in the ledger before starting L, and do (iii) first: E τ_a ≤ 1.5γ^{−1} log γ suggests an exponentially small bound.
- **Payoff.** Moderate (F alone: minor). The paper would get a version 3.

### A2. N205 `poincare-cube-lp`: Problem prob:gauss (the Gaussian version)
- **Statement.** There is p₀ < 2 such that ∫|φ|^p dγ_n − |∫φ dγ_n|^p ≤ ∫|∇φ|^p dγ_n for every n ≥ 1, every φ ∈ W^{1,p}(γ_n) and every p ∈ [p₀, 2). Here γ_n is the standard Gaussian measure on ℝ^n and |∇φ| is the Euclidean length of the gradient. The constant κ_p^G is defined at `paper/poincare-cube-lp/main.tex` line 98, and Problem prob:gauss is at lines 513–515.
- **Route, step 1.** Reduce to n = 1 and nondecreasing φ by Ehrhard's Gaussian symmetrization. The left side depends only on the distribution of φ, and the Gaussian Pólya–Szegő inequality ∫F(|∇φ*|) dγ ≤ ∫F(|∇φ|) dγ holds for convex F, in particular F(s) = s^p. `targets/poincare-cube-lp/constructor_A.md` lines 263–266 flag this reduction as plausible and unverified; the paper does not mention it.
- **Route, step 2.** Prove the one-dimensional statement near p = 2 by the compactness and second-order scheme of Theorem B (line 120), in the Hermite basis, with δ = 2 − p. At p = 2 linear φ is the only extremal, and its ratio is 1/E|Z|^p = 1 + 0.365δ to first order (line 522).
- **Why this statement.** It is a necessary condition for Problem prob:main (line 176), and line 511 calls it the "natural intermediate target". Step 1 makes it dimension-free, which is the hard part on the cube. Numerically the one-dimensional crossover is p* ≈ 1.1156, so there is room on [1.12, 2).
- **Obstructions and forbidden routes.**
  - The dictator x₁ has no Gaussian counterpart, so this does not settle prob:main.
  - The expansion in δ is not uniform when |∇φ| has spikes (line 511). In one dimension a steep piece of jump J and width w costs J^p w^{1−p}, which should keep spikes harmless.
  - Proposition E (line 155) rules out two-point or Bellman arguments that track only the pair (f, |∇f|) on the cube.
  - Φ-Sobolev inequalities for |x|^p are not admissible for sign-changing φ.
- **First 30 minutes.** State and prove the symmetrization lemma with exact hypotheses: Lipschitz φ first, then density; sign-changing φ by rearranging every superlevel set. Check with `code_A/gauss1d.py` that the one-dimensional minimizers are monotone. Then set up compactness on W^{1,p}(γ₁).
- **Payoff.** Moderate. Stretch: κ_p ≥ 1 − o(δ) on the cube, uniformly in n, would answer (Q2) negatively (line 511); that would be strong.

### A3. N213 `heat-smoothing-real`: Problem prob:sym, the missing lemma (L2)
- **Statement.** For 1 < p < ∞ there are ε, c > 0 such that ‖Δg‖_p ≤ (1−c) n ‖g‖_p for every symmetric g: {−1,1}ⁿ → ℝ of degree ≤ εn. Sources: `paper/heat-smoothing-real/main.tex`, Problem prob:sym (lines 464–466) and Problem prob:L1 (lines 172–174).
  - In the variable j = #{i : x_i = −1}, g = G(j) with G a polynomial of degree ≤ εn.
  - Δ is the Ehrenfest generator ΔG(j) = (j/2)(G(j) − G(j−1)) + ((n−j)/2)(G(j) − G(j+1)), acting on L^p of the Binomial(n, ½) law (`constructor_A.md` line 269).
- **Equivalent forms.** By Lemma refl (lines 205–211: ΔM = M(n − Δ), where M is multiplication by w_[n] = (−1)^j) and Corollary 3.10 of constructor_A, the statement is equivalent to:
  - the weak form (W), ‖Δf‖_p ≥ c′d‖f‖_p, and the constant-one form (C1), both for symmetric tail functions f of level d ≥ (1−ε)n;
  - the lazy Ehrenfest step I − Δ/n = (1/n)Σ_i E_i (E_i averages over x_i) being a strict contraction on symmetric top-tail functions.
- **Why this statement.** It is explicit, one-dimensional, and numerically true with room: the symmetric Bernstein constant is about 2.1k–2.2k ≤ 0.72n at p = 6, k = 0.32n, n ≤ 400 (lines 452–460).
- **Obstructions and forbidden routes.**
  - Hypercontractivity loses (p−1)^{−k/2}, and any Bernstein bound C k^γ with γ > 1 reaches only k = o(n).
  - The Stroock–Varopoulos route fails at large levels (constructor_A §5.6, lines 439–459).
  - The L² projection onto low degrees is exponentially unbounded on L^p, so Krawtchouk-coefficient arguments are out.
  - The statement fails at p = 1 (Ivanisvili–Vershynin–Xie) and in L^∞ (Proposition prop:linf, line 343). A proof must therefore use 1 < p < ∞, for instance through ℓ^p boundedness of a Riesz-type frequency projection (§5.5, lines 427–437).
- **First 30 minutes.** Test a discrete Mhaskar–Rakhmanov–Saff localization: polynomials of degree εn should carry their binomial L^p mass in |j − n/2| ≲ √ε·n, where the weight ratio b(j)/b(j−1) is bounded. Combine it with a local discrete Bernstein inequality to get ‖G(·±1) − G‖_p ≤ C√ε ‖G‖_p, and check numerically at n = 200, p = 6 that the difference ratio scales like √(k/n).
- **Payoff and tractability.** Moderate payoff. Tractability medium-low, since discrete potential theory may be needed near the edges of the window.

### A4. N123 `flotation-homothety`: Lemma (T2a′), hence uniform C³ rigidity
- **Statement.** Notation from `targets/flotation-homothety/constructor_D.md`: f ∈ C³ is real and π-periodic; d_j = Σ_{i≤j} ‖f^{(i)}‖_∞ (line 83); (SA) means d₂ ≤ η₀ = 1/100 and 0 < λ ≤ λ₀ (line 85).
  - Goal: under (SA) and d₃ ≤ η₀, the remainder N_λ(f) = Φ_λ(1+f) − Φ_λ(1) − L_λ f (line 722) satisfies ‖N_λ(f)‴‖_∞ ≤ C_N (d₃ + d₂/λ)(d₂ + d₁/λ), with C_N independent of λ and f (lines 766–769).
  - Together with (T1) (a sketch, lines 733–756) and (T2b) (standard but not written out, lines 773–789), this gives Theorem D.12 (lines 793–822): uniform C³ local rigidity for D ∈ (7/18, ½).
- **Why this statement.** It is the only missing lemma of the uniform C³ theorem. The quadratic level is proved from Lemma D.10, and the ratio is at most 0.213 on 8 families for λ ≥ 0.0125 [numerical] (lines 881–884; ledger line 1017). It also justifies the version 4 of the paper that is owed anyway: the verified fourth pass (explicit C³ and C² neighbourhoods) is in no paper (`AUDIT.md` lines 119–125).
- **Obstructions and forbidden routes.** Wiener-algebra (ℓ¹) estimates fail: N_λ involves composition with the body-dependent endpoint maps τ^∓, and by the Beurling–Helson theorem only affine changes of variable act boundedly on the Wiener algebra (lines 786–789). Any argument that does not use the equation at frequencies ≳ 1/λ fails by exactly one factor 1/λ (§7, lines 690–702; paper Remark rem:m3, lines 1095–1101).
- **First 30 minutes.** Expand N_λ(f)‴ with the formulas of Lemma D.3 into terms multilinear in (f, f′, f″, λf‴), composed with τ^∓. Bound each term with Faà di Bruno's formula, tracking only powers of λ. The target is that every term containing f‴ carries a factor λ (Lemma D.3(d)).
- **Payoff and tractability.** Minor payoff:
  - the uniform theorem moves from C⁴ to C³, and Problem prob:m2 for C² stays open;
  - local rigidity at each fixed D is already known qualitatively, from the C⁰ rigidity result of Alfonseca, Nazarov, Ryabogin, Stancu and Yaskin (ANRSY).
  - Tractability is medium, because (T1) and (T2b) must also be written out.

### A5. N060 `reflectionless-products`: half-line classification
- **Statement.** Notation from `paper/reflectionless-products/main.tex`: k(t) = sign(t)|t|^{−β} with β = s − d + 1 ∈ (0, 1); k-reflectionless is defined at line 102, the field W_ν at line 105, and the condition (H1) at line 109.
  - Let ν be k-reflectionless with (H1) and supp ν = [0, ∞), and assume Lebesgue measure on [0, ∞) is absolutely continuous with respect to ν. Then ν = c · t_+^{β/2} dt.
  - This is the half-line analogue of Proposition M (line 266).
- **Route.** Lemma pointwise (line 493) gives W_ν constant ν-almost everywhere, hence Lebesgue-almost everywhere on (0, ∞). Lemma derivative (line 823) then gives (−Δ)^{β/2} ν = 0 in distributions on (0, ∞). A nonnegative (β/2)-harmonic function on a half-line that vanishes outside it is a·x_+^{β/2} + b·x_+^{β/2−1}: these are the Martin kernels at ∞ and at 0, which the Kelvin transform swaps. Finally, (H1) excludes b ≠ 0 (compare Proposition G, line 196).
- **Why this statement.** It settles Conjecture conj:growth (lines 1558–1560) for measures without gaps, in the stronger form of a classification. The ingredients are classical potential theory plus lemmas already proved in the paper.
- **Stretch (moderate payoff).** Supports equal to [0, ∞) minus finitely many bounded gaps, using Lemma gap (lines 1527–1531: W_ν is strictly decreasing in gaps). This also touches Problem prob:gaps (line 1521).
- **Obstructions.** Constancy of the field is known only ν-almost everywhere (Problem prob:full and Remark rem:H(a)); this is why absolute continuity of Lebesgue measure is assumed. Self-similar measures with κ ≥ β that violate (H1) are not covered (line 1562).
- **First 30 minutes.** Locate a citable Martin representation of nonnegative σ-harmonic functions on (0, ∞), or prove uniqueness of the Martin kernel at 0 from the boundary Harnack principle and use the Kelvin transform. Check the passage from a measure to a function by mollification, as in Remark (a) at line 1105.
- **Payoff and tractability.** Minor payoff (one class; moderate if the stretch succeeds). Tractability medium-high.

## Tier B

### B1. N082 `bilipschitz-factorization`: lower bound on the local scale factor
- **Statement.** Work in the setting of subsection subsec:firstproof of `paper/bilipschitz-factorization/main.tex`, with φ the solution of Lemma 3.3 of Nazarov–Polterovich–Sodin (NPS), and assume |Dh_δ| ≤ L on D(z*, s).
  - Goal: λ_δ = δ^{−1} max_{|z−z*|≤δ} |h_δ(z) − h_δ(z*)| ≥ c₀ > 0 for all N ≥ 2, all γ and all small δ (Remark rem:missing, lines 508–510).
  - By that remark, this answers Problem prob:lip (lines 502–504) negatively.
- **Why this statement.**
  - The remark already derives the contradiction from this bound.
  - The heuristic is explicit: at scales δ ≪ |z − z*| ≪ 1, u_z is close to a multiple of (z − z*)^{N−1}, whose model (Proposition E(a)) is uniformly bi-Lipschitz, with errors summable over dyadic scales.
- **Obstructions.**
  - Corollary 5.1 does not rule out (Q2-Lip) (`AUDIT.md` lines 37–38).
  - Under a one-sided bound the blow-ups of Lemma blowup may degenerate.
- **First 30 minutes.** Write the dyadic-annulus comparison between h_δ and the model map of Proposition E(a), and sum the distortion errors over scales.
- **Payoff.** Minor. It strengthens the negative result for the NPS map; whether some other admissible map is bi-Lipschitz (the catalogue question) stays open.

### B2. N029 `uncentered-maximal-dimension`: a dimension-free covering constant
- **Statement.** Decide whether C^cov_n is bounded independently of n (open problem 1, line 620 of `paper/uncentered-maximal-dimension/main.tex`).
  - C^cov_n is the covering constant of Problem prob:fpl.
  - Lemma lem:cover (lines 496–511) gives C^cov_n ≤ 2^{n/2}; in the plane 1 + 1.454·10⁻⁵ ≤ C^cov_2 ≤ 2.
- **Why this statement.**
  - A bound C would give c_cube(n,p) ≥ p/((p−1)C) in every dimension, and R_p(1_E) ≥ 1 + C^{−p}/(p−1) for indicators.
  - These would be the first dimension-free lower bounds for the uncentered cube maximal operator in this range.
- **Obstructions.**
  - The exact fractional tiling with constant 1 is false (a square with two unit holes, exact certificate), so any bound is > 1.
  - Besicovitch-type arguments are dimension-dependent, and the gain in the bound of Ivanisvili–Jaye–Nazarov (IJN) is at most 1/((p−1)2ⁿ).
- **First 30 minutes.**
  - Try a subexponential bound for the maximal-inner-cube cover with randomly shifted grids of ratio closer to 1.
  - In parallel, compute the covering linear program on small voxel sets for n = 3 and 4, looking for growth.
- **Payoff.** Strong if bounded; moderate for a lower bound growing with n, which would close the covering route.

### B3. N105 `dilation-transport`: Problem prob:K2
- **Statement.** Prove Proposition K2 (`paper/dilation-transport/main.tex` lines 750–761) without the monotonicity hypothesis (b) on ρ_{x₁}(λ) = p(Φ(x₁, λ)) |det DΦ(x₁, λ)|.
  - Instead, assume the sparsity condition (I2) along all Knothe rays (Problem prob:K2, lines 883–885).
- **Why this statement.**
  - The paper names the missing ingredient: a two-dimensional analogue of Lemma transfer (one-sided sparsity transferred along the ray foliation Φ to a model where the bathtub step applies).
  - In dimension one the same step is done by Proposition boundary.
- **Obstructions.**
  - Without (b), the condition at boundary points alone fails already in dimension one (Theorem P7), so the conditions on the initial pieces of rays from interior points must be used.
  - The condition (HT) does not suffice for log-concave measures (Corollary product).
  - Cores that are not supergraphs need two-dimensional share identities.
- **First 30 minutes.** Rewrite the one-dimensional transfer lemma in the coordinates of the concave map from ν_κ, and try to carry it along Φ for a supergraph core.
- **Payoff.** Moderate.

## Notes

- **Suggested batches.**
  - First batch, now: A1–A5 as five constructors.
  - Second batch, as constructor slots free up: B1, then B2 or B3.
  - Paper versions: chemotaxis-bound version 3, poincare-cube-lp version 2, heat-smoothing-real version 2, flotation-homothety version 4 (including the verified fourth pass), and reflectionless-products version 4.
- **N123 without a new pass.** If N123 is not launched, a version 4 of the paper with the verified fourth pass alone is still worth a paper slot.
- **Unaudited constructor outputs.**
  - The only one worth an audit (about 1 hour) instead of a new pass is N069 constructor C. It claims Statement B on 2514 certified boxes, about 78% of the region Ω.
  - Not recommended: N116 E (failed), N089 B (method exhausted), N191 B, N053 A, and N056 A (the coordinator found nothing worth auditing).
- **Tier C entries with explicit lemmas** (N080 prob:worst, N138 q:junction, N109 Lemma U_m, N110 Lemma V, N130 (LOC)) need a new idea, not more time. Earlier passes record each of them as the point where the method stopped.
- **Never-attempted entries.** None qualifies. A note-writer run on N189 or N155 would be the cheapest way to look for a new angle if capacity is left over.
