# Fifth-pass candidates (planning note, 2026-12-20 22:23 PST)

**Scope.** We look for red problems where a modest but genuine partial result could be proved and verified in about
3–6 hours, then pass a hostile audit and a blind reconstruction (precedent: N100, red → half by localizing a known theorem).
A partial result is one of:
- a natural special case;
- a weaker but nontrivial bound;
- one direction of an equivalence;
- a sharp counterexample to a natural strengthening;
- a reduction with real proved content.

The pool is the 33 red entries N010, N020, N021, N027, N037, N040, N049, N052, N054, N056, N063, N073, N081, N091, N092,
N093, N094, N113, N118, N127, N128, N139, N149, N160, N174, N188, N190, N193, N199, N206, N207, N214, N225.

Excluded:
- N143–N145 and N196 (in flight);
- the famous list of `FOURTH_PASS_CANDIDATES.md` (within the pool this removes only N093(a) and N225 Q5);
- constant-only improvements (owner directive);
- problems whose only solution claim is an unrefereed AI-assisted manuscript.

**Sources read (45-minute budget).**
- The sheets `problems/<id>-*/problem.tex` of all 33 entries (statement and previous results; for N199 only the status
  section).
- `problems.yaml` status fields.
- `catalog/recheck/LOG.md`, `catalog/recheck/B.md` and `catalog/recheck/C.md`.
- For N052: `catalog/openness/B_riesz.md` (block P091-Q1) and `catalog/openness/ATT_attributed.md` (block
  ATT-jaye-nazarov-reflectionless-rigidity).
- Targets of pool entries:
  - `homogeneous-czo-wolff` (N056): NOTE.md and constructor_A.md §7;
  - `u-large-bessel` (N139): AUDIT.md;
  - `conditional-gauge-proof` (N174): AUDIT.md;
  - `cantor-sums-measure` (N190): AUDIT.md.
- Adjacent verified targets, used as templates or overlap checks (status lines and grep only): `nodal-variance` (N096),
  `nodal-concentration` (N087), `reflectionless-growth` (N055) and `reflectionless-products` (N060).
- **Not read:** Chen–Liu–Liu, arXiv:2609.32179 (only the abstract quoted in the catalog), and Priya, AIHP 62 (2026).
  Each is the first read before launching rank 1 and rank 3 respectively.

**Honest summary.**
- Only two entries look realistic in the 3–6 hour window:
  - N052: a codimension-one case of the rigidity question. A short proof is sketched below and I believe it is correct.
    A radial case of part (a) comes with it.
  - N094: a transplant of the verified N096 proof to Kostlan's ensemble.
- N225 (rank 3) would give a real exponent improvement, but it depends on transplanting N087 to the plane. Expect a day
  or more.
- N063 (rank 4) is conditional on a provenance call by the coordinator.
- I see no short, new partial result for anything else in the pool.

**Difficulty.** A = about 3 hours for a strong constructor; B = about a day; C = longer.

## Ranked list

| rank | id | sub-question (short) | disk move if it works | difficulty |
|---|---|---|---|---|
| 1 | N052 | (b) in codimension one: a reflectionless (d−1)-AD-regular measure on a Lipschitz graph (or a two-sided chord-arc boundary) is flat; plus (a) for rotation-invariant measures | red → half | A/B (radial part A) |
| 2 | N094 | Kostlan's ensemble on S^m: Var N(f_n) ≤ C n^{m/2} (volume order) | red → half | A/B |
| 3 | N225 | Q2 for the random plane wave: Var N(R) ≤ C_γ R^{10/3+γ}, beating R^{7/2} | red → half | B (risk C) |
| 4 | N063 | part (iii) for Ginibre: invariant matching to √π ℤ² with tails e^{−cR⁴/log R} (conditional) | red → half | B |

## 1. N052: rigidity of reflectionless measures in codimension one (and the radial case of (a))

**Sub-question 1a (main).**
- Setting: let d ≥ 3, s = d − 1 and K(x) = x/|x|^d. Let Γ = {(x′, φ(x′)) : x′ ∈ ℝ^{d−1}} with φ Lipschitz. Let
  μ = h·H^{d−1}|_Γ with c ≤ h ≤ C. Then μ is (d−1)-AD-regular; the proof uses only h ≤ C and h > 0 a.e.
- Claim: if μ is reflectionless for the (d−1)-Riesz transform (Jaye–Nazarov definition), then Γ is a hyperplane and h is
  constant.
- Extension 1a′ (same proof, if the boundary tools hold): Γ = ∂Ω for an unbounded two-sided chord-arc domain Ω, i.e. Ω and
  ℝ^d∖Ω̄ are both NTA and ∂Ω is AD-regular. Bounded Ω is excluded anyway, since nonzero reflectionless measures are
  infinite.

**Sub-question 1b (cheap add-on).**
- Setting: let d ≥ 3 and 1 < s < d − 1, with s integer or not. Let μ be O(d)-invariant, with μ(B(x,r)) ≤ r^s and
  ∫_{|x|≥1}|x|^{−s−1}dμ < ∞.
- Claim: if μ is reflectionless for the s-Riesz transform, then μ = 0.
- The same argument works for every s ∈ (0, d). Only the range 1 < s < d − 1 is new.

**Why open and not covered.**
- Sheet N052 and `ATT_attributed.md`:
  - (a) is known only for s ∈ (0,1) (Prat–Tolsa) and s ∈ (d−1, d) (Jaye–Nazarov);
  - (b) is known only for s = 1 (Jaye–Nazarov, via Menger curvature).
- Chen–Liu–Liu (arXiv:2609.32179, Sep 2026) prove flatness for all 1 ≤ n < d, but only in two classes:
  - Lipschitz-graph measures with finite Ḣ^{1/2} energy and density deviation in L²;
  - measures that are flat outside a compact set.

  1a assumes neither: the graph is any Lipschitz graph and the density is only bounded.
- Tolsa, arXiv:2512.14534: "It is not known if they are all n-flat even in the n-Ahlfors regular case with n = d−1".
  See also Tolsa, ICM 2026, Question 4.10.
- `catalog/recheck/B.md` records N052 as NO CHANGE. `B_riesz.md` (P091-Q1) suggests exactly this angle: "remove the
  finite-Ḣ^{1/2} assumption in Chen–Liu–Liu's graph rigidity".
- 1b: no rotation-invariant statement appears in the sheet, in the catalog, or in the verified N055 work. N055's
  `reflectionless-growth` has two related results, and neither covers the radial case, whose shells can fill every radius:
  - lacunary thin-shell rigidity (Cor. 6.2);
  - a radial virial identity for cut-off profiles.

**Route for 1a.** Every step is classical; the new content is the combination.
1. *Pointwise form.*
   - R_μ is bounded on L²(μ) (Coifman–McIntosh–Meyer), and principal values exist μ-a.e.
   - Write the Jaye–Nazarov pairing ⟨R(fμ),1⟩_μ (f ∈ Lip_0, ∫f dμ = 0) in antisymmetric form. This gives
     ∫ f·R̃μ dμ = 0, where R̃μ(x) = p.v.∫[K(x−y) − K(−y)1_{|y|>1}]dμ(y).
   - Hence R̃μ ≡ A, a constant vector, μ-a.e.
2. *Jump relations.*
   - For x ∉ Γ put W(x) = ∫[K(x−y) − K(−y)1_{|y|>1}]dμ(y). Then W = ∇P, with P harmonic on both sides Ω_± of Γ; P is
     a second-order renormalized single-layer potential.
   - The far part of μ is harmonic near any compact piece of Γ, so all local results apply.
   - Non-tangentially, W_± = R̃μ ± (σ/2)h n a.e. on Γ (Verchota 1984; Dahlberg–Kenig). Here σ = H^{d−1}(S^{d−1})
     (because div K = σδ_0), and n is the unit normal pointing into Ω_+.
   - N(W) ∈ L^p_loc(Γ), and W ∈ L^p_loc(ℝ^d) for all p < ∞ (the tangential part grows like log 1/dist). So P is continuous.
3. *V is constant on Γ.*
   - Put V := P − A·x. Then ∇V_± = ±(σ/2)h n on Γ, which is purely normal.
   - So V|_Γ ∈ W^{1,p}_loc(Γ) has zero tangential gradient, i.e. V|_Γ ≡ V_0.
4. *Reflection.*
   - Put w := V − V_0 on Ω̄_+ and w := V_0 − V on Ω_−.
   - Then w is continuous, vanishes on Γ, is harmonic off Γ, and has ∂_n w = (σ/2)h from both sides.
   - Green's formula on the two Lipschitz domains gives Δw = 0 in D′(ℝ^d). So w is harmonic on ℝ^d.
5. *Growth and Liouville.*
   - Only the upper growth μ(B(x,r)) ≤ Cr^{d−1} is used. It gives |B_R|^{−1}∫_{B_R}|W| ≲ 1 + log R:
     - the local part is O(1), by integrating |x−y|^{1−d} in x first;
     - the renormalized tail contributes the log.
   - |∇w| = |W − A| off Γ. By the mean-value property on B(x, |x|+1), each ∂_i w is a harmonic function with
     |∂_i w(x)| ≲ log(2+|x|), hence constant.
   - So w(x) = b·x + w_0.
6. *Conclusion.*
   - Γ ⊂ {w = 0}.
   - If b = 0, then w ≡ 0 and h = (2/σ)∂_n w = 0, which is impossible.
   - So Γ lies in the hyperplane {b·x + w_0 = 0}. A Lipschitz graph over ℝ^{d−1} contained in a hyperplane is that
     hyperplane, and h = (2/σ)|b| is constant.

For 1a′:
- Replace the Lipschitz tools by the jump relations for two-sided chord-arc domains of Hofmann–Mitrea–Taylor (2010), or
  more generally for UR boundaries of two-sided corkscrew domains. Also use that ∂Ω is connected.
- Step 5 is essential. It is what rules out the Kenig–Preiss–Toro cone over the Clifford torus in ℝ⁴, the zero set of
  u = x_1²+x_2²−x_3²−x_4², whose two sides are NTA:
  - the cone's natural density |∇u| is unbounded;
  - a quadratic w has |∇w| ≍ |x|, which step 5 excludes.

**Route for 1b.**
1. *Decomposition.* Write μ = ∫σ_ρ dν(ρ), where σ_ρ is the normalized surface measure on ρS^{d−1}. The growth condition
   excludes an atom at 0.
2. *Shell lemma.* For 1 < s < d−1:
   - x ↦ ∫|x−y|^{1−s}dσ_ρ(y) is radial and strictly superharmonic, since Δ|z|^{1−s} = (1−s)(d−1−s)|z|^{−1−s} < 0;
   - so its value at radius r is strictly decreasing in r;
   - hence the s-Riesz field of σ_ρ at x ≠ 0 is g(ρ,|x|)x/|x| with g > 0. It is continuous across the shell because
     s < d − 1.
3. *Test functions.* Take f_i(x) = x_iφ(|x|), with φ ≥ 0 radial and in Lip_0. By symmetry each f_i has μ-mean zero, and the
   renormalization at infinity vanishes.
4. *Sign of the pairing.*
   - The symmetrized pairing is Σ_i⟨R_i(f_iμ),1⟩_μ = −½∬(x−y)·(xφ(|x|) − yφ(|y|))|x−y|^{−s−1}dμ(x)dμ(y).
   - Over each pair of shells (ρ, ρ′) it contributes −½[ρφ(ρ)g(ρ′,ρ) + ρ′φ(ρ′)g(ρ,ρ′)] ≤ 0.
   - The total is strictly negative once φ > 0 on part of supp ν. This contradicts reflectionlessness unless μ = 0.

**Risks.**
- *Novelty of 1a.*
  - First read §1 of Chen–Liu–Liu and any codimension-one remark there. If they, or a paper they cite, already give a
    harmonic-function argument in codimension one, 1a is not new.
  - The reflection step is the two-phase mechanism of Kenig–Toro and Kenig–Preiss–Toro (u = G⁺ − G⁻). The audit should
    search the two-phase harmonic-measure literature for "R̃μ constant on a two-sided chord-arc boundary ⇒ flat". Places
    to look: Kenig–Toro; Kenig–Preiss–Toro; Azzam–Mourgoglou–Tolsa(–Volberg); Prat–Puliatti–Tolsa.
- *Step 1* must be written inside the Jaye–Nazarov definition (renormalized pairings for infinite μ). This is easy but must
  be explicit.
- *Too elementary?*
  - 1b alone is probably too thin for a disk move.
  - 1a removes both Chen–Liu–Liu hypotheses in codimension one, which is the angle the catalog names, so the pair should
    count.
- *Do not overclaim.* Supports whose complement has one component, or more than two (general UR sets), are not covered.
  That is where the real difficulty of (b) lies.
- *Overlap with N051.* Question (b) with n = d − 1 is also N051, which is on the famous list. Record a 1a result on N052
  and cross-reference N051; the coordinator decides whether N051's disk moves.

**Grade.** 1a: A/B (A if Chen–Liu–Liu contains nothing similar). 1b: A.

## 2. N094: Kostlan's ensemble, an upper bound of volume order for the variance of the component count

**Sub-question.**
- Setting: f_n(x) = Σ_{|α|=n}(n!/α!)^{1/2}ξ_α x^α on S^m with m ≥ 2 and ξ_α i.i.d. N(0,1). So
  E f_n(x)f_n(y) = (x·y)^n and L = √n. N(f_n) is the number of connected components of Z(f_n) ⊂ S^m.
- Claim: Var N(f_n) ≤ C_m n^{m/2}.
- Stretch (grade C): Var N(f_n) ≥ c_m n^{m/2}.

**Why open.**
- Sheet N094: "Nothing was found for Kostlan's ensemble on S^m or for trigonometric ensembles on T^m". The sheet itself
  states the guess Var ≍ L^m for Kostlan.
- On compact manifolds only Var ≥ L^σ is known, with a small unquantified σ, for regular isotropic ensembles on S²(L) and
  for spherical harmonics (Nazarov–Sodin 2020).
- McAuley (arXiv:2601.04002, 2026) only suggests that the manifold covariance formula of Beliaev–Muirhead–Rivera "may offer
  a route".
- The only upper bound available is the trivial n^{2m}, from N ≤ Cn^m.

**Route.** Transplant the verified N096 proof (`targets/nodal-variance/constructor_A.md` and `AUDIT.md`). That proof gives
Var N ≤ Cn^{7/2} for spherical harmonics by running Beliaev–McAuley–Muirhead's bounding step on the sphere.
1. *Set-up.* N is bounded on the finite-dimensional Gaussian space (N ≤ Cn^m for real algebraic hypersurfaces) and is BV
   along Ornstein–Uhlenbeck interpolation. Use:
   - the exact Gaussian-interpolation variance identity;
   - the pivotal-jump bound |J| ≤ 2 (a Morse surgery at level 0 changes b_0 by at most 1, in every dimension).
2. *Variance bound.* This gives Var N ≤ ∫_0^1∬|K(x,y)|ρ_t(x,y)dxdydt. Here K(x,y) = (x·y)^n, and ρ_t is a two-point
   Kac–Rice density of zero-level critical points of the interpolated pair.
3. *Estimates.*
   - |K| = |cos θ|^n ≤ e^{−nθ²/2} away from the antipode.
   - ρ_t ≲ n^m for θ ≥ Cn^{−1/2}, with an integrable singularity on the diagonal at scale n^{−1/2}. Both follow from:
     - the uniform Bargmann–Fock local limit: (cos(u/√n))^n → e^{−|u|²/2} with all derivatives on |u| ≤ n^δ;
     - two-point non-degeneracy of the Bargmann–Fock field, which Beliaev–McAuley–Muirhead's hypotheses cover.
   - Altogether ∬|K|ρ ≲ n^m·n^{−m/2} = n^{m/2}.
4. *Antipodes.* f_n(−x) = (−1)^n f_n(x), so the pair (x, −x) is degenerate. Either handle it by symmetry as N096 did, or run
   the argument on ℝP^m and compare the component counts on S^m and ℝP^m.
5. *Two-sided bound for m = 2.* Check whether Kostlan on S² is a "regular isotropic ensemble" in the sense of
   Nazarov–Sodin 2020. If it is, the result is n^{σ/2} ≤ Var N ≤ Cn, which is the "nontrivial upper and lower bounds" the
   problem asks for, for that ensemble.

**Risks.**
- *Novelty.* Check Beliaev–Muirhead–Rivera (Ann. Probab. 48 (2020)); their applications include Kostlan (mixing, lower
  concentration). Also check later work on Kostlan nodal sets (Gayet–Welschinger, Letendre, Ancona–Letendre, Stecconi,
  McAuley) for a variance bound.
- *"Expected outcome of a known method."* The N096 audit met the same objection and accepted "new as far as we can tell".
- *Main work.* Near-diagonal non-degeneracy in dimension m, uniform in n. N096 did m = 2 by an explicit determinant.

**Grade.** A/B for the upper bound; C for the matching lower bound.

## 3. N225 Q2: beat the R^{7/2} variance bound for the random plane wave

**Sub-question.**
- Setting: F is the random plane wave on ℝ², with spectral measure uniform on the unit circle. N(R) is the number of nodal
  components contained in D(R).
- Claim: Var N(R) ≤ C_γ R^{10/3+γ} for every γ > 0.
- Working target: the concentration bound P(|N(R) − νπR²| > εR²) ≤ C exp(−c_γ ε^{3+γ}R) for
  R^{−1/(3+γ)}(log R)² ≤ ε ≤ 1, together with polynomial moment bounds.
- Integrating the tail as in N096 then gives R^{4−2/(3+γ)+o(1)}.

**Why open.**
- N225 sheet, Q2 for long-range fields: "the order of Var N(R;F) for the random plane wave lies between R^η and R^{7/2}".
  The upper bound is Beliaev–McAuley–Muirhead 2025, Cor. 2; the lower bound is Nazarov–Sodin 2020, via local limits.
- `catalog/recheck/C.md` records NO CHANGE. McAuley (Feb 2026): "precise asymptotics have not been established, but lower
  and upper bounds are known".
- Priya (AIHP 62 (2026) 1926–1968) proves concentration for the nodal count, not variance asymptotics.
- Q5, the famous part, is not touched.

**Route.**
1. *Priya's bound.* Read Priya's concentration theorem and record its ε-dependence c(ε) and its rate in R. If c(ε) ≈ ε^p,
   integration gives R^{4−2/p}, which beats R^{7/2} only when p < 4.
2. *Transplant N087.* Bring the verified N087 improvement into Priya's planar setting. On the sphere N087 has
   c(ε) = c_γ ε^{3+γ} instead of Nazarov–Sodin's ε^{15} (`targets/nodal-concentration`).
3. *Integrate.* Integrate the tail exactly as in N096's corollary, which derives n^{10/3+γ} from N087.

Precedent: N096 went red → half on exactly this kind of exponent improvement.

**Risks.**
- *Finite dimension.* The N087 argument may use that the space of degree-n spherical harmonics is finite-dimensional and
  compact (Lévy concentration on the sphere S^{2n}). The plane wave on D(R) is only approximately finite-dimensional
  (Fourier–Bessel truncation at |k| ≈ R), and every truncation error must also be polynomial in ε.
- *Credit.* Priya's exponent may already be below 4. Then most of the gain is hers, and the result is a corollary that
  must credit her.
- *Literature.* Check McAuley's 2026 papers for a planar improvement of R^{7/2}.
- *Time.* Expect a day; it may grow.

**Grade.** B, with a real risk of C.

## 4. N063: Ginibre, a translation-invariant matching with near-optimal tails (conditional)

**Sub-question.**
- Setting: 𝒢 is the limiting Ginibre process (kernel e^{z w̄}, density 1/π).
- Claim: there is a translation-invariant perfect matching M between √π ℤ² and 𝒢 with
  P(|M(0)| > R) ≤ C exp(−cR⁴/log R).
- This is the Ginibre analogue of the Sodin–Tsirelson / Nazarov–Sodin GEF theorem (Theorem 2.1 of the sheet), and a weaker
  form of part (iii), which asks for e^{−cR⁴}.

**Why open.**
- Sheet N063: parts (i)–(ii) are open for the GEF zeros, and part (iii) is open for 𝒢.
- Elboim–Spinka–Yakir (2026, §4.2) on Ginibre: "We are not aware of any results in this direction in the literature".
- Their perturbed-lattice theorem does not apply to 𝒢.

**Route.**
1. Run the Hall-marriage scheme of Sodin–Tsirelson and Nazarov–Sodin.
2. It needs a discrepancy bound for all lattice-aligned unions of squares of size R, failing with probability at most
   e^{−cR⁴/log R}. For Ginibre this comes from:
   - the determinantal structure (counts are sums of independent Bernoulli variables);
   - Kostlan's theorem on independent moduli, for discs;
   - large-deviation bounds for the two-dimensional Coulomb gas at β = 2, for general domains.
3. The log loss comes from the union bound over shapes, as for the GEF.

**Risks and the condition.**
- *Provenance.* An unrefereed repository manuscript posted on 15 Dec 2026 and removed on 18 Dec 2026 claimed exactly the
  GEF and Ginibre parts with e^{−cr⁴} tails (sheet; `catalog/recheck/LOG.md`, "noted, not counted"). Its provenance is
  unknown. Launch only if the coordinator rules that the AI-claim exclusion does not apply.
- *Domination.* If the claim reappears and is correct, a log-loss result is dominated.
- *Shape-uniform deviations.* The Ginibre large-deviation bounds must hold uniformly over unions of squares, not only for
  discs. This is the real work.

**Grade.** B.

## Rejected (one line each)

- **N010**: "checkable" is undefined in the source (sheet). The finite-dimensional case is classical and the
  infinite-dimensional one needs a new idea, so there is no precise sub-question.
- **N020**: UNCLEAR; the only claim (Zhou 2026) carries an AI-use disclosure. Excluded by rule.
- **N021**: UNCLEAR; the same Zhou claim. Excluded by rule.
- **N027**: what is open is either the exact Bellman function (a Monge–Ampère problem) or the power of log Q between 1/3 and
  1 in the lower bound. Both are research-level, and there is no natural special case in between.
- **N037**: necessity of the β-number condition for 1 < m < n−1 is research-level and entangled with an unrefereed 2026
  AD-regular claim.
- **N040**: UNCLEAR (Marshall's unrefereed n^{−1/5+u} claim); already sent to the literature team in the fourth pass.
- **N049**: the unbuffered local Tb theorem outside p, q ≤ 2 needs a new stopping-time mechanism; even d = 1 is open there.
- **N054**: the positive sub-question is answered (arcsine example). What remains is a full characterization, and the
  natural special cases (absolutely continuous measures on ℝ) only restate the condition in Hardy-space terms.
- **N056**: the target `homogeneous-czo-wolff` is paused. The missing lemmas ML (translation-invariant blow-ups) and BC
  (s′ ∈ (0,1) without boundedness) are research-level, and the proved product reduction is too thin alone.
- **N073**: needs a shift-invariant perturbation field with quantitative decorrelation, which is strictly harder than
  N063.
- **N081**: the √(log log λ) loss is built into the only known method. Removing it is the whole problem, and it is close
  to a constant-type gain.
- **N091**: no method gives polynomial-order bounds for the mean number of components of diameter ≍ n^{−α}; the barrier
  method only gives e^{−Cn^{1−α}}.
- **N092**: UNCLEAR and vague. Reading (i) is a literature task: Nazarov–Sodin 2016 with Canzani–Hanin or Canzani–Sarnak
  local limits, and genericity of non-self-focal points near the round metric.
- **N093**: part (a) is on the famous list; part (b) asks for explicit tail exponents, which is constant chasing.
- **N113**: Busemann–Petty Problem 8 is classical, with no modest special case; even the intended smoothness is unclear
  (sheet).
- **N118**: the Koldobsky–Paouris–Zymonopoulou conjecture is research-level, with no tractable class in reach.
- **N127**: Kislyakov-type Λ(p)-set conjectures are research-level in both directions, with no clean special case.
- **N128**: going beyond log^{1/2−ε} for Zygmund-lacunary spectra needs new ideas (C at best).
- **N139**: the target `u-large-bessel` closed without a substantive result; the only route loses
  log(1/a)(log log)^{1+η}.
- **N149**: UNCLEAR and vague, and the OPUC statement it imitates is false in general (sheet).
- **N160**: tied to the local smoothing conjecture (endpoint open for d = 2, 3, plus an unrefereed 2026 claim); there is no
  partial case short of that.
- **N174**: the target `conditional-gauge-proof` made no progress; the missing lemmas MLB/ML1 are the problem itself.
- **N188**: Shmerkin–Usuki already have the partial result; the remaining L^q theory for non-homogeneous self-similar
  measures is research-level.
- **N190**: the target `cantor-sums-measure` gave only instance novelty (Pourbarat 2015), and the Pisot case is hard.
- **N193**: deciding χ_IID(T_4) ∈ {3,4} needs either a factor-of-IID 3-colouring of T_4 or a new obstruction; neither is a
  few-hours job.
- **N199**: UNCLEAR with AI claims (`catalog/recheck/LOG.md`, "same treatment as N199"). Excluded by rule.
- **N206**: UNCLEAR (two unrefereed claimed proofs, already with the literature team), and essentially a sharp-constant
  question.
- **N207**: the constants c_p and T_p are constant-only (owner directive).
- **N214**: what remains (b ≠ 0, which the authors call "relatively straightforward", and continuous space) is announced by
  the authors of an unrefereed 2026 paper as their own next step. The routine part would not count, and the rest is hard.

## Notes for the coordinator

- **Launch order.**
  - Start N052 first: one constructor takes 1a and 1b together.
  - Run N094 in parallel; its constructor should start from N096's `constructor_A.md` and reuse its lemmas verbatim where
    possible.
- **N052 pre-check (about 15 minutes, before any proof writing).** Read Chen–Liu–Liu §1 and do the two-phase literature
  search named under Risks.
  - If 1a is already there, stop and report: 1b alone is probably not enough for a disk move.
  - If it is not there, the hostile audit should focus on steps 1, 2 and 5 (weak-to-pointwise, jump relations for
    unbounded graphs, growth).
- **N052 and N051.** A verified 1a also answers N051 for Lipschitz-graph and two-sided chord-arc supports. Decide whether
  to record it there as well, since N051 is on the famous list.
- **Capacity.** Only launch N225 if capacity allows. Its first hour is reading Priya; if her exponent is already below 4,
  re-scope.
- **N063.** It needs your ruling on the removed 15–18 Dec 2026 manuscript under the AI-claim rule before launch.
- **Literature team.** N092 reading (i), N040 and N206 (the last two were already assigned in the fourth pass).

## Coordinator rulings
- Ranks 1–3 were launched. N052 constructor A: hostile audit running, blind A VALID. N094 and N225: audits and blinds
  running.
- **N063 is not launched** (2026-12-21 00:00 PT). Literature batch C (`catalog/recheck/C.md`) classified the only solution claim, the
  manuscript posted 15 Dec and removed 18 Dec 2026, as an unrefereed AI-assisted claim. The AI-claim rule therefore
  excludes N063 from attack.
- Remaining capacity goes to a sixth-pass planning note (`SIXTH_PASS_CANDIDATES.md`).
