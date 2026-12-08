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
  mpmath, `code_hostile/numerics_S12_S14.py`; value at 0.93: 0.4395 < log φ = 0.4812), so "for every μ ≤ 0.93" is correct.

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

