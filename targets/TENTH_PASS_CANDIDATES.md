Curated by Paata Ivanisvili

# Tenth-pass candidates (planning note, 2026-12-21; started 07:25 PT, written 07:52 PT)

## Scope

Up to five precise sub-questions whose proof would be a new partial result, for constructors launched at about 08:15 PT
(about 4 h, then hostile audit and blind reconstruction, about 2 h; everything recordable before 17:00 PT). Target grade A, or a
well-scoped B with an A fallback. Evaluated first: the results recorded since 06:20 PT (N095 items (12)–(14), N094 item (4),
N225 items (5)–(7)); then the angles they open; then the red and half pool.

## Pool

**Evaluated first** (from `PROGRESS.md` after 06:20 PT and the sheets):

- N095 item (12) (`rm-upper-tail`), item (13) (`trig-lower-tail`) and item (14) (`trig-upper-tail`). Item (13) is the lower tail at
  speed L^m for the trigonometric ensembles, by the NS09 isoperimetric route; it uses no decay of correlations.
- N094 item (4) (`trig-variance-lower`): the one-bump theorem, Theorem C, with hypotheses (H0)–(H5) and no stationarity or decay.
  Item (5) (real projective manifolds, verified 07:34 PT) is known only from `STATE.md` and `PROGRESS.md`.
- N225 items (5)–(7) (`plane-wave-level`): the Euler-characteristic identity, the Faber–Krahn area bound for pits, and the
  obstruction example for islands.

**Angles they open.**

- (α) The NS09 lower route needs only three ingredients: a finite-dimensional Gaussian ensemble with i.i.d. coefficients, a
  Plancherel–Pólya inequality, and the mean of stable truncated counts. Its speed is the dimension D. It therefore reaches
  ensembles on compact manifolds with no symmetry and no macroscopic decay of correlations: the Sarnak–Wigman band-limited and window
  ensembles, and the eigenvalue clusters of −Δ+V on S². This angle gives candidates 1 and 3, touching N092 (red) and N095(b).
- (β) Theorem C needs only localized reproducing-kernel bumps. Band-limited ensembles with α<1 on any compact manifold have them,
  because a smooth spectral cutoff has a rapidly decaying kernel. This angle gives candidate 2 (N094).
- (γ) The Euler-characteristic identity and the Faber–Krahn bound give nothing beyond N225's own open list in a 4 h window. The
  variance for the random plane wave stays open, and the upper tail at ℓ≠0 is blocked by the obstruction u_n of item (7).
- (δ) Upper tails via tube integrals and the face recursion need a complexification and Bézout-type counts. On a general manifold
  neither exists; on the round sphere the route is possible but heavy (see Rejected).

**Red and half pool.** I filtered `problems.yaml` to literature status STILL OPEN, UNCLEAR or PARTIALLY SOLVED with progress other
than full, which leaves 148 entries.
- Today's tools touch only the random-nodal-set block N087–N096 and N225.
- Within that block, I checked N087, N088 (famous), N089, N091, N093 and N096. None gives a new 4 h result: N087 would be exponent
  chasing, N091 needs RSW for the random plane wave, and for N096 the bumps fail.
- The remaining entries (harmonic analysis, geometric measure theory, convex geometry, fluid equations, combinatorics) were scanned
  by title. No angle from today's results applies to them.

## Sources read

**Repository.**
- `targets/ROLES.md` (in full) and `targets/NINTH_PASS_CANDIDATES.md` (in full).
- `STATE.md` (top and the in-flight table), `PROGRESS.md` from 06:20 PT to 07:40 PT, and `problems.yaml`.
- The sheets of N092 (in full), N094 (in full, including item (5) added at 07:34 PT), N095 (in full) and N225 (in full).
- `targets/trig-variance-lower/constructor_A.md`: §2 (Theorem C and hypotheses (H0)–(H5)) and §4 (the torus verification; §4.4,
  Lemma 4.3, the bump lemma).
- `targets/trig-lower-tail/blind_reconstruction_A.md`: the route summary, the isoperimetric step, Remarks (2) and (4), and Y3.
- `targets/rm-lower-tail/constructor_A.md` §§4–5 (Lemma 5.1 and Proposition D).
- `targets/FOURTH_PASS_CANDIDATES.md` (famous list) and `targets/SIXTH_PASS_CANDIDATES.md` (AI-claim list), by search.
- None of the in-flight folders was opened.

**Literature** (searches of Dec. 21, 2026, on arXiv and the web; copies in `/tmp/tenth/web/`, outside the repository):
- [SW] Sarnak–Wigman, *Topologies of nodal sets of random band limited functions*, arXiv:1510.08500 (Comm. Pure Appl. Math. 2019),
  and the announcement arXiv:1312.7858.
  - Setting: (Sⁿ,g) for every smooth metric g; their text says "Theorem 1.1 holds on general compact smooth Riemannian manifolds
    with no boundary".
  - Ensembles: f = Σ_{αT≤t_j≤T} c_jφ_j for α∈[0,1); for α=1 the window [T−η(T),T] with η→∞ and η=o(T) (η=T^β, 0<β<1/2, in §2).
  - (1.4): |C(f)| ~ β_{n,α}ω_n(2π)^{−n}Vol(M)Tⁿ with probability → 1, credited to Nazarov–Sodin.
  - Local Weyl law (2.1)–(2.2) with remainder O(T^{n−1}), with no condition on the geodesic flow.
- [BMW] Beliaev–Muirhead–Wigman, *Mean conservation of nodal volume and connectivity measures for Gaussian ensembles*,
  arXiv:1901.09000 (Adv. Math. 2021).
  - Definition 1.7 defines the nodal lower concentration property for ensembles: P{N<(c−ε)vol} = o(L^{−d}).
  - It is known for spherical harmonics [NS09] and Kostlan's ensemble [BMR18].
  - §2.1.3, on band-limited ensembles: "it is not known … whether the nodal lower concentration property (1.11) holds. We believe
    that the nodal lower concentration property should hold for both F and {Φ_T}_T for all α∈[0,1], in all dimensions d≥2".
  - Their Theorem 1.8 (mean conservation for ensembles) assumes this property.
- [BW] Beliaev–Wigman, *Volume distribution of nodal domains of random band-limited functions*, Probab. Theory Related Fields 172
  (2018). Same context; no concentration result.
- [Pri] Priya, *Concentration for nodal component count of Gaussian Laplace eigenfunctions*, arXiv:2012.10302. Exponential
  concentration for eigenfunction ensembles (torus, plane wave); no windows, potentials or general manifolds.
- [NS20] Nazarov–Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 2020: Var ≥ L^σ for isotropic ensembles
  on S².
- [ST26] Stecconi–Todino, *Statistics on Yau's conjecture: variance asymptotics*, arXiv:2607.09946 (Oct. 2026). It treats the
  variance of the nodal *volume* for band-limited ensembles on compact manifolds; nothing on component counts.
- [Wig23] Wigman, *On the nodal structures of random fields: a decade of results*, J. Appl. Comput. Topology (2023), a survey.
  It has no concentration or variance result for component counts of band-limited ensembles on general manifolds.
- [Roz] Rozenshein, arXiv:1604.00638 (arithmetic random waves), and [NS10], the Nazarov–Sodin ICM survey arXiv:1003.4237 (its
  §6.5 is the source of N092).

Search phrases:
- "exponential concentration nodal components band-limited compact manifold";
- "nodal lower concentration property band-limited proof";
- "eigenvalue clusters Laplacian plus potential sphere random combination nodal";
- "variance number of nodal domains band-limited Riemannian manifold";
- "random waves perturbed sphere nodal components".

No source was found that proves any of the following:
- an exponential lower tail, or any lower-concentration bound, for band-limited, window or cluster ensembles on a manifold other
  than for spherical harmonics, Kostlan's ensemble and the torus;
- a volume-order lower bound for the variance of their component count.

## Honest summary

There are three candidates, not five. All three transplant verified repository proofs to ensembles on compact manifolds that have
no exact symmetry and no decay of correlations at macroscopic distances, which are the two features those proofs were shown not to
need:
- the NS09 lower route of `trig-lower-tail` (N095 item (13));
- the one-bump theorem of `trig-variance-lower` (N094 item (4)).

The novelty risk is that the transplants are natural, so a specialist might call them routine. Even so, no written source was
found, and [BMW] (2021) state the lower concentration for band-limited ensembles as unknown and conjectured.

Rank 1 is the only red → half move. Its part (a), the law of large numbers for the clusters of −Δ+V, is short and presumably
folklore. Its part (b), the exponential lower tail, appears to be new.

I left out two items:
- the long-range lower-tail speed, deferred because of overlap with the in-flight `ns09-lower-tail` (see Rejected);
- upper tails, since a general manifold has no Bézout bound.

## Difficulty

- **Rank 1:** short. The kernel comparison is elementary (one page, by the resolvent identity); the rest is the verified
  `trig-lower-tail` route with the cluster space in place of the trigonometric space.
- **Rank 2:** medium. It verifies (H0)–(H5) of Theorem C from cited spectral asymptotics, with §4 of `trig-variance-lower` as the
  template.
- **Rank 3:** medium. It is the route of rank 1 with Weyl-law citations and cells on a general manifold.

All three fit in 4 h for a constructor who reads the verified files first. None depends on an in-flight folder.

## Ranked list

| Rank | Problem | Sub-question | Grade | Expected disk move |
|---|---|---|---|---|
| 1 | N092 (red), also N095(b) | Law of large numbers and lower tail e^{−cn} for the n-th eigenvalue cluster of −Δ+V on S², every smooth V | A | N092 red → half |
| 2 | N094 (half) | Var N(f_T) ≥ cT^m for band-limited ensembles (α<1) on every compact Riemannian manifold, m≥2; same for nodal domains | A | N094 half, stronger (new item) |
| 3 | N095 (half), also N092 | Lower tail at speed D_T for the Sarnak–Wigman band-limited and window ensembles on every compact manifold (the [BMW] conjecture, exponential form) | A for α<1, A/B for windows | N095 half, stronger; N092 metric reading |

## 1. N092 — the n-th cluster of −Δ+V on S²: law of large numbers and the lower exponential tail

**Setting.**
- Let V ∈ C^∞(S²;ℝ) and P_V := −Δ+V on the round unit sphere (area 4π, so the sheet's normalization holds).
- By min–max, |λ_k(P_V)−λ_k(−Δ)| ≤ ‖V‖_∞. So for n ≥ n₀ := 4‖V‖_∞+4 the spectrum of P_V in [n(n+1)−n, n(n+1)+n] consists of exactly
  2n+1 eigenvalues, counted with multiplicity: the n-th cluster.
- Let H_n^V be its span, Π_n^V the orthogonal projection onto it, (ψ_j) an orthonormal basis of H_n^V, and
  f_n^V := Σ_{j=1}^{2n+1} ξ_jψ_j with ξ_j i.i.d. N(0,1). The law does not depend on the basis.
- For V=0 this is the Gaussian spherical harmonic of degree n. Let a be the constant of [NS09, Theorem 1.1] (= [NS10, Theorem 5.7]),
  so that P{|N(f_n^0)/n²−a|>ε} ≤ C(ε)e^{−c(ε)n}.

**Sub-question (Theorem 1).** For every real V ∈ C^∞(S²):
- (a) E|N(f_n^V)/n² − a| → 0. In particular N(f)/λ → a in probability with λ = n(n+1), which is reading (i) of N092 for the
  cluster ensemble.
- (b) For every ε>0 there are c=c(ε,V)>0 and n₁ such that, for n ≥ n₁,
  P{N(f_n^V) < (a−ε)n²} ≤ e^{−cn}.
- (c) *Stretch, not required:* the upper half P{N(f_n^V) > (a+ε)n²} ≤ e^{−cn}, i.e. the full NS09 statement for the cluster
  ensemble. Attempt it only if the upper half of NS09 transplants; see Risks.

**Why open.**
- *The sheet.* N092 says (Previous results) that reading (i) is "plausibly known but not written up". The route it suggests is
  NS16 plus Canzani–Hanin for *generic metrics* with windows [λ,λ+1]. Canzani–Hanin's local limit needs points that are not
  self-focal, which fails at every point of the round sphere, so that route does not reach the clusters of −Δ+V. The sheet
  mentions no exponential concentration for any perturbation of the sphere, and its own searches (Dec. 6) found nothing.
- *Literature.* [SW] cover windows of width η(T)→∞ (see rank 3), which are much wider than one cluster (width O(1/n) in √λ).
  [BMW] record lower concentration as known for spherical harmonics, Kostlan's ensemble and fields with fast decay of correlations,
  and as not known for band-limited ensembles (§2.1.3). [Pri] treats eigenfunction ensembles only. I found no source on random
  combinations within the clusters of −Δ+V.
- *Honest assessment.* Part (a) is short once Step 1 below is in place, and should be recorded as "presumably folklore, written
  out here". Part (b) is new as far as we can tell: it is the potential version of NS09's lower half.

**Route.**
- *Step 1 (kernel comparison; elementary, new).* Take Riesz projections on Γ_n = {|z−n(n+1)| = n}:
  Π_n^V − Π_n^0 = (2πi)^{−1}∮_{Γ_n} R_0(z)VR_V(z)dz.
  - On Γ_n, ‖R_0‖ ≤ 1/n and ‖R_V‖ ≤ 2/n for n ≥ n₀, so ‖Π_n^V − Π_n^0‖_{L²→L²} ≤ 2‖V‖_∞/n.
  - Write Π^V − Π^0 = Π^V(1−Π^0) − (1−Π^V)Π^0. The kernel of each term, as a function of the second variable, lies in a space of
    dimension ≤ 4n+2 and has L² norm ≤ (2‖V‖/n)·O(√n).
  - Combine this with the cluster bounds Σ_j|∇^kψ_j(x)|² ≤ C_k n^{1+2k}. These come from Hörmander's local Weyl law for the
    first-order classical operator √(P_V+C), for unit windows, as in Sogge's book; they are needed with derivatives. The result is
    |∂_x^α∂_y^β(Π_n^V−Π_n^0)(x,y)| ≤ C n^{|α|+|β|}, a relative error O(1/n) against Π_n^0(x,x) = (2n+1)/4π.
  - Hence the rescaled covariance of f_n^V converges in C^k, uniformly in the base point, to J_0(|u−v|). This is the same local
    limit (the random plane wave) as for spherical harmonics.
- *Step 2 (part (a)).* Apply Nazarov–Sodin's theorem for ensembles with a uniform translation-invariant local limit [NS16, Theorem 1
  and the examples of §2]; the random plane wave satisfies their spectral conditions. It gives E|N/n² − a_V| → 0, where a_V depends
  only on the local limit and the area. V=0 identifies a_V = a.
- *Step 3 (part (b)).* Run the NS09 lower route of `targets/trig-lower-tail/` (verified, N095 item (13); `blind_reconstruction_A.md`,
  the isoperimetric step and Remark (2)), with H_n^V in place of the trigonometric space:
  - (i) Stable truncated counts in cells of diameter R/n are superadditive, with E Σ_cells N^stable_cell ≥ (a−ε/4)n² for R large and
    n ≥ n(R). This follows from Step 1 and the local lemmas of NS16, or from the trig file's stability lemma.
  - (ii) Let A := {Σ N^stable ≥ (a−ε/2)n²}. Then P(A) ≥ 1/3, by (a) and Markov's inequality applied to N − Σ N^stable ≥ 0
    (take (i) with ε/16 in place of ε/4).
  - (iii) Plancherel–Pólya on H_n^V: Σ_Q sup_Q(|u|²+n^{−2}|∇u|²)·area(Q) ≤ C‖u‖²_{L²} for cells Q of diameter ≤ c/n. Proof: the
    reproducing formula u = χ(√P_V/n)u with χ ∈ C_c^∞((1/2,2)) and χ=1 near 1, together with the localized bound
    |∂^kχ(√P_V/n)(x,y)| ≤ C_N n^{2+k}(1+n·d(x,y))^{−N}. That bound comes from the smooth functional calculus, via finite
    propagation speed for cos(t√P_V), or Kerkyacharian–Petrushev 2015.
  - (iv) Gaussian isoperimetry (Borell) in ℝ^{2n+1}. If dist(ξ,A) ≤ κ√(2n+1), the perturbation has L² norm ≤ κ√(2n+1). By (iii),
    only a θ(κ)-fraction of the cells see a rescaled C¹ perturbation above δσ_n. Stable counts per cell are at most C(R,δ), so
    N ≥ (a−ε)n². Hence
    P{N < (a−ε)n²} ≤ P{dist(ξ,A) > κ√(2n+1)} ≤ e^{−cκ²n}.

**Risks.**
- The cluster bounds with derivatives for P_V must be cited precisely. Hörmander's theorem is stated for first-order classical
  pseudodifferential operators; √(P_V+C) is one, with principal symbol |ξ|.
- NS16's hypotheses (local limits with C³ convergence) must be checked in the exact form they state.
- The δ-stability lemma of the trig file must be restated for a manifold. Cells can be images of cubes under a fixed finite atlas of
  S², at scale R/n.
- Part (c) may fail to transplant. NS09's upper half may use properties specific to spherical harmonics (polynomials of degree n),
  which cluster functions lack; this has not been checked. That is why (c) is only a stretch.

**A fallback:** (a) with Step 1 written in full; this is short, grade A, and already makes reading (i) explicit for −Δ+V. Then
(b) for the round-sphere degree windows ⊕_{n≤k≤n+w}H_k, where the kernels are explicit Legendre sums.

**Grade A. Disk move:** N092 red → half. The new partial result: for −Δ+V on S², the law of large numbers (folklore made explicit)
and the lower exponential tail at speed n. If (c) is proved, it is the full NS09 theorem for every smooth potential. **Dependencies:**
none in flight. It uses `trig-lower-tail` (verified) and the literature results NS09 and NS16.

## 2. N094 — variance of volume order for band-limited ensembles on every compact Riemannian manifold

**Setting.**
- (M,g) is a closed Riemannian manifold of dimension m ≥ 2, and P = −Δ_g + V with V ∈ C^∞ real (V=0 is the case of [SW]).
- Pφ_j = t_j²φ_j, with (φ_j) orthonormal in L²(M).
- Fix α ∈ [0,1) and let f_T := Σ_{αT≤t_j≤T} ξ_jφ_j with ξ_j i.i.d. N(0,1). This is [SW]'s ensemble E_{M,α}(T); D_T ≍ T^m.
- N(f_T) is the number of nodal components and V(f_T) the number of nodal domains.

**Sub-question (Theorem 2).**
- (a) There are c>0 and T₀, depending on (M,g,V,α), such that Var N(f_T) ≥ cT^m for T ≥ T₀.
- (b) V−1 ≤ N ≤ V−1+b₁(M;𝔽₂) deterministically. Hence Var V(f_T) ≥ (√(cT^m) − b₁)² ≥ c'T^m.
- With [SW] (1.4) and E N ~ c_{m,α}Vol(M)T^m, the variance is at least of the order of the mean. No upper bound is claimed.

**Why open.**
- *The sheet.* The N094 sheet's items (1)–(5) cover Kostlan on S^m, the trigonometric ensembles on T^m, and real algebraic
  (Bergman) ensembles on real projective manifolds. Its "What remains" list does not mention Laplace band-limited ensembles.
- *Literature.* [NS20] give only Var ≥ L^σ, for isotropic ensembles on S²; this covers at most the round S². [ST26] treat the
  variance of the nodal volume, not of component counts. [Wig23] records no volume-order lower bound for component counts on a
  general manifold. The searches of the Sources section found nothing.
- *Honest assessment.* This is the angle opened by Remark (1) of Theorem C ("nothing is assumed about stationarity, symmetry or
  decay"). Item (5)'s verified transplant to Bergman kernels makes the analogue for Laplace band-limited ensembles likely to work.

**Route.** Apply Theorem C of `targets/trig-variance-lower/constructor_A.md` (§2.2–§3, hypotheses (H0)–(H5)) to M_T := (M,(4T)²g).
In this scaling the band corresponds to frequencies α/4 ≤ |λ| ≤ 1/4, so Lemma 4.3(d) (positivity) carries over verbatim. Charts
of radius 4 in M_T are exponential maps of radius 1/T in M. Template: §4 of the same file (§4.1–§4.4, Lemma 4.3). M is assumed
connected (otherwise argue componentwise).

- **(H0).** For each T, N ≤ #crit(f_T) + b₁(M;𝔽₂): in the graph of nodal domains, the cycles inject into H₁(M;𝔽₂). Moreover
  E(#crit)² < ∞ by the finiteness of moments of critical points (Gass–Stecconi, arXiv:2305.17586, Probab. Theory Related Fields
  2024, Theorem 1.2 with p=2, applied in charts). Their hypothesis, a non-degenerate 2-jet (∂^αf)_{|α|≤2} at every point, follows
  from (H1) and (H3).
- **(H1)–(H3).** The local Weyl law with derivatives (Hörmander; [SW] (2.1)) gives uniform C^k convergence of the rescaled
  covariance to the stationary field with spectral measure uniform on the annulus {α/4≤|λ|≤1/4}.
  - (H1): the 1-jet covariance of the limit is diagonal and positive.
  - (H3): the conditional variance of ⟨A,∇²F⟩ given the 1-jet equals Var_μ(λᵀAλ) > 0, since μ has open support.
  - (H2): sup bounds on the derivatives of the band kernel, from the local Weyl law.
- **(H4).** Split pairs by distance.
  - Rescaled distance in [r,R₁]: the limit field is non-degenerate (exponentials on an open set of frequencies) and uniform
    convergence carries this over.
  - Rescaled distance ≥ R₁, including macroscopic distances: the cross-covariances of the normalized jets are
    O(R₁^{−(m+1)/2}+T^{−1}). This uses the Fourier decay of the annulus and the O(T^{m−1}) remainder, which is the whole kernel when
    d(x,y) ≥ inj/2. The joint covariance is then close to block-diagonal with blocks ≥ λ₁, so det ≥ c(r).
- **(H5).** Sites are a maximal ρ-separated set in M_T, so J ≥ c_J(ρ)vol(M_T) by volume comparison at small scales.
  - Bumps: φ_c := S_T^{−1}·χ(√P/T)(·,c) with χ ∈ C_c^∞((α,1)), χ ≥ 0, χ ≢ 0. Then φ_c ∈ H, and the reproducing-kernel norm is the
    L² norm of the coefficients.
  - (i) Positivity: the main term at rescaled distance |v| ≤ 4 is ∫χ(4|λ|)e^{iλ·v}dλ ≥ cos(1)∫χ(4|λ|)dλ, since |λ| ≤ 1/4 on the
    support.
  - (ii) Gram matrix: ⟨φ_c,φ_{c'}⟩_H = S_T^{−2}·χ²(√P/T)(c,c'). This decays like C_N(1+T·d(c,c'))^{−N} by the localized-kernel bound
    for smooth multipliers on compact manifolds (Kerkyacharian–Petrushev 2015; Filbir–Mhaskar 2010; or finite propagation speed);
    the Schur test then bounds it.
  - (iii) and (iv) follow from the same decay, as in Lemma 4.3(c) and the "Choice of sites" paragraph.
- **Theorem C** then gives Var N ≥ c_*J ≳ T^m.
- **(b)** follows from the graph argument used in (H0); compare N ≤ V ≤ N+1 on T^m in item (4).

**Risks.**
- The constructor must cite a uniform C^k local Weyl law (remainder O(T^{m−1})) for the sharp band projector and a uniform
  localized-kernel bound for smooth multipliers, both with derivatives. They are standard but must be quoted in the exact form.
- (H4) needs care at the transition between the scaling regime and macroscopic distances.
- Gass–Stecconi's hypotheses must be matched exactly. The alternative is a direct Kac–Rice second moment for critical points, using
  (H1)–(H4).

**A fallback:** the round S^m with band-limited ensembles (α<1). There the kernels are explicit Gegenbauer sums, and smooth
Gegenbauer multipliers are the classical localized "needlet" kernels (Narcowich–Petrushev–Ward 2006). Grade A.

**Grade A. Disk move:** N094 half, stronger: a new item (6), a volume-order lower bound on every compact Riemannian manifold for
an ensemble with no symmetry and no macroscopic decay. **Dependencies:** `trig-variance-lower` (verified). `algebraic-variance`
(verified at 07:34 PT) is the Bergman analogue. It was not opened for this note, and the coordinator decides whether constructors
may read it.

## 3. N095(b) — lower tail at speed D_T for Sarnak–Wigman ensembles on every compact Riemannian manifold

**Setting.**
- (M,g), m ≥ 2, P = −Δ_g+V and (t_j,φ_j) are as in rank 2.
- For α ∈ [0,1), f_T := Σ_{αT≤t_j≤T} ξ_jφ_j. For α=1, f_T := Σ_{T−η(T)≤t_j≤T} ξ_jφ_j with η(T) = T^β, 0<β<1/2, as in [SW] §2.
- D_T is the number of terms. By Weyl's law with remainder O(T^{m−1}), D_T ≍ T^m for α<1 and D_T ≍ ηT^{m−1} for α=1.
- c_{m,α} := β_{m,α}ω_m(2π)^{−m} is the constant of [SW] (1.4).

**Sub-question (Theorem 3).**
- (a) For every ε>0 there are c=c(ε,M,g,V,α,β)>0 and T₀ such that, for T ≥ T₀,
  P{N(f_T) < (c_{m,α}Vol(M) − ε)T^m} ≤ exp(−c·D_T).
  In particular {f_T} has the nodal lower concentration property of [BMW, Definition 1.7], so [BMW, Theorem 1.8] holds
  unconditionally for these ensembles.
- (b) *Optional, α=0:* the speed is optimal, P{N(f_T)=0} ≥ exp(−C·D_T).
- (c) *Optional:* the same at every level ℓ, with N_ℓ and the level-ℓ constant of the local limit.

**Why open.**
- *Literature.* [BMW] §2.1.3 (quoted in Sources) state lower concentration as not known for band-limited ensembles and conjecture it
  for all α∈[0,1] and d≥2. [SW] prove convergence in probability only. NS09 and [Pri] treat eigenfunction ensembles, and [BW],
  [Wig23] and [ST26] contain nothing on it.
- *The sheet.* On compact manifolds, N095 has item (8) (Kostlan on S^m) and item (13) (trigonometric ensembles on T^m); the in-flight
  `kodaira-lower-tail` treats real algebraic ensembles. All of these have an exact symmetry or a holomorphic structure. Laplace
  band-limited ensembles on a general M have neither.
- *Not claimed:* the Euclidean limit field F (α<1). It is covered by Remark (4) of the `trig-lower-tail` blind (bounded, compactly
  supported spectral density), and its credit is being checked by the in-flight `ns09-lower-tail`.

**Route.** This is Step 3 of rank 1 with the following inputs:
- *Local limit and mean.* [SW] (2.1)–(2.2) and Hörmander's local Weyl law (uniform in C^k, remainder O(T^{m−1})) give the local
  limit. The mean of stable cell counts comes from NS16's local lemmas.
- *Probability of the good set.* [SW] (1.4) and NS16 give P(A) ≥ 1/3.
- *Plancherel–Pólya.* For E_T := span{φ_j : t_j≤T}, use the localized kernel of χ(√P/T) (Kerkyacharian–Petrushev 2015,
  Filbir–Mhaskar 2010; Ortega-Cerdà–Pridhnani 2013 for Plancherel–Pólya and Carleson measures on E_T).
- *Cells and isoperimetry.* Cells are images of cubes of side R/T under a fixed finite atlas. Gaussian isoperimetry is applied in
  ℝ^{D_T}.
- *Part (b).* Shift along the ground state φ_0 (constant if V=0, and positive in general) by t√D_T. Bound the remaining field's
  supremum by the Gaussian correlation inequality on a Plancherel–Pólya net, as in Y3 of `trig-lower-tail`.

**Risks.**
- For α=1 the window kernel must satisfy (2.2) of [SW] *with derivatives*, uniformly on balls of radius R/T. [SW] use it, but the
  derivative version has to be cited or proved.
- Placing cells on a general M changes only bookkeeping, but the mean bound must handle cell boundaries. NS16's integral-geometric
  sandwich over balls is the clean way.
- Credit: the in-flight `ns09-lower-tail` is a credit check for the Euclidean items. If it finds a source covering ensembles on
  compact manifolds, drop this rank.

**A fallback:** α ∈ [0,1) only, on every compact M, where the band contains a fixed proportion of the spectrum and no window
asymptotics are needed (grade A). Alternatively, the round S^m with explicit Gegenbauer kernels (grade A).

**Grade A for α<1, A/B for the windows. Disk move:** N095 half, stronger. It covers Laplace band-limited ensembles on every compact
manifold and proves the [BMW] conjecture for {Φ_T} in exponential form. For m=2 and M=(S²,g) with any metric, the window case
also gives the metric reading of N092(i) with an exponential lower tail; the in-probability law there is [SW] (1.4).
**Dependencies:** `trig-lower-tail` (verified). If capacity is short, launch it with rank 1 as one constructor: rank 1 is the core
and rank 3 the extension.

## Rejected

1. **Long-range lower-tail speed** (N095(a)): for q*W on ℝ^m with q ~ |x|^{−β}, β∈(m/2,m], the expected speed is R^{2β−m} up to
   logarithmic factors. This would be the upper bound matching Proposition D of `rm-lower-tail`, which gives
   P{N=0} ≥ ¼e^{−CR^{2β−m}log R} for β<m and ≥ ¼e^{−CR^m/log R} for β=m.
   - It overlaps the in-flight `ns09-lower-tail`, whose credit check tries the converse (unbounded spectral density implies that
     volume speed fails).
   - Deferred, not dropped. Launch it after `ns09-lower-tail` reports, if its files do not contain it; a 10:00 PT launch still
     fits before 17:00 PT.
2. **Upper tails for band-limited, window or cluster ensembles.** They need NS09's upper half (Bézout-type control of unstable
   cells) or a complexification (`trig-upper-tail`, `rm-upper-tail`). A general manifold has neither, and the round S^m version is
   heavy, grade B/C in 4 h. Only the stretch (c) of rank 1 is kept.
3. **Variance for windows or clusters (α=1, N094).** Hypothesis (H5) of Theorem C fails: bumps in a window of width η ≪ T are
   spread over scale T/η, so ∫|φ_j| ~ (T/η)^m. This is the same obstruction as for spherical harmonics (N094 "What remains").
4. **An upper bound Var N ≲ T^m for band-limited ensembles on general M.** The sharp band kernel has no macroscopic decay beyond
   relative O(T^{−1}), and even on T^m only L^{(3m−1)/2} is known for the ball (item (3)).
5. **N092(ii), individual eigenfunctions:** this is a quantitative form of Berry's conjecture; research level.
6. **N087**, improving c(ε): exponent chasing.
7. **N091**, large components: needs RSW for the random plane wave.
8. **N096**, beyond L^σ: the bumps fail.
9. **N225** (variance of the random plane wave; upper tail at ℓ≠0, blocked by the obstruction of item (7); β≤d white noise, in flight
   in `whitenoise-longrange`): nothing fits in 4 h.
10. **Kostlan and real algebraic ensembles at ℓ≠0:** rejected in the ninth pass, with no new angle since.
11. **Level-ℓ versions of ranks 1–3:** folded in as optional parts, not separate candidates.
12. **Not opened, not proposed:** famous problems (fourth-pass list), items whose only evidence is an AI claim (sixth-pass list),
    and all in-flight folders.

## Notes for the coordinator

1. **Launch order.** Rank 1 (the only red → half move) and rank 2 at about 08:15 PT, then rank 3. If capacity is short, give
   ranks 1 and 3 to one constructor: same route, with the cluster case as the core.
2. **Overlap flags.**
   - `ns09-lower-tail`: Euclidean credit check. If it finds a manifold source, drop rank 3.
   - `kodaira-lower-tail`: real algebraic ensembles. The method is parallel but the ensembles are disjoint, so there is no conflict.
   - `algebraic-variance`: the Bergman analogue of rank 2.
   - `whitenoise-longrange`: Euclidean, disjoint.
   - Constructors must not open the in-flight folders.
3. **Literature note for N092, independent of any constructor.** [SW] (1.4) already states the in-probability law for window
   ensembles of width η→∞ on (S^n,g), for every smooth metric g. The N092 sheet's remark "plausibly known but not written up (NS16 +
   CH20)" should cite [SW] for the metric reading. This is a literature update, not a result of ours.
4. **Blind reconstructions.**
   - Ranks 1 and 3: rebuild the kernel comparison (rank 1, Step 1), the Plancherel–Pólya inequality for the cluster or band space,
     and the isoperimetric step.
   - Rank 2: rebuild (H4) and (H5).
5. **Expected disk moves.** N092 red → half (rank 1); N094 half, stronger (rank 2, new item (6)); N095 half, stronger (rank 3; ranks 1
   and 3 together cover both readings of N092(i)).
