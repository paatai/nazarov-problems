# Hostile audit — nodal-concentration-bf (P100-Q3 / N095)

Auditor role: hostile auditor (2026-12-08). Version audited: `NOTE.md` (locked note, first pass) and `constructor_A.md`
(first pass, 2026-12-08), as committed in `fc82b603`. Scratch code: `code_hostile/`.
Status: COMPLETE (2026-12-08).

## 0. Summary of verdicts
| item | verdict |
|---|---|
| (F1)–(F6), (F8) standard facts, hypotheses checked against sources | VALID |
| (F7) Sobolev H²⊂C⁰ | VALID as stated; misapplied once (Lemma 1, gradient part) |
| Lemma 1 (remainder uniformly small) | VALID WITH FIX: gradient part applies (F7) to ∂_iG_r, only C¹ under (W1); replace by Morrey W^{1,4}⊂C⁰ (§3) |
| **Lemma 2 (deterministic tube/stability lemma)** | **VALID** (flow box, escape argument, A=A_Γ, injectivity via disjoint A_Γ, containment in the region; only sup|g|<μ needed) |
| Lemma 3 (Hölder–Hoeffding over residue classes) | VALID |
| **Lemma 4 (few tiles with large remainder)** | **VALID — uses no independence**: Borell–TIS for the single supremum (Σ_j sup_{Q_j}G_r²)^{1/2}, variance proxy bounded by a Schur row-sum, needs only summable decay of K_{G_r} (β>2), uniform in r |
| Measurability of the box variables | VALID WITH FIX (one line: closed-square count = limit of open-square counts) |
| Proposition 1 (mean of stable truncated count; order s→M→μ→r₀→r) | VALID (inherits the Lemma 1 fix); no use of ν(F_r) |
| **Theorem 1 (lower tail ≤2e^{−c vol S(R)})** | **VALID WITH FIXES** (only the minor fixes above); no hidden inter-tile dependence, no NS-constant mismatch, all constants re-derived |
| **Proposition 5 (P{N_S=0} ≥ p₀^{vol S(R)+√2R per S+2π}, BF)** | **VALID** (Pitt's hypothesis K>0 holds; p₀>0 via Cameron–Martin correct) |
| Proposition 6 (finite range: speed-R² upper tail ⇒ exponential one-box tail) | VALID WITH FIX (locality set for the closed unit square; spell out the Theorem 1 step) |
| Theorem 2 | correctly stated as CONDITIONAL on Lemma U everywhere (not audited further) |
| NOTE wording | minor fixes (§9): kernel vs covariance decay in "improves", optimality only for BF, ν>0 automatic |

**Overall verdict: VALID WITH FIXES** (all fixes minor and fully specified in §§3, 7, 9; none affects the statement of
Theorem 1, its constants' structure, or Propositions 5–6). Per protocol, the [proved] tag for A4 additionally requires the
independent blind reconstruction.

**Novelty verdict: NEW AS FAR AS WE CAN TELL** for Theorem 1 (speed R² lower tail for BF and all (W1)–(W3) white-noise
fields in the plane); no prior statement found (searches in §10). **Required attribution:** the probabilistic scheme is the
planar transplant of the 1D lower-tail proof of Basu–Dembo–Feldheim–Zeitouni (finite-range moving-average approximation +
Hoeffding over residue classes + exponential bound on the number of sites where the remainder is non-negligible); the new
planar ingredients are the stability Lemma 2 and the Borell–TIS control of the sup-norm remainder. Props. 5–6 are elementary.

## 1. Sources re-checked by the auditor (not taken from the note)
- NS 2016, arXiv v1 TeX `data/src/P100/main.tex`, lines 203–244: Theorem 1 exactly as quoted in (F3): hypotheses (ρ1) ∫|λ|⁴dρ<∞,
  (ρ2) no atoms, (ρ3) not supported on a linear hyperplane; conclusion a.s. and L¹ convergence of N_S(R;F)/vol S(R) to ν for
  every bounded open convex S ∋ 0; N_S(R;F) = number of components of Z(F) **contained in** S(R) (lines 204–206). ✔
- NS 2016 §4.1 (lines 1269–1300), "Almost surely, zero is not a critical value": proof uses C^{2−} smoothness and a bounded
  density of (f,∇f); this is the Bulinskaya fact cited in (F4). ✔
- NS 2016 measurability (lines 1771–1798): counts of components contained in an open set are lower semicontinuous on
  C¹_* (functions for which 0 is a regular value). ✔ (used below for the closed-square counts, see §3 item M.)
- NS 2016 App. C (lines 3740–3778): if spt ρ is not contained in a quadric, then (ρ4) holds, so ν>0.
  Remark: under (W1)–(W3), β>2 gives q∈L¹, so q̂ is continuous and ≢0, hence ≠0 on an open set; so **ν>0 automatically**
  under (W1)–(W3). The note's "ν>0 holds e.g. if q̂≠0 on an open set" is therefore always the case (not an error).
- RV19 TeX (`/tmp/nbf/d_1711.05009`, lines 335–347): Thm 1.4(1) gives exactly C₀exp(−c₀s) for |κ|≤Ce^{−c|x|²}; (2) gives
  C₀s^{4−α+δ}; line 349: concentration for BF/Kostlan "is not known (neither from below nor from above)". ✔
- BMR20 TeX (`/tmp/nbf/d_1811.08169/updated.tex`, lines 330–347): Cor. 1.6 gives c₄exp(−γ s^{dα/(d+α)}) for every γ>0 when
  κ≤c₂e^{−β|x|^α}; for BF (d=α=2) this is speed s¹. ✔
- McAuley arXiv:2601.04002 (Jan 2026) TeX lines 139–145: "For general Gaussian fields, somewhat weaker lower concentration
  bounds were proven [rv19,bmr20]" with exp(−c′R^{dα/(d+α)}); Cor. 2.x gives only O(R^{−N}) two-sided. ✔
So the note's §3 (known results, exponents) is accurate.

## 2. Standard facts (F1)–(F8)
- **(F1) Kolmogorov–Chentsov / C² version — VALID.** E|Z_α(x)−Z_α(y)|² = ‖∂^αk(·+x−y)−∂^αk‖₂² ≤ |x−y|²‖∇∂^αk‖₂² is
  correct for |α|≤2 (needs derivatives of order ≤3 in L²). Gaussianity gives all moments, Kolmogorov gives continuous versions
  of Z_α=(∂^αk)∗W, and the L²-identity ∂^αk(x+he_i−·)−∂^αk(x−·)=∫₀^h ∂^{α+e_i}k(x+te_i−·)dt, applied through the isometry W and
  extended from rational (x,h) by continuity, gives Z_α∈C¹ with ∂_iZ_α=Z_{α+e_i}. (The note states the conclusion and the key
  estimate; the derivative identification is one routine line.)
- **(F2) independence — VALID.** Jointly Gaussian, mutually uncorrelated families generate independent σ-algebras; supp q_r ⊂
  B̄_{2r}, so F_r(x) depends on W|_{B̄(x,2r)}; sets at mutual distance >4r have disjoint 2r-neighbourhoods. The continuous version
  is measurable w.r.t. the completed σ-algebra (countable dense set + continuity), which suffices.
- **(F3) NS LLN — VALID.** (ρ1): ∫|λ|⁴|q̂|² = (2π)^{−4}Σ_{i,j}‖∂_i∂_jq‖₂² (ordered pairs; the note's "c Σ_{|α|=2}" is correct up
  to the harmless multiplicity convention). (ρ2): |q̂|²dλ is absolutely continuous. (ρ3): a nonzero L¹ density is not carried
  by a hyperplane. The form used — E N_{S□}(t;F)/t² → ν with "contained in the open square" — is exactly NS's.
  E N_S(R;F)<∞ for every R (monotone in R for convex S∋0, finite for large R by L¹-convergence), as needed in Prop. 1(2).
- **(F4) Bulinskaya + compactness consequence — VALID.** (F(0),∇F(0)) has covariance diag(‖q‖², (4π²∫λ_iλ_j|q̂|²)) which is
  non-degenerate because |q̂|² is not carried by a line; (F,∇F):ℝ²→ℝ³ is C¹. The decreasing-events/compactness argument for
  P{Crit_μ(F;Q)≠∅}→0 is correct.
- **(F5) Borell–TIS — VALID** as stated (Adler–Taylor Thm 2.1.1; countable index set, a.s. finite sup). The strict/non-strict
  inequality at the threshold is immaterial (take limits).
- **(F6) Hoeffding's lemma — VALID.**
- **(F7) Sobolev H²⊂C⁰ on unit squares — VALID as stated, but MISAPPLIED in Lemma 1 (gradient part); see §3, Lemma 1.**
  The covering remark (a square of side s≥1 is a union of unit squares contained in it, also for non-integer s) is correct.
- **(F8) convex geometry — VALID.** vol{x∈K: d(x,∂K)≤t} = ∫₀^t per(K_{−u})du ≤ t per K (inner parallel bodies are convex
  subsets of K); Steiner in the plane: vol(K+B̄_t)=vol K+t per K+πt².

## 3. Lemmas 1–4
- **Lemma 1 (remainder small) — VALID WITH FIX (minor).**
  *First claim* (E sup_Q G_r² ≤ C_Sob s² Σ_{|α|≤2}‖∂^αk_r‖₂²): correct — (F7) applied pathwise to φ=G_r∈C² on each unit square
  U⊂Q, Fubini, E|∂^αG_r(x)|²=‖∂^αk_r‖₂². Leibniz bound: every term of ∂^α(q(1−χ_r)) is supported in {|x|≥r} (for γ≠0 in
  r≤|x|≤2r) and bounded by C_χ|∂^{α−γ}q|1_{|x|≥r}; dominated convergence gives →0. ✔
  *Second claim* (gradient): **as written it applies (F7) to φ=∂_iG_r, which under (W1) is only known to be C¹** (G_r is C² by
  (F1); third derivatives of G_r are not known to exist classically). (F7) is stated for φ∈C²(U). So the second inequality is
  not justified by the cited fact for general (W1) kernels (it is fine for BF, which is Schwartz).
  *Fix (fully specified, no change of hypotheses):* use Morrey's inequality W^{1,4}(U)⊂C⁰(Ū) in 2D,
  sup_U|φ|⁴ ≤ C_M Σ_{|α|≤1}∫_U|∂^αφ|⁴ for φ∈C¹(Ū), with φ=∂_iG_r and Gaussian moments E Z⁴=3(EZ²)²:
  E sup_Q|∂_iG_r|⁴ ≤ 3C_M (s+1)² Σ_{|α|≤1}‖∂^α∂_ik_r‖₂⁴ → 0 (needs only derivatives of k_r of order ≤2). Then
  P{sup_Q|∇G_r|≥μ} ≤ Σ_i P{sup_Q|∂_iG_r|≥μ/√2} ≤ 8 max_i E sup_Q|∂_iG_r|⁴/μ⁴ → 0, which is all Prop. 1(4) uses.
  (Alternatively: show ∂_iG_r∈H²_loc a.s. with weak derivatives (∂^{α+e_i}k_r)∗W via Fubini on test functions; or Dudley.)
  The multiplicity constant in "Σ_{1≤|α|≤3}" is off by a factor ≤2 (multi-indices reached twice); immaterial.
- **Lemma 2 (deterministic tube/stability lemma) — VALID.** Checked line by line:
  (i) On Γ, u=0 so (a) forces |∇u|>λ; Γ compact connected component of a regular level set = C² embedded circle. ✔
  (ii) V=W_Γ∩{|u|<μ} open, |∇u|>λ on V by (a), X=∇u/|∇u|² is C¹ (u∈C²), |X|<1/λ, Xu≡1, unique integral curves. ✔
  (iii) Escape argument: if s₊<μ the maximal curve has finite length (<s₊/λ), converges to y with u(y)=s₊∈(0,μ),
  |y−p|≤s₊/λ<ℓ, so y∈V and the solution extends — contradiction with maximality (a maximal solution with finite s₊ must leave
  every compact subset of V). Since u(φ_p(s))=s<μ in V, actually s₊=μ, s₋=−μ. ✔
  (iv) Ψ(p,s)=Φ_s(p) is C¹ on the 2-manifold Γ×(−μ,μ); injective (apply u, then uniqueness of integral curves);
  DΨ has rank 2 because ∂_sΨ=X is transversal (∇u·X=1) and DΦ_s maps T_pΓ⊂ker∇u(p) into ker∇u(Φ_s p) injectively
  (differentiate u∘Φ_s=u+s). Inverse function theorem ⇒ A=Ψ(Γ×(−μ,μ)) open; connected; A∩Z(u)=Γ. ✔
  (v) A relatively closed in {|u|<μ} (compactness of Γ, continuity of Ψ at (p,u(x))) ⇒ A is clopen and connected in {|u|<μ}
  ⇒ A=A_Γ⊂V⊂W_Γ. ✔
  (vi) **Injectivity of Γ↦C_Γ:** for Γ≠Γ′ both satisfying (a) (and compact), A_Γ, A_{Γ′} are components of the same open set;
  if they met they would coincide and then Γ=A_Γ∩Z(u)=A_{Γ′}∩Z(u)=Γ′. So A_Γ∩A_{Γ′}=∅, and since C_Γ⊂A_Γ, distinct Γ give
  disjoint, hence distinct, C_Γ. No hypothesis (b) is needed for disjointness. ✔
  (vii) Existence/containment: μ′=sup_{W_Γ}|g|<μ; along each flow line s↦s+g(Ψ(p,s)) is >0 on (μ′,μ), <0 on (−μ,−μ′), so
  Z(u+g)∩A_Γ is non-empty and contained in the compact K=Ψ(Γ×[−μ′,μ′])⊂A_Γ; a component C meeting A_Γ has C∩A_Γ=C∩K
  clopen in C, so C⊂K⊂A_Γ. ✔ Note: only sup|g|<μ is used — **no gradient bound on g is needed**; this is what makes the
  F_r→F transfer in Theorem 1 depend on sup_{Q_j}|G_r| alone.
  *Hypotheses (a), (b) and "components contained in the region" in the two applications:*
  Theorem 1: Γ⊂Q_j^−=Λ(sj,s−2) ⇒ W_Γ⊂{x: d_∞(x,Q_j^−)<1}=int Q_j (ℓ=μ/λ=1); (a) from Crit_μ(F_r;Q_j)=∅ with the same μ for
  value and gradient (λ=μ); (b) from sup_{Q_j}|G_r|<μ; C_Γ⊂K⊂int Q_j⊂S(R) (closed tile inside the open S(R) since j∈J). ✔
  Prop. 1: Γ⊂(−(s−4)/2,(s−4)/2)² ⇒ W_Γ⊂int Q^−⊂Q; thresholds (2μ,2μ), ℓ=1; (a) from Crit_{2μ}(F;Q)=∅; (b) from
  sup_Q|G_r|<μ<2μ; C_Γ⊂int Q^− are components of Z(F−G_r)=Z(F_r) contained in Q^−. ✔
- **Lemma 3 (Hölder–Hoeffding over residue classes) — VALID.** Markov, generalized Hölder with P=p² equal exponents (empty
  classes contribute 1), independence inside each class, Hoeffding's lemma with λ=−θP; optimisation θ=4t/(PM²) gives exactly
  exp(−2t²|J|/(PM²)). Re-derived: −θt|J|+θ²PM²|J|/8 at θ=4t/(PM²) equals −2t²|J|/(PM²). ✔
- **Lemma 4 (few boxes where the remainder is large) — VALID. It uses no independence at all.**
  *What independence is available for G_r=k_r∗W:* none between tiles (k_r has unbounded support, every G_r(x) depends on all
  of W), and none between G_r and F_r (same noise). The proof correctly avoids both:
  Φ=(Σ_j sup_{Q_j}H²)^{1/2}=sup_{(a,t)}Σ_j a_jH(t_j) over a countable dense subset of the unit ball of ℝ^J and t_j∈Q_j∩ℚ²
  (Cauchy–Schwarz for fixed t; then sup over the t_j separately; continuity). This is one Gaussian supremum, so Borell–TIS
  applies; its variance proxy is the largest eigenvalue of (K_H(t_j−t_k))_{jk}, bounded by the maximal absolute row sum
  (Schur test for symmetric matrices) ≤σ_H². EΦ≤(EΦ²)^{1/2}≤√|J| m_H. On the event, Φ≥μ√(δ|J|)≥2EΦ, so
  Φ−EΦ≥μ√(δ|J|)/2 and P≤exp(−μ²δ|J|/(8σ_H²)). ✔
  *Variance constant:* |K_{G_r}|≤|q|∗|q̃| since 0≤1−χ_r≤1; the splitting bound 2^{β+1}c_βA²(1+|y|)^{−β} and
  c_β=2π/((β−1)(β−2)) are correct; for |j−k|_∞=t≥6, |y|≥s(t−1)−4≥t−5≥t/6; 11²=121 near terms, 8t lattice points at
  ℓ^∞-distance t; the series converges iff β>2. σ_W² is uniform in r≥1, s≥1, J. ✔ (Numerically: the decay bound holds with
  ratio ≤0.16 for β∈{2.2,2.5,3,4}; σ_W²/(2^{β+1}c_βA²)=1145, 463, 232, 147 — `code_hostile/check_constants.py`.)
  BF remark (K_{G_r}≤min(e^{−2r²},e^{−|y|²/2})): correct (∫_{|x|≥r}q²=e^{−2r²}, verified numerically); not needed for Thm 1.
- **M (measurability of X) — VALID WITH FIX (minor, citation-level).** NS prove lower semicontinuity of counts of components
  contained in an *open* set on C¹_*. For the closed square Q^−: N(u;Q^−)=lim_k N(u;O_k) with O_k open squares decreasing to
  Q^− (a component lies in Q^− iff it lies in every O_k; the counts are finite on C¹_*), a limit of Borel functions; and
  {Crit_μ(u;Q)=∅} is open in C¹(Q). One line should be added instead of the vague pointer "NS §5.1.2 / BMR20 Cor. 5.8".
  The locality claim "Y is a function of F_r|_Q" is correct (components contained in Q^−⊂int Q of Z(F_r) and of Z(F_r|_Q)
  coincide: clopen/quasi-component argument in the compact set Z(F_r)∩Q).

## 4. Proposition 1 (mean of the stable truncated box count) — VALID (given the Lemma 1 fix)
- *Order of choices:* s (from (F3) and η) → M (from s, η; needs E N₀<∞, true) → μ (from s, M, η via (F4)) → r₀ (from s, M, μ,
  η via Lemma 1 + Chebyshev; "for every r≥r₀" is legitimate since the Lemma 1 bounds tend to 0). No circularity. ✔
- (1) E N_{S□}(s−4;F)/s² → ν because (s−4)²/s²→1. ✔ (2) monotone convergence. ✔ (3) (F4). ✔ (4) Lemma 1 (with fix). ✔
- P(B^c) ≤ ηs²/(2M)+ηs²/(2M) = ηs²/M. ✔
- (i) On B: |F|>2μ ⇒ |F_r|≥|F|−|G_r|>μ; |∇F|>2μ ⇒ |∇F_r|>μ (Euclidean norm, sup_Q|∇G_r|<μ). So Crit_μ(F_r;Q)=∅. ✔
- (ii) Lemma 2 application checked in §3. On B, Y=N(F_r;Q^−)≥N₀. ✔
- E X ≥ E[min(N₀,M);B] ≥ E min(N₀,M) − M P(B^c) ≥ E N₀ − 2ηs² ≥ (ν−3η)s². ✔
- **NS-constant mismatch: none.** ν is the constant of F; ν(F_r) is never used; F_r is compared with F box by box on an
  event of probability ≥1−ηs²/M. This is exactly the route prescribed in NOTE §5 ("do not assume ν(F_r)→ν(F)"). ✔

## 5. Theorem 1 (lower tail at speed R²) — VALID WITH FIXES (minor; the fixes are those of Lemma 1 and item M)
Checked every inequality:
- ε≥ν: event empty (N≥0). ✔ Otherwise η=ε/8<ν/8 so Prop. 1 applies; δ=ηs²/M∈(0,1]. ✔
- r≥r₀ with m_r≤μ√δ/2 exists (Lemma 1, s fixed). p=⌈4r/s⌉+2. All parameters fixed before R. ✔
- *Tiles:* {x∈S(R): d(x,∂S(R))>√2 s} ⊂ ∪_{j∈J}Q_j (the tile containing x has diameter √2 s and lies in B̄(x,√2 s)⊂S(R));
  (F8) gives |J|s² ≥ vol S(R) − √2 sR per S. ✔
- *(5.1):* for good tiles every stable F_r-component in Q_j^− yields a distinct F-component in int Q_j ⊂ S(R); interiors of
  tiles are disjoint, so the C_Γ are distinct across tiles. Y_j≥X_j, X_j≤M ⇒ Σ_jY_j1[sup_{Q_j}|G_r|<μ] ≥ Σ_jX_j − MD. ✔
- *Hidden dependence between tiles: none.* X_j is a function of F_r|_{Q_j}, measurable w.r.t. W on Q_j+B̄_{2r}; within a
  residue class mod p, distinct tiles are at distance ≥(p−1)s≥4r+s>4r, so the 2r-neighbourhoods are disjoint and (F2) gives
  mutual independence. Adjacent tiles (sharing edges) are always in different classes (p≥3). Across classes Lemma 3 uses
  only Hölder. D is handled by Lemma 4 (no independence). The two exceptional events are combined by a union bound, so the
  dependence between F_r and G_r (same noise) is irrelevant. ✔
- *Conclusion:* outside the two events N_S ≥ |J|((ν−3η)s²−ηs²) − Mδ|J| = |J|s²(ν−5η) (Mδ=ηs²); then
  (ν−5η)(vol S(R) − √2 sR per S) ≥ (ν−5η)vol S(R) − ν√2 sR per S ≥ (ν−ε)vol S(R) iff 3η R vol S ≥ √2 ν s per S, i.e. R≥R₂. ✔
  R≥R₁ ⇒ |J| ≥ vol S(R)/(2s²). ✔ Exponents: 2η²s⁴|J|/(p²M²) ≥ η²s² vol S(R)/(p²M²) and
  μ²δ|J|/(8σ_W²) ≥ μ²η vol S(R)/(16Mσ_W²). So c=min(η²s²/(p²M²), μ²η/(16Mσ_W²)), total ≤2e^{−c vol S(R)}. ✔
- Cosmetic: c depends on (ε,q) only (S enters only through R₀); A §0 writes c(ε,q,S). Harmless.
- *Plausibility checks:* (1) consistency with Prop. 5: c≤C necessarily, no contradiction. (2) β>2 ⇔ (for q≥0) integrable
  covariance; a "mean-shift" competitor (Cameron–Martin shift of W by h with q∗h≈t on S(R)) costs ≍t²R²/(∫q)², i.e. also
  speed R², so speed R² for all β>2 is the natural answer, not a red flag. (3) Simulation (evidence only,
  `code_hostile/tile_transfer_sim.py`): BF on a grid (h=0.04), 1089 tiles of side 8, r∈{1.5,2}, μ∈{0.05,0.02}: **0 violations**
  of N(F;int Q_j) ≥ Y_j on good tiles; sup|G_r| ≤ 3.3·10⁻² (r=1.5), 1.5·10⁻³ (r=2), consistent with Var G_r ≤ e^{−2r²};
  stable-tile fraction 0.51 (μ=0.05) → 0.92 (μ=0.02), illustrating that μ must be small for Prop. 1(3). Scale checks:
  Var F≈0.99, local-max density 0.096 vs exact 1/(2√3π)=0.092 (`extrema_check.py`); component density on boxes of side
  32–96 ≈0.015–0.017 (`density_check.py`).
- *Remarks (2)–(3) of A §5* (m≥3, other levels/excursions) are correctly tagged "claimed, not written"/"not checked"; they
  are **not** covered by this verdict. (Side remark: A's bookkeeping "derivatives up to order ⌊m/2⌋+3 in L²" is sufficient
  for the classical Sobolev route in dimension m; for m=2 it would mean 4 derivatives, i.e. one more than the planar (W1).
  This is exactly the one-derivative shortfall in the gradient part of Lemma 1 noted in §3, repaired there by Morrey.)

## 6. Proposition 5 (speed optimality for BF) — VALID
- Pitt (Ann. Probab. 10 (1982) 496–499): a finite Gaussian vector with entrywise nonnegative covariance is associated
  (Esary–Proschan–Walkup). Hypothesis holds: K=e^{−|x|²/2}>0. The indicators 1{F≥0 on D∩U_i} are nondecreasing; induction
  (products of nonnegative nondecreasing functions are nondecreasing) gives P{F≥0 on D} ≥ Π_i P{F≥0 on D∩U_i} ≥ p₀^{|I_R|}.
  Monotone limit over finite D↑ countable dense subset of the closed set ∪U_i, continuity. ✔
- On {F≥0 on S(R)} a zero in the open S(R) is a local minimum, hence critical; a.s. excluded by (F4). ✔
- |I_R| ≤ vol(cl S(R)+B̄_√2) = vol S(R)+√2R per S+2π (Steiner; disjoint interiors). Exponent direction correct since p₀≤1/2. ✔
- p₀>0: g=q∗1_{B_1}>0 continuous, γ=min_{U₀}g>0; P{F+tg≥0 on U₀} ≥ P{sup_{U₀}|F|≤tγ}→1; g is in the Cameron–Martin space
  of F (g(x)=E[F(x)W(1_{B_1})], q even), so law(F+tg)~law(F) on C(U₀), hence P{F≥0 on U₀}>0. ✔
- Status: correct but elementary (positive association + Cameron–Martin); I would not claim novelty for it. It proves
  optimality only for positively correlated fields (BF); for general (W1)–(W3) fields optimality is not proved in A
  (it can be obtained by a Cameron–Martin shift towards a plane wave cos(2πλ·x), λ∈spt q̂ — not needed, not claimed).

## 7. Proposition 6 (exponential single-box tail necessary, finite range) — VALID WITH FIX (minor)
- Λ(0,1) and V=S(R)∖B̄(0,4a+3) are disjoint; super-additivity N_S ≥ N(F;Λ(0,1))+N(F;V). ✔ F=F_r, G_r≡0 for r>a. ✔
- *Fix 1 (locality set):* "N(F;Λ(0,1)) is measurable w.r.t. W on Λ(0,1)+B̄_a" is imprecise for the **closed** square (a
  component touching ∂Λ(0,1) from inside is identified only using F slightly outside). Correct statement: N(F;Λ(0,1)) is a
  function of F|_{Λ(0,2)} (components contained in Λ(0,1)⊂int Λ(0,2)), hence of W on Λ(0,2)+B̄_a⊂B̄(0,a+√2); N(F;V) is a
  function of F|_{V̄}, hence of W on V̄+B̄_a⊂{|x|≥3a+3}. Still disjoint ⇒ independence holds. 
- *Fix 2 (spell out):* with G_r≡0, N(F;V) ≥ Σ_{j∈J_V}X_j, J_V={j∈J: Q_j⊂V}, |J∖J_V| ≤ (2(4a+3)/s+2)²; Lemma 3 gives
  P{N(F;V) < (ν−ε)vol S(R)} ≤ e^{−c|J_V|} ≤ 1/2 for R≥R₀′. Then Ce^{−cR²} ≥ ½P{N(F;Λ(0,1)) > 2ε vol S(R)}; k=2ε vol S(R)
  sweeps [k₀,∞) continuously; small k and "≥ vs >" are absorbed into C′. ✔
- Content: elementary (a Cramér-type necessity, anticipated in RV19); correct.

## 8. Theorem 2 (upper tail) — correctly stated as CONDITIONAL on Lemma U
- A §0, §7 header, §9 table and NOTE ledger A6 all tag it "[conditional on Lemma U]"; Lemma U is stated precisely
  (E exp(θ₀Σ_{i∈I}T_i) ≤ C_U^{|I|} for all finite I) and tagged [open]; A7 (edge half, (LB2)) is tagged sketch/open. ✔
- Not audited in full (per instructions). A cursory pass found no inconsistency (the 4-fold overlap is absorbed by
  θ₁=θ₀/8: 2θ₁·4=θ₀; Lemma 4 for ∂_iG_r uses the BF derivative decay, as stated). The phrase "Combined with Theorem 1 this
  is P100-Q3(a) for BF" must keep the qualifier "conditional on Lemma U" wherever it is repeated.

## 9. Note-level statements (NOTE.md) — wording fixes (minor)
- NOTE §6 A4 / A §0: "Improves RV19/BMR20 (... polynomial for |x|^{−β} decay)" conflates **covariance** decay (RV19 Thm 1.4(2):
  |κ|≲|x|^{−α}, α>4; BMR20: α>2d) with **kernel** decay (Theorem 1: |q|≲(1+|x|)^{−β}, β>2). The classes overlap but neither
  contains the other (a field with fast-decaying κ need not have a C³ kernel q with power decay, e.g. if √(spectral density)
  is not smooth). Suggested wording: "for BF: from e^{−γR} (all γ) to e^{−cR²}; more generally, speed R² for every
  white-noise field with (W1)–(W2), a class overlapping those of RV19/BMR20".
- NOTE §6 A4 "to the optimal speed": optimality is proved (Prop. 5) only for BF/positively correlated fields; say so.
- NOTE §2 "ν>0 holds e.g. if q̂≠0 on an open set": under (W1)–(W3) this always holds (q∈L¹ ⇒ q̂ continuous, ≢0), so ν>0
  automatically by NS App. C; can be stated as a fact.
- (F3) "∫|λ|⁴|q̂|²=cΣ_{|α|=2}‖∂^αq‖₂²": equality holds for the sum over ordered pairs (i,j); otherwise "≍". Trivial.
- Measurability pointer "NS 2016 §5.1.2": in the arXiv v1 TeX the relevant text is the "Checking measurability" paragraph of
  the proof of Theorem 1 (lines 1771–1798); add the closed-square limit argument of §3 item M.

## 10. Novelty (literature) check
**Verdict: Theorem 1 is NEW AS FAR AS WE CAN TELL (as a statement), with one attribution that must be added.**
- Nothing found giving a lower tail exp(−cR²) (speed = area) for the nodal component count of BF or of any non-eigenfunction
  stationary field in dimension ≥2. Best published/preprint bounds: RV19 Thm 1.4 (e^{−c₀s} for BF), BMR20 Cor. 1.6
  (exp(−γs^{dα/(d+α)}) ∀γ, i.e. speed s for BF), McAuley 2026 (O(R^{−N}) two-sided; its intro restates RV19/BMR20 as the
  state of the art for lower concentration). BMW (Adv. Math. 2020, arXiv:1901.09000) only uses "nodal lower concentration"
  = o(R^{−d}) and calls the general case plausible. Exponential concentration is known only for eigenfunction ensembles
  (NS09, Rozenshein, Priya — the latter now AIHP 2026).
- **Attribution (important for honest framing):** the probabilistic mechanism of Theorem 1 is the **planar transplant of the
  1D lower-tail argument of Basu–Dembo–Feldheim–Zeitouni** (IMRN 2020, arXiv:1709.06760, proof of Thm 1.4 ⇒ Prop. 1.3):
  there Y=W^{(m)}+Z^{(m)} with W^{(m)} an (m−1)-dependent moving average obtained by Fejér-truncating the Fourier coefficients
  of √p_Y (the discrete analogue of q↦qχ_r), Hoeffding over residue classes mod m for the m-dependent part, and an
  exponential bound on #{k: |Z_k|≥δ} (via E exp(θΣ|Z_k|) and the smallness of the remainder's spectral density) — exactly the
  roles of Lemma 3, F_r, and Lemma 4/D here. In 1D the count of zeros reduces to lattice sign changes (a local functional);
  the genuinely new planar ingredients are (i) the deterministic stability Lemma 2, which makes the non-local component count
  locally comparable between F_r and F using only sup|G_r|, and (ii) the sup-norm control of the remainder on a
  δ-fraction of tiles by Borell–TIS (bounded variance proxy, small mean). The note/constructor should cite BDFZ for the
  mechanism, not only for the 1D result. The white-noise finite-range approximation itself is standard in planar Gaussian
  percolation (Muirhead–Vanneuville 2020; Muirhead–Severo 2024; the 2025 PTRF giant-component paper arXiv:2406.09659, which
  uses finite-range approximation + sprinkled decoupling for volume-order deviations of the giant's area — a different
  functional). A referee may therefore view Theorem 1 as a natural consequence of known tools; it is nonetheless not written
  anywhere we could find.
- Prop. 5: elementary (positive association + Cameron–Martin); likely folklore, no novelty claim advised.
  Prop. 6: elementary; RV19 (TeX line ~1007) already anticipated the Cramér obstruction.
- **Search record (2026-12-08):**
  (a) Local TeX: NS 2016 (`data/src/P100/main.tex`), RV19, BMR20, McAuley 2026 (`/tmp/nbf/…`), statements verified (§1).
  (b) OpenAlex `filter=cites:W2770808707` (RV19; 34 citing works) and `cites:W2900881716` (BMR20; 23 citing works): all titles
      inspected; none concerns lower concentration/large deviations of planar component counts (the 2025 "zero overcrowding and
      undercrowding" paper is 1D; "Smooth Gaussian fields and percolation" (Probab. Surveys 2023) is a survey).
  (c) arXiv API, math.PR abstracts: nodal∧concentration (7 hits: NS09, Rozenshein, RV19, Priya, McAuley 2026, two unrelated);
      "number of components"∧deviation (1, random graphs); "nodal domains"∧deviation (0); excursion∧concentration∧components
      (5: McAuley 2026, giant-component 2406.09659, BMR20, two unrelated); Bargmann∧concentration (0); "white noise"∧nodal
      (3, unrelated); title "spectral universality"∧excursion (2606.15630, excursion-volume fluctuations, unrelated).
  (d) Web searches: "lower concentration number of nodal components Bargmann-Fock exponential volume order exp(-cR^2)";
      "large deviations number of nodal domains stationary Gaussian field 2025 2026"; "white noise finite range truncation
      concentration number of connected components excursion sets lower tail volume order"; "exponential concentration nodal
      components Bargmann-Fock OR Kostlan lower deviation 2024 2025 2026"; "Nazarov-Sodin constant exponential concentration open
      problem non-eigenfunction ... 2026". Hits: RV19, BMM 2018/2022/2024, BMW 2020, McAuley 2026, cumulant papers
      2501.10226/2501.07356, Priya (AIHP 2026), Aguirre–Nguyen–Wang 2402.08773 (real roots, 1D), giant component (PTRF 2025),
      universality of the NS constant (EJP 2023). **Warning:** one search engine summary asserted that RV19 proves
      exp(−c₀R²) for BF; this is false (RV19 TeX line 340: C₀exp(−c₀s)). Do not cite search summaries.
  (e) BDFZ arXiv:1709.06760 read for the method (abstract, Thm 1.1–1.4, proof of Thm 1.4).
