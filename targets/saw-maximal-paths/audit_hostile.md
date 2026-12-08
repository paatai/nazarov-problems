# Hostile audit — saw-maximal-paths (P121-Q1, non-directed DKNPS)

Auditor role: hostile referee (ROLES.md). Version audited: `NOTE.md` (locked note, ledger C1–C7b) and `constructor_A.md`
as of 2026-12-06 18:52 (file timestamps). Scratch code: `code_hostile/` (independent of `code_A/`). Written incrementally.
Source compared against: DKNPS arXiv v1 TeX (`data/src/P121/exponentially-many-paths-finite5.tex`), Prop 3, Prop 4, Cor 5,
Lemma 6, Def 7, Lemma 8, Lemma 10 (`prop:intermediate`), Claim 1, Claim 2.

Conventions as in the note: min Θ = 0, max Θ = 1, SAW_n = SAWs with n steps from 0, W over n+1 sites.

---

## S1–S3 (C1): M_n ≥ μn; every maximal SAW has ≥ κ_0 n turns — **VALID**

Checked line by line.
- S1. Staircase π° (steps e_1, e_2 alternately): every interior site is a turn; for odd k, y* = π°_{k−1} + e_2 has
  ‖y*‖_1 = k, all coordinates ≥ 0, y* ≠ π°_k, so y* ∉ π° (one site of π° per ℓ¹-level). Distinct odd k give distinct levels,
  hence distinct y*; odd indices have gaps ≥ 2. So every T ⊂ S° gives a SAW in SAW_n. |S°| = ⌊n/2⌋ ≥ (n−2)/2. The n+1
  summands of Y are functions of the pairwise disjoint site sets {y, y*} (y ∈ S°) and {z} (z ∈ π°∖S°), so they are
  independent with values in [0,1]. EY = (n+1)Eω_0 + |S°|Δ ≥ nEω_0 + (n−2)Δ/2 (uses Eω_0 ≥ 0). EY − μn ≥ (3n/8 − 1)Δ ≥ nΔ/4
  iff n ≥ 8. Hoeffding with N = n+1: exp(−2(nΔ/4)²/(n+1)) = exp(−n²Δ²/(8(n+1))) ≤ exp(−nΔ²/16). Δ = E(ω'_0 − ω_0)^+ > 0 by
  non-degeneracy. Correct.
- S2. For n ≥ 2/(μ − Eω_0): μn − (n+1)Eω_0 ≥ n(μ − Eω_0) − 1 ≥ n(μ − Eω_0)/2 (uses Eω_0 ≤ 1). Hoeffding gives
  exp(−(μ−Eω_0)²n²/(2(n+1))) ≤ e^{−c'n}, c' = (μ−Eω_0)²/4. Count of SAWs with exactly j turns ≤ 2d·C(n−1, j)·(2d−2)^j
  (first step; turn positions in {1,…,n−1}; at a turn the new direction is one of the 2d−2 directions orthogonal to the
  current one — reversal is impossible in a SAW). Since 2d−2 ≥ 1 and C(n−1,j) ≤ C(n,j),
  Σ_{j<κn} 2d(2d−2)^j C(n−1,j) ≤ 2d(2d−2)^{κn} e^{nH(κ)} for κ ≤ ½. The choice κ ≤ min(½, c'/4),
  κ ln(2d−2) + H(κ) ≤ c'/2 is possible (left side → 0) and gives 2d e^{−c'n/2} ≤ e^{−κn} for large n. Correct.
  (If μ > 1 the event is empty for large n; harmless.)
- S3. κ_0 = ½ min(Δ²/16, κ) < κ, the inclusion is correct, and e^{−Δ²n/16} + e^{−κn} ≤ 2e^{−2κ_0 n} ≤ e^{−κ_0 n} once
  e^{κ_0 n} ≥ 2. Correct.

Comparison with DKNPS: S1 is the point-to-anywhere version of Prop 3 (DKNPS deduce it from Prop 3 via x_n ∈ C_{1/3});
the explicit constants are new but routine. S2 is Prop 4 with the SAW count (2d−2 replaces d−1). No issue.

## S4 (C2): conflict graph, |B'| ≥ |B|/(2d+1), simultaneous switches — **VALID**

- Degree. Neighbours of y = π_k through |k−k'| = 1: at most 2. Through y'* = y* = w: π_{k'±1} are π-neighbours of w, and
  π_{k'} = y' is *not* a neighbour of w (‖y' − y'*‖_1 = 2), so k'−1, k'+1 are consecutive in the increasing list
  m_1 < … < m_r (r ≤ 2d) of indices of π-neighbours of w. Hence at most r − 1 ≤ 2d − 1 such k', one of them k itself.
  Degree ≤ 2 + (2d − 2) = 2d (double counting only helps). Greedy colouring: ≤ 2d+1 classes.
  The case y*_k = y*_{k+2} (π winding around w) does occur and is correctly excluded by the "same y*" edge.
- Simultaneous switches. For T ⊂ B' independent: switched indices have gaps ≥ 2, so each y* is adjacent to its unswitched
  path-neighbours π_{k±1}; the y* are off π (free) and pairwise distinct; π_0 is never a turn. So π^T ∈ SAW_n, and distinct
  T give distinct paths. With all y ∈ B' bifurcations of a maximal π, W_{π^T} = W_π. |B'| is an integer ≥ k/(2d+1), so
  |B'| ≥ ⌈k/(2d+1)⌉. Correct.
- Cosmetic: "equivalently" in the statement should read "consequently" (the converse is not claimed). No effect.
- Brute-force check of the degree bound and of the switch property on random SAWs: see §Numerics below.

## S5–S7 (C3): multi-valued map principle, Definition S6, counting lemma — **VALID** (one cosmetic fix)

- S5 is DKNPS Lemma 6 verbatim; the proof (double counting over a finite probability space) is correct as long as
  𝒮(ω) ≠ ∅ on ℰ (otherwise the bound is vacuous).
- Definition S6 and the use of (L1)/(L2) in S7: checked.
  1. Fix ω' and a preimage (ω⁰, π⁰, S⁰). By (L2), the map (Ψ, σ̃) ↦ Ψ(σ̃) from 𝔐(ω⁰,π⁰,S⁰) × Π_max(ω⁰) onto Π_max(ω') gives
     |Π_max(ω')| ≤ K^{|S⁰|}|Π_max(ω⁰)| ≤ K^{δn}2^{δn} (ω⁰ ∈ ℰ). Correct (K ≥ 1 implicitly).
  2. By (L1), π ∈ Π_max(ω') for every (π, S) ∈ 𝒯(ω').
  3. For fixed π and one preimage (ω¹, π, S¹): bif(π, ω') ⊂ S¹ ∪ bif(π, ω¹), |S¹| ≤ δn, and |bif(π, ω¹)| ≤ (2d+1)δn by S4
     because π ∈ Π_max(ω¹) and |Π_max(ω¹)| ≤ 2^{δn}. Every admissible S is ⊂ bif(π, ω') by (L1). So ≤ 2^{(2d+2)δn} sets S.
  4. Product: K^{δn}·2^{δn}·2^{(2d+2)δn} = 2^{(2d+3+log₂K)δn}. Correct.
- Observation (not an error): because 𝔐 may depend on (ω, π, S), condition (L2) is equivalent to the cardinality bound
  |Π_max(ω')| ≤ K^{|S|}|Π_max(ω)| (given such a bound, split Π_max(ω') into ≤ K^{|S|} blocks of size ≤ |Π_max(ω)| and let each
  Ψ map Π_max(ω) onto one block). This is all S7 uses. It does not weaken anything, but it shows that the "maps"
  formalism adds no structure; (ML-B) is really "π stays maximal + |Π_max(ω')| ≤ K^{|S|}|Π_max(ω)|".
- Cosmetic fix F1. Replace "only the weights in Λ_n := {z : ‖z‖_1 ≤ n+2} matter" by "only the weights in
  Λ_n := {z : ‖z‖_1 ≤ n} matter for Π_max and for bifurcations; we work on Θ^{Λ} for a finite Λ ⊇ Λ_n that also contains
  every site modified by the maps T used below (e.g. Λ = {‖z‖_1 ≤ n + dR + 2} in S15)". (With the box surgery of S15 the
  modified sites can lie outside {‖z‖_1 ≤ n+2}; the principle is unaffected.)

## S8 (C4): (Sat) ⇒ near-saturated case — **VALID**

- (i) Σ_{z∈π}(1 − ω_z) = n + 1 − M_n < δn + 1 on ℰ, each z ∈ S_π contributes ≥ c_Θ, so |S_π| < s_n. Correct.
- (ii) The global comparison: W'_σ = W_σ + Σ_{z∈S∩σ}(1−ω_z) ≤ M_n + Σ_{z∈S}(1−ω_z) = Σ_{z∈π}1 = n+1 = W'_π, with equality iff
  W_σ = M_n and S ⊂ σ (every term 1 − ω_z, z ∈ S, is > 0). So Π_max(ω') = {σ ∈ Π_max(ω) : S ⊂ σ} ≠ ∅, M_n(ω') = n+1,
  |Π_max(ω')| ≤ 2^{δn}: ω' ∈ ℰ' ⊂ 𝒜_n ∩ {|Π_max| ≤ 2^{δ₁n}} since δ ≤ δ₁. Correct; no geometry used, so the directed →
  SAW transfer is genuinely trivial here.
- (iii) All preimages of (ω', (π,S)) agree with ω' off S and ω' ≡ 1 on S, so
  P(preimages) ≤ P(ω' off S) = P(ω')p_1^{−|S|} ≤ P(ω')p_1^{−s_n}. Correct.
- (iv) π ∈ Π_max(ω') (≤ 2^{δn} choices), then S ⊂ π with |S| ≤ s_n: ≤ e^{(n+1)H(s_n/(n+1))} once s_n/(n+1) ≤ ½.
  s_n/(n+1) ≤ 2δ/c_Θ for n ≥ (1−2δ)/δ. Correct.
- Final choice of δ: exponent n[δ ln2 + (1+1/n)H(2δ/c_Θ) + ((δ + 1/n)/c_Θ) ln(1/p_1) − δ₁] ≤ −δ₁n/2 for large n if
  δ ln 2 + H(2δ/c_Θ) + (δ/c_Θ) ln(1/p_1) ≤ δ₁/4 (needs also 2δ/c_Θ ≤ ½, automatic for small δ). δ₂ = min(δ, δ₁/2) and the
  monotonicity of the event in δ finish the proof. Correct.
- This is the second half of DKNPS Lemma 10 (`prop:intermediate`); the cone part is not needed point-to-anywhere. Agreed.

## S9–S11 (C5): comparison identity, neutralising surgery, end reservoir — **VALID WITH FIXES** (lemmas correct; two overstatements in the surrounding text must be corrected)

Line-by-line check of the lemmas.
- S9 is an identity (W'_τ = W_τ + Δ(τ)). Correct.
- S10(a). With U = B and B = C ⊔ {y} ⊔ {y*} ⊔ (B∖(π∪{y*})):
  Δ(σ) = Σ_{σ∩C}(1−ω_z) − ω_y1{y∈σ} − ω_{y*}1{y*∈σ} − Σ_{σ∩B∖(π∪{y*})}ω_z, Δ(π) = g − ω_y, and
  Δ(σ) − Δ(π) = ω_y1{y∉σ} − ℒ(σ). All signs correct.
- S10(b) follows; the "in particular" clause is correctly restricted to σ ∩ B = ∅ (then ℒ(σ) = g).
- S10(c): y* ∉ π and ω'_y = ω'_{y*} = 0, so π^y ∈ SAW_n has the same ω'-weight. Correct (needs π ∈ Π_max(ω'), assumed).
- S10(d): for y ∈ σ, D(σ) + ℒ(σ) = 0 with both terms ≥ 0. Correct.
- S10(e): σ̃ := σ with y* replaced by y is in SAW_n: y ∉ σ, y is adjacent to both σ-neighbours π_{k±1} of y*, and y* is an
  interior site of σ (it lies between π_{k−1} and π_{k+1}), so σ̃_0 = 0 and σ̃ has n steps. D(σ) = ω_y − ℒ(σ) ≤ ω_y − ω_{y*},
  so D(σ̃) ≤ 0, i.e. σ̃ ∈ Π_max(ω); y is a free turn of σ̃ (y* ∉ σ̃) and σ = σ̃^y. Correct.
- S10(f): definition-chasing. Correct.
- S11: σ̃ has (n − 2s) + 2s = n steps; its sites are (σ∖P°) ∪ {y} ∪ E, pairwise distinct because y ∉ σ (σ unexplained) and E
  avoids (σ∖P°) ∪ {y} and is self-avoiding; 0 = π_0 ∈ π so 0 ∉ P°, hence σ̃_0 = 0; the endpoint of σ is not in P°, so the
  continuation is attached to the endpoint of the modified walk. W_σ̃ ≥ W_σ − ω(P°) + ω_y (weights ≥ 0), and by (f),
  D(σ) = ω_y − ℒ(σ) ≤ ω_y − ω(P°) because P° ⊂ σ ∩ B∖(π∪{y*}). So W_σ̃ ≥ W_π. Correct. s ≥ 1 is automatic (|P| is even and
  |P| = 2 is excluded for unexplained σ). The count of maps: Ψ_{P,s} is determined by P (a self-avoiding path in B between
  π_{k−1}, π_{k+1}) and its orientation; s is determined by |P|. So ≤ 2·#{paths in B}, independent of n. The stated
  K_B = |B|·#{paths in B} is a (generous) valid bound. Ψ must be extended arbitrarily to inputs where the operation does not
  produce a SAW of n steps; this is harmless.
- So "σ̃ in (e) and in S11 is a SAW with n steps": confirmed in both cases.

Brute-force/random confirmation (`code_hostile/random_S10_S11_MLB.py`, own enumerator): over 14,464 surgery cases
(laws Bern(0.3), Bern(0.5), Bern(0.8), uniform{0,½,1}; n = 10, R = 2, and n = 11, R = 3), identity (a) and criterion (b)
hold in every case, and (c), (d), (e), (f) hold for every ω'-maximal walk whenever π ∈ Π_max(ω'). S11's construction
returns an ω-maximal SAW of n steps whenever its hypotheses hold (checked on E2; see `s11_on_E2.py`).

Required fixes (overstatements, not errors in the lemmas):
- F2 (constructor_A §3.2, sentence after the proof of S10). Replace "So Φ^N achieves what DKNPS need from a local surgery,
  except for the unexplained paths in (f)." by: "So, *granted* π ∈ Π_max(ω') — a global condition (S10(b)) which can fail
  even at an R-clean free turn with g_y ≥ ω_y > ω_{y*} (audit example H1, see S15 below) — Φ^N gives (c)–(e); the walks in
  (f) remain unexplained."
- F3 (constructor_A §3.3, "Consequence", and §4 O3). The sentence "…and it explains the competitors of Example E2" is false.
  In E2 there are **16** ω'-maximal walks that are not ω-maximal, avoid y, and do not contain (π_{k−1}, y*, π_{k+1})
  consecutively; only one of them (the detour σ, the unique ω'-maximal walk avoiding y and y*) is of the form required by
  S11. The other 15 pass through y* (entering it from π_{k−1} = (2,0)) and then traverse part of the corridor backwards,
  e.g. (0,0),(1,0),(2,0),(2,1),(2,2),(2,3),(3,3),(3,2),(3,1),(4,1),(5,1); for them P° contains y* and π-sites, so S11 does
  not apply (they belong to the uncovered item (i)). Replacement text: "…and it explains the detour competitor σ of
  Example E2. It does not explain the 15 other non-switch ω'-maximal walks of E2, which pass through y* and run backwards
  along the corridor (brute force, audit `code_hostile/check_E1_E2_H1.py`, `s11_on_E2.py`)." In O3 append to the script-output
  sentence: "16 ω'-maximal walks are neither ω-maximal nor switches at y; 15 of them visit y*."
- Numerical observation (evidence only): in the random runs, ω'-maximal walks of type (f) that are *not* ω-maximal are the
  norm (e.g. 90,505 such walks over 3,747 cases for Bern(½), n = 10), and S11's hypotheses were met by **none** of them.
  At these sizes the end reservoir explains a negligible fraction of the new ties.

## S12 (C6, combs) — **VALID**

- Run i lies in column i−1 and is monotone, so κ(a) is self-avoiding with Σ(a_i + 1) = n + 1 sites. Since every a_i ≥ 1,
  each horizontal step is preceded and followed by a vertical step, so the turns are exactly the two ends of each horizontal
  step. At t (end of run i, direction v) y* = t − v + e_1 = second site of run i+1 (exists as a_{i+1} ≥ 1); at t' = t + e_1,
  y* = t − v, the second-to-last site of run i (= start of run i, a previous turn or the origin, if a_i = 1). Both on κ(a).
- Count Σ_m C(n−m, m−1) = Σ_j C(n−1−j, j) = F_n; F_n ≥ φ^{n−2} by induction (F_1 = F_2 = 1, φ² = φ + 1). Correct.
- Exhaustive check (`code_hostile/check_S4_S12.py`, n ≤ 12): every comb is a SAW of n steps with all turns closed and the
  number of combs is exactly F_n (1, 1, 2, …, 144). For information: the number of all SAWs with all turns closed (all
  orientations) is 4, 4, 12, 20, 52, 76, 188, 284, 628, 1028, 2156, 3548 for n = 1..12, so combs are far from the only ones.
- "Consequence" (union bound needs I(μ) > log φ): a heuristic remark about a class of arguments, correctly worded; numerics:
  for Bern(½), μ = 17/32 is right (Δ = ¼), and log 2 − H(μ) < log φ holds exactly for μ < μ* = 0.94537 (root computed with
  high-precision arithmetic, `code_hostile/numerics_S12_S14.py`; value at 0.93: 0.4395 < log φ = 0.4812), so "for every μ ≤ 0.93" is correct.

## E1 — **VALID** (independently re-verified)

Own enumerator (`code_hostile/check_E1_E2_H1.py`, not `code_A`): #SAW_8 = 5916; ω: M_8 = 7, |Π_max(ω)| = 19, π ∈ Π_max(ω).
After Φ^D (only change: ω_{y*} → 1): M_8(ω') = 8, |Π_max(ω')| = 2, π ∉ Π_max(ω'), the displayed σ is a SAW with W'_σ = 8.
Hand check agrees (σ collects the 7 old ones and y*, pays with π_7, π_8 of weight 0). The mechanism is generic as stated:
it needs only a free turn with ω_{y*} < 1, a two-step detour from y* back to π_{k+2} through B∖π, and two removable sites of
total ω'-weight < 1 − ω_{y*} at the end of π (point-to-anywhere).

## E2 — **VALID WITH FIXES** (numbers re-verified; one overstatement, fix F3 above)

Own enumerator: #SAW_10 = 44100; ω: M_10 = 6, |Π_max(ω)| = 230, π ∈ Π_max(ω), every ω-maximal walk visits y (trivially:
y is one of the six ones). After Φ^N: M_10(ω') = 6, |Π_max(ω')| = 364; π, π^y, σ ∈ Π_max(ω'); exactly one ω'-maximal walk
avoids y and y*; for it, P has 6 = 2 + 2·2 steps, P° ⊂ B∖(π∪{y*}) and σ̃ (S11) = π. All claims of E2 confirmed. Fix F3:
E2 has 15 further non-switch ties that S11 does not explain.

## S13 (C6, tree no-go) — **VALID**

- γ := sup{x : I(x) ≤ log b}: I is finite, convex and lower semicontinuous on [0,1] = [min Θ, max Θ], hence continuous
  there; I(Eω) = 0 < log b (b = 2d−1 ≥ 3) < log(1/q) = I(1) when bq < 1; I is strictly increasing on [Eω, 1]. So
  γ ∈ (Eω, 1) and I(γ) = log b. Correct.
- BRW law of large numbers. Each of the 2d subtrees of the root is a branching random walk with deterministic offspring
  b ≥ 3 (no extinction) whose children receive i.i.d. displacements of law ν (bounded, so E Σ e^{θX} < ∞ for all θ).
  Hammersley (1974), Kingman (1975), Biggins (1977, J. Appl. Probab. 14, "Chernoff's theorem in the branching random walk")
  give max_{|v|=n} S_v / n → γ' := inf_{θ>0} (log b + Λ(θ))/θ a.s. The root weight is a common shift and the maximum of 2d
  independent copies has the same limit, so M^𝕋_n/n → γ' a.s. The note identifies γ' with γ without comment; this is the
  standard duality and is correct here: if I(x) ≤ log b then x ≤ (log b + Λ(θ))/θ for all θ > 0, so γ ≤ γ'; if x ∈ (γ, 1]
  then I(x) > log b and, since I(x) = sup_{θ≥0}(θx − Λ(θ)) for x ≥ Eω, some θ > 0 has x > (log b + Λ(θ))/θ ≥ γ'. Hypotheses
  of the cited theorem: satisfied.
- Chernoff + union bound: #paths = 2d b^{n−1}; for n ≥ γ/ε, (γ−ε)n/(n+1) ≥ γ − 2ε ≥ Eω, so
  P(S_{n+1} ≥ (γ−ε)n) ≤ e^{−(n+1)I(γ−2ε)}; η(ε) = log b − I(γ − 2ε) ↓ 0 by continuity. On {M^𝕋_n ≥ (γ−ε)n} every maximal path
  is counted by N, so P(|Π^𝕋_max| > 2^{δn}) ≤ P(M^𝕋_n < (γ−ε)n) + EN·2^{−δn} → 0 once η(ε) < (δ ln 2)/2. Correct.
- Optional precision (no fix needed): the "Meaning" paragraph is a meta-statement about a class of arguments and is worded
  as such.

## S14 (C7a): d = 2, ε ≤ 1/100 — **VALID** (with a recommended strengthening that also simplifies the proof)

Line-by-line.
- W_π ≥ n + 1 − #closed(π) and {M_n ≤ n+1−m} ⊂ G_m: correct (real-valued M_n is fine).
- Step 1 (loop erasure, first n steps): correct; dimension-free.
- Step 2: every site of a minimising path to x has T ≤ T(x), so A_j is nearest-neighbour connected; contains 0 iff j ≥ T(0);
  on G_m, A_j ⊂ {‖x‖_1 ≤ n−1} for j ≤ m−1. Correct.
- Step 3. Outer-boundary lemma: Timár (Proc. AMS 141 (2013) 475–480), Lemma 2, last paragraph: "any finite connected subset
  of ℤ^d has a *-connected exterior ℤ^d-boundary", where the exterior boundary of C is {y : y adjacent to C, and there is a
  path from y to ∞ disjoint from C}. This is exactly Γ_j with C = A_j (finite, nearest-neighbour connected). Deuschel–
  Pisztora (PTRF 104 (1996)) prove it for finite *-connected C, which also covers A_j. Hypotheses satisfied.
  Separation (first site after the last visit to the finite set A_j ∋ 0): correct. z ∈ Γ_j ⇒ z ∉ A_j and z ~ u ∈ A_j ⇒
  j+1 ≤ T(z) ≤ T(u) + 1{z closed} ≤ j + 1{z closed} ⇒ z closed, T(z) = j+1 ⇒ disjointness. Number of sets: m − T(0) ≥ m − 1;
  all inside {‖x‖_1 ≤ n}. Correct.
- Step 4. A *-connected set not containing 0 that meets every nearest-neighbour path from 0 to ∞ meets both half-axes at
  (t,0), (−t',0) with t, t' ≥ 1, so ℓ ≥ t + t' + 1 (ℓ^∞-distance) and 1 ≤ t ≤ ℓ − 2 ≤ ℓ; it also meets the
  four half-axes in four distinct points, so ℓ ≥ 4. Lattice animals: every connected set of size ℓ containing v in a graph of
  maximal degree Δ lifts injectively to a subtree of size ℓ of the rooted tree with ≤ Δ children per vertex, and there are
  ≤ C(Δℓ, ℓ)/((Δ−1)ℓ+1) ≤ (eΔ)^ℓ of those; Δ = 8 gives (8e)^ℓ. Numerics (high precision): x = 8e/100 = 0.217463,
  Σ_{ℓ≥4} ℓx^ℓ = x⁴(4−3x)/(1−x)² = 0.012225 < 1/40. Correct.
- BK: H := {∃ closed *-connected set in {‖x‖_1 ≤ n} separating 0 from ∞} is increasing in the closed-indicators, depends on
  finitely many i.i.d. Bernoulli(ε) variables, and a closed separating set is a witness; m − 1 disjoint witnesses give
  H^{□(m−1)}, and van den Berg–Kesten (J. Appl. Probab. 22 (1985)) gives P ≤ P(H)^{m−1} ≤ 40^{−(m−1)}. Correct.
- (b): "⇒" trivial; "⇐": m = ⌊δ₂n⌋ + 1 gives n + 1 − m = n − ⌊δ₂n⌋ ≥ (1−δ₂)n, so
  P(|Π_max| ≤ 2^{δ₂n}) ≤ e^{−δ₂n} + 40^{−⌊δ₂n⌋} ≤ e^{−δ₂n/2} for large n. Correct.

**Recommended strengthening (audit; full proof, checked).** The outer-boundary lemma, the lattice-animal count, the
threshold 1/100 and the restriction d = 2 are all unnecessary:

> **S14'.** For every d ≥ 2, every finite Θ with q := ν({max Θ}), and all n, m ≥ 1,
> P(M_n ≤ n + 1 − m) ≤ (1 − θ_d(q))^{m−1}, where θ_d is the site-percolation probability of ℤ^d.
> Consequently, Q1 ⟺ (Sat) for every law with θ_d(q) > 0, in particular for every q > p_c^{site}(ℤ^d), in every d ≥ 2.

*Proof.* Steps 1–2 of S14 are dimension-free. Replace Γ_j by the full outer vertex boundary ∂A_j := {z ∉ A_j : z ~ A_j}.
The argument of Step 3 shows that every z ∈ ∂A_j is closed with T(z) = j+1, so the sets ∂A_j, T(0) ≤ j ≤ m−1, are pairwise
disjoint, lie in Λ_n := {‖x‖_1 ≤ n}, and each meets every nearest-neighbour path from 0 to S_n := {‖x‖_1 = n} (such a path
starts in A_j ∋ 0 and ends outside A_j ⊂ {‖x‖_1 ≤ n−1}; its first site outside A_j is in ∂A_j). Let
H_n := {no open path from 0 to S_n} — an increasing event in the closed-indicators of the finitely many sites of Λ_n; a set
of closed sites meeting every path from 0 to S_n is a witness for H_n. Hence G_m ⊂ H_n^{□(m−1)}, and BK gives
P(G_m) ≤ P(H_n)^{m−1}. Finally H_n ⊂ {0 ↮ ∞ in open sites}, so P(H_n) ≤ 1 − θ_d(q). Part (b) follows verbatim with
40^{−⌊δ₂n⌋} replaced by (1 − θ_d(q))^{⌊δ₂n⌋}. ∎

(Monte Carlo consistency check of P(G_m) ≤ P(H_n)^{m−1} for d = 2, n = 10, q ∈ {0.6, 0.7, 0.8}, exact M_n:
`code_hostile/numerics_S12_S14.py`; e.g. q = 0.7: P(M_n ≤ n−1) ≈ 0.0043 ≤ P(H_n) ≈ 0.318. Evidence only.)

Consequences for the note: Remark 1 of §5.1 ("should hold … via exponential decay / Grimmett–Marstrand; neither checked")
can be replaced by S14'; ledger C7a can be upgraded to "any d ≥ 2, θ_d(ν({max Θ})) > 0"; and (ML-Sat) can be stated for
every q > p_c^{site}(ℤ^d), any d. S14 as written remains correct.

## S15 (C7b): (Sat) + (ML-A) + (ML-B) ⇒ Q1 — implication **VALID (with minor fixes)**, but hypothesis **(ML-B) is FALSE** (counterexample H1; still false on the event where S15 uses it, family H1''), so C7b is vacuous as stated

### The implication
Checked step by step; correct as an implication.
1. For π as in (ML-A): clean free turns are bifurcations or have ω_y > ω_{y*} (maximality); ≤ (2d+1)δn bifurcations by S4;
   so ≥ cn/2 with ω_y > ω_{y*} if δ ≤ c/(2(2d+1)). Greedy separation at ℓ^∞-distance > 2R+2 keeps
   c'n, c' = c/(2(4R+5)^d).
2. |𝒮(ω)| ≥ C(c'n, δn) ≥ (c'/δ)^{δn} (δ < c').
3. Preimages of (ω', (π,S)) agree with ω' off ∪_{y∈S}B_R(y), on which ω' takes the values 0 and 1, so
   ε = p_min^{|B_R|δn} works.
4. (ML-B) + S7 (|Π_max| ≤ 2^{δn} on ℰ, |S| = δn) give |𝒯(ω')| ≤ 2^{(2d+3+log₂K)δn}.
5. S5 with ℰ' = Θ^Λ: P(ℰ) ≤ [2^{2d+3}K p_min^{−|B_R|} δ/c']^{δn} ≤ e^{−δn} for δ small.
The unconditional part of (L1) is correct *given* π ∈ Π_max(ω'): for a free turn z ∉ S, if z ∈ C_y then ω'_z = 1 and
ω'_{z*} = 0 when z* ∈ B_y (z* ∉ π; z* cannot lie in another box by the separation), and when z* ∉ ∪B equality forces
ω_{z*} = 1 hence ω_z = 1 by maximality; if z ∉ ∪B and z* ∈ B_y then ω'_{z*} = 0 forces ω_z = 0 ≥ ω_{z*}; otherwise
nothing changes. (Also confirmed numerically: 0 failures in all random single-box runs.)

Minor fixes to the implication (fully specified):
- F4. State the quantifiers of (ML-A) explicitly: "There is R ≥ 2 such that for every δ₂ > 0 there are c > 0 and n₀ with
  P({M_n ≤ (1−δ₂)n} ∖ 𝒢_n) ≤ e^{−cn} for n ≥ n₀, where 𝒢_n := {some π ∈ Π_max has ≥ cn R-clean free turns y with
  g_y ≥ ω_y}." (The current wording "with probability ≥ 1 − e^{−cn}, on {…}" leaves R and n implicit.)
- F5. End of the proof of S15: add "Hence, for δ ≤ min(δ₂, c/(2(2d+1)), c'/2) small enough,
  P(|Π_max| ≤ 2^{δn}) ≤ P(M_n > (1−δ₂)n, |Π_max| ≤ 2^{δ₂n}) + P(ℰ) + P({M_n ≤ (1−δ₂)n} ∖ 𝒢_n)
  ≤ e^{−δ₂n} + e^{−δn} + e^{−cn} ≤ e^{−δn/2} for large n, which is Q1 with δ/2." and fix a measurable choice of π in 𝒮(ω).

### Hypothesis (ML-B) is false — counterexample H1 (audit; proof + brute force)
Fix R ≥ 2, a ≥ 1 (a ≥ R+1 if one wants π_0 ∉ B), n ≥ a + 2R + 1, d = 2, Θ = {0,1}.
- π: a steps +e₁ from 0 to (a,0), then R steps −e₂ to y := (a, −R) = π_k (k = a+R), then −e₁ until n steps.
- σ: the same a steps to (a,0), then +e₂ until n steps.
- ω := 1 on (π ∪ σ) ∖ {u}, u := (a−1, 0); ω := 0 elsewhere.

Claims. (i) M_n(ω) = n and π, σ ∈ Π_max(ω): W_π = W_σ = n, and no SAW is all-ones, since the ones-cluster of 0 is
{(0,0),…,(a−2,0)} (its other neighbours (x, ±1), x ≤ a−1, are zeros because R ≥ 2). (ii) y is a free turn,
y* = (a−1, 1−R) ∉ π, ω_y = 1 > 0 = ω_{y*}. (iii) y is R-clean: B_R(y) = [a−R, a+R] × [−2R, 0] and π ∩ B_R(y) =
{π_{a−R∨0}, …, π_{a+2R}} is one strand; R < k = a+R < n − R. (iv) g_y = Σ_{z∈C}(1−ω_z) = 1 − ω_u = 1 ≥ ω_y (u ∈ B_R(y)).
(v) σ ∩ B_R(y) ⊂ {(x,0) : a−R ≤ x ≤ a} ⊂ π (σ's column {(a,j) : j ≥ 1} lies in rows ≥ 1, outside the box). Hence
ℒ(σ) = Σ_{C∖σ}(1−ω_z) = 0 (all corridor sites off σ have weight 1), D(σ) = 0, and S10(a) gives
W'_σ − W'_π = −0 − 0 + ω_y = 1 > 0. So π ∉ Π_max(ω') after Φ^N at S = {y}: (L1) fails, for every R ≥ 2 and every K. ∎
Brute force (own enumerator, `code_hostile/check_E1_E2_H1.py`, a = 3): R = 2, n = 8: M_8(ω) = 8, |Π_max(ω)| = 4,
π, σ ∈ Π_max(ω); after Φ^N, M_8(ω') = 9 = W'_σ > W'_π = 8. Same for R = 3 (n = 10) and R = 4 (n = 12; 324,932 SAWs).

The mechanism is not exotic. In random fields (`code_hostile/random_S10_S11_MLB.py`) the hypotheses of (ML-B) with
S = {y} held in 3,421 cases and π ∉ Π_max(ω') in 178 of them (Bern(½), R = 2: 64/713; Bern(0.3): 12/1413; Bern(0.8): 13/18;
uniform{0,½,1}: 46/901; Bern(½), n = 11, R = 3: 43/376). Mechanism: another ω-maximal walk shares the part of the
corridor that carries the deficit g_y and then leaves the box without visiting y; after Φ^N it receives the full corridor
bonus g_y and does not pay ω_y. Since (ML-B) quantifies over *every* admissible S, one such turn suffices to violate it.
H1 itself lies outside the event on which S15 uses (ML-B) (there M_n = n, and the junction (a,0) is also an eligible turn,
so a greedy selection could skip y); the family H1'' below removes both objections.

### Addendum: the failure persists on the event where S15 uses (ML-B) — family H1'' (audit; proof + exact computation)
Fix R ≥ 2, ℓ ≥ 2R + 3, a ≥ R + 1, d = 2, Θ = {0,1}, J := (a, 0).
- π: +e₁ from 0 to J, then R steps −e₂ to y := (a, −R) = π_{a+R}, then alternately ℓ steps +e₁ and ℓ steps −e₂ until n
  steps. Its turns are J, y and t_j := π_{a+R+jℓ} (j ≥ 1, a+R+jℓ ≤ n−1).
- σ: +e₁ from 0 to J, then +e₂ until n steps.
- ω := 0 at J, at π_{a+R+jℓ−1} (the site before t_j), at (a, R+jℓ−1) (the site of σ at the same distance from J), and
  off π ∪ σ; ω := 1 at all other sites of π ∪ σ.

Claims.
(i) M_n(ω) = W_π = W_σ = n − #{j}, so M_n/n → 1 − 1/ℓ, and |Π_max(ω)| is bounded uniformly in n.
*Proof.* T := π ∪ σ is a tree whose tree distance equals the ℓ¹ distance: prefix + π-branch is monotone (x ↑, y ↓),
prefix + σ-branch is monotone (x ↑, y ↑), and for s on π's branch ({x ≥ a, y ≤ −1}) and t on σ's branch ({x = a, y ≥ 1}),
‖s − t‖₁ = ‖s − J‖₁ + ‖J − t‖₁. Given an n-step SAW γ from 0, join its consecutive visits to T by tree geodesics: this is
a walk in T from 0 of length ≤ n that visits every site of γ ∩ T, and ω = 0 off T. A walk in T reaching depths e_A ≥ 1
(π's branch) and e_B ≥ 1 (σ's branch) below J has length ≥ a + e_A + e_B + min(e_A, e_B). If e_B ≤ e_A, replace its
σ-part by 2e_B further steps along π's branch: zeros on that branch are ℓ ≥ 3 apart, so 2e_B consecutive sites contain
≥ e_B ones and the weight does not drop; symmetrically if e_A < e_B (the zero pattern is the same on both branches). So
W_γ ≤ max(W_π, W_σ) = W_π. For boundedness of Π_max: by parity, a detour between consecutive visits to T costs ≥ 2 extra
steps, and 2 extra steps at the tip gain ≥ 1; corner cuts at y or t_j trade a 1 for a 0. Hence a maximal walk follows π or
σ except within distance 2 of J (where J is a bifurcation, see (ii)) and in its last ≤ 2 steps. ∎
(ii) J is a bifurcation (ω_J = ω_{J*} = 0, J* = (a−1, −1)), so S15 does not use it. y and every t_j with
R < a+R+jℓ < n−R are R-clean free turns with ω = 1 > 0 = ω_*; each corridor contains exactly one zero (J for y,
π_{a+R+jℓ−1} for t_j), so g = 1 = ω. They are pairwise at ℓ^∞-distance ≥ ℓ > 2R+2. Thus π has ≈ n/ℓ eligible turns
((ML-A)'s requirement holds with any c < 1/ℓ), and the set of *all* of them is an admissible S containing y; it is what
any greedy selection in index order returns.
(iii) For every admissible S ∋ y: W'_π = W_π + Σ_{z∈S}(g_z − ω_z) = W_π, while σ meets ∪_{z∈S} B_R(z) only in the prefix
sites of B_R(y) (corridor sites, J among them; σ's column lies above B_R(y), whose top row is 0; the boxes of the t_j lie
in {x > a + R}). So W'_σ = W_σ + 1 > W'_π and π ∉ Π_max(Φ^N_S(ω)). ∎

Hence for δ₂ < 1/ℓ − o(1), δ > 0 and n large, ω lies in {M_n ≤ (1−δ₂)n, |Π_max| ≤ 2^{δn}} ∩ {(ML-A) holds}, and (ML-B)
fails for every admissible S containing y. Exact computation (`code_hostile/check_H1prime.py`, pruned search returning all
SAWs of weight ≥ W_π, hence M_n and Π_max exactly; output `out_H1prime.txt`): (a,R,ℓ) = (3,2,7), n ∈ {12,16,20,24,28,34,40}
and (4,3,9), n ∈ {20,26,34,44}: always M_n = W_π = W_σ, |Π_max(ω)| = 4 (π, σ and their switches at J), and after Φ^N at
S = all eligible turns, M_n(ω') = W'_σ = W'_π + 1 (e.g. n = 40: M_n = 36, S = {π_5, π_12, π_19, π_26, π_33}, M_n(ω') = 37).
Limit of the example: H1'' has one bad turn; with S = (eligible turns) ∖ {y}, π stays maximal in all computed cases. So
H1'' does not exclude a selection rule that avoids bad turns, but such a rule looks at walks other than π and would have to
be part of a repaired (ML-A).

Consequences (required changes; not minor):
- S15 remains a true implication but is vacuous; ledger C7b must say "(ML-B) is refuted as stated (audit H1), also on the
  event where S15 uses it (audit H1'')" and (ML-B) must not be listed as a missing lemma. The note's statement that (ML-B) "is proved in S10 and S11 for the competitors
  that pass through y …" is misleading: the competitors in H1 do not pass through y and break (L1), not only (L2).
- NOTE §5, third bullet: "The neutralising surgery (…) keeps the good properties but creates …" is false. Replacement:
  "The neutralising surgery keeps π maximal only under the global condition S10(b), which can fail at R-clean free turns
  with g_y ≥ ω_y > ω_{y*} (audit H1: a second maximal walk shares the deficit-carrying part of the corridor and leaves the
  box avoiding y); when π stays maximal it can still create non-switch ties (E2)."
- A repaired conditional statement would have to build "π ∈ Π_max(Φ^N_S(ω)) for all S ⊂ (chosen turns)" into the abundance
  hypothesis (or change the surgery); whether any such version is plausible is open. Requiring the deficit on *both*
  sides of y (as in DKNPS's R-good turns) does not obviously suffice: a competitor may leave the box after the first side
  and re-enter the second side from outside.

## §5.2 ((Sat) when (2d−1)q < 1 or q < p_c) — **VALID WITH FIXES** (citation precision only)

- (i) P(𝒜_n) ≤ |SAW_n| q^{n+1} ≤ 2d(2d−1)^{n−1}q^{n+1}: correct, exponentially small iff (2d−1)q < 1.
- (ii) 𝒜_n ⊂ {|C(0)| ≥ n+1} (the n+1 sites of an open SAW are in the open cluster of 0): correct.
- Citation. The needed fact is P_q(|C(0)| ≥ N) ≤ e^{−c(q)N} for q < p_c^{site}(ℤ^d). Aizenman–Newman (J. Stat. Phys. 36
  (1984)) give the exponential tail of |C| from χ(q) < ∞, and Menshikov (1986) / Aizenman–Barsky (1987) give χ < ∞ below
  p_c. These are usually stated for bond percolation; the site case is standard but should be cited explicitly.
  F6 (replacement text): "…by (ii) and the exponential tail of subcritical cluster sizes for site percolation: χ(q) < ∞
  for q < p_c^{site} (Menshikov 1986; Aizenman–Barsky 1987; Duminil-Copin–Tassion, Comm. Math. Phys. 343 (2016) and
  Enseign. Math. 62 (2016), whose proof covers site percolation), and χ < ∞ ⇒ P(|C| ≥ N) ≤ e^{−cN} (Aizenman–Newman 1984;
  the BK-based proof, e.g. Grimmett, *Percolation*, 2nd ed., Thm 6.75, applies verbatim to site percolation)."
- The closing remark ("gives nothing new for Q1") is correct: S14/S14' needs θ(q) > 0, i.e. the opposite regime.


## Literature / novelty check (searches run 2026-12-08)

Searches (all recorded; raw arXiv output in `/tmp/arxiv_searches.txt`, not kept in the repository):
1. Works citing DKNPS (DOI 10.1214/19-AOP1419). OpenAlex (W2783902639): 6 citing works; a second citation index: 9. Together:
   Nakajima, J. Stat. Phys. 174 (2019) 259–275 (arXiv:1709.03647); Nakajima, divergence of shape fluctuations in FPP
   (arXiv:1706.03493); Fukushima–Junk, PTRF 183 (2022) 1119 (number of open oriented paths, zero-temperature polymer);
   Berger–Torri, directed polymers in heavy-tail environment (arXiv:1802.03355); continuum directed FPP, maximal jump
   (arXiv:1912.11728); number of shortest paths in graphs (arXiv:2311.10014); a survey and a publication list of Kesten's
   work; one polymer adsorption paper. None treats non-directed (self-avoiding) maximal paths.
2. zbMATH Open (DKNPS = Zbl 1459.60195; the cited-by query is not exposed by the API). Title search "greedy lattice paths":
   Martin (2002); Gouéré–Marchand (2008); He–Shen (2006, Gaoxiao Yingyong Shuxue Xuebao); Chang–Zheng, Acta Math. Sin.
   Engl. Ser. 40 (2024) 2213 (arXiv:2202.07558). All concern the growth or limit of M_n, not the number of maximisers.
   "number of maximal paths": DKNPS only. "optimal paths" ∧ percolation ∧ number: Yu Zhang (arXiv:1905.12819).
3. arXiv API (abstract/all fields): "maximal self-avoiding" 0 hits; "greedy lattice paths" 2 (above + continuous greedy
   paths); "greedy lattice animals" 5 (growth/LLN); "number of maximal paths" 2 (DKNPS + unrelated); "number of geodesics" ∧
   percolation 0; "many geodesics" ∧ percolation 1 (unrelated); "open self-avoiding walks" 0; "number of optimal paths" 4
   (Zhang 2019; Nakajima 2017/19; 2 unrelated); "self-avoiding" ∧ "last-passage" 2 (complete graph; Chang–Zheng);
   "self-avoiding" ∧ "maximal weight" 1 (greedy polyominoes); "number of open paths" 4 (oriented percolation / trees);
   "quenched connective constant" 0; "exponentially many" ∧ "maximal paths" 0.
4. Web/OpenAlex: Lacoin, PTRF 159 (2014) 777–808 and J. Stat. Phys. 154 (2014) 1461–1482 (number Z_N of open SAWs on the
   supercritical bond-percolation cluster: limsup Z_N^{1/N} is a.s. non-random; strictly below the annealed value for
   p ∈ (1/2,1) in d = 2; a non-averaging regime in high d). Jacquet, EJP 28 (2023) (FPP geodesics cross any pattern
   linearly often). Seno–Stella–Vanderzande, Phys. Rev. E 55 (1997) 3859–3864 (numerical scaling of optimal undirected SAWs
   in a dilute random medium; no counting of maximisers). DKNPS §1 (checked in `data/src/P121/`): "It also seems very
   likely that the theorem can be generalized to the non-directed case … which would require a certain amount of work."

Verdicts.
- **Q1 itself: not KNOWN; OPEN as far as we can tell.** No proof found. DKNPS list it as a likely but unproved
  extension, and the target does not claim to prove it.
- Closest known results (none implies Q1 or any partial result here): Nakajima 2019 (exponentially many FPP geodesics
  when F has an atom; minimisation without length constraint; van den Berg–Kesten resampling); Zhang 2019 (number of FPP
  optimal paths at F(0) = p_c); directed analogues (DKNPS; Fukushima–Junk). Lacoin 2014 concerns the a.s. growth rate on
  the infinite cluster. It does not give the large-deviation bound (Sat), whose bad event includes 0 lying in a large
  finite cluster, so **(Sat)/(ML-Sat) are NEW (open) AS FAR AS WE CAN TELL**.
- S1–S8 (turn density, conflict graph, multi-valued map, counting, Lemma 10 transfer): routine SAW transfers of DKNPS
  Prop 3/4, Cor 5, Lemmas 6, 8, 10, anticipated by DKNPS's remark. Not found in print as SAW statements; no
  methodological novelty.
- S9–S11, S12 (combs), E1, E2, S13 (tree no-go), S14/S14' (Q1 ⟺ (Sat) when θ_d(q) > 0): **NEW AS FAR AS WE CAN TELL** as
  statements (no paper treats this problem), but of modest weight. S13 is immediate from the branching-random-walk LLN
  plus a first-moment bound. S14' combines DKNPS Lemma 10 with van den Berg–Kesten applied to disjoint closed separating
  sets, a standard device in Bernoulli first-passage percolation. We claim no novelty for that inequality itself.
- Possibly useful for a repair (not checked in detail): the resampling/pattern arguments of van den Berg–Kesten (1993),
  Nakajima (2019) and Jacquet (2023) control optimality of a geodesic after a local modification. This is exactly the
  global issue exposed by H1/H1''.

## Numerics index (all in `code_hostile/`, independent of `code_A/`)
- `saw_tools.py`: SAW enumeration, turns, boxes. `check_E1_E2_H1.py`: E1, E2, H1 (R = 2, 3, 4).
- `check_H1prime.py` → `out_H1prime.txt`: families H1' (shared zero at u) and H1'' (shared zero at J), exact maxima.
- `random_S10_S11_MLB.py` → `out_rand_*.txt`: random tests of S10(a)–(f), S11, unconditional (L1), (ML-B) failures.
- `s11_on_E2.py`: S11 logic on E2. `check_S4_S12.py` → `out_S4_S12.txt`: S4 and combs, exhaustive n ≤ 12.
- `numerics_S12_S14.py` → `out_numerics_S12_S14.txt`: comb threshold μ* = 0.94537, Peierls sum 0.012225, BK Monte Carlo.

## Overall verdict

| Claim | Verdict |
|---|---|
| S1–S3 (C1) | VALID |
| S4 (C2) | VALID |
| S5–S7 (C3) | VALID (cosmetic F1) |
| S8 (C4) | VALID |
| S9–S11 (C5) | VALID WITH FIXES (F2, F3: two overstatements) |
| S12 (C6) | VALID |
| E1 | VALID |
| E2 | VALID WITH FIXES (F3) |
| S13 (C6) | VALID |
| S14 (C7a) | VALID (strengthening S14' recommended) |
| S15 (C7b) | implication VALID WITH FIXES (F4, F5); hypothesis (ML-B) INVALID (H1, H1'') ⇒ C7b vacuous |
| §5.2 | VALID WITH FIXES (F6, citation) |

**No fatal error in any [proved] lemma** (S1–S14, E1, E2, §5.2): all are correct, and the fixes F1–F6 are minor and
fully specified above. **The conditional assembly fails**: S15 is a correct implication, but (ML-B) is false as stated
(H1). It is still false on the event where S15 uses it (H1'': M_n ≈ (1 − 1/ℓ)n, four maximal walks, linearly many
eligible turns, bad turn included in every index-order selection). C7b must be withdrawn or restated with a
safe-selection hypothesis, the remark that (ML-B) "is proved in S10 and S11 for the competitors that pass through y …"
must be corrected, and NOTE §5 (third bullet) must be replaced as specified. Q1 remains open; the target does not claim
otherwise. Recommended upgrade: S14' (any d ≥ 2, θ_d(q) > 0), which also replaces Remark 1 of §5.1.

**Novelty:** Q1 is NEW (open) AS FAR AS WE CAN TELL. The partial results are NEW AS FAR AS WE CAN TELL as statements,
but are either routine transfers of DKNPS or short arguments built from standard tools.
