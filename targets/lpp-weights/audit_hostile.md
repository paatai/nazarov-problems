# lpp-weights — Hostile audit (with literature duty)

Role: hostile auditor plus literature check (ROLES.md). Date: 2026-12-06.

Audited versions:
- `constructor_A.md`: 38631 bytes, mtime 2026-12-06 14:31:00 UTC, md5 df546798d9b2cef76f3ae9764d1737a2 (first pass, §0–§10).
- `NOTE.md`: 8023 bytes, mtime 14:30:49 UTC, md5 3679363fcc81ddf363608c9c1d491ce5 (locked statements (T1), (T2), A, B and the ledger).
- `code_A/` (count_paths.py, out_small.txt, out_large.txt): mtimes 14:25 UTC.
- Source: DKNPS arXiv v1, TeX `data/src/P121/exponentially-many-paths-finite5.tex`, md5 f1f9127a6eabb2fe81a92d5343c1cbb1. DKNPS
  numbering below is the one used in NOTE.md (Lemma 6 = multi-valued map principle, Def 7 = local map, Lemma 8 = |𝒯(ω')| ≤ 2^{5δn},
  Lemmas 9, 10, 12, Claim 2).

Independence:
- No other role file exists in the target except `AUDIT.md` (617 bytes); I did not read it.
- Per the task message, this is the only file written in the repository. Scratch code and outputs are in `/tmp/audit/`; downloads
  and query outputs are in `/tmp/lit/` and `/tmp/lit2/` (not in the repository). At most 2 CPU cores were used.

## 0. Verdicts

| Claim | Where | Verdict |
|---|---|---|
| L1, L1' (chain bound for sparse sites; greedy functional) | §1 | **VALID.** Arithmetic re-done (§2.1). |
| Prop B (no exponential upper moment ⇒ (T1), (T2) fail) | §2 | **VALID.** Both cases (I < ∞, I = ∞) and the point-to-anywhere variant re-checked (§2.2). |
| L2: Props 3', 4', Cor 5' | §3 | **VALID**; cosmetic fix F-1. The lower exponential moment is used only in Prop 3' (agrees with §10). |
| L3: general surgery (Claim L3.1, cost, counting) | §4 | **VALID**; cosmetic fix F-3. Locality re-derived in full (§2.4); exhaustive small-case checks (§4.1). |
| A-T1: L4 + Theorem A-T1 | §5 | **VALID**; fix F-2 (a wrong one-line justification of a true statement). |
| A-T2: Lemmas 9', 10', 12' + Theorem A-T2 | §6 | **VALID**; cosmetic fix F-4. The gap of DKNPS Lemma 10 is correctly replaced by the chain bound. |
| A-Thm1: (T1) from (T2) | §7 | **VALID.** |
| **Theorem A** (assembled) | §3–§7 | **VALID WITH FIXES** (F-1 to F-4; none changes a statement, a constant or a rate). |
| **Prop B** | §2 | **VALID.** |

**No fatal error found.** I tried to break the surgery (radius, separation, windows, excursions through several y*, excursions
entering a box from far away), the parameter order in Case T1, the measurability of the slab events in Lemma 12', the replacement
of the gap in Lemma 10', the uniformity in n and x, and the subsequence argument in Prop B. Everything holds. Per ROLES.md a blind
reconstruction is still required before the ledger may treat Theorem A as proved.

**Novelty: NEW AS FAR AS WE CAN TELL**, for both claims (§5). No written extension of DKNPS to countable Θ or to unbounded weights was
found, and no necessity statement of the type of Prop B. Prop B is elementary (one large weight at a corner); it may be folklore,
but we found no written source.

## 1. Where DKNPS uses finiteness of Θ, and the replacements

All uses were located in the TeX and compared with the constructor's replacements.

| Use of finiteness in DKNPS | Where | Replacement in constructor_A | Audit |
|---|---|---|---|
| min Θ = 0 and max Θ = 1 are attained atoms, so maps can set weights to 0 or 1 | Lemma 9 (shields → 0, y* → 1), Lemma 10 (S → 1), Claim 2 (box → 0/1) | Case T1: monotone maps max(ω,b) on π and min(ω,a) off π, with y, y* → b (L3). Case T2: max Θ = 1 is attained; shield sites with ω = 1 are set to an atom a < 1 (Lemma 9') | correct; cost ratios ≥ p_min, p_1, p_a/(p_a+p_1) |
| gap c between max Θ and the second largest atom | Lemma 10 (\|S\| ≤ δn/c + 1) | H_η: by L1(a), every path has ≤ s_1 n sites with ω ∈ (1−η, 1) (Lemma 10') | correct; costs nothing in the rate |
| bounded large deviations | Props 3, 4 | Chernoff bounds under E e^{t\|ω_0\|} < ∞ (Props 3', 4') | correct |
| \|ω_y − ω_{y*}\| ≤ 1 | Def 11 (threshold R − 1), Claim 2 | turns with ω_{y*} < −K are sparse (L1 on the chain of y*'s), giving ω_y − ω_{y*} ≤ D_0; window condition (g3) with sum > D_0 | correct |
| endpoint weights bounded | Lemma 12 slabs (implicit) | W̃ excludes the endpoint weight, so the slab events depend on disjoint level sets (Lemma 12') | correct; needed for unbounded weights |
| finite configuration space | Lemma 6, Def 7, Lemma 8 | countable space Θ^{V_x}; Lemma 6 is a rearrangement of nonnegative countable sums. Lemma 8's proof gives ≤ 4^{δn} paths times ≤ 2^{3δn} sets S; it uses only Def 7 | correct (re-read in the TeX, lines 440–457) |

## 2. Section-by-section findings

### 2.1 L1 and L1' (§1)
- The chain count x^{−N}(1−x)^{−dk} is correct (it overcounts by allowing ‖v_i‖ = 0).
- (a): with x = 1 − ds ∈ [1/2, 1) we have −N ln x ≤ 2dk, and q ≤ (ds)^d e^{−2d−1} gives P ≤ e^{−k} ≤ e^{−sN}.
- (b): s_q = c_d q^{1/d} ≤ 1/(2d) when q ≤ q_d'. For k/N > 1/(2d), (2^{3d}q)^k ≤ e^{−k}. The final step min(A, B+2) ≤ B + 2A^{1/d}
  is right.
- L1': the bound ω^+ ≤ 1 + Σ_k 2^k 1{ω^+ > 2^k} is right, as is the layer-cake bound Σ_k 2^k q_k^{1/d} ≤ 2I.

### 2.2 Prop B (§2)
- L is the only directed path from 0 to x through every corner. A depends only on weights off C, so (2.1) holds by independence.
- On {ω_c > A ∀c}: for π ≠ L, W_L − W_π ≥ Σ_{C∖π} ω_c − Σ_{L∖C} ω^− − Σ_{π∖C} ω^+ > 0. So L is the unique maximal path.
- Case I < ∞: E A ≤ C_1(n+1). No exponential upper moment means that for every c > 0 the bound P(ω_0 > s) ≤ e^{−cs} fails for
  arbitrarily large s. Hence s_k, c_k → 0 and n_k = ⌊s_k/2C_1⌋ − 1 give probability ≥ ½e^{−o(n_k)}.
- Case I = ∞: E A ≤ (n+1)^d E|ω_0|. A stretched-exponential tail bound P(ω^+ > s) ≤ e^{−cs^{1/d}} would force I < ∞, so it fails
  for arbitrarily large s; the scale n_k ≍ s_k^{1/d} again gives e^{−o(n_k)}. This is the only place where E|ω_0| < ∞ is used, and it
  covers laws so heavy that A_n is superlinear.
- x_k ∈ C_β for every β < 1 − 1/d (balanced coordinates). Point-to-anywhere: the corner is c = (n−1)e_1, and a path of n sites
  contains c iff it equals L.
- Contradiction with (T1)/(T2): for each δ > 0, P(|Π_max| ≤ 2^{δn}) ≥ P(|Π_max| = 1) ≥ e^{−o(n)} > e^{−δn} along n_k. So no δ works
  for all large n. The conclusion "along a subsequence" is the right one: only liminf_{s→∞} (−ln P(ω_0 > s))/s = 0 is assumed.

### 2.3 Props 3', 4', Cor 5' (§3)
- The Chernoff bounds (two-sided, for sums of independent copies of ω_0 and of max(ω_0, ω_0')) are correct with the stated λ.
- Prop 3': the comparison path Y is valid. Switching y ↦ y* at index-separated turns gives directed paths, and all n+1 summands are
  independent (y* ∉ π°; distinct levels). Δ = ½E|ω_0 − ω_0'| > 0. The bound on |S°| is understated (F-1), which is harmless.
- Prop 4': the count d(d−1)^j C(n−1, j) and the union bound are correct.
- Cor 5' follows from Props 3' and 4'.
- The lower-tail Chernoff bound in Prop 3' is the only use of E e^{tω_0^−} < ∞. Everything else needs only E e^{tω_0^+} < ∞ and
  P(ω_0 < −K) → 0. This agrees with §10 and with NOTE sub-question C.

### 2.4 L3, the general surgery (§4), with the task's questions answered
Claim L3.1 was re-derived line by line:
- (i) No y* in the excursion: (F1), maximality of π in ω, then (F2).
- (ii) j ≤ R+1: by (G-b) every site of π'(z_0,y_0*) is within distance j+1 ≤ R+2 of y_0, so inside B(y_0), off π and not a y*;
  its ω'-weight is therefore ≤ a. The two pieces have the same number of sites (j−1), so the gain is ≥ (j−1)(b−a) > 0. The radius
  R+2 is exactly what (G-b) requires (see §2.9 and the mutant in §4.1).
- (ii) j ≥ R+2: comparing z_0 → v_0 in ω and using (g2) gives W'_{π'(z_0,y_0*)} ≤ W_{π(z_0,y_0)} + D_0. The window sites lie in
  B(y_0) ∩ π ∖ {y_0}, so (g3) gives a gain > D_0. The other sites of π(z_0,y_0) satisfy ω' ≥ ω by (F2), including those in other
  boxes and those equal to some y' ∈ S, because ω_{y'} ≤ b.
- Several y* in one excursion: the comparison π_{k_2−1} → π_{k_3+1} costs ≤ 2D_0. The two windows are disjoint (k_3 − k_2 ≥ 2R+5).
  The unit steps y_2* → π_{k_2+1} and π_{k_3−1} → y_3* are correct.
- Bifurcation bookkeeping (item 1): by (G-a), z ∈ B(y) iff z* ∈ B(y). Inside a box and off S, ω'_{z*} ≤ a < b ≤ ω'_z.
- The cost (ratio ≥ p_min per modified site, at most (2R+5)^d k_n sites), the counting (every L-th good turn gives
  |𝒮(ω)| ≥ (δ_3/(Lδ))^{k_n}) and the final arithmetic (the bracket equals e^{−2}) are correct.

Answers to the task's questions:
- Does a modification keep the path maximal? Yes: π ∈ Π_max(ω'), and every y ∈ S becomes a bifurcation.
- Are the modified paths distinct, and how many? In ω' the k_n bifurcations at pairwise distance ≥ L can be switched independently,
  giving 2^{k_n} distinct maximal paths.
- How does this give the bound? Not by exhibiting paths in ω. Lemma 6 bounds P(few maximal paths and many good turns) through
  |𝒯(ω')| ≤ 2^{5δn} (Lemma 8) against the cost and |𝒮(ω)|.

### 2.5 Case T1 (§5)
- Parameter order: κ → ε → K → a_0 → a → b → D_0 → m → R → δ_3 = κ/2 → δ_4. Nothing depends on n or on a later choice.
- The atoms a, b ∈ (a_0, s*) exist because s* = sup Θ is not attained.
- G_2 (L1 with ξ = 1{ω > a}) and G_3 (the y*'s of same-parity turns form a chain, since y* < succ(y) ≤ pred(y') < y'*) are correct.
- Discards: (4)–(5) by double counting (each index lies in ≤ R windows; R = 2m). The surviving windows have ≥ m sites with ω ≤ a,
  so each window sum is ≥ m(b−a) > D_0. The total is ≥ κn − 6εn − 2R − 6 ≥ κn/2.
- The justification "s* > −K (otherwise ν would have an atom at s* = −K)" is wrong as written, though the claim is true (F-2).

### 2.6 Case T2 (§6)
Shifting all weights by a constant does not change Π_max (all competing paths have the same number of sites).

Lemma 9':
- Shields lie on levels ‖y'‖ ± 1, which never equal ‖y‖ for y, y' ∈ S, so they never contain a y*.
- Π_max(ω') is the set of all-1 paths. Both π'-neighbours of an increased site y* have ω' = 1, while off π its neighbours are
  shield sites with ω' < 1; so the excursion is {y*}.
- ε_1 = p_1(p_a/(p_a+p_1))^{2d−2}. Overlapping shields only reduce the cost.

Lemma 10':
- (i) The union bound exponent is λ/4 + λ/4 − (3/4)λ < 0.
- (ii) Intersecting with H_η and adding back P(H_η^c) ≤ e^{−s_1 n} is legitimate. |S| ≤ δn/η + s_1 n + 1 ≤ s_0 n.
- Π_max(ω') = {π'' ∈ Π_max(ω) : S ⊂ π''}, so ω' ∈ ℰ'. The cost is (p_1/(1−p_1))^{|S|} ≥ p_1^{s_0 n}, and
  |𝒯(ω')| ≤ 2^{δn} e^{(n+1)H(s_0)}. Lemma 9' applies with x ∈ C_{β_*} and δ ≤ δ_1.
- The statement holds for every x with ‖x‖ ≥ n_0, as Lemma 12' requires (slab increments point in every direction).
- δ_2 depends on the law near the top through q'(η). DKNPS make no uniformity claim either (see §5.3 on the published version).

Lemma 12':
- A(y,y') depends only on levels [‖y‖, ‖y'‖−1], thanks to W̃. Independence over disjoint slabs gives P(ℰ_slab) ≤ e^{−m}.
- Saturated slabs number ≤ κm/4 + κm/16. The windows of length R = 2r contain the adjacent slabs (checked with index ranges), and
  the terms 1 − ω are ≥ 0.
- Discards: ≤ 5κn/8 + κn/8 + 7r + 6, leaving ≥ δ_3 n good turns.
- Theorem A-T2 then follows from L3 with b = 1 (p_min = min(p_a, p_1)).

### 2.7 (T1) from (T2) (§7)
- The trichotomy (a)/(b)/(c) is exhaustive: if (a) fails, Π^{(x)}_max ⊂ Π^{(n)}_max for the endpoint x.
- Paths to x ∉ C_β have < 2β‖x‖ < κ‖x‖ turns.
- The union bounds over ≤ n^{d−1} endpoints are correct.

### 2.8 Uniformity, cones, quantifiers
- Every "n large" threshold depends only on (d, ν, β), never on x. For (T2), δ = δ(β), and the cone condition enters only through
  Cor 5' and Lemma 9'.
- Theorem A covers every bounded countable Θ (A0) and, in particular, finite Θ (Case T2).
- "Purely atomic" is used exactly where it must be: the product measure on Θ^{V_x} is carried by a countable set (Lemma 6), and the
  atoms a, b, 1 have positive mass. Density or accumulation of Θ is never excluded.

### 2.9 A remark on the source (DKNPS Claim 2), not affecting the constructor
In Claim 2 (TeX lines 727–729), the case ‖z_0 − y_0‖ ≤ R asserts that π'(z_0,y_0*) consists of sites of ω'-weight 0. When
‖z_0 − y_0‖ = R this is not literally true. The first site u after z_0 can be at distance R+1 from y_0, outside the radius-R box.
- Example (d = 2): π enters y_0 along e_1 and leaves along e_2, y_0* = y_0 − e_1 + e_2, and u = z_0 + e_2.
- By (G-b) only that one site can lie outside, and ω'_u = ω_u ≤ 1. So W'_{π'(z_0,y_0*)} ≤ 1 < R − 1 = W'_{π(z_0,y_0)} for R ≥ 3,
  and R is large in DKNPS.
- With weights unbounded above, that single site can carry any weight. This is why the constructor's radius R+2 is not cosmetic:
  the radius-R mutant in §4.1 produces genuine violations.

## 3. Fixes (all minor and fully specified)
- **F-1 (§3, Prop 3').** Replace "|S°| ≥ β'n/2 − 1" by "|S°| = ℓ ≥ β'n (S° = {π°_1, π°_3, …, π°_{2ℓ−1}})". The rest of the proof is
  unchanged; the bound as written also suffices.
- **F-2 (§5, L4).** Replace "then s* > −K (otherwise ν would have an atom at s* = −K)" by: "then s* > −K: if s* ≤ −K, then, s* not
  being an atom, P(ω_0 < −K) ≥ P(ω_0 < s*) = 1 > (ε/2c_d)^d, a contradiction."
- **F-3 (§4.3, Cost).** Replace "condition (2.6) of Lemma 6" by "the hypothesis P(ω') ≥ ε P(ω ∈ ℰ : F ∈ 𝒮(ω), T(ω,F) = ω') of
  Lemma 6 (§4.1)". Equation numbers differ between versions of DKNPS.
- **F-4 (§4.1/§6).** V_x is defined with the parameter R of L3. Add: "in Lemmas 9' and 10', V_x is defined with R := 1." Shield
  sites are within ℓ¹ distance 1 of [0,x], because y* ∈ [pred(y), succ(y)] ⊂ [0,x]. Lemma 10' modifies only sites of π.

## 4. Numerics (evidence only; d = 2; scripts in /tmp/audit, not in the repository)

### 4.1 Exhaustive check of the surgery (Claim L3.1) on small random instances
Script: `surgery_check.py <mutant> <N> <seed>` and its adversarial variants.
- Setup: grid side m ∈ [14, 30], R ∈ {1, 2, 3}, atoms a ∈ {−1, …, 2}, b = a + 1 or a + 2, D_0 ∈ {0, …, 3}. Six laws: geometric
  (p = 0.5, 0.3), a difference of two geometrics (p = 0.4), uniform {0..3}, ⌊U^{−1/1.5}⌋ − 1, and fair Bernoulli.
- Each instance: pick a maximal path π, compute its good turns via (g1)–(g3), take a subset S with separation L = 2R+5, and apply T.
  Then enumerate all maximal paths of ω' exactly (integer dynamic programming plus depth-first search) and check four conditions:
  (c1) π is maximal in ω'; (c2) every excursion of every maximal π' has equal ω-weight or equals {y*}; (c3)
  S ⊆ bif(π,ω') ⊆ S ∪ bif(π,ω); (c4) |Π_max(ω')| ≤ |Π_max(ω)| 2^{|S|}.
- Planted adversaries:
  - "enter": a competitor path from π_{k−j} (j ∈ [2, R+4]) to y*, with weight planted so that it ties exactly in ω, π stays
    maximal and the chosen turns stay good.
  - "double": a competitor joining two y*'s.
  - "smart": the competitor's sites inside the box are set to a, and its weight is placed outside the boxes.

| Run | Instances | Violations |
|---|---|---|
| faithful construction, random | 12,000 (Σ\|S\| = 20,179) | 0 |
| faithful + planted "enter" / "double" / "smart enter" | 8,940 / 987 / 17,970 | 0 / 0 / 0 |
| mutant: window condition (g3) dropped | 4,800 random; 2,400 smart-planted | 7 (c1, c2); 76 (c1) |
| mutant: separation 2 instead of 2R+5 | 4,800 | 1,937 (c3) |
| mutant: box radius R instead of R+2 | 2,400 | 2 (c2, c4) |

The checker has power, since every mutant is caught, and the construction as written survived every test.

### 4.2 Counts of maximal point-to-point paths
Script: `count_diag.py`, an anti-diagonal dynamic program vectorised over samples with exact integer ties.
- Validation: it agrees with brute-force enumeration on 1,680 small grids (0 mismatches).
- Setup: x = (n/2, n/2), B = 2000 samples per (law, n), n = 50, 100, 200, 400.
- Laws:
  - bern = fair {0,1}.
  - geom: P(ω = k) = 2^{−k−1} (Case T1, unbounded).
  - twosided: a difference of two geometric(0.4) variables (Case T1, unbounded both ways).
  - nonatomsup: P(ω = 2^{40} − 2^{40−k}) = 2^{−k} (Case T1 bounded, supremum not an atom).
  - acc p: top atom 2^{40} with probability p, otherwise 2^{40} − 2^{40−k} with k geometric (Case T2, atoms accumulating at the
    attained top: the situation where DKNPS Lemma 10 fails).
  - sqrtexp: P(ω ≥ k) = e^{−√k} (no exponential moment).
- The 40-level truncations make nonatomsup and acc formally finite laws, with gaps of relative size 2^{−40}. At these sizes they
  mimic accumulation.

| Law | E[log₂C]/n, n = 50 / 100 / 200 / 400 | 1% quantile of log₂C/n | P(log₂C ≤ 0.02n) |
|---|---|---|---|
| bern | 0.248 / 0.244 / 0.235 / 0.233 | 0.080 / 0.124 / 0.149 / 0.176 | 0 / 0 / 0 / 0 |
| geom | 0.104 / 0.099 / 0.096 / 0.093 | 0.000 / 0.030 / 0.046 / 0.056 | 0.039 / 0.0075 / 0 / 0 |
| twosided | 0.052 / 0.050 / 0.048 / 0.047 | 0.000 / 0.000 / 0.015 / 0.024 | 0.261 / 0.111 / 0.036 / 0.005 |
| nonatomsup | 0.080 / 0.074 / 0.070 / 0.068 | 0.000 / 0.020 / 0.028 / 0.039 | 0.100 / 0.024 / 0.004 / 0 |
| acc 0.2 | 0.064 / 0.061 / 0.057 / 0.056 | 0.000 / 0.010 / 0.020 / 0.032 | 0.174 / 0.057 / 0.013 / 0 |
| acc 0.5 | 0.133 / 0.133 / 0.134 / 0.135 | 0.020 / 0.046 / 0.067 / 0.092 | 0.016 / 0.0005 / 0 / 0 |
| acc 0.8 | 0.560 / 0.595 / 0.618 / 0.634 | 0.370 / 0.479 / 0.553 / 0.597 | 0 / 0 / 0 / 0 |
| sqrtexp | 0.102 / 0.097 / 0.093 / 0.092 | 0.000 / 0.026 / 0.043 / 0.054 | 0.054 / 0.0075 / 0.0005 / 0 |

Reading:
- For every law the mean appears to level off at a positive value, the 1% quantile increases with n, and the lower tail at a fixed
  level vanishes. This is consistent with Theorem A in both cases, including a law unbounded in both directions and laws with atoms
  accumulating at the attained top.
- acc 0.8 is above the oriented site-percolation threshold, so all-top paths dominate.
- The constructor's figures are reproduced: geom 0.0946 and bern 0.2342 at n = 320.
- sqrtexp looks the same at these sizes. Prop B concerns events far too rare to see in plain sampling (§4.3).

### 4.3 Prop B mechanism
Script: `propB_check.py`.
- **Deterministic step.** Use two-sided integer weights and set every corner weight to A + 1. In 710 of 710 trials (d = 2 with n =
  20, 40; d = 3 with n = 15, 24) the staircase L was the unique maximal path.
- **Exact lower bound.** LB_n := E[P(ω_0 > A_n)] ≤ P(|Π^{(x)}_max| = 1), estimated by Monte Carlo over A_n (d = 2, one corner,
  x = (n/2, n/2), 400 samples; 150 at n = 800).

| Law | −ln(LB_n)/n at n = 50 / 100 / 200 / 400 / 800 | median A_n/n at n = 800 |
|---|---|---|
| geom (exponential moment) | 1.31 / 1.41 / 1.49 / 1.56 / (underflow) | 2.36 |
| sqrtexp, P(ω ≥ k) = e^{−√k} | 0.305 / 0.228 / 0.168 / 0.122 / 0.088 | 6.23 |
| poly3, P(ω ≥ k) = (k+1)^{−3} | 0.217 / 0.133 / 0.078 / 0.045 / 0.025 | 1.02 |

For the heavy laws the rate tends to 0 as predicted (≈ √(6/n) and ≈ 3 ln n / n); for the geometric law it does not. This matches
the dichotomy of Theorem A and Prop B.

## 5. Literature and novelty

### 5.1 Verdict
- Theorem A (countable Θ, two-sided exponential moments; including every bounded countable Θ; the Case T1 route; the gap-free
  Lemma 10'): **NEW AS FAR AS WE CAN TELL**.
- Prop B (an exponential upper tail is necessary for the e^{−δn} rate): **NEW AS FAR AS WE CAN TELL** (elementary; no written source
  found).
- Nothing found affects NOTE sub-questions C, D, E, which remain open and are outside both claims.

### 5.2 Closest items (none overlaps the claims)
- S. Nakajima, J. Stat. Phys. 174 (2019) 259–275, arXiv:1709.03647 (source read).
  - Setting: first-passage percolation on ℤ^d with self-avoiding optimal paths. The law is "useful" (E τ < ∞, subcritical atom at
    the infimum) and has an atom; then liminf N^{−1} log #optimal paths > c almost surely.
  - Differences: a different model (minimisation) and an almost-sure statement with no exponential rate, proved by a resampling
    argument.
  - Unbounded weights are allowed there because large passage times repel geodesics. In last passage they attract them, which is
    exactly the mechanism of Prop B.
- R. Fukushima, S. Junk, Probab. Theory Related Fields (2022), arXiv:2103.13687: numbers of open paths in oriented percolation
  (Bernoulli) as a zero-temperature limit.
- Q. Berger, N. Torri, arXiv:1802.03355: directed polymers in heavy-tailed environments (continuous laws; maximisers unique; not
  about counts).
- A. Jacquet, Electron. J. Probab. (2023), arXiv:2204.02021, and arXiv:2310.04091: in first-passage percolation, geodesics cross a
  given pattern linearly often outside an event of exponentially small probability. This is a cousin of "many good turns", but not
  for last passage.
- S. McKeown, S. Nakajima, arXiv:2608.11378 (2026), on the most likely geodesics in last passage being corner paths, and
  S. Groathouse, C. Janjigian, F. Rassoul-Agha, J. Stat. Phys. (2025), on bi-infinite geodesics for geometric weights. Neither
  counts maximal paths.

### 5.3 Version note on the source
- The first author's homepage PDF (dated January 17, 2018) and arXiv v1 contain the remark verbatim: "the argument may extend to
  countable sets Θ, and even to unbounded random variables under some mild moment assumptions."
- A third-party full-text rendering of the published version, reached through the DOI, differs in three ways:
  - The strategy paragraph ends after "… using Lemma 6", with no remark about independence, the non-directed case or
    countable/unbounded Θ.
  - The arXiv sentence "δ depends on the distribution of ω_0: we do not claim any uniformity" is replaced by "δ may be expressed in
    terms of the lower bounds for the probabilities that ω_0 is equal to min and max only".
  - The proof of Lemma 10 still uses the gap c ("the second largest element of Θ is smaller than 1 − c").
- The publisher's own page could not be opened (automated-access protection), so this comparison is unverified. Either way, the
  published version does not contain the extension. We did not check whether the published constants support its uniformity
  remark; that is outside the audited claims.

### 5.4 Query log (2026-12-06)
- **OpenAlex.** Title search found the DKNPS record W2783902639 (Ann. Probab. 48 (2020), doi 10.1214/19-AOP1419), cited by 6.
  `filter=cites:W2783902639` returned 6 works:
  - Nakajima (Ann. Inst. Henri Poincaré Probab. Stat. 2020, shape fluctuations in first passage);
  - Grimmett (survey of Kesten's work, 2021);
  - Fukushima (continuum directed first passage, 2021);
  - Legrand (thesis on polymer adsorption, 2021);
  - Fukushima–Junk (2022);
  - Benjamini–Tzalik (numbers of shortest paths in graphs, 2023).
- **A second citation index** (citations of arXiv:1801.05777) returned 9 records. Besides the above, it lists Nakajima
  arXiv:1709.03647 (two records), Nakajima arXiv:1706.03493, Berger–Torri arXiv:1802.03355 and a list of Kesten's publications.
  Union of both indices: 9 distinct works, none on countable or unbounded weights in directed last passage.
- **arXiv API** (abstract field), with total hits:
  - "last passage percolation" AND "number of geodesics": 0; the same with "last-passage": 0.
  - "last passage percolation" AND discrete AND geodesics AND number: 1 (dynamical Brownian model; irrelevant).
  - "non-uniqueness of geodesics": 4 (irrelevant).
  - "exponentially many" AND paths AND percolation: 0.
  - "maximal paths" AND percolation: 13; "maximizing paths" AND percolation: 13. Only DKNPS is relevant.
  - "last passage percolation" AND geometric AND geodesics AND unique*: 0.
  - "last passage percolation" AND atoms: 1 (irrelevant).
  - "last passage percolation" AND countable: 3 (semi-infinite geodesics; irrelevant).
  - "last passage percolation" AND pattern AND geodesic: 0; "last-passage percolation" AND pattern: 1 (irrelevant).
  - geodesics AND "cross any pattern": 1 (Jacquet, first passage).
  - "maximal paths" AND "last passage" AND number: 2 (DKNPS; a Brownian paper).
  - "number of geodesics" AND percolation: 0; "directed polymer" AND "zero temperature" AND "number of" AND paths: 0; "ground
    states" AND "directed polymer" AND degenera*: 0.
- **Web search**, the three phrasings requested in the task:
  - 'number of geodesics last passage percolation discrete weights';
  - 'non-uniqueness of geodesics' with directed last passage and geometric weights;
  - 'exponentially many maximal paths' with a heavy-tail moment condition.

  Results: DKNPS (published and homepage versions); Busemann-function papers (non-uniqueness of semi-infinite geodesics in
  exceptional directions; continuous or exactly solvable weights); Jacquet; Nakajima; a 2025 numerical study of numbers of spanning
  paths in diluted planar lattices (Entropy 27 (2025) 1008); a 2012 survey of polymer models (arXiv:1210.0600). None is relevant to
  the claims.

### 5.5 Not accessed (residual risk)
- The publisher's PDF of the Annals version (see §5.3).
- Mathematical reviewing databases.
- Full texts of the citing works other than Nakajima 1709.03647 and Berger–Torri 1802.03355 (abstracts only).
- Literature not indexed by the tools above (theses, non-English venues).

## 6. Reproduction notes (scratch code in /tmp/audit, not in the repository)
- `surgery_check.py <none|box_R|no_g3|sep2> <N> <seed>`: random instances. Outputs: run_none.txt, run_nog3.txt, run_sep2.txt,
  run_boxR_fixed.txt.
- `surgery_adversarial.py <seed> <N> <enter|double>` and `surgery_adversarial_smart.py <seed> <N> enter <none|no_g3>`: planted
  competitors. Outputs: adv_enter.txt, adv_double.txt, adv_smart_A.txt, adv_smart_B.txt.
- `count_diag.py <laws> <ns> <B>` (seed 1000 + n + 7·len(law)), validated by `validate_dp.py`. Outputs: counts_1.txt, counts_2.txt.
- `propB_check.py`: the deterministic uniqueness check (d = 2, 3) and LB_n = E[P(ω_0 > A_n)].
