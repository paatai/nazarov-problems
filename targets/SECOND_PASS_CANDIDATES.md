# Second-pass candidates (planning note, 2026-12-08)

**Scope.** This note covers only entries of `problems.yaml` with `literature_status: STILL OPEN` that have either `progress: partial` (37 entries in 34 target folders) or a recorded failed, paused or unaudited attempt with a concrete missing lemma (N056, N099, N187, N230). Excluded:
- entries that are SOLVED, PARTIALLY SOLVED or UNCLEAR;
- STILL OPEN entries with `progress: full`.

N082, N089, N116 and N151 are not ranked, because their first passes (wave 21) are still running.

**Sources read.** For each candidate: `AUDIT.md`, the NOTE.md ledger, the missing-lemma and open parts of the constructor files, and the open-problems or scope section of the final paper. From `STATE.md`: "Open but attacked (no full solution)" and the wave sections.

**Conventions.**
- *Payoff.*
  - **full**: would answer the catalogue question as recorded in `our_status`.
  - **strong**: a substantially stronger partial result.
  - **moderate**: a clean new case or regime.
  - **minor**: a small improvement or a prerequisite.
- *Tractability.* The chance that one constructor run of about 3 hours produces an auditable proof: high, medium or low, with intermediate grades.
- *Passes.* Constructor runs so far on this question. The items recorded in `mini-observations` came from the openness check, so they count as 0.
- *Priority.* The rank, plus a tier:
  - **A**: first batch;
  - **B**: when an A slot frees up;
  - **C**: no second pass without a new idea;
  - **W**: wait for running audits.

**Budget.** One constructor run (about 3 h) plus hostile audit and blind reconstruction gives roughly 12–15 second passes in 70 hours. Tiers A and B together hold 11 runs.

## Ranked table

In the table, m(E) denotes the length of E.

| rank | id | slug | next statement (one line) | payoff | tractability | passes | priority |
|---|---|---|---|---|---|---|---|
| 1 | N146 | mini-observations | For c∈(0,1), ε>0, δ₀>0 there is s₀ with m{u≤−cδ} ≥ m(E)^{c+ε} whenever δ≥δ₀ and m(E)≤s₀ (BNS comparison lemma + equal-mass atomisation) | full (closes the version recorded as open) | high | 0 | 1 A |
| 2 | N064 | gradient-curve-tail | Lemma RS: the pinning event around the explicit Archimedean spiral g_* satisfies (i′), (ii′) of the tentacle Lemma 5.1 | strong: Λ(R) ≤ CR^{3/2}(log R)^{1/4}, below the proved R^{8/5} | medium-high | 1 | 2 A |
| 3 | N078 | gef-deviations | For fixed β>2, τ>0: log P{±n̄(r,h) > τr^β} = −(β/2−1)(τ/M_±)² r^{2β} log r (1+o(1)), with M_± = max(±h) | moderate (the t ≫ r³ regime at polynomial scales) | high | 1 | 3 A |
| 4 | N181 | smooth-backward-uniqueness | Theorem A and Corollary B for ‖D^l𝒢‖ ≤ C M_l ρ^{−l}, with (M_l) log-convex and quasi-analytic | moderate | medium-high | 1 | 4 A |
| 5 | N211 | lpp-weights | Lemma (M): every maximal path has ≥ κ‖x‖ turns with probability ≥ 1−e^{−κ‖x‖} (atomic law, E e^{t₀ω⁺}<∞, Eω⁻<∞) | strong (gives (T2); with (M′) it answers Question q:lower) | medium-low | 1 | 5 A |
| 6 | N069 | sphere-skeletons | Statement B on Ω. It suffices that no descending separatrix of s′ ends at s₂ or s₅. Realistic run: B on an explicit subregion of Ω | strong (N = 3 classified as figure-eight or theta) | low-medium | 2 | 6 B |
| 7 | N231 | mini-observations | Natural version: f_k ∈ A(𝔻), k ∈ ℤ, sup‖f_k‖∞ < ∞, (f_k(ζ)) Bohr a.p. for all ζ ∈ 𝕋 ⇒ is (f_k(0)) a.p.? | full | low-medium | 0 | 7 B |
| 8 | N210 | saw-maximal-paths | (NM), the small-slack case, for ν(max) ≥ 0.99 in d = 2; this gives (Fat) ⇒ (Conf) ⇔ (Sat) | strong (an exponential count instead of 2^{c√n/ln n}) | low-medium | 2 | 8 B |
| 9 | N068 | skeleton-topology | Decide Θ: either a certified realisation via Theorem soft, or almost-sure exclusion | moderate (realisation) / full (exclusion) | low-medium | 1 | 9 B |
| 10 | N123 | flotation-homothety | Problem local: C^m-close to an ellipse and D ∈ (½−ε, ½) ⇒ ellipse | strong | medium-low | 1 | 10 B |
| 11 | N080 | rademacher-exponent | Problem DL: D(ν) ≤ exp(A₀log²(2/ν)) D(min{(1+c)ν, 9/10}), giving κ* ≤ 3 | strong (κ* ≤ 3; now 2 ≤ κ* ≤ 4) | medium-low | 1 | 11 B |
| 12 | N133 | zygmund-exponent | (ML1) for every R gives β* = 1; first test case: random multi-scale dust | full | low | 2 | 12 C |
| 13 | N161 | density-zero-spectrum | Problem dioph: a Riesz skeleton with (S1), (S2) and full-measure periodisations exists | minor (prerequisite for Problem M1) | medium | 1 | 13 C |
| 14 | N187 | bounded-onb-exponentials | TC: bounded ONB of exponentials for the two-cluster space P_{n−1} ⊕ e^{iDx}P_{n−1}, D ≍ n | moderate (a test case) | medium-low | 1 (unaudited) | 14 W |
| 15 | N134 | semi-one-sided | (L*) with constants independent of M, for F thick by arcs at one scale; first open case: lacunary head with F nowhere dense | strong | medium-low | 2 | 15 C |
| 16 | N060 | reflectionless-products | Problem halfline: a k-reflectionless ν ≠ 0 with supp ν ⊂ [0,∞) is a single atom (Theorem F covers finite ν) | minor-moderate | medium-low | 1 | 16 C |
| 17 | N178 | chemotaxis-bound | Problem kernel: γ-uniform rim bound e^{H(0)}q_u(r₁,r₁) ≤ C(1+u^{−1/2}), giving the ledger bound C5 in general | minor-moderate | medium-low | 1 | 17 C |
| 18 | N180 | nonsmooth-decay | Intermediate regularity: a non-smooth bounded decaying solution with 𝒢 ∈ C^{1,α}; examples of (S2) need 𝒢 ∉ C² | moderate | low | 1 | 18 C |
| 19 | N234 | turan-small-sets | Progression of clusters with s ≍ m ≍ √n: ∫_{I∖G}‖h‖² ≤ ½∫_I‖h‖² uniformly in s | moderate | medium-low | 1 | 19 C |
| 20 | N055 | reflectionless-growth | Lemma LAL for s ≥ 2; a growth exponent above s/2 | moderate | low-medium | 2 | 20 C |
| 21 | N083 | quasisymmetry-scale | Lower bound a(c)/log n at the wavelength scale; a fixed C at radii ≫ 1/n | moderate | low-medium | 2 | 21 C |
| 22 | N099 | boundary-doubling-lipschitz | ML1 (conical almost-monotonicity) of the unaudited first pass | not assessable until audited | not assessable until audited | 1 (unaudited) | 22 W |
| 23 | N138 | mps-inequality | C(1) > 0; first case: two-block sets | minor | medium-low | 1 | 23 C |
| 24 | N129 | turan-constant | Questions O and Z of the paper (is A_∞ = 4?) | moderate | low | 1 | 24 C |
| 25 | N223 | lattice-lebesgue | (Q*₂) via lemma ML-B | moderate | low-medium | 2 | 25 C |
| 26 | N191 | packing-cantor-sums | Fixed pair: lemma SNR of the unaudited constructor B; the model counterexample rules out soft arguments | moderate | low | 2 | 26 W |
| 27 | N105 | dilation-transport | Problem single (one transport map, dimension 1), then n ≥ 2 | minor-moderate | low-medium | 1 | 27 C |
| 28 | N132 | zygmund-union | Lemma S (uniform constants for unions of k arcs) | moderate | low-medium | 1 | 28 C |
| 29 | N233 | random-sparse-zygmund | General E (unions of up to n−1 arcs); blind check of A4.4 first | moderate | low-medium | 1 | 29 C |
| 30 | N047 | riesz-max-principle | (ML_1) of the paper; (ML_s) is a well-known hard problem | moderate | low | 1 | 30 C |
| 31 | N131 | abn-constant | Sharp exponent for two general sets | full | low | 2 | 31 C |
| 32 | N033, N034 | cww-constant | Exact c (is c = c_ch?); 𝔹 on (1, √3); remove the computer-assisted step | minor | low | 1 | 32 C |
| 33 | N066 | basin-tails | Close the large gap between the proved tail bounds | moderate | low | 1 | 33 C |
| 34 | N087 | nodal-concentration | Get past the exponent-3 barrier recorded in AUDIT.md (needs a two-sided argument) | moderate | low | 1 | 34 C |
| 35 | N096 | nodal-variance | Order of Var N(f_n) (conjectured n²) | full | low | 1 | 35 C |
| 36 | N141, N142 | large-spaces | FD-Q3 for general bodies (equivalent to a question of K. Ball) | full | low | 1 | 36 C |
| 37 | N235 | energy-chain | ML-W (front stability) | strong | low | 4 | 37 C |
| 38 | N056 | homogeneous-czo-wolff | Lemmas ML and BC of A7 (paused) | not assessed | low | 1 | 38 C |
| 39 | N230 | triangle-dissection | A new admissible n (paused; the finite search found none) | not assessed | low | 1 | 39 C |

## The top 12

**1. N146 (`mini-observations`): the |E|^{c+ε} bound of Borichev–Nazarov–Sodin.**

*Statement.* Let u = U^μ + C, where μ ≥ 0 is compactly supported with μ(ℂ) ≤ 1, and u ≤ 0 on [0,1]. Let δ > 0 and E = {x ∈ [0,1] : u(x) ≤ −δ}. Prove: for all c ∈ (0,1), ε ∈ (0, 1−c) and δ₀ > 0 there is s₀(c, ε, δ₀) > 0 such that δ ≥ δ₀ and 0 < |E| ≤ s₀ imply |{u ≤ −cδ}| ≥ |E|^{c+ε}.

*Route.*
1. If max_{[0,1]} u = −M with M ≥ cδ, the bound is trivial. Otherwise pass to v = u + M, with δ′ = δ − M > (1−c)δ. Then {v ≤ −cδ′} ⊆ {u ≤ −cδ}. Put any missing mass at a far point, so that μ(ℂ) = 1.
2. Approximate μ weakly by equal-mass atomic measures, supported in a fixed compact set. Then u_n = (1/n)log|P_n| + C_n converges to u in measure on [0,1], and the principle of descent gives limsup max u_n ≤ max u.
3. Apply the comparison lemma of [BNS, §3], as recalled in Remark rem:poly: |𝓔_Q(tδ)| ≥ |𝓔_Q(δ)|^{t+γ} once |𝓔_Q(δ)| is small depending only on (δ₀, γ, t₀). Use it for Q_n(y) = P_n((1+y)/2) with slightly perturbed (c, δ), then let n → ∞.

*Why tractable.* Every ingredient is published or standard, and BNS themselves expect this route to work.

*Check first.* In the source, confirm that the smallness threshold in BNS §3 does not depend on the degree. Optional: decide whether the dependence of s₀ on δ₀ is necessary.

*Payoff.* Together with Theorem thm:bns and Corollary cor:log, the answer becomes |E|^{c+o(1)}, and no better than |E|^c(log(1/|E|))^{c−1}. The sharp log-corrected bound κ(c)|E|^c(log(e/|E|))^{c−1} remains a stretch goal.

*Passes and obstructions.* No constructor run; no recorded obstruction.

*Files.*
- `paper/mini-observations/main.tex`, section "Sublevel sets of logarithmic potentials" (about lines 243–410: Theorem thm:bns, Corollary cor:log, Remark rem:poly, Scope and novelty);
- `catalog/openness/E1_uncertainty.md`, block P026-Q1 (line 432);
- `targets/mini-observations/AUDIT.md`;
- BNS, Math. Scand. 95 (2004), arXiv:math/0301217, §3 and §6.2.

**2. N064 (`gradient-curve-tail`): Lemma RS (robust spiral).**

*Statement* (constructor_A.md, line 300). There are absolute A₀ and C with the following property. For L ≥ L₀ take g = √(A₀ log L), ρ_in = L^{1/4}, πρ_out² = gL, v = (gL)^{−1/2}, W = ½, η = L^{−C}, a = C√(log L) and σ₀ = 2. Then every f in the pinning event E satisfies conditions (i′) and (ii′) of Lemma 5.1 on the strip of half-width W around p([C, L−C]). Here:
- E = {|ξ_k − c_k| ≤ ηe^{−D(√k)} for k ≤ K₀ = (ρ_out + a)²} ∩ E_tail;
- c_k are the Fock coefficients of g_*(z) = ∫₀^L A(s)e^{iψ(s)}k_{p(s)}(z) ds;
- p is the Archimedean spiral with gap g.

*Content.* (a) Uniform stationary-phase asymptotics of g_* and ∇U on the strip, with explicit constants. The constructor calls this "careful but standard"; it was done numerically in §6. (b) Control of the other turns, and (c) the pinned remainder; both are called routine.

*Why tractable.* The statement is fully explicit. Lemma 5.1, Proposition 5.2 and the cost of E are already proved. The numerics found no violation in 240 checks at arm lengths 286, 679 and 1229.

*Payoff* (Corollary 5.3). Λ(R) = −log P(ℓ_z > R) ≤ CR^{3/2}(log R)^{1/4}. So the length tail would be heavier than the distance tail (exponent 8/5). The lower side, Lemma SL (§7), is heuristic and stays open, so the entry stays partial.

*Passes.* 1.

*Files.*
- `targets/gradient-curve-tail/constructor_A.md` §5 (Lemma 5.1, Proposition 5.2, "The spiral function", Lemma RS, Corollary 5.3) and §7;
- `NOTE.md`, `AUDIT.md`;
- `paper/gradient-curve-tail/main.tex`, open problems (around line 610).

**3. N078 (`gef-deviations`): huge deviations at polynomial scales.**

*Statement.* Let h ∈ C²₀(ℂ) be real and not identically zero, with M₊ = max h and M₋ = max(−h). For fixed β > 2 and τ > 0, as r → ∞:
- if M_± > 0, then log P{±n̄(r,h) > τr^β} = −(β/2 − 1)(τ/M_±)² r^{2β} log r (1+o(1));
- if M_± = 0, the probability is 0 for large r.

*Upper bound for the probability.* Remark rem:krishnapur, with ‖h‖∞ replaced by M_± and α = β (Krishnapur, J. Stat. Phys. 124 (2006), Theorem 3).

*Lower bound* (the missing half). Re-centre the GEF at rx₀, where x₀ maximises ±h; translation invariance allows this. Consider the event that the coefficient ζ_m, with m ≈ τr^β/((1−ε)M_±), dominates all other terms on |z| = δr and on |z| = Kr, where D(x₀, K) ⊇ supp h. By Rouché, this event gives exactly m zeros in D(rx₀, δr) and none in the annulus out to radius Kr, so ±n(r,h) ≥ (M_± − o(1))m. The probability of the event is exp(−m² log(√m/(δr))(1+o(1))), which matches.

*Why tractable.* This is the standard overcrowding construction made explicit, and the other half is already in the paper.

*Optional extension.* The same asymptotics uniformly for λ/r² → ∞, in the form (λ/M_±)² log(√λ/r). This needs Krishnapur's proof, not only his statement.

*Payoff and what stays open.* This settles the t ≫ r³ regime at polynomial scales of the problem "Macroscopic and larger deviations". Still open: t = cr³ with large c, and the fixed-κ rate function, so the entry stays partial.

*Not needed.* The paper's "Small κ" problem is already answered by Corollary cor:kappa of `paper/tsirelson-moderate` (N077). Record that in the ledger rather than re-attacking it.

*Passes.* 1.

*Files.*
- `paper/gef-deviations/main.tex`, Remark rem:krishnapur (lines 709–711) and the problems at lines 738–744;
- `targets/gef-deviations/AUDIT.md`;
- `paper/tsirelson-moderate/main.tex`, lines 649–675.

**4. N181 (`smooth-backward-uniqueness`): quasi-analytic nonlinearities.**

*Statement.* Assume the hypotheses (NZhyp) of the paper. Suppose that on a ball containing the values of the solutions, ‖D^l𝒢(z)‖ ≤ C M_l ρ^{−l} for all l, where (M_l) is log-convex, M₀ = 1, and the Denjoy–Carleman class C{M_l} is quasi-analytic (Σ M_{l−1}/M_l = ∞). Show that bounded solutions lie in a quasi-analytic class in t on (0,∞). This is the analogue of Theorem A, where M_l = l! gives the analytic case. Backward uniqueness, the analogue of Corollary B, then follows from the identity theorem.

*Why tractable.* Classes with log-convex weights are closed under composition, and the identity theorem holds in them. The only recorded obstacle is that Lemma R uses the factorial form through a geometric series; it needs a Faà di Bruno estimate with the weights M_l.

*Payoff.* Moderate: a strictly larger class. The C^∞ question (Problem ML) and intermediate regularity stay open.

*Passes.* 1.

*Files.*
- `paper/smooth-backward-uniqueness/main.tex` (Theorem thm:A, Lemma lem:R, Corollary cor:B, §Open problems at lines 598–607);
- `targets/smooth-backward-uniqueness/NOTE.md`, `AUDIT.md`.

**5. N211 (`lpp-weights`): lemma (M) under a heavy lower tail.**

*Statement.* The law of ω₀ is purely atomic and non-degenerate, with E e^{t₀ω₀⁺} < ∞ for some t₀ > 0 and Eω₀⁻ < ∞. Claim (M): for every β > 0 there is κ > 0 such that P(some π ∈ Π_max(x) has fewer than κ‖x‖ turns) ≤ e^{−κ‖x‖} for all x ∈ C_β with ‖x‖ large.

*What it gives.* By Remark rem:reduction, the rest of the proof uses the moment hypothesis only through Corollary cor:turns. So (M) gives (T2), and together with (M′) it gives (T1). Here (M′) says: some β > 0 has P(some maximal path of length n ends outside C_β) ≤ e^{−βn}. (T1) and (T2) together answer Question q:lower.

*Obstruction (recorded).* Comparing a straight run of length ℓ with its ℓ parallel detours costs only about ℓ^{−1/2} per run. Any cost polynomial per run loses to the e^{H(κ)n} paths with κn turns, so the second pass needs a cost exponential in the run length. Absolute bounds such as Proposition prop:mu are false under heavy lower tails, so the comparison must be relative.

*Passes.* 1.

*Files.*
- `paper/lpp-weights/main.tex` (Question q:lower and Remark rem:reduction, lines 701–717; Corollary cor:turns; Lemma lem:surgery);
- `targets/lpp-weights/constructor_A.md`, `AUDIT.md`.

**6. N069 (`sphere-skeletons`): Statement B.**

*Statement* (constructor_B.md §10). For every c in the explicit connected two-maxima region Ω, the two descending separatrices of the saddle s′ end at the zeros 1 and ω.

*Already proved.* B implies Conjecture C: the N = 3 types are exactly figure-eight and theta. B in turn follows from (B′): no descending separatrix of s′ converges to s₂ or s₅. B also holds near the wall Π_C, near the Morse–Smale points of Π₀ (Proposition 10.1) and near the dipole axis.

*Numerics.* All 137 two-maxima configurations among 3000 random ones are theta. So are 299 of 300 samples in Ω; the remaining one is a root-finder artefact.

*Routes.* (a) c-dependent barrier arcs Γ. There is a proved sufficient criterion, explicit for lines and for field lines of log|w³−1| (Proposition 2′); lines and circles work for 5 of 12 sampled parameters. (b) The blow-up model F(u) = −Re(u³ + 3κu) − (3/2)|u|² at the ideal point of Ω, which has a barrier family for α > −1/4. The passage from this model to Ω is unproved.

*Realistic 3-hour goal.* B on an explicit subregion of Ω (near the ideal point, or where m′ is near 0), or a certified barrier for a compact part of Ω.

*Payoff.* The complete N = 3 case; the catalogue question asks about general N.

*Obstructions.* Six failed routes are listed in §10.

*Passes.* 2.

*Files.*
- `targets/sphere-skeletons/constructor_B.md` §8–§10 (Statement B at line 332, Proposition 10.1 at 353, failed attempts at 398, routes at 413, blow-up at 429);
- `code_B/` (`sample_omega.py`, `fold_probe.py`, `barrier_circles.py`, `test_bisectors.py`);
- `AUDIT.md`.

**7. N231 (`mini-observations`): almost periodicity at the centre, natural version.**

*Statement.* Let f_k ∈ A(𝔻) for k ∈ ℤ, with sup_k‖f_k‖∞ < ∞, and suppose (f_k(ζ))_{k∈ℤ} is Bohr almost periodic for every ζ ∈ 𝕋. Must (f_k(0))_k be almost periodic?

*Known* (openness block).
- The Bohr coefficients a_λ are boundary values of bounded analytic functions, so a_λ is not identically zero only for λ in a countable set Λ₀.
- If the boundary spectra lie in Λ₀ for almost every ζ, a Bochner-integral argument gives "yes".
- So a counterexample needs ζ-dependent frequencies outside Λ₀, each one living on a null set of ζ.
- Analyticity must be used: the harmonic family z^k, z̄^{|k|} fails.

*Goal.* Either show that analyticity forces the spectra into Λ₀ almost everywhere, or build a uniformly bounded counterexample. For the counterexample, the outer-function, limit-periodic construction of the unbounded case is the template. The one-sided Weyl and Besicovitch versions are side targets.

*Payoff.* A full answer to a question from Nazarov's own problem page.

*Tractability.* Unclear: there has been no constructor run, and the direction is unknown.

*Files.*
- `catalog/openness/W001_unsolved_page.md`, block W001-Q3 (lines 110–135);
- `paper/mini-observations/main.tex` (abstract item (4); Proposition prop:onesided; Scope and novelty, around lines 676–690);
- `targets/mini-observations/AUDIT.md`.

**8. N210 (`saw-maximal-paths`): condition (NM).**

*Statement* (paper, §Slack). Take laws with ν({max}) ≥ 0.99 in d = 2. Then there are δ, ε, η > 0 such that, for all large n and all ∗-connected Γ ⊂ ℤ²∖{0} with I(Γ) finite and 2√(n+1) ≤ |Γ| ≤ ηn:
P(N_n^{I(Γ)} ≤ 2^{δn} and n ≤ L^{I(Γ)} < n+εn) ≤ e^{−δn}.

*What it gives.* Combined with the large-slack case, (NM) gives (Fat). (Fat) gives (Conf), which is equivalent to (Sat) by Proposition B8. Together this is an exponential count of maximal SAWs, instead of 2^{c√n/ln n} (B10).

*Large-slack case.* Lemma uturn handles it, provided long open paths can be produced except with probability e^{−δn}; this is still undone.

*Obstructions.* Small slack is the core case. Holes can force a unique longest walk in 5×5 and 6×6 boxes. S15 was withdrawn.

*Passes.* 2.

*Files.*
- `paper/saw-maximal-paths/main.tex`, lines 780–860;
- `targets/saw-maximal-paths/constructor_B.md`, `NOTE.md`, `AUDIT.md` (lines 77–104).

**9. N068 (`skeleton-topology`): the configuration Θ.**

*Statement.* Decide whether Θ occurs with positive probability in the GEF skeleton. Θ is a triangle m, u, w, plus three edges from m to an interior vertex v, with all faces marked.
- (a) Realisation. By Theorem soft, it suffices to exhibit an entire g satisfying (S1)–(S4) whose patch at three zeros is Θ. Its skeleton must be certified, for example by interval arithmetic. This would answer [Iva1, Question 12.4] negatively, by Proposition prop:theta-intro.
- (b) Exclusion almost surely. This would answer the source's Question 12.5 affirmatively. It also follows from an affirmative answer to Question 12.4.

*Numerics.* No Θ-type vertex among 3018 degree-3 maxima, against about 4.7 expected under independence. This favours (b), for which there is no route yet.

*Cheap parallel item.* The blind check of the hostile-only items §1.3(ii), C4a, C4b, C4d, C6 and Proposition H.

*Passes.* 1.

*Files.*
- `paper/skeleton-topology/main.tex` (Proposition prop:theta-intro at line 212, Theorem soft, lines 843–858);
- `targets/skeleton-topology/constructor_A.md`, `AUDIT.md`.

**10. N123 (`flotation-homothety`): Problem local.**

*Statement.* Are there m ≥ 2, γ > 0 and ε > 0 such that the following holds? Every origin-symmetric planar convex body K with K^D = λK for some D ∈ (½−ε, ½), and with ‖h_{AK} − 1‖_{C^m} < γ for some A ∈ GL(2), is an ellipse.

*Payoff.* With Corollary cor:compact, this gives rigidity for D near ½ in every precompact C^m class. This is strong, but it is not Question (Q).

*Obstructions.* The linearised multipliers degenerate like β³ and β⁶ as D → ½, so the implicit-function argument loses uniformity. A Lyapunov–Schmidt expansion to those orders is the natural attempt. Hausdorff limits as D → ½ are Radon bodies that may fail to be C², for example the affine-regular hexagon.

*Passes.* 1.

*Files.*
- `paper/flotation-homothety/main.tex` (Problem prob:local at line 541, Corollary cor:compact, Proposition prop:limit, line 133);
- `targets/flotation-homothety/constructor_A.md`, `AUDIT.md`.

**11. N080 (`rademacher-exponent`): Problem DL.**

*Statement.* Are there absolute A₀, c > 0 such that D(ν) ≤ exp(A₀ log²(2/ν)) D(min{(1+c)ν, 9/10}) for all ν ∈ (0, 9/10)?

*What it gives.* By Proposition prop:DL(a), log D(ν) ≤ C log³(2/ν), hence (DI₃) and κ* ≤ 3. The current bounds are 2 ≤ κ* ≤ 4. DL would follow from the spreading statement at line 697.

*Obstructions.* DL is proved for single-scale sets (Lemma 4.3). Multi-scale, Cantor-type sets are the heuristic obstruction.

*Passes.* 1.

*Files.*
- `paper/rademacher-exponent/main.tex` (§Towards κ* ≤ 3 from line 622; Problem prob:DL at line 690; Proposition prop:DL);
- `targets/rademacher-exponent/constructor_A.md`, `AUDIT.md`.

**12. N133 (`zygmund-exponent`): (ML1).**

*Statement* (Proposition prop:implications(a)). For R given, there are A ≥ 1, c > 0 and μ₀ ∈ (0,1) such that D_R(μ) ≤ e^{w_A(μ)}D_R((1+c)μ) for 0 < μ ≤ μ₀, where w_A(m) = A(R/m)log(AR/m). If this holds for every R, then β* = 1. Nazarov's iteration gains only μ²/(32R) per step, which is why it stops at β* ≤ 2. Remark rem:local gives an equivalent relative Zygmund–Remez form, which is easier to test.

*First test.* Random multi-scale dust: is log C = o(n²) with high probability? Then (ML2), or β* < 2.

*Assessment.* Full payoff, but low tractability: two passes made no progress on general E. Run it only if the dust test gives a new mechanism.

*Files.*
- `paper/zygmund-exponent/main.tex` (§What would improve the exponent, lines 661–700);
- `targets/zygmund-exponent/constructor_B.md`, `AUDIT.md` (line 18).

## Notes

- **First batch (tier A):** ranks 1–5, run in parallel. Ranks 1 and 3 are the most likely to finish in one run.
- **Second batch (tier B):** ranks 6–11, as slots free up.
- **Waiting (tier W):** N187 and N099 (audits running), and N191 (constructor B unaudited). Re-rank them after their verdicts. Do the same for N082, N089, N116 and N151 once their first passes are audited.
- **Below rank 12:** these entries have either no concrete next statement that fits a 3-hour run, or several earlier passes that stopped at the same obstruction. N235, with 4 passes, should not get a fifth without a new idea.
