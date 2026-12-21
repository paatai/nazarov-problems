# Seventh-pass candidates (planning note, 2026-12-21 02:00–02:33 PST)

**Scope.** Up to six new attack candidates for the rest of the continuation run (the run ends at 19:05 PT on Mon Dec 21,
2026). A constructor has about 4–5 hours, then a hostile audit and a blind reconstruction (about 2 hours), so the target
is grade A (about 3 hours for a strong constructor) or a well-scoped B. A candidate is a precise sub-question whose proof
would be a genuine new partial result: a natural special case, a weaker but nontrivial bound, one direction, a sharp
counterexample, a reduction with content, or the next step beyond a verified partial result on a half sheet. This pass
looked for:
- (a) transplants of this run's verified proofs (N100, N196, N052/N051, N143/N144/N145, N094, N095 v2, N225, N162, N191,
  N186, N067(b)) to neighbouring problems;
- (b) next steps on half sheets whose "What remains" names a concrete, non-constant item;
- (c) red entries with a concrete new angle;
- and it evaluates the queued "N095(b) upper tail (grade B)" (rank 2 below).

**Pool.** Every half or red entry of `problems.yaml` (recounted 02:30 PT: 73 half = `progress: partial`; 75 red = no
`progress` and `literature_status` not SOLVED; also 43 green and 46 yellow, 237 in all), excluding:
- in flight: N047 (round spheres), the N095(b) lower tail (`targets/kostlan-lower-tail/`: hostile audit VALID at 02:23 PT;
  `blind_reconstruction_A.md` reports K0–K2 VALID in its status log at 02:26 PT; the coordinator's verdict is pending),
  N180 (C^{1,α}), N094 trigonometric ensemble on the torus, N196 tricosm/hexacosm, N116 (Barker–Larman);
- the famous list of `FOURTH_PASS_CANDIDATES.md`;
- AI-claim-only problems and items (`catalog/recheck/LOG.md`; the list in `SIXTH_PASS_CANDIDATES.md`), including every
  remaining item of N186 (see the rejections);
- constant-only and constant-like questions (no constant chasing);
- the fifth- and sixth-pass rejections, unless a concrete new angle is named.

**Sources read (about 30 minutes of reading; skimmed; nothing below is proved).**
- `targets/SIXTH_PASS_CANDIDATES.md` (format, pool, exclusions, rejections, notes), `FIFTH_PASS_CANDIDATES.md`,
  `FOURTH_PASS_CANDIDATES.md`, `STATE.md` (top section, 01:59 PT), `problems.yaml` (status fields), `catalog/recheck/LOG.md`.
- "Our progress" and "What remains" of the sheets N051, N052, N055, N060, N067, N078, N094, N095, N099, N100, N143, N144,
  N145, N162, N186, N191, N196, N225.
- Verified-target files: `AUDIT.md` of maxima-basin-tails, plane-wave-variance, kostlan-variance, nodal-concentration-bf,
  reflectionless-codim-one, bang-degree, kostlan-lower-tail; `targets/kostlan-variance/constructor_A.md` §10;
  `targets/kostlan-lower-tail/constructor_A.md` §3 (literature) and the ledger of §§6–11;
  `targets/nodal-concentration-bf/constructor_B.md` §§5–10 (Propositions E, J, Lemmas T, H/H′, Theorem B, B′, obstacles
  O1–O5); `targets/bang-degree/constructor_A.md` §4; `targets/fiid-matchings/constructor_B.md` §4 (Propositions 4.1–4.3,
  Remark 4.4) and §7; `targets/plane-wave-variance/constructor_A.md` (closing remarks 1–5).
- Web, for ranks 1–4 (02:20–02:28 PT): Nazarov–Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61
  (2020) 123302 [NS20]; Beliaev–McAuley–Muirhead, *A covariance formula for the number of excursion set components…*,
  AIHP 61 (2025), arXiv:2303.07823 [BMM25] (Theorem 3, Question 1, (9)–(10)); Bowen–Kun–Sabok, arXiv:2106.01988v2, §9
  (Lemma 9.1 and its proof) [BKS]; Murray, arXiv:2612.10338 (Dec 7, 2026); Kastner–Lyons, arXiv:2310.20047v3;
  Csóka–Lippner, arXiv:1211.2374; Gayet–Welschinger and Lerario–Lundberg (expected Betti numbers of Kostlan
  hypersurfaces); Gayet's lecture notes (Letendre's volume variance); Aguirre–Nguyen–Wang, arXiv:2402.08773 [ANW].
- Not read: BMM24's positivity proof (flagged in ranks 1 and 3), NSV07's long-curve proof, most constructor files in full.

**Honest summary.** Six candidates survive; none is a famous problem, AI-claim-only, constant-like or in flight.
- Ranks 1 and 3 rest on one mechanism that no verified file uses: a first-order Hoeffding projection onto independent
  localized Gaussian pieces, plus a "big-bump" lemma. A large coefficient on one piece kills every nodal component in a
  region of size growing with the coefficient and creates only boundary effects. Rank 1 (Kostlan, the matching lower bound
  Var N ≳ n^{m/2}) has Gaussian bumps and a thin transition shell, so I rate it A/B. Rank 3 (BMM25's Question 1, σ² > 0)
  needs the far-field control under power decay and an oscillating bump when ∫q = 0, so it is B.
- Rank 2 is the queued N095(b) upper tail. Every ingredient is a verified repository file, and Kostlan's polynomial
  structure makes two steps easier than for Bargmann–Fock. I rate it A/B (queued as B). It reuses §§6–8 of the lower-tail
  proof, whose blind reconstruction reports VALID (02:26 PT), so it can start once the coordinator records that verdict.
- Rank 4 is a combinatorial conjecture of our own N196 constructor, with 201/201 numerical checks. It is grade B, with a
  range-one fallback that looks grade A.
- Ranks 5 and 6 are cheap transplants named in "Still open" / "What remains" (an analytic class for the N095 upper tail;
  levels ℓ ≠ 0 for the N225 plane-wave theorem). Their value is moderate.
- The red pool gave nothing new: every red entry not excluded is famous, AI-claim-only, constant-only, or a fifth/sixth-pass
  rejection, and the mechanism of ranks 1 and 3 does not reach any of them.

**Difficulty.** A = about 3 hours for a strong constructor (a transplant, or a short new argument on top of verified or
published results); B = about a day (a new idea is needed at one identified step); C = longer, or unclear.

## Ranked list

| rank | id | sub-question (short) | disk move if it works | difficulty |
|---|---|---|---|---|
| 1 | N094 | Kostlan's ensemble on S^m, m ≥ 2: Var N(f_n) ≥ c_m n^{m/2}, matching our verified upper bound, by independent localized bumps (Gershgorin) and a first-order Hoeffding projection | half → half, stronger (Var N ≍ n^{m/2} for Kostlan) | A/B |
| 2 | N095(b) | Kostlan on S²: P{N(f_n) > (ν_BF + ε)·4πn} ≤ C e^{−c√n} (upper tail, transplant of the verified planar speed-R theorem (5)); large components at speed n^{m/2} for all m; m ≥ 3 at some speed if (5) extends | half → half, stronger (two-sided exponential concentration for Kostlan) | A/B |
| 3 | N225 (Q2) | White-noise fields q*W in d ≥ 2 with power decay β > β₀ (β₀ < 9d) and no sign condition on ∫q: Var N(R) ≥ cR^d, hence σ² > 0 in BMM25 Theorem 3 (their Question 1) | half → half, stronger | B |
| 4 | N196 | Two-ended Γ with Γ/Δ ≅ Z, \|Δ\| even, Cay(Γ,S) not bipartite: gcd(P) = 1 for the slab set P (constructor B's conjecture), completing the two-ended case; fallback π(S) ⊆ {−1,0,1} | half → half, stronger (two-ended groups classified) | B (fallback A) |
| 5 | N095(a) | Upper tail at speed R (and large components at speed R²) for analytic white-noise fields beyond Bargmann–Fock: q holomorphic in a strip with power decay β > 2 | half → half, stronger | A/B |
| 6 | N225 | Random plane wave at a fixed level ℓ ≠ 0: concentration at rate ε^{3+γ}R and Var ≤ C_γ R^{10/3+γ}, improving BMM25's R^{7/2} there | half → half, stronger | A |

## 1. N094: the matching lower bound for the Kostlan variance

**Sub-question.** Let f_n be Kostlan's ensemble on S^m (centred Gaussian, E f_n(x)f_n(y) = (x·y)^n), m ≥ 2, and N(f_n)
the number of connected components of its zero set. Prove that there are c_m > 0 and n_0(m) with

  Var N(f_n) ≥ c_m n^{m/2}   for all n ≥ n_0.

With the verified upper bound (sheet item (1): Var N(f_n) ≤ C_m n^{m/2}) this gives Var N(f_n) ≍ n^{m/2} = L^m, the natural
guess of the sheet. The case m = 1 (zeros; Dalmao 2015, Var ≍ √n) is a sanity check, not a target.

**Why open (and not covered).**
- Sheet `problems/N094-*/problem.tex`, lines 148–151: "What remains. The matching lower bound Var N(f_n) ≳ n^{m/2}. The
  lower bound of [NS20] does not apply as stated, because the Kostlan kernel does not decay at antipodal points." The
  question (lines 66–68) asks for an asymptotic formula "or at least nontrivial upper and lower bounds", with the guess
  Var N(f_L) ≍ L^m for Kostlan.
- `targets/kostlan-variance/constructor_A.md` §10 left even Var N ≥ n^{σ/2} on S² open. It examined only two routes, both
  stuck:
  - the [NS20] antipodal modification: "blinking circles" cannot be excluded by Faber–Krahn for Kostlan;
  - the second Wiener chaos: this needs a Kurlberg–Wigman-type non-universality, "not attempted".
  No independent-block argument was tried. Numerics there: Var N/n ≈ 0.38 for 16 ≤ n ≤ 1024 on S².
- Literature (see the novelty check). [NS20] gives Var ≥ L^σ with an unquantified small σ for regular isotropic ensembles
  on S² ("power decay of correlations" up to the antipode), plus a modification for spherical harmonics. Kostlan is not
  covered.

**Route (one new mechanism; every other piece is standard or in the repository).**
1. *Independent bumps.* Choose centres c_1, …, c_J ∈ S^m with J ≍ ρ^{−m} n^{m/2}, pairwise at projective distance at least
   ρ/√n (distance to ±c_{j'}). Put K_c(x) = (c·x)^n. It lies in the reproducing kernel Hilbert space, with
   ⟨K_c, K_{c'}⟩ = (c·c')^n. Gershgorin bounds the Gram matrix: ‖G‖ ≤ 1 + Σ_{j'≠j} cos^n θ_{jj'} ≤ 1 + Ce^{−cρ²}.
   With a := ‖G‖^{−1/2} the frame bound gives a²Σ_j K_{c_j}⊗K_{c_j} ⪯ K. Hence f_n has the law of
   g + aΣ_j ξ_j K_{c_j}, with ξ_j i.i.d. N(0,1) independent of a centred Gaussian g.
2. *Hoeffding projection.* N is a function of the independent family (g, ξ_1, …, ξ_J), and first-order projections are
   orthogonal. So Var N ≥ Σ_j Var E[N | ξ_j] = J·Var Ψ(ξ). Here Ψ(t) := E N(f^{(j)} + a t K_{c_j}), and f^{(j)} := f_n −
   aξ_jK_{c_j} is independent of ξ_j with covariance K − a²K_{c_j}⊗K_{c_j}. By rotation invariance Ψ is the same for every j.
3. *Big-bump lemma (the real work).* Find t_1 = t_1(m) and δ = δ(m) > 0 with Ψ(t) ≤ E N(f_n) − δ for all t ≥ t_1,
   uniformly in n ≥ n_0. Then Var Ψ(ξ) ≥ P(ξ ≥ t_1)·δ², so Var N ≥ c J ≍ n^{m/2}. Heuristic, in scaled coordinates u
   (√n times the geodesic offset from ±c), where atK_c ≈ ±a t e^{−|u|²/2}:
   - *dead caps.* On |u| ≤ r_t := (2 log(at/M))^{1/2} we have |atK_c| ≥ M, which exceeds sup|f^{(j)}| there with high
     probability (Borell–TIS on a cap of scaled volume ≍ r_t^m, with M ≍ (log r_t)^{1/2}). So there are no zeros there.
     For f_n itself the same two caps carry about 2ν_BF vol(B_1) r_t^m components in expectation (NS16 local limit;
     uniform cell means as in `targets/kostlan-lower-tail/constructor_A.md` §11);
   - *thin shell.* Where atK_c ∈ [1/M, M], the radial derivative is about r_t·atK_c, which is large. The shell has scaled
     width ≍ (log M)/r_t, so the components meeting it number O(r_t^{m−1}) + o(1) in expectation, i.e. o(r_t^m);
   - *far field.* Where |atK_c| < 1/M, the count changes only through near-critical cells (flow-box stability lemma,
     `targets/nodal-concentration-bf/constructor_A.md` Lemma 2). With Gaussian decay in |u| the expected change is O(1);
   - net: Ψ(t) − E N(f_n) ≤ −c r_t^m + C r_t^{m−1} + C < 0 once r_t is large. Fix t_1 accordingly.
4. *Antipodes.* K_c(−x) = (−1)^n K_c(x), so each bump sits at ±c. Work on RP^m, as both Kostlan targets already do.
- Files to reuse:
  - `targets/kostlan-variance/constructor_A.md` (uniform local estimates, Kac–Rice framework), read-only;
  - `targets/kostlan-lower-tail/constructor_A.md` §§6–11 (white-noise representation, uniform Bulinskaya, cell means
    through the Bargmann–Fock coupling), once the coordinator has recorded the verdict on that proof;
  - `targets/nodal-concentration-bf/constructor_A.md` Lemma 2 (flow box).
- Consistency checks for the constructor:
  - m = 1 must give √n;
  - the planar analogue must give Var ≥ cR² for Bargmann–Fock (known, BMM24);
  - the mechanism must fail for spherical harmonics and the plane wave. There the Gram row sums Σ_{j'}|K(c_j, c_{j'})|
    diverge (kernel decay (n·dist)^{−(m−1)/2}), so a → 0, consistent with the known difficulty.

**Risks.**
- Uniformity in n of the big-bump lemma (Kostlan-to-Bargmann–Fock comparison on caps of a fixed large scaled radius).
  Standard, but it is the whole proof.
- Long components crossing the shell: bound them by the critical points of the shifted field near the shell (Kac–Rice
  with a density bounded uniformly in t there).
- f^{(j)} is nearly degenerate at c (Var f^{(j)}(c) = 1 − a² ≈ e^{−cρ²}). The dead-cap step needs only an upper bound on
  sup|f^{(j)}|, but compare Ψ(t) with E Ψ(ξ) = E N(f_n) directly; do not compare with Ψ(0).
- Mechanism overlap: BMM24 prove σ > 0 for planar q*W (β > 9d, ∫q > 0) by a martingale argument. I did not read that proof.
  If it uses the same "large local shift kills components" idea, rank 1 is a transplant of it to the sphere and must
  credit it; the Gershgorin bumps and the antipodal bookkeeping stay new.

**Novelty check (web, 02:20–02:24 PT).** Searched for a lower bound on the variance of the number of nodal components for
Kostlan's ensemble (any m), and for random real algebraic hypersurfaces in general. Found:
- [NS20] (Var ≥ L^σ on S², regular ensembles; Kostlan not covered, per kostlan-variance §10);
- Letendre 2018–19 (variance of the volume of the zero set, not of the component count);
- Gayet–Welschinger, Lerario–Lundberg (expected Betti numbers ≍ n^{m/2}; no variance);
- Dalmao (m = 1).
No bound of order n^{m/2}, and no n^{σ} for m ≥ 3, was found. The kostlan-variance novelty check (§11, Dec 20) found no
variance result of any kind for the Kostlan component count. Read first: [NS20] §§1–2 and the last section; BMM24 §§3–5
(see the risk); McAuley arXiv:2601.04002.

**Grade.** A/B: A if the big-bump lemma is routine (Gaussian bumps, thin shell), B if the shell bookkeeping needs real
effort.

**Disk move.** N094: half → half, stronger (Var N(f_n) ≍ n^{m/2} for Kostlan, every m ≥ 2). The question's weak form ("at
least nontrivial upper and lower bounds") would then be answered for Kostlan. Spherical harmonics and the trigonometric
ensemble remain, so not green.

## 2. N095(b): the Kostlan upper tail (the queued item, evaluated)

**Sub-question.** Kostlan's ensemble f_n on S^m, ν_BF as in the lower-tail theorem (E N(f_n) = (ν_BF + o(1)) vol(S^m)
n^{m/2}).
- (a) m = 2: for every ε > 0, P{N(f_n) > (ν_BF + ε)·4πn} ≤ C e^{−c√n} (the analogue of speed R for area R²).
- (b) Every m ≥ 2: with N^{≥δ} the number of components of diameter at least δ/√n,
  P{N^{≥δ}(f_n) > (ν_BF + ε) vol(S^m) n^{m/2}} ≤ C e^{−c n^{m/2}} (the analogue of sheet item (6)).
- (c) If the planar argument of (5) extends: m ≥ 3 at some speed n^{s_m}, s_m > 0.
Do not ask for the full speed n^{m/2} in (a). That is the analogue of Lemma U, which is open even for Bargmann–Fock.

**Why open (and not covered).**
- Sheet `problems/N095-*/problem.tex`, lines 219–223 ("Still open"): "part (b), which is not addressed: Kostlan's ensemble
  on S^m (natural rate e^{−cn^{m/2}}) …". The lower-tail claim (`targets/kostlan-lower-tail/AUDIT.md`, line 17): "Not
  addressed: the upper tail".
- `targets/kostlan-lower-tail/constructor_A.md` §3, lines 96–97, quoting Rivera–Vanneuville (AIHP 2019): for Kostlan
  polynomials the concentration "is not known (neither from below nor from above)". The only rate in the literature is
  BMR20 Cor. 2.18, which is *lower* concentration (lines 86–91).
- The rarefaction results (Gayet–Welschinger, Diatta–Lerario, Ancona, Letendre) concern counts of the order of the maximal
  count, not counts near ν vol (sheet, lines 214–217).

**Route.** Transplant (5) and (6) of the sheet (`targets/nodal-concentration-bf/constructor_B.md`: Proposition E,
Proposition J, Lemma T, Lemmas H/H′, Theorems B and B′), with the Kostlan truncation of the lower-tail proof.
1. Truncation and cells: `targets/kostlan-lower-tail/constructor_A.md` §§6–8. Exact white-noise representation on
   L²(C^{m+1}, γ); eigenvector cut-off with projective range 2arcsin(2r/√n); cube-sphere cells in a fundamental domain of
   x ↦ −x; remainder bounds to order 3, uniform in n.
2. Components meeting cell boundaries:
   - Kostlan is easier here: f_n restricted to a great circle is a trigonometric polynomial of degree n, so it has at most
     2n zeros there, deterministically;
   - locally, f_n is a polynomial (entire), and Jensen on discs of scaled radius O(1) in the complexification gives the
     joint exponential moments of the edge zeros, as (B6)/(B10) do for Bargmann–Fock.
3. Count in one box: Lemma T (degree √k, error 2^{−√k}, Cauchy estimates on complex polydiscs) is native to Kostlan
   (Diatta–Lerario, Ancona). The new lemma needed: growth of the complexified f_n on polydiscs of scaled radius O(1),
   uniform in n. This replaces the explicit entire kernel of constructor B, line 67.
4. Joint tails over well-separated boxes (Theorem B′), then summation over cells. This gives speed √(number of cells) = √n
   for m = 2.
5. (b): the grid argument of (6) at mesh δ/(2√n), at full speed.

**Risks.**
- The uniform complexification bound in step 3; the lower-tail proof works on the real sphere only.
- m ≥ 3: the count bound becomes D^m (Milnor–Thom) instead of D². The tails may degrade to e^{−κk^{1/m}}, so (c) may give a
  worse speed or fail. That is acceptable; (a) and (b) are the target.
- Dependency: steps 1–2 reuse §§6–8 of the lower-tail proof. Its hostile audit (02:23 PT) and the verdict table of its
  blind reconstruction (status log 02:26 PT) report VALID. Launch once the coordinator has recorded the verdict; any later
  correction there would carry over.

**Novelty check (web, 02:26 PT).** Searched for exponential concentration and large deviations of the number of nodal
components of Kostlan polynomials.
- ANW (arXiv:2402.08773, Theorem 2.9): two-sided concentration at speed √n/polylog, but for m = 1 (real roots) only.
- Gayet–Welschinger (Exponential rarefaction, arXiv:1005.3228): counts near the maximum.
- Muirhead–Wigman (PTRF 2025): giant-component volume, not counts.
No upper-tail bound near the mean at any exponential speed was found for m ≥ 2, consistent with Rivera–Vanneuville's
statement and with the lower-tail constructor's survey of 2025–26 papers (§3, lines 110–117).

**Grade.** A/B (queued as B). Every ingredient is a verified repository file, and two steps (edge zeros, low-degree
approximation) are easier for polynomials. The one new lemma is the uniform complexification bound.

**Disk move.** N095: half → half, stronger (two-sided exponential concentration for Kostlan on S²: e^{−cn} below,
e^{−c√n} above; large components at full speed in every dimension).

## 3. N225 Q2 and BMM25's Question 1: positivity of the volume-order variance

**Sub-question.** Let d ≥ 2 and F = q*W (W white noise on R^d), with q smooth, (F(0), ∇F(0)) non-degenerate, and
|∂^α q(x)| ≤ A(1 + |x|)^{−β} for |α| ≤ 3, where β > β₀. Target β₀ = 2d; any β₀ < 9d is new. No sign condition on ∫q.
Let N(R) be the number of components of Z(F) contained in [−R, R]^d (also level sets {F = ℓ} and excursion sets
{F ≥ ℓ}). Prove Var N(R) ≥ cR^d for R ≥ R_0. With BMM25 Theorem 3 (K ∈ L¹ ⇒ Var N(R) = σ²R^d + o(R^d)) this gives
σ² > 0.

**Why open (and not covered).**
- Sheet `problems/N225-*/problem.tex`:
  - line 63 (Q2): "is it of order vol B(R) under assumptions similar to those of Theorem 1?";
  - line 76: BMM24 give σ > 0 only "if ∫q > 0", and only under β > 9d;
  - line 78: "What remains: Q5; Q2 beyond short-range fields".
- BMM25, after Theorem 3:
  - "Question 1. Is the constant σ² ≥ 0 in Theorem 3 strictly positive in general?";
  - "At present we only know how to verify σ² > 0 for a restricted class of fields [6, 7], which includes the
    Bargmann–Fock field";
  - on ∫K > 0: "we do not believe it to be necessary for σ² > 0".
  Their conditional criterion (10) also needs Î⁺ ≠ Î⁻. For the nodal count of a symmetric field that fails by symmetry,
  so even the conditional route misses the nodal level.

**Route (the mechanism of rank 1 on R^d).**
1. Independent blocks: restrictions of W to disjoint cubes Q_j of side L (fixed, large) are independent. Put
   ξ_j = ⟨W, φ_j⟩ with φ_j ∈ L²(Q_j) normalized, and ψ_j = q*φ_j. Then Var N(R) ≥ Σ_j Var Ψ_j(ξ_j), with
   Ψ_j(t) = E N(F − ξ_jψ_j + tψ_j).
2. Bump without ∫q ≠ 0. Pick ω with q̂(ω) ≠ 0 and let φ_j be a smoothly cut-off plane wave of frequency ω on Q_j, so
   that ψ_j ≈ |q̂(ω)| L^{−d/2} cos(ω·x + θ) on most of Q_j.
   - For t ≍ M L^{d/2}, |tψ_j| is large off the hyperplanes {cos = 0}, and in d ≥ 2 the zero set inside Q_j collapses
     to about L|ω| hyperplane pieces.
   - About ν L^d components are lost; O(L^{d−1} + L|ω|) are created or changed.
   - If ∫q ≠ 0, ω = 0 works (a constant bump, presumably close to BMM24's mechanism).
3. Far field. |tψ_j(x)| ≲ M L^d dist(x, Q_j)^{−β}. The layer where this is ≥ 1 has width ≲ (ML^d)^{1/β} = o(L) when
   β > d. Beyond it, the count changes only through near-critical cells. If a perturbation of size η changes a unit
   cell's count with probability ≲ η^κ (stability lemma), the expected change is ≲ ∫min(1, |tψ_j|)^κ = o(L^d) when
   βκ > d. This is where β₀ enters.
4. Hence Ψ_j(t) ≤ E N(R) − cL^d for t ≥ t_1(L), so Var Ψ_j(ξ_j) ≥ P(ξ ≥ t_1)·(cL^d)² > 0, uniformly over the cubes in
   the bulk (stationarity). Summing over about (R/L)^d cubes gives Var N(R) ≥ c(L)R^d.
- Files to reuse:
  - `targets/nodal-concentration-bf/constructor_A.md` (white-noise truncation, Morrey, Borell–TIS, Lemma 2 flow box);
  - `targets/plane-wave-variance/constructor_A.md` (Lemma P6 stability, the multiplicity lemma; for far-field counting);
  - the big-bump lemma of rank 1.

**Risks.**
- The stability exponent κ decides β₀. With κ = 1, β₀ = d suffices; with a weaker κ the threshold rises (but should stay
  below 9d).
- Components crossing ∂Q_j: bound them by the critical points of the shifted field near ∂Q_j, which is O(L^{d−1}).
- Overlap with BMM24. Read their positivity proof first. If it is the same idea with a constant bump, the new content is
  the oscillating bump (∫q = 0) and the weaker decay, and the write-up must say so.
- d = 1 (zeros of processes) is classical and excluded.

**Novelty check (web, 02:21 PT).** BMM25's Question 1 is open in the published paper (AIHP, Feb 2025) and in the arXiv
version dated Oct 2025. The N225 sheet (line 79) records that searches through December 2026 found no later resolution of
Q2. I did not search specifically for a 2026 positivity paper; the constructor's first 20 minutes should (keywords:
"σ² > 0", "non-degenerate variance", "component count"; McAuley; Beliaev–McAuley–Muirhead 2026).

**Grade.** B; A/B once the big-bump lemma of rank 1 is in hand.

**Disk move.** N225: half → half, stronger. Volume-order variance (the lower bound new; the upper bound from BMM25 Theorem
4) for short-range white-noise fields with β > β₀, without ∫q > 0. This would answer BMM25's Question 1 for that class.

## 4. N196: two-ended groups with |Δ| even

**Sub-question.** Let Γ be two-ended with a finite normal subgroup Δ, Γ/Δ ≅ Z (quotient map π) and |Δ| even. Let S be a
finite symmetric generating set with Cay(Γ, S) not bipartite. Put P := {ℓ ≥ 1 : the subgraph induced on π^{−1}([1, ℓ]) has
a perfect matching}. Prove gcd(P) = 1, equivalently P ⊇ [L_0, ∞) (P + P ⊆ P).
- Combined with constructor B's Proposition 4.3 (slab criterion) and BKS Theorem 1.4 (bipartite case), this completes
  question (a) for two-ended groups: the exceptions are exactly the Cayley graphs of Δ ⋊ Z with |Δ| odd.
- Fallback (A): the case π(S) ⊆ {−1, 0, 1}.

**Why open (and not covered).**
- Sheet `problems/N196-*/problem.tex`, lines 98–103 (item (3), the two-ended dichotomy and the slab criterion), and lines
  164–165: still open is, "for two-ended groups with Γ/Δ ≅ Z and |Δ| even, a complete characterisation (every random
  example tested satisfies the slab criterion)".
- `targets/fiid-matchings/constructor_B.md`:
  - Remark 4.4, lines 258–279: all 201 random non-bipartite examples have gcd(P) = 1, with exact certificates for the 27
    not covered earlier. "Conjecture [to prove]: if |Δ| is even and G is not bipartite, then gcd(P) = 1";
  - lines 280–288: the remaining two-ended case;
  - lines 405–409, the natural route: Tutte barriers of long slabs should be periodic in the interior, forcing a
    level-parity structure; "I did not complete this".

**Route.**
1. Structural observations (to check).
   - Left multiplication by Δ preserves every slab and acts simply transitively on each level. So the Gallai–Edmonds sets
     (D, A, C) of a slab are unions of whole levels.
   - D-components are factor-critical, hence odd. An involution δ ∈ Δ (Cauchy) acts freely, so a δ-invariant component
     would have even order. Hence δ pairs the D-components.
   - The deficiency of long slabs is bounded by a periodic perfect matching. It comes from the finite Cayley quotient
     Γ/⟨γ^N⟩, with N a multiple of the order of conjugation by γ; that quotient has even order and so a perfect matching
     (connected vertex-transitive graphs of even order do; Lovász–Plummer).
2. Range one (fallback).
   - If H = ⟨S ∩ Δ⟩ has even order, ℓ = 1 ∈ P by the same theorem.
   - If S ∩ Δ = ∅, level parity is a proper 2-colouring (bipartite, BKS).
   - If |H| is odd and at least 3, the H-cosets in a level are factor-critical blocks (vertex-transitive, odd order). By
     Δ-homogeneity the block graph between consecutive levels is regular bipartite with equal sides, so every even ℓ is
     in P.
   - For some odd ℓ: let one block expose three vertices (remove w, then a matched edge uv of block − w) and use Hall's
     theorem for the rest. The Z × A_4 example (ℓ = 3 ∈ P) shows the gadget can work.
3. General range: two options.
   - Turn step 1 into a level-type word in {D, A, C}: D and C levels never at a difference in π(S); def = c(D) − |A|
     bounded. Show that positive deficiency on all long slabs of a residue class forces D/A alternation, hence a proper
     2-colouring.
   - Or prove a generalized flexibility criterion (a flexible cut state, placed equivariantly using the maximal-label
     vertex of a marked level). This may be easier than gcd(P) = 1 itself and suffices for FIID existence.
4. Sanity: `code_B/two_ended_slabs.py` and `code_hostile_B/za4_slabs_exact.py` (exact certificates).

**Risks.**
- gcd(P) = 1 could fail through barriers at the slab ends even when an FIID matching exists. Then switch to the
  generalized flexibility criterion of step 3.
- A counterexample (non-bipartite, |Δ| even, gcd(P) > 1) would be informative but would not decide FIID existence.
- In step 2, the three exposed vertices need partners in adjacent levels. With a single generator in π^{−1}(1) the
  partners are forced; check with the scripts.

**Novelty check (web, 02:22–02:27 PT).**
- BKS Lemma 9.1 assumes "the corresponding Cayley graph is bipartite"; its proof of (ii) uses Hall's condition and a
  regular bipartite finite quotient (arXiv:2106.01988v2, §9).
- Murray (arXiv:2612.10338, Dec 7, 2026) proves Borel degree-edge-colourings for *bipartite* Schreier graphs of Z ⋉ Δ,
  |Δ| even (with a generator in Δ).
- Kastner–Lyons (arXiv:2310.20047v3) treats non-bipartite graphs, but only non-amenable ones.
- Weilacher covers abelian groups.
No result for non-bipartite two-ended Cayley graphs was found.

**Grade.** B overall; the range-one fallback A.

**Disk move.** N196: half → half, stronger (two-ended groups classified, or the range-one subclass).

## 5. N095(a): upper tail at speed R for analytic white-noise fields

**Sub-question.** Let q satisfy (W1)–(W3), and suppose q extends holomorphically to the tube {z ∈ C² : |Im z| < τ} with
|q(x + iy)| ≤ A(1 + |x|)^{−β} there (β > 2), and similarly for a few derivatives. For F = q*W prove:
- P{N_S(R; F) > (ν + ε) vol(RS)} ≤ C e^{−cR};
- the large-component bound of sheet item (6) at speed R².

**Why open (and not covered).**
- Sheet, lines 219–221 ("Still open"): "the upper tail at any exponential speed for fields q*W other than the
  Bargmann–Fock field". Items (5)–(6) are proved for Bargmann–Fock only.
- `targets/nodal-concentration-bf/constructor_B.md`, obstacle (O4) (line 537): "The method is specific to analytic
  fields". So analytic q is exactly the natural class, and no finite-range C^∞ field is reachable by that proof.

**Route.** Rerun constructor B.
- The complexified field Ψ(z) = W(q(z − ·)) is defined on the tube; constructor B, line 67, does this on all of C² for
  Bargmann–Fock.
- Cauchy estimates on polydiscs of radius τ/2 give Lemma T with constants depending on τ.
- Joint density bounds for separated boxes need only summable correlations (β > 2).
- The decoupling must keep analyticity: replace the compactly supported cut-off χ_r of (1) by an entire one (for example
  q·e^{−z·z/r²}, holomorphic with Gaussian decay on the tube). The non-finite-range remainder is then handled by
  Borell–TIS, as for G_r in (1).

**Risks.**
- Constructor B's decoupling may use Bargmann–Fock identities (the explicit Gaussian kernel) at more places than line 67.
- (O3), decoupling at tiny scales, concerns speed R², not R, so it should not bite.
- The value is moderate: a generalization of a Bargmann–Fock-only result to a natural class.

**Grade.** A/B.

**Disk move.** N095: half → half, stronger.

## 6. N225: the random plane wave at levels ℓ ≠ 0

**Sub-question.** Let F be the random plane wave (E F(x)F(y) = J_0(|x − y|)), ℓ ≠ 0 fixed, N_ℓ(R) the number of components
of {F = ℓ} contained in D(R), and m_R a median. Prove that for every γ > 0:
- P(|N_ℓ(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ} R);
- Var N_ℓ(R) ≤ C_γ R^{10/3+γ}.

**Why open (and not covered).**
- Sheet `problems/N225-*/problem.tex`, line 139 ("What remains"): "The levels ℓ ≠ 0, where [BMM25] remains the best upper
  bound" (R^{7/2}, line 77). Also `targets/plane-wave-variance/AUDIT.md`, line 58.
- BMM22 give Var ≥ cR³ at ℓ ≠ 0 under a derivative condition (line 77), so the exponent would be pinned in
  [3, 10/3 + γ].

**Route.** Re-run `targets/plane-wave-variance/constructor_A.md` with F − ℓ in place of F:
- Fourier–Bessel coefficient space and Gaussian isoperimetry, unchanged;
- stability: near-critical points become |F − ℓ| and |∇F| small, and the density of (F, ∇F) at (ℓ, 0) is bounded;
- Jensen for F − ℓ on grid lines (still of exponential type);
- the multiplicity lemma (small-ball estimates for F − ℓ at m points; the shift does not hurt);
- the boundary layer.
The constructor's first task is to list every place where ℓ = 0 is used (for example the symmetry F ↦ −F).

**Risks.**
- Low mathematical risk. The main risk is that it is routine, but it is a new bound at those levels.
- Check whether Priya's Theorem 1.6 [Pri26] covers ℓ ≠ 0. If it does, the comparison is ε^{16} against ε^{3+γ}, still an
  improvement.

**Grade.** A (about 2 hours).

**Disk move.** N225: half → half, stronger.

## Rejected (one line each)

Transplants of this run's verified proofs, and next steps on half sheets:
- N094, spherical harmonics and the random plane wave (lower bound by the mechanism of rank 1): Gram row sums diverge
  (kernel decay (n·dist)^{−(m−1)/2}), so a → 0; consistent with the known difficulty. Research-level.
- N094, trigonometric ensemble on T^m (lower bound): its upper bound is in flight, and the Dirichlet-kernel Gram rows grow
  like (log n)^m, so the bump mechanism loses at least a power of log n. Not now.
- N095(a), Lemma U (speed R² upper tail for Bargmann–Fock): obstacles O2–O3 of constructor B. Research-level.
- N095(a), the lower tail (1) in R^m (m ≥ 3) and at levels ℓ ≠ 0: probably a direct corollary of the all-m machinery of
  the Kostlan lower tail; a recording task, not a launch (see note 5).
- N067(b), the order of decay. The area-π lemma plus Krishnapur's overcrowding bound force about N/2 of the basins to have
  diameter ≳ √N. Turning many disjoint long basins into a cost e^{−cN} would need NSV07's long-curve mechanism to add up
  over disjoint curves, which is unclear (B/C). The sixth pass's rejection of the N064 and N066 exponents stands.
- N145, growth-spurt weights (liminf A(j)/j < ∞, sup(M_k/k!)^{1/k} = ∞): not scoped. A quick check suggests the windowed
  extremal functions a·Re(i^{−j}e^{iλθ}) leave C_A when the returns are deep (liminf A(j)/j small against 1/r_0(φ)), so
  the answer may depend on φ. It needs its own planning note (B/C).
- N144: the floor-degree normalization is a technicality; the sums question fails by trivial cancellation.
- N143: green; nothing open.
- N052, N051: stacked graphs are already covered by Theorem A (the slab is a UR domain); one-sided supports and flatness
  without the present hypotheses are research-level.
- N162: the separated Key Lemma on two circles or on analytic curves. The Möbius transfer is unavailable, and general
  conformal maps give distortion factors exponential in q (B/C).
- N191: explicit pairs (the log* obstacle), unchanged.
- N196: BS(1,2) stalled; tricosm and hexacosm in flight.
- N186: every remaining item (the local characterization conjecture, the cusp for α ≥ 1, the endpoints in (6)(d)) is
  claimed in the unrefereed manuscript [Lon] (sheet, lines 106–107). Excluded as AI-claim-only.
- N225, the order of Var N for the plane wave at the nodal level: needs a two-sided cancellation argument (constructor A,
  remark 3: "the exponent 3 is the limit of this route"). Q5 is research-level.
- N078: the exact rate function at t ≍ r and the limit at t = cr³ (constant-like).
- N055, N060, N064, N066, N099, N100: research-level (sixth pass); no new angle.

Red entries and exclusions:
- No red entry with a concrete new angle was found. Those not excluded are famous, AI-claim-only, constant-only, or
  fifth/sixth-pass rejections (N010, N027, N037, N040, N049, N054, N056, N073, N081, N091, N092, N093(b), N113, N118, N127,
  N128, N139, N149, N160, N174, N188, N190, N193, N206, N207, N214, N215, N230), and the mechanism of ranks 1 and 3 does not
  apply to any of them.
- In flight, not proposed: N047, N095(b) lower tail, N180, N094 trigonometric ensemble, N196 tricosm/hexacosm, N116.

## Notes for the coordinator

1. Launch order.
   - Now: ranks 1 (N094) and 4 (N196). They are independent and in different areas.
   - Rank 2 (the N095(b) upper tail): as soon as the lower tail is recorded as verified. Its blind reconstruction
     (bc-6b665fa9, `targets/kostlan-lower-tail/blind_reconstruction_A.md`) reports K0–K2 VALID in its 02:26 PT log.
   - Rank 3: after rank 1's constructor has a written big-bump lemma (or in parallel, with an instruction to state its own
     lemma and compare).
   - Ranks 5 and 6: cheap fillers for idle slots.
2. Ranks 1 and 3 share one mechanism.
   - Ask rank 1's constructor to state the big-bump lemma as a stand-alone result with explicit hypotheses (shape of the
     bump, shell width, far-field decay), so that rank 3 can cite it.
   - Both constructors should spend their first 20–30 minutes on BMM24's positivity proof, for credit.
3. On the queued N095(b) upper tail: grade A/B, rank 2.
   - The realistic target is speed √n on S² (the analogue of speed R), plus large components at full speed n^{m/2}.
   - Full speed for all components would need the Kostlan analogue of Lemma U, which is open even for Bargmann–Fock. Do
     not ask for it.
   - It reuses §§6–8 of the lower-tail proof; launch it right after that proof is recorded as verified.
4. For rank 4, ask for the range-one case first (about an hour), then the general case, with an explicit instruction to
   report a precise obstruction (or a certified counterexample to gcd(P) = 1) if the general case does not close.
5. Editorial, not a launch: the R^m (m ≥ 3) and ℓ ≠ 0 versions of the N095 lower tail (1) for q*W look like corollaries of
   the all-m Kostlan lower-tail proof (cells, uniform remainder bounds, flow box, Hoeffding, Borell–TIS are dimension-free).
   A note-writer could check and record them once that proof is verified.
6. No candidate touches a famous problem, an AI-claim-only item, a constant-only question, or an in-flight item. Nothing
   in this note is a proof: every route above is a plan with named risks.
