Curated by Paata Ivanisvili

# N225, thirteenth pass, rank 1: Morse inequalities for the mean component densities, strict decrease at high levels, and variance of order R^{2d−α} at explicit levels (Theorem M)

Constructor A, folder `targets/highlevel-variance-order/`. Version 1 (complete).

**STATUS: PROVED** (core (a)–(c) of Theorem M, with full proofs; plus the optional (d) and (e), and an extension of (c) to
0 < α < d). Summary: for every planar or higher-dimensional white-noise field with (H′), the mean component densities
satisfy the Morse inequalities ν_ES(ℓ) − ν_ES(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1}) and ν_LS(ℓ) − ν_LS(ℓ+δ) ≥
∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − p_0), already at finite R with a boundary error C(1+|ℓ|+δ)^{d−1}R^{d−1}δ (Theorem 5.1). The
conditional Hessian at height u is −(u/σ²)Λ + Z with Z independent of the height, which gives p_d(u) ≥ c u^dφ_σ(u) and
Σ_{k<d}p_k(u) ≤ C(1+u)^de^{−cu²}φ_σ(u) (Lemma 4.1), hence strict decrease ν_⋆(ℓ+δ) − ν_⋆(ℓ) ≤ −c_ℓδ for ℓ ≥ ℓ_0(q)
(Theorem 5.2), with an explicit ℓ_* (Proposition 6.1). Item (9) then gives Var N_⋆ ≥ c(ℓ)R^{2d−α}L(R) at these levels
(Theorem 5.3); because the mean comparison now holds at finite R with an error proportional to δ, the sandwich of (9) is not
needed and the bound extends to every 0 < α < d (Theorem 5.4; for d ≥ 3 this includes 2 ≤ α < d, listed as not covered in
(9)), and to balls (Theorem 6.2). No isotropy is assumed anywhere.

**Claim ledger.**

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Jump table at an isolated interior critical value (both counts, every index, d ≥ 2); boundary jumps ≤ 1 | Lemmas 2.1–2.4 | [proved, conditional on the published [BMM25] Lemmas 2, 12 (Morse continuity), as in items (3), (8)] |
| 2 | No ties; genericity in a height window | Lemmas 2.5–2.7 | [proved] |
| 3 | Pathwise finite-R Morse inequalities with boundary count B | Prop 2.8 | [proved] |
| 4 | Kac–Rice with heights and indices: E#{index k, value in I, in O} = \|O\|∫_I p_k | Lemma 3.2 | [proved, conditional on [AW09, Thms 6.2, 6.4] (hypotheses checked)] |
| 5 | Boundary term E B ≤ C_∂(1+\|ℓ\|+δ)^{d−1}R^{d−1}δ | Lemma 3.3 | [proved, conditional on [WN, Lemma 7.2] and [LV, Prop 3.1] as verified] |
| 6 | (b) bounds p_d ≥ c u^dφ_σ, Σ_{k<d}p_k ≤ C(1+u)^de^{−cu²}φ_σ | Lemma 4.1, Cor 4.2 | [proved] |
| 7 | Theorem M(a), and its finite-R form | Thm 5.1 | [proved] |
| 8 | Theorem M(b): ν_⋆(ℓ+δ) − ν_⋆(ℓ) ≤ −c_ℓδ (ℓ ≥ ℓ_0), D⁺ν_⋆ < 0, D₋ν_LS(ℓ) > 0 (ℓ ≤ −ℓ_0) | Thm 5.2 | [proved] |
| 9 | Theorem M(c) under item (9)'s hypotheses (α < min(2,d)), matching upper bound, example | Thm 5.3 | [proved, conditional on item (9) as stated and audited] |
| 10 | (c) for every 0 < α < d at the same levels; upper bound under (9)'s extra hypotheses; example d/2 < β < d, order R^{3d−2β} | Lemma 5.5, Thm 5.4 | [proved, conditional on [LV, Prop 7.1(i)–(iii) and Claim B] holding for α < d (stated in [LV]; audited there for α < 2 only), and on [BMM25, Thm 4 / Cor 2(1)]] |
| 11 | (d) explicit ℓ_* (any field; isotropic formula) | Prop 6.1 | [proved] |
| 12 | (e) balls: Morse inequalities, strict decrease, Var ≥ cR^{2d−α}L(R) at the same levels (no upper bound) | Thm 6.2 | [proved, conditional on the [LR] §8 ball lemmas as verified for item (8)] |
| 13 | Literature: (a) d = 2 KNOWN ([BMM18, Thm 1.9]); (b) d = 2 isotropic KNOWN ([BMM18, Cor 1.19]); (a), (b), (c) for d ≥ 3, (c) for 2 ≤ α < d, (e): NEW AS FAR AS WE CAN TELL | §7 | searches listed in §7 |
| 14 | Bargmann–Fock field: p_d > Σ_{k<d}p_k for u above ≈ 1.02, 1.76, 2.37 (d = 2, 3, 4), against ℓ_* = 7.67, 12.21, 17.45; no threshold for this inequality can lie below the largest zero of He_d | §6.3 | [numerical] (the He_d bound: [proved]) |

The only numerics (evidence for the size of the threshold, not used in any proof) are in `code_A/` (§6.3).

Plan of the proof (as carried out):
- Step 1 (§2): a jump table for the counts at an isolated interior critical value, proved from Morse continuity [BMM25,
  Lemma 12] alone, by (i) making g exactly quadratic near the critical point, (ii) replacing the level change by a local bump,
  (iii) an explicit description of the local pieces, and (iv) a gluing lemma for compact sets. Boundary critical points
  change the counts by at most 1 ([WN] Lemma 5.4). Ties have probability 0 (two-point Bulinskaya argument).
- Step 2 (§3): Kac–Rice with heights and indices ([AW09] Theorems 6.2 and 6.4); (F(0), ∇²F(0)) is independent of ∇F(0).
- Step 3 (§4): given F(0) = u, ∇F(0) = 0, the Hessian is −(u/σ²)Λ + Z with Z := ∇²F(0) + F(0)Λ/σ² independent of
  (F(0), ∇F(0)).
- Observation used for (b)–(c): only the crude inequality ν_⋆(ℓ) − ν_⋆(ℓ+δ) ≥ ∫(p_d − Σ_{k<d}p_k) is needed there, and
  it uses only "+1 at local maxima" and "|jump| ≤ 1 elsewhere". The finer signs are needed only for (a) as stated.

## 0. Status log (PT, from `TZ=America/Los_Angeles date`)

- 2026-12-21 11:40 PST. Read ROLES, the plan (rank 1 of `THIRTEENTH_PASS_CANDIDATES.md`), the N225 sheet (items (3), (8),
  (9), credits, Not covered, What remains), `longrange-variance-order` (constructor §§1–5 and AUDIT), `whitenoise-variance-lower`
  (§§3–7), `whitenoise-longrange` (Lemma 4.1′, §8 ball lemmas).
- 2026-12-21 11:58 PST. Folder created; first checkpoint.
- 2026-12-21 12:05 PST. Checkpoint: §1 (setting, cited results) and §2 (Step 1) written.
- 2026-12-21 12:08 PST. §§3–5 written: Kac–Rice with heights and indices ([AW09] Theorems 6.2 and 6.4, statements checked
  against the book's text), the boundary term (proportional to the height window), the conditional Hessian bounds, and
  the assembly of (a)–(c); plus Theorem 5.4 (the same levels for 0 < α < d, no sandwich).
- 2026-12-21 12:12 PST. §6 written: (d) explicit threshold ℓ_* (Proposition 6.1) and (e) balls (Theorem 6.2); both closed
  before 13:00 PT, so both are claimed.
- 2026-12-21 12:14 PST. §§7–10 written (literature with verdicts, attack list, proposed sheet text, references); STATUS and
  claim ledger updated. Version 1.
- 2026-12-21 12:21 PST. §6.3: Monte Carlo of the index densities of the Bargmann–Fock field in d = 2, 3, 4
  (`code_A/index_densities_mc.py`, `nice -n 10`, 2 threads, 51 s; output in `code_A/output.txt`), and the He_d remark.
  Re-read §§2–6 against the cited statements; fixed the quotation of [BMM18, Theorem 1.9] in §7.

## 1. Setting, notation, and the verified results used

### 1.1 Setting

- d ≥ 2. W is white noise on ℝ^d. (H′): q ∈ C³(ℝ^d) is real, q ≢ 0, and |∂^γq(x)| ≤ A(1+|x|)^{−β} for |γ| ≤ 3, with
  β > d/2. Then ∂^γq ∈ L² for |γ| ≤ 3.
- F := q∗W, i.e. F(x) = W(q(x−·)), in the version of [LR, Lemma 4.1′(b)]: C² paths, ∂^γF(x) = W(∂^γq(x−·)) for |γ| ≤ 2,
  and every ∂^γF (|γ| ≤ 2) locally γ′-Hölder for every γ′ < 1. So F has locally C^{2,γ′} paths.
- K(x) := E F(x)F(0) = ∫q(x+z)q(z)dz; σ² := K(0) = ‖q‖₂² > 0; Λ := Cov ∇F(0) = (⟨∂_iq, ∂_jq⟩)_{ij}, positive definite
  [LR, Lemma 4.1′(c)]. λ_min, λ_max are the extreme eigenvalues of Λ.
- λ_0, Λ_0 are the constants of [LR, Lemma 4.1′(c)]: λ_0 I ≤ Cov(F(x), ∇F(x)) ≤ Λ_0 I and Var ∂_a∂_bF(x) ≤ Λ_0 for unit
  vectors a, b.
- Q_R := (−R, R)^d (open cube) and Q̄_R := [−R, R]^d. A closed box D is stratified by its relatively open faces of
  dimensions 0, …, d (vertices included); D° is the d-dimensional stratum.
- For u ∈ C²(U), U ⊃ D open, and t ∈ ℝ: X_ES(u; t) := {x ∈ U : u(x) ≥ t}, X_LS(u; t) := {x ∈ U : u(x) = t}, and
  N_⋆(D; u; t) := the number of components of X_⋆(u; t) contained in D°. By the proof of [WN, Lemma 5.3(b)] (with O = D°),
  this is the number of components of the compact set Y_⋆(u; t) := X_⋆(u; t) ∩ D that do not meet ∂D. We use this form
  throughout. N_⋆(D; u; t) = N_⋆(D; u + c; t + c) for constants c.
- N_⋆(R; ℓ) := N_⋆(Q̄_R; F; ℓ), the number of components of {F ≥ ℓ} (⋆ = ES), resp. {F = ℓ} (⋆ = LS), contained in the
  open cube Q_R. This is the convention of items (3) and (9) of the N225 sheet.
- ν_⋆(ℓ) := lim_{R→∞} (2R)^{−d} E N_⋆(R; ℓ). It exists, is finite, and equals sup_{R≥1}(2R)^{−d}E N_⋆(R; ℓ) by [LV, Lemmas
  4.1–4.2] (there with the cube [−R/2, R/2]^d and R^{−d}; the two normalisations define the same function, as in the sheet's
  statement of (9), audit fix F3 of `longrange-variance-order/AUDIT.md`).
- Stratified critical points, ℓ-regularity, (strong) non-degeneracy: as in [WN, §3] (following [BMM25, §2.1]). A point x of
  a stratum f is a stratified critical point of u if ∇_f u(x) = 0 (every vertex is one); its value is u(x). u is ℓ-regular
  on D if it has no stratified critical point in D with value ℓ. An interior critical point x ∈ D° is non-degenerate iff
  det ∇²u(x) ≠ 0; its index is the number of negative eigenvalues of ∇²u(x).
- Dini derivatives: D⁺g(ℓ) := limsup_{δ↓0}(g(ℓ+δ) − g(ℓ))/δ, D₊g(ℓ) := liminf_{δ↓0}(g(ℓ+δ) − g(ℓ))/δ,
  D⁻g(ℓ) := limsup_{δ↓0}(g(ℓ) − g(ℓ−δ))/δ, D₋g(ℓ) := liminf_{δ↓0}(g(ℓ) − g(ℓ−δ))/δ.
- φ_σ(u) := (2πσ²)^{−1/2}e^{−u²/(2σ²)}; φ_Λ(0) := (2π)^{−d/2}(det Λ)^{−1/2}.
- Z := ∇²F(0) + (F(0)/σ²)Λ, a centred Gaussian symmetric matrix (§4.1 shows it is independent of (F(0), ∇F(0))).
  H_u := −(u/σ²)Λ + Z. For k = 0, …, d:

    p_k(u) := φ_Λ(0) · φ_σ(u) · E[ |det H_u| 1{ind H_u = k} ],

  where ind H := the number of negative eigenvalues of H. This is the plan's p_k (§4.1 shows H_u has the conditional law of
  ∇²F(0) given F(0) = u, ∇F(0) = 0).

### 1.2 Verified results used (read-only), with their hypotheses

References: [WN] = `targets/whitenoise-variance-lower/constructor_A.md` (item (3), verified); [LR] =
`targets/whitenoise-longrange/constructor_A.md` (item (8), verified); [LV] = `targets/longrange-variance-order/constructor_A.md`
with its `AUDIT.md` (item (9), verified with fixes F1–F3).

| Label | Content (faithful abridgement) | Hypotheses | Check here |
|---|---|---|---|
| [BMM25, Lemma 12] (Morse continuity; via [WN] §5) | If g, h ∈ C²(U) and g + th has no stratified critical point in the closed box D at level ℓ for every t ∈ [0,1], then N_⋆(D; g + th; ℓ) is constant on [0,1] | U ⊃ D open; g, h ∈ C² | all functions below are C² |
| [WN, Lemma 5.4] (multi-point jump) | If the level-ℓ stratified critical points of g in D are finitely many strongly non-degenerate x_1, …, x_r with k(x_i) ≠ 0, then \|N_⋆(D; g+κk; ℓ) − N_⋆(D; g−κk; ℓ)\| ≤ r for 0 < κ < κ_0 | g, k ∈ C²(U) | used with k ≡ 1, r = 1; [proved, conditional on the published BMM25 Lemmas 2, 12] |
| [WN, Lemma 5.3(b)] (locality) | components of X contained in an open bounded O are the components of X ∩ Ō contained in O | X closed | — |
| [WN, Lemma 6.1] (Bulinskaya) | U ⊂ ℝ^n open, K ⊂ U compact, Y : U → ℝ^{n′}, n′ > n, C¹ paths, densities of Y(x) bounded by D_0 on {\|y\| ≤ 1} uniformly in x ∈ U ⟹ a.s. no zero in K | as stated | used in Lemma 2.6 |
| [WN, Lemma 6.2] | same with n′ = n and C^{1,γ} paths ⟹ a.s. no degenerate zero in K | as stated | ∇F, ∇_fF have C^{1,γ′} paths |
| [WN, Cor 6.3] (genericity) | Φ Gaussian, locally C^{2,γ}, Cov(Φ, ∇Φ) ≥ λI; ψ ∈ C³; γ_s := Φ + (tχ + s(1−χ))ψ, I := [s_0∧t, s_0∨t]. A.s.: h_{s_0} = Φ + s_0ψ and h_t = Φ + tψ are ℓ-regular on the box; the events (s, x) ∈ I × D (x a stratified critical point of γ_s at level ℓ) are finitely many, lie in I° × D, and are strongly non-degenerate with k_*(x) ≠ 0 | as stated | Φ := F, ψ :≡ 1, χ :≡ 0 (Lemma 2.7) |
| [LR, Lemma 4.1′] | (H′) ⟹ C^{2,γ′} paths, ∂^γF(x) = W(∂^γq(x−·)); λ_0 I ≤ Cov(F, ∇F) ≤ Λ_0 I, Var ∂_a∂_bF ≤ Λ_0 | (H′) | assumed |
| [LV, Lemmas 4.1–4.2] | ν_⋆ exists, = sup, finite; E N_⋆ < ∞ | (H′) | assumed |
| [LV, Thm S] = sheet item (9) | stated in §5.3 with its hypotheses | (H′), (RV), (DC) at ℓ; for the upper bound also C⁴ and (S) | §5.3 |
| [LR, Lemmas 8.1, 8.3, 8.5, 8.6] | ball versions of Lemma 12, Lemma 5.4, Cor 6.3, and Kac–Rice on the sphere | as stated there | only in §6 (part (e)) |

Morse continuity is used in this form: if g ∈ C²(U) has no stratified critical point in D with value in [t_1, t_2], then
t ↦ N_⋆(D; g; t) is constant on [t_1, t_2]. (Apply [BMM25, Lemma 12] at level t_2 to the path g + (t_2 − t_1) + s(t_1 − t_2),
s ∈ [0,1], whose level-t_2 stratified critical points are those of g with values t_1 + s(t_2 − t_1); and use
N_⋆(D; g + c; t_2) = N_⋆(D; g; t_2 − c).)

## 2. Step 1: signs of the jumps (deterministic)

Throughout §2.1–§2.4, D is a closed box, U ⊃ D is open, and g ∈ C²(U) is deterministic.

### 2.1 A gluing lemma for compact sets

**Lemma 2.1 (gluing).** Let Y_+, Y_− ⊂ ℝ^d and P ⊂ ℝ^d be compact, with Y_+ \ int P = Y_− \ int P. Put T_± := Y_± ∩ P.

- (i) If C is a component of Y_+ with C ∩ P = ∅, then C is a component of Y_−. The same holds with + and − exchanged.
- (ii) If T_− is connected (possibly empty), and x, y ∈ Y_+ \ int P lie in one component of Y_+, then they lie in one
  component of Y_−. The same holds with + and − exchanged.
- (iii) Let D be a closed set with P ⊂ D°, Y_± ⊂ D, and let N_± be the number of components of Y_± that do not meet ∂D.
  If T_− is connected and either T_− = ∅ or T_− ∩ ∂P ≠ ∅, then N_+ ≥ N_−. If T_+ is connected and either T_+ = ∅ or
  T_+ ∩ ∂P ≠ ∅, then N_− ≥ N_+.

*Proof.* Put S := Y_± \ int P. Since ∂P ⊂ P is disjoint from int P, also Y_+ \ P = Y_− \ P.

(i) C is a component of the compact Hausdorff space Y_+, hence a quasi-component: C is the intersection of the family 𝒱 of
clopen subsets of Y_+ containing C, which is closed under finite intersections. The sets V ∩ P (V ∈ 𝒱) are compact with
empty intersection C ∩ P, so some V_0 ∈ 𝒱 has V_0 ∩ P = ∅. Then V_0 ⊂ Y_+ \ P = Y_− \ P ⊂ Y_−, and V_0 is compact. It is
open in Y_−: put r := dist(V_0, P) > 0; for z ∈ V_0 pick r_z ∈ (0, r) with B(z, r_z) ∩ Y_+ ⊂ V_0; since B(z, r_z) misses P,
B(z, r_z) ∩ Y_− = B(z, r_z) ∩ (Y_− \ P) = B(z, r_z) ∩ (Y_+ \ P) ⊂ V_0. So V_0 is clopen in Y_−. The component C′ of Y_−
containing the connected set C lies in V_0 ⊂ Y_+, is connected, and contains C; so C′ = C.

(ii) Suppose x, y ∈ S lie in different components of Y_−. Components of a compact Hausdorff space are quasi-components,
so Y_− = A ⊔ B with A, B clopen in Y_−, x ∈ A, y ∈ B. As T_− is connected, T_− ⊂ A or T_− ⊂ B; by symmetry of the
roles of x and y we may assume T_− ⊂ B. Then A ∩ P = A ∩ T_− = ∅, so A ⊂ Y_− \ P = Y_+ \ P, and the argument of (i) (with
the roles of Y_± exchanged) shows that A is clopen in Y_+. A contains x and not y (y ∈ B, and B ∩ A = ∅). So x and y lie
in different components of Y_+. This is the contrapositive of the first statement; the second is symmetric.

(iii) First statement. Let 𝒦_± be the set of components of Y_± not meeting ∂D; N_± = #𝒦_±. Since T_− is connected, at most
one component C_−⁰ of Y_− meets P (any component meeting P meets T_− and then contains it). Define Ψ : 𝒦_− → 𝒦_+.
- If C ∈ 𝒦_− and C ∩ P = ∅, then C is a component of Y_+ by (i), and it does not meet ∂D: put Ψ(C) := C.
- If C ∈ 𝒦_− and C ∩ P ≠ ∅, then C = C_−⁰ ⊃ T_− ≠ ∅, so by hypothesis there is x ∈ T_− ∩ ∂P ⊂ S ⊂ Y_+. Let C_+ be the
  component of Y_+ containing x. If y ∈ C_+ ∩ ∂D, then y ∉ P (as P ⊂ D°), so y ∈ Y_+ \ P ⊂ S, and by (ii) y lies in the
  component of Y_− containing x, which is C_−⁰. But C_−⁰ ∩ ∂D = ∅. So C_+ ∩ ∂D = ∅: put Ψ(C_−⁰) := C_+.

Ψ is injective: the images of the first kind are distinct and do not meet P, while Ψ(C_−⁰) contains x ∈ P. So N_+ ≥ N_−.
The second statement is symmetric. ∎ [proved]

### 2.2 Reduction to a quadratic model and a local bump

Fix once and for all φ ∈ C^∞([0, ∞)) nonincreasing with φ = 1 on [0, 1/4] and φ = 0 on [1/2, ∞), and put L_φ := sup|φ′|.
For ε > 0 let φ_ε(s) := φ(s/ε) (so φ_ε = 1 on [0, ε/4], φ_ε = 0 on [ε/2, ∞), sup|φ_ε′| = L_φ/ε).

**Hypothesis (H_v).** v ∈ ℝ, θ_0 > 0, and the stratified critical points of g in D with value in [v − θ_0, v + θ_0] consist of
exactly one point p, which lies in D°, has g(p) = v, and satisfies det ∇²g(p) ≠ 0. Let k be its index.

**Lemma 2.2 (reduction).** Assume (H_v). Then:

- (a) t ↦ N_⋆(D; g; t) is constant on [v − θ_0, v) and on (v, v + θ_0].
- (b) There are ε > 0, an affine bijection x ↦ z = (a, b) ∈ ℝ^k × ℝ^{d−k} with p ↦ 0, and g̃ ∈ C²(U) with the following
  properties. The compact set P := {|a| ≤ ε, |b| ≤ ε} (in z-coordinates) lies in D°; g̃ − v = −|a|² + |b|² on P; and,
  with ρ := φ_ε(|a|)φ_ε(|b|) ∈ C^∞_c(int P), for every θ ∈ (0, θ_1], where θ_1 := min(θ_0, ε²/(8 L_φ + 8)) > 0:

    N_⋆(D; g; v − θ) = N_⋆(D; g̃ + θρ; v)  and  N_⋆(D; g; v + θ) = N_⋆(D; g̃ − θρ; v).

(Conventions: if k = 0 there is no variable a, |a| := 0 and φ_ε(|a|) := 1; if k = d there is no b, likewise.)

*Proof.* (a) is Morse continuity (§1.2) on closed subintervals, using (H_v).

(b) *Quadratic model.* Let H := ∇²g(p), μ := min_i|h_i| > 0 over the eigenvalues h_i of H, and
ω(r) := sup_{|y−p|≤r}‖∇²g(y) − H‖, which tends to 0 as r → 0. Fix χ ∈ C^∞_c(B(0,2)) with 0 ≤ χ ≤ 1, χ = 1 on B(0,1), and
put C_χ := sup|∇χ|. Choose r > 0 with B̄(p, 2r) ⊂ D° and (1 + C_χ)ω(2r) < μ. Let q_2(x) := v + ½(x−p)ᵀH(x−p),
e := q_2 − g, χ_r(x) := χ((x−p)/r) and g_s := g + sχ_r e (s ∈ [0,1]). By Taylor's formula with integral remainder, for
|x − p| ≤ 2r: |∇g(x) − H(x−p)| ≤ ω(2r)|x−p|, |∇e(x)| ≤ ω(2r)|x−p|, |e(x)| ≤ ½ω(2r)|x−p|². Since
∇g + sχ_r∇e = H(x−p) + (1 − sχ_r)(∇g − H(x−p)) and |s e ∇χ_r| ≤ ½ω(2r)|x−p|²C_χ/r ≤ C_χω(2r)|x−p|,

  |∇g_s(x) − H(x−p)| ≤ (1 + C_χ)ω(2r)|x−p| < μ|x−p| ≤ |H(x−p)|  (0 < |x−p| < 2r).

So p is the only critical point of g_s in B(p, 2r), g_s(p) = v, and ∇²g_s(p) = H (g_s = (1−s)g + sq_2 near p). Off B(p, 2r),
g_s = g; B̄(p, 2r) ⊂ D° does not meet the lower strata. Hence (H_v) holds for every g_s, with the same p, and for
t ∈ [v − θ_0, v + θ_0] \ {v} no g_s has a stratified critical point at level t. [BMM25, Lemma 12] at level t, with the C²
path g + s(χ_r e), gives N_⋆(D; g; t) = N_⋆(D; g̃; t), where g̃ := g_1. Note g̃ = q_2 on B(p, r).

*Coordinates.* Let e_1, …, e_d be an orthonormal eigenbasis of H with eigenvalues h_1, …, h_k < 0 < h_{k+1}, …, h_d, and
z_i := (|h_i|/2)^{1/2}(x − p)·e_i, a := (z_1, …, z_k), b := (z_{k+1}, …, z_d). Then q_2 − v = −|a|² + |b|². Choose ε ∈ (0, 1]
so small that P := {|a| ≤ ε, |b| ≤ ε} ⊂ B(p, r).

*Bump.* ρ := φ_ε(|a|)φ_ε(|b|) is C^∞ (φ_ε is constant near 0), 0 ≤ ρ ≤ 1, supp ρ ⊂ {|a| ≤ ε/2, |b| ≤ ε/2} ⊂ int P, and
ρ = 1 on P′ := {|a| ≤ ε/4, |b| ≤ ε/4}. In z-coordinates, ∇_z(g̃ − v) = (−2a, 2b), so |∇_z g̃| ≥ 2 max(|a|, |b|) ≥ ε/2 on
P \ P′, while |∇_zρ| ≤ 2L_φ/ε. Since 2L_φθ/ε < ε/2 for θ ≤ θ_1, ∇(g̃ + cρ) ≠ 0 on P \ P′ whenever |c| ≤ θ_1.

Fix θ ∈ (0, θ_1] and a sign ±, and consider u_s := g̃ ± θ(ρ + s(1 − ρ)), s ∈ [0,1], at the level v. Its stratified critical
points in D are: in P′, where u_s = g̃ ± θ, only p, with value v ± θ ≠ v; in P \ P′, none (above); in D \ P, where ρ = 0
and u_s = g̃ ± sθ, the stratified critical points of g̃ in D \ P, which are those of g in D \ B(p, 2r) (g̃ has no critical
point in B(p, 2r) \ {p}), with values outside [v − θ_0, v + θ_0] by (H_v), so that their values for u_s differ from v (as
sθ ≤ θ_0). So no u_s has a stratified critical point at level v, and [BMM25, Lemma 12] with the C^∞ increment
±θ(1 − ρ) gives N_⋆(D; g̃ ± θρ; v) = N_⋆(D; g̃ ± θ; v) = N_⋆(D; g̃; v ∓ θ) = N_⋆(D; g; v ∓ θ). ∎ [proved]

### 2.3 The local pieces

In the setting of Lemma 2.2(b), fix θ ∈ (0, θ_1] and put, for ⋆ ∈ {ES, LS},

  Y_± := Y_⋆(g̃ ± θρ; v) = X_⋆(g̃ ± θρ; v) ∩ D,  T_± := Y_± ∩ P.

Then Y_+ \ int P = Y_− \ int P (the two functions agree off supp ρ ⊂ int P). In z-coordinates on P,

  ES: T_± = {(a,b) ∈ P : |b|² ± θφ_ε(|a|)φ_ε(|b|) ≥ |a|²},  LS: T_± = {(a,b) ∈ P : |b|² ± θφ_ε(|a|)φ_ε(|b|) = |a|²}.

**Monotonicity.** For c ∈ [0, 1], the functions s ↦ s² ± θcφ_ε(s) are strictly increasing on [0, ε]: their derivative is
2s > 0 on (0, ε/4], and ≥ 2s − θL_φ/ε ≥ ε/2 − ε/8 > 0 on [ε/4, ε] (θ ≤ ε²/8). Likewise t ↦ t² − θφ_ε(t) is strictly
increasing on [0, ε] (derivative 2t − θφ_ε′(t) ≥ 2t); it is −θ < 0 at t = 0 and ε²/4 > 0 at t = ε/2, so it has a unique
zero t_0 ∈ (0, ε/2).

Fix a with |a| ≤ ε and put f^±_a(s) := s² ± θφ_ε(|a|)φ_ε(s) on [0, ε]. It is continuous, strictly increasing, and
f^±_a(ε) = ε² ≥ |a|² (φ_ε(ε) = 0). Let σ_±(a) := min{s ∈ [0, ε] : f^±_a(s) ≥ |a|²}. Then:

- the ES b-slice of T_± over a is {b : σ_±(a) ≤ |b| ≤ ε}, a closed ball (σ = 0) or closed shell in ℝ^{d−k}, always
  containing the sphere {|b| = ε};
- the LS b-slice of T_± over a is {|b| = σ_±(a)} if f^±_a(0) ≤ |a|², and empty otherwise;
- f^−_a(0) = −θφ_ε(|a|) < |a|² for every a (at a = 0 it equals −θ), so σ_−(a) ∈ (0, ε] and the LS slice of T_− is a
  sphere of positive radius; σ_−(a) = ε when |a| = ε;
- f^+_a(0) = θφ_ε(|a|) ≤ |a|² iff |a| ≥ t_0; so the LS slice of T_+ is the sphere {|b| = σ_+(a)} for t_0 ≤ |a| ≤ ε
  (the point b = 0 when |a| = t_0), and empty for |a| < t_0; σ_+(a) = 0 for |a| ≤ t_0;
- σ_± is continuous in a (the root of a continuous family of strictly increasing functions, clamped at 0).

**Lemma 2.3 (local pieces).** In this setting (d ≥ 2):

- (a) k = d (local maximum): for both counts, T_− = ∅, Y_± ∩ ∂P = ∅, and T_+ is non-empty, compact and connected (the
  ball {|a| ≤ t_0} for ES, the sphere {|a| = t_0} ≅ S^{d−1} for LS).
- (b) k = 0, LS: T_+ = ∅, Y_± ∩ ∂P = ∅, and T_− = {|b| = t_0} ≅ S^{d−1} is non-empty and connected.
- (c) ES, 0 ≤ k ≤ d − 2: T_+ and T_− are connected and meet ∂P.
- (d) ES, k = d − 1: T_+ is connected and meets ∂P.
- (e) LS, 1 ≤ k ≤ d − 2: T_− is connected and meets ∂P.
- (f) LS, 2 ≤ k ≤ d − 1: T_+ is connected and meets ∂P.

*Proof.* (a) Here z = a, P = {|a| ≤ ε}, and f^±_a ≡ ±θφ_ε(|a|) (no b). ES: T_− = {−θφ_ε(|a|) ≥ |a|²} = ∅ (at a = 0 it
reads −θ ≥ 0); T_+ = {θφ_ε(|a|) ≥ |a|²} = {|a| ≤ t_0} by the monotonicity of t² − θφ_ε(t). LS: T_− = ∅ likewise and
T_+ = {|a| = t_0}, connected as d ≥ 2. On ∂P = {|a| = ε}, g̃ ± θρ − v = −ε² < 0, so Y_± ∩ ∂P = ∅. Also t_0 < ε/2, so
T_+ ⊂ int P.

(b) Here z = b, P = {|b| ≤ ε}: T_+ = {|b|² + θφ_ε(|b|) = 0} = ∅, T_− = {|b|² = θφ_ε(|b|)} = {|b| = t_0}, connected as
d ≥ 2; on ∂P, g̃ ± θρ − v = ε² > 0, so Y_± ∩ ∂P = ∅ for LS.

(c) If k = 0 (no a): T_+ = P and T_− = {σ_−(0) ≤ |b| ≤ ε}, a closed shell in ℝ^d (d ≥ 2): both connected, both contain
∂P. If 1 ≤ k ≤ d − 2: T_± = ⋃_{|a|≤ε} {a} × {σ_±(a) ≤ |b| ≤ ε}. Each slice is connected (a ball or a shell in ℝ^{d−k},
d − k ≥ 2) and contains {a} × {|b| = ε}. The set Σ := {|a| ≤ ε} × {|b| = ε} ⊂ ∂P is connected (S^{d−k−1} is connected) and
contained in T_±. A union of connected sets each meeting the connected set Σ, together with Σ, is connected.

(d) Here b ∈ ℝ. Each slice {b : σ_+(a) ≤ |b| ≤ ε} contains ±ε, and each of its points b is joined inside the slice to
sign(b)·ε (the segment between them has |b′| ≥ |b|); for b = 0 both signs work. The sets Σ_± := {|a| ≤ ε} × {±ε} ⊂ ∂P are
connected and contained in T_+, and the slice over a = 0 is all of [−ε, ε] (σ_+(0) = 0 because f^+_0(0) = θ > 0), which
joins Σ_+ to Σ_−. So T_+ is connected.

(e) T_− = {(a, σ_−(a)ω) : |a| ≤ ε, ω ∈ S^{d−k−1}} is the continuous image of the connected set {|a| ≤ ε} × S^{d−k−1}
(d − k − 1 ≥ 1). It meets ∂P at |a| = ε.

(f) T_+ = {(a, b) : t_0 ≤ |a| ≤ ε, |b| = σ_+(a)}. The shell A := {t_0 ≤ |a| ≤ ε} ⊂ ℝ^k is connected (k ≥ 2). If d − k ≥ 2,
T_+ is the continuous image of A × S^{d−k−1}, which is connected. If d − k = 1, T_+ is the union of the graphs of σ_+ and
−σ_+ over A, both connected, which meet at {|a| = t_0} × {0} ≠ ∅. T_+ meets ∂P at |a| = ε. ∎ [proved]

### 2.4 The jump table

**Lemma 2.4 (signed jump at an isolated interior critical value).** Assume (H_v), with index k, and let

  J_⋆ := N_⋆(D; g; v − θ) − N_⋆(D; g; v + θ)  (0 < θ ≤ θ_0),

the change of the count when the level decreases through v. J_⋆ does not depend on θ, |J_⋆| ≤ 1, and:

| index k | J_ES | J_LS |
|---|---|---|
| d (local maximum) | +1 | +1 |
| d − 1 | −1 or 0 | d ≥ 3: −1 or 0; d = 2: −1, 0 or +1 |
| 1 ≤ k ≤ d − 2 (d ≥ 3) | 0 | k = 1: 0 or +1; 2 ≤ k ≤ d − 2: 0 |
| 0 (local minimum) | 0 | −1 |

In particular, in every case J_ES ≥ 1{k = d} − 1{k = d−1} and J_LS ≥ 1{k = d} − 1{k = d−1} − 1{k = 0}.

*Proof.* Independence of θ: Lemma 2.2(a). |J_⋆| ≤ 1: [WN, Lemma 5.4] with B := D, level v, its g := g and its k :≡ 1
(the only level-v stratified critical point is p ∈ D°, and an interior point is strongly non-degenerate iff
det ∇²g(p) ≠ 0), which gives |N_⋆(D; g + κ; v) − N_⋆(D; g − κ; v)| ≤ 1 for small κ > 0, i.e. |J_⋆| ≤ 1.

Signs. Take θ ≤ θ_1. By Lemma 2.2(b), J_⋆ = N_+ − N_−, where N_± := N_⋆(D; g̃ ± θρ; v) is the number of components of Y_±
not meeting ∂D (§1.1).
- k = d, both counts. By Lemma 2.3(a), T_− = ∅, so Y_− = Y_− \ P = Y_+ \ P, and Y_+ = Y_− ⊔ T_+. T_+ = Y_+ ∩ int P is
  closed and relatively open in Y_+, and connected: it is a component of Y_+, and it does not meet ∂D (P ⊂ D°). Y_− is
  then clopen in Y_+, so the components of Y_+ are those of Y_− together with T_+. Hence N_+ = N_− + 1.
- k = 0, LS. By Lemma 2.3(b), symmetrically Y_− = Y_+ ⊔ T_− with T_− a component inside D°: N_− = N_+ + 1.
- ES, k ≤ d − 2: Lemma 2.3(c) and both parts of Lemma 2.1(iii) give N_+ = N_−.
- ES, k = d − 1: Lemma 2.3(d) and Lemma 2.1(iii) give N_− ≥ N_+, so J_ES ∈ {−1, 0}.
- LS, 2 ≤ k ≤ d − 2: Lemma 2.3(e), (f) and Lemma 2.1(iii): J_LS = 0.
- LS, k = 1 ≤ d − 2: Lemma 2.3(e) and Lemma 2.1(iii): N_+ ≥ N_−, so J_LS ∈ {0, +1}.
- LS, k = d − 1 ≥ 2: Lemma 2.3(f) and Lemma 2.1(iii): N_− ≥ N_+, so J_LS ∈ {−1, 0}.
- LS, d = 2, k = 1: only |J_LS| ≤ 1 is claimed.

The final inequalities follow from the table and |J_⋆| ≤ 1. ∎ [proved, conditional on the published [BMM25] Lemmas 2 and 12
exactly as [WN] Lemma 5.4 is; the signs themselves use only [BMM25, Lemma 12]]

*Remarks.* (1) Components touching ∂D are handled inside Lemma 2.1(iii): no case distinction is needed, because the
local pieces lie in P ⊂ D°, and the gluing lemma compares the two global sets through their common part outside int P,
which contains all their points on ∂D. For instance, for ES at k = d − 1, if the two local sheets belong to two components
of Y_− of which one touches ∂D, the merged component touches ∂D and the count drops by 1; if both touch ∂D, it does not
change. Both are ≥ −1. (2) The signs are those of the plan (Step 1), with one precision: at k = 0 the excursion count does
not change (a hole is filled), and for d = 2 the level-set count at a saddle can change by −1, 0 or +1.
(3) Only the first row, and |J_⋆| ≤ 1, are needed for parts (b) and (c) of Theorem M (§5.2).

### 2.5 No ties, and the pathwise Morse inequality

**Lemma 2.5 (two-point non-degeneracy).** Assume (H′). For x ≠ y the Gaussian vector (F(x), ∇F(x), F(y), ∇F(y)) ∈ ℝ^{2d+2}
is non-degenerate. Consequently, for every compact set K ⊂ {(x, y) ∈ ℝ^d × ℝ^d : x ≠ y}, its covariance is ≥ λ_K I for
some λ_K > 0.

*Proof.* A linear combination c_0F(x) + c·∇F(x) + c_0′F(y) + c′·∇F(y) equals W(h), h(z) := c_0q(x−z) + c·∇q(x−z) +
c_0′q(y−z) + c′·∇q(y−z), whose variance is ‖h‖₂². With f̂(ξ) := ∫f(z)e^{−iξ·z}dz on L² (Plancherel) and since
∂_jq ∈ L² with (∂_jq)^(η) = iη_j q̂(η), ĥ(ξ) = q̂(−ξ)P(ξ), P(ξ) := e^{−iξ·x}(c_0 − ic·ξ) + e^{−iξ·y}(c_0′ − ic′·ξ). If
‖h‖₂ = 0, then P = 0 a.e. on {ξ : q̂(−ξ) ≠ 0}, a set of positive measure [LR, Lemma 4.1′(a)]; P is real-analytic, so
P ≡ 0. Put w := y − x ≠ 0. For ξ_0 ⊥ w and s ∈ ℝ, multiplying P(ξ_0 + sw) = 0 by e^{i(ξ_0+sw)·y} and using ξ_0·w = 0 gives
e^{is|w|²}(α + βs) = −(α′ + β′s) with α = c_0 − ic·ξ_0, β = −ic·w, α′ = c_0′ − ic′·ξ_0, β′ = −ic′·w.
If (α, β) ≠ (0, 0), then e^{is|w|²} would equal a rational
function of s for all but at most one s; a rational function has a limit in ℂ ∪ {∞} as s → ∞, and e^{is|w|²} has none.
So α = β = 0, hence α′ = β′ = 0. As c_0, c are real, α = 0 for all ξ_0 ⊥ w gives c_0 = 0 and c·ξ_0 = 0 for ξ_0 ⊥ w, and
β = 0 gives c·w = 0; so c = 0. Likewise c_0′ = 0, c′ = 0. The covariance is continuous in (x, y), so its smallest
eigenvalue has a positive minimum on K. ∎ [proved]

**Lemma 2.6 (no ties).** Assume (H′) and let D be a closed box. Almost surely, no two distinct stratified critical points
of F in D (of any strata, vertices included) have the same value.

*Proof.* Fix two strata f, f′ of D (possibly equal), of dimensions m, m′, and n ∈ ℕ. Identify aff(f) ≅ ℝ^m, aff(f′) ≅ ℝ^{m′}
by affine isometries, and let U_n := {(x, y) ∈ aff(f) × aff(f′) : |x − y| > 1/(2n), dist(x, f̄) < 1, dist(y, f̄′) < 1}
(bounded, open) and K_n := {(x, y) ∈ f̄ × f̄′ : |x − y| ≥ 1/n} (compact, ⊂ U_n). Consider

  Y(x, y) := (∇_fF(x), ∇_{f′}F(y), F(x) − F(y)) ∈ ℝ^{m+m′+1}, (x, y) ∈ U_n

(∇_f := 0 if m = 0). Y has C¹ paths (F ∈ C²). Y(x, y) = A·(F(x), ∇F(x), F(y), ∇F(y)) for a fixed linear map A of full
rank m + m′ + 1 (its rows select tangential derivatives and the difference of values, which are linearly independent). On
the compact closure of U_n, which lies in {|x − y| ≥ 1/(2n)}, Lemma 2.5 gives Cov ≥ λ I, so Cov Y ≥ λ s_min(A)² I and Y(x, y)
has a density bounded by a constant D_0, uniformly. Since m + m′ < m + m′ + 1, [WN, Lemma 6.1] shows that a.s. Y has no zero
in K_n. A pair x ∈ f, y ∈ f′ of stratified critical points with |x − y| ≥ 1/n and F(x) = F(y) would be such a zero. Take the
union over n and over the finitely many pairs of strata. ∎ [proved]

**Lemma 2.7 (genericity in a height window).** Assume (H′), let D be a closed box, ℓ ∈ ℝ and δ > 0. Almost surely: ℓ and
ℓ + δ are not values of stratified critical points of F in D; the stratified critical points of F in D with values in
[ℓ, ℓ + δ] are finitely many, strongly non-degenerate, and have pairwise distinct values in (ℓ, ℓ + δ).

*Proof.* [WN, Cor 6.3] with Φ := F (locally C^{2,γ′}, Cov(F, ∇F) ≥ λ_0 I by [LR, Lemma 4.1′]), ψ :≡ 1, χ :≡ 0 (allowed: it
is C^∞, 0 ≤ χ ≤ 1 and vanishes off any small closed box B ⊂ D°), s_0 := −δ, t := 0, at the level ℓ. Then γ_s = F + s,
whose level-ℓ stratified critical points are the stratified critical points of F with value ℓ − s; s ∈ I = [−δ, 0] iff
the value lies in [ℓ, ℓ + δ]. Part (a) of Cor 6.3 says that h_{s_0} = F − δ and h_t = F are ℓ-regular, i.e. ℓ + δ and ℓ are
not stratified critical values; part (b) gives finiteness, s ∈ I°, and strong non-degeneracy (γ_s and F have the same
derivatives). Distinct values: Lemma 2.6. ∎ [proved]

**Proposition 2.8 (pathwise Morse inequalities).** Assume (H′). Fix R > 0, ℓ ∈ ℝ, δ > 0, and let

- M_k := #{x ∈ Q_R : ∇F(x) = 0, ind ∇²F(x) = k, F(x) ∈ (ℓ, ℓ + δ)} (k = 0, …, d);
- B := #{stratified critical points of F on ∂Q̄_R (faces of dimension ≤ d − 1, vertices included) with value in (ℓ, ℓ+δ)}.

Then almost surely

  N_ES(R; ℓ) − N_ES(R; ℓ + δ) = Σ_x J_ES(x) ≥ M_d − M_{d−1} − B,
  N_LS(R; ℓ) − N_LS(R; ℓ + δ) = Σ_x J_LS(x) ≥ M_d − M_{d−1} − M_0 − B,

where x runs over the stratified critical points of F in Q̄_R with value in (ℓ, ℓ+δ), and J_⋆(x) is the jump of the count
when the level decreases through F(x). In particular, for both counts,

  N_⋆(R; ℓ) − N_⋆(R; ℓ + δ) ≥ M_d − Σ_{k<d} M_k − B.  (2.1)

*Proof.* Work on the event of Lemma 2.7 for D := Q̄_R. Let v_1 < ⋯ < v_n be the values in (ℓ, ℓ+δ), attained by single
stratified critical points x_1, …, x_n; put v_0 := ℓ, v_{n+1} := ℓ + δ. By Morse continuity (§1.2), t ↦ N_⋆(Q̄_R; F; t) is
constant on [v_0, v_1), on each (v_i, v_{i+1}), and on (v_n, v_{n+1}]. Fix i and θ_0 := ½min(v_i − v_{i−1}, v_{i+1} − v_i).
- If x_i ∈ Q_R, then (H_v) holds for g := F, v := v_i (F ∈ C²(ℝ^d), x_i non-degenerate), and Lemma 2.4 gives
  N(v_i − θ) − N(v_i + θ) = J_⋆(x_i) for 0 < θ ≤ θ_0, with the bounds of its table.
- If x_i ∈ ∂Q̄_R, [WN, Lemma 5.4] (level v_i, its k :≡ 1, r = 1, x_i strongly non-degenerate) gives
  |N(v_i − κ) − N(v_i + κ)| ≤ 1 for small κ > 0.
Telescoping over the n values gives the identities, and the bounds of Lemma 2.4 (J_ES ≥ 1{k=d} − 1{k=d−1},
J_LS ≥ 1{k=d} − 1{k=d−1} − 1{k=0}, J ≥ −1 on the boundary) give the inequalities. (2.1) follows since M_k ≥ 0. ∎ [proved]

## 3. Step 2: Kac–Rice with heights and indices, and the boundary term

### 3.1 The cited theorems (checked against the text of [AW09])

**[AW09, Theorem 6.2] (Rice formula for the expectation).** *Let Z : U → ℝ^d be a random field, U an open subset of ℝ^d
and u ∈ ℝ^d a fixed point. Assume that: (i) Z is Gaussian, (ii) almost surely the function t ↦ Z(t) is of class C¹,
(iii) for each t ∈ U, Z(t) has a non degenerate distribution (i.e. Var(Z(t)) ≻ 0), (iv) P{∃ t ∈ U, Z(t) = u,
det(Z′(t)) = 0} = 0. Then, for every Borel set B contained in U, one has
E(N_u(Z, B)) = ∫_B E(|det(Z′(t))| | Z(t) = u) p_{Z(t)}(u) dt. If B is compact, both sides are finite.*

**[AW09, Theorem 6.4] (expected number of weighted roots).** *Let Z be a random field that verifies the hypotheses of
Theorem 6.2. Assume that for each t ∈ U one has another random field Y^t : W → ℝ^n, where W is some topological space,
verifying the following conditions: a) Y^t(w) is a measurable function of (ω, t, w) and almost surely, (t, w) ↦ Y^t(w) is
continuous. b) For each t ∈ U the random process (s, w) ↦ (Z(s), Y^t(w)) defined on U × W is Gaussian. Moreover, assume
that g : U × C(W, ℝ^n) → ℝ is a bounded function, which is continuous when one puts on C(W, ℝ^n) the topology of uniform
convergence on compact sets. Then, for each compact subset I of U, one has
E(Σ_{t∈I, Z(t)=u} g(t, Y^t)) = ∫_I E(|det(Z′(t))| g(t, Y^t) | Z(t) = u) p_{Z(t)}(u) dt.*

The conditional expectations are Gaussian regressions [AW09, Ch. 6]; when (Z′(t), Y^t) is independent of Z(t) they are
plain expectations. The passage from continuous weights to the indicator of an index and a height window, by monotone
approximation, is the one written out in Azaïs–Delmas [AD22, §3 and Appendix A] for isotropic fields; isotropy is not
used in that step.

### 3.2 Covariances at a point

**Lemma 3.1.** Assume (H′). Then E F(0)∂_kF(0) = 0, E ∂_kF(0)∂_i∂_jF(0) = 0 and E F(0)∂_i∂_jF(0) = −Λ_{ij} for all
i, j, k. Hence:
- (i) ∇F(0) is independent of (F(0), ∇²F(0));
- (ii) Z = ∇²F(0) + (F(0)/σ²)Λ is independent of (F(0), ∇F(0));
- (iii) given F(0) = u and ∇F(0) = 0 (Gaussian regression), ∇²F(0) has the law of H_u = −(u/σ²)Λ + Z.
By stationarity the same holds at every point x.

*Proof.* ∂^γF(0) = W((∂^γq)(−·)) for |γ| ≤ 2 [LR, Lemma 4.1′(b)], so E ∂^γF(0)∂^{γ′}F(0) = ⟨∂^γq, ∂^{γ′}q⟩. Since
∂^γq ∈ L² for |γ| ≤ 3, Plancherel gives ⟨∂^γq, ∂^{γ′}q⟩ = (2π)^{−d}∫(iξ)^γ\overline{(iξ)^{γ′}}|q̂(ξ)|²dξ, the integrand being
a product of two L² functions. As q is real, |q̂(−ξ)| = |q̂(ξ)|, so the integral vanishes when |γ| + |γ′| is odd; this
gives the first two identities. For γ = e_i + e_j, γ′ = 0 the integrand is −ξ_iξ_j|q̂|², and
(2π)^{−d}∫ξ_iξ_j|q̂|² = ⟨∂_iq, ∂_jq⟩ = Λ_{ij}. (i): uncorrelated coordinates of a Gaussian vector are independent.
(ii): Cov(Z_{ij}, F(0)) = −Λ_{ij} + Λ_{ij}σ²/σ² = 0 and Cov(Z_{ij}, ∂_kF(0)) = 0. (iii): ∇²F(0) = Z − (F(0)/σ²)Λ with Z
independent of (F(0), ∇F(0)). ∎ [proved]

### 3.3 The Kac–Rice formula with heights and indices

**Lemma 3.2.** Assume (H′). For every bounded open set O ⊂ ℝ^d, every interval I ⊂ ℝ (open, closed or half-open) and
k ∈ {0, …, d},

  E #{x ∈ O : ∇F(x) = 0, ind ∇²F(x) = k, F(x) ∈ I} = |O| ∫_I p_k(u) du < ∞.

Moreover Σ_{k=0}^d p_k(u) = φ_Λ(0)φ_σ(u)E|det H_u| ≤ C(1+|u|)^dφ_σ(u). In particular, with M_k as in Prop 2.8,
E M_k = (2R)^d∫_ℓ^{ℓ+δ}p_k(u)du.

*Proof.* 1. *Hypotheses of [AW09, Thm 6.2]* for Z := ∇F on U := ℝ^d at u := 0: (i) Gaussian; (ii) C¹ paths (F is C²);
(iii) Var ∇F(t) = Λ ≻ 0; (iv) for each compact box K, [WN, Lemma 6.2] (n = n′ = d, ∇F has C^{1,γ′} paths, the density of
∇F(t) is ≤ φ_Λ(0)) shows that a.s. ∇F has no zero in K with det ∇²F = 0; take a countable union of boxes.

2. *Weights.* Take W := {w_0} (a point), Y^t(w_0) := (F(t), ∇²F(t)) ∈ ℝ × Sym_d ≅ ℝ^n, n = 1 + d(d+1)/2, and
g(t, y) := w(y(w_0)) with w : ℝ^n → [0, 1] continuous. Condition a): Y^t is continuous in t. Condition b): (∇F(s), Y^t)
is a jointly Gaussian family (all are W(·) of L² functions). g is bounded and continuous. So for every compact I′ ⊂ ℝ^d,

  E Σ_{t∈I′, ∇F(t)=0} w(F(t), ∇²F(t)) = ∫_{I′} E(|det ∇²F(t)| w(F(t), ∇²F(t)) | ∇F(t) = 0) φ_Λ(0) dt
   = |I′| φ_Λ(0) E[|det ∇²F(0)| w(F(0), ∇²F(0))],

by Lemma 3.1(i) and stationarity.

3. *Indicators.* Let I be open and O_k(I) := {(s, H) : s ∈ I, det H ≠ 0, ind H = k}, an open subset of ℝ × Sym_d
(eigenvalues depend continuously on H). The continuous functions w_m(y) := min(1, m·dist(y, O_k(I)^c)) increase to
1_{O_k(I)}. By monotone convergence on both sides of step 2, and since a.s. every critical point is non-degenerate (step 1),

  E #{t ∈ I′ : ∇F(t) = 0, ind ∇²F(t) = k, F(t) ∈ I} = |I′| φ_Λ(0) E[|det ∇²F(0)| 1{F(0) ∈ I, ind ∇²F(0) = k}].

Write ∇²F(0) = H_{F(0)} with F(0) ~ N(0, σ²) independent of Z (Lemma 3.1(ii)), and use Fubini: the right side is
|I′|∫_I φ_Λ(0)φ_σ(u)E[|det H_u| 1{ind H_u = k}]du = |I′|∫_I p_k (on {det H_u = 0} the integrand vanishes).

4. *Endpoints, open sets.* A.s. no critical point of F has a given value a ∈ ℝ: [WN, Lemma 6.1] applied on compact boxes to
Y := (∇F, F − a) (n = d < n′ = d + 1, C¹ paths, density ≤ (2πλ_0)^{−(d+1)/2} since Cov(F, ∇F) ≥ λ_0 I [LR, Lemma 4.1′(c)]).
So the formula for I° extends to every interval I with the same interior. For O: the compact sets
I′_j := {x ∈ O : dist(x, O^c) ≥ 1/j} increase to O, and monotone convergence gives the formula on O.

5. *Bound.* |det H_u| ≤ ‖H_u‖^d ≤ (|u|λ_max/σ² + ‖Z‖)^d, and E‖Z‖^d < ∞. ∎ [proved]

### 3.4 The boundary term

**Lemma 3.3.** Assume (H′). There is C_∂ = C_∂(d, λ_0, Λ_0) such that for R ≥ 1, ℓ ∈ ℝ and δ > 0, the variable B of
Prop 2.8 satisfies E B ≤ C_∂(1 + |ℓ| + δ)^{d−1}R^{d−1}δ.

*Proof.* Apply [LV, Prop 3.1 and Lemma 3.3] on Λ := Q̄_R (a closed cube of side 2R ≥ 1) at the level ℓ, with
u_0 :≡ 0 and u_1 :≡ −δ; so k ≡ −δ, u_θ ≡ −θδ and γ_θ = F − θδ. This is the case "u_0 constant" of [LV, Remark 3.4], i.e.
literally [WN, Lemma 7.2] with Φ := F (centred, locally C^{2,γ′}, λ_0 I ≤ Cov(F, ∇F) ≤ Λ_0 I, Var∂_a∂_bF ≤ Λ_0),
ψ :≡ −δ ∈ C³, χ :≡ 0. For a face f of dimension m ∈ {1, …, d−1}, a stratified critical point x ∈ f of F with value in
(ℓ, ℓ + δ) gives exactly one event (θ, x) = ((F(x) − ℓ)/δ, x) ∈ (0, 1) × f with γ_θ(x) = ℓ, ∇_fγ_θ(x) = 0. So

  E #{x ∈ f : ∇_fF(x) = 0, F(x) ∈ (ℓ, ℓ+δ)} ≤ C(m, λ_0, Λ_0)∫_0^1∫_f δ(1 + |ℓ| + 2θδ)^m dσ_f dθ
   ≤ C(m, λ_0, Λ_0)δ(1 + |ℓ| + 2δ)^m(2R)^m.

For a vertex v, E 1{F(v) ∈ (ℓ, ℓ+δ)} ≤ (2πσ²)^{−1/2}δ ≤ (2πλ_0)^{−1/2}δ. Sum over the C(d, m)2^{d−m} faces of dimension
m ≤ d − 1, and use R ≥ 1. ∎ [proved]

The factor δ matters: it makes the boundary error proportional to the height window, which is what removes the restriction
α < 2 in Theorem 5.4.

## 4. Step 3: the conditional Hessian and the bounds of (b)

Constants (all depend only on q): μ := λ_min/σ², M := λ_max/σ², and τ² := the largest eigenvalue of the covariance matrix
of the vector (Z_{ij})_{1≤i,j≤d} ∈ ℝ^{d²}. Writing this vector as Σ^{1/2}G with G standard Gaussian in ℝ^{d²},
‖Z‖ ≤ ‖Z‖_F ≤ τ|G|, and E e^{|G|²/4} = 2^{d²/2}, so

  P(‖Z‖ ≥ r) ≤ 2^{d²/2} e^{−r²/(4τ²)} (r > 0)  (4.1)

(if τ = 0 the left side is 0). Also m_{2d} := E‖Z‖^{2d} < ∞.

**Lemma 4.1 (high levels).** Let u_1 ≥ 1 be such that 2^{d²/2}e^{−u_1²μ²/(16τ²)} ≤ 1/2. For u ≥ u_1:
- (i) p_d(u) ≥ c_1 u^d φ_σ(u), with c_1 := φ_Λ(0)(μ/2)^d/2;
- (ii) Σ_{k<d} p_k(u) ≤ C_2(1+u)^d e^{−c_2u²} φ_σ(u), with c_2 := μ²/(8τ²) (any c_2 > 0 if τ = 0) and
  C_2 := φ_Λ(0)2^{d²/4}2^d(M^d + m_{2d}^{1/2}).
In particular p_0(u) + p_{d−1}(u) ≤ C_2(1+u)^de^{−c_2u²}φ_σ(u). No isotropy is used.

*Proof.* For u > 0, −(u/σ²)Λ ≤ −uμ I, so H_u ≤ (−uμ + ‖Z‖)I.
(i) On {‖Z‖ < uμ/2}, H_u < −(uμ/2)I: ind H_u = d and |det H_u| ≥ (uμ/2)^d. By (4.1), this event has probability ≥ 1/2
for u ≥ u_1. So E[|det H_u|1{ind H_u = d}] ≥ (uμ/2)^d/2.
(ii) If ind H_u < d, H_u has an eigenvalue ≥ 0, so some unit e has eᵀZe ≥ (u/σ²)eᵀΛe ≥ uμ, whence ‖Z‖ ≥ uμ. Also
|det H_u| ≤ ‖H_u‖^d ≤ (uM + ‖Z‖)^d. By Cauchy–Schwarz and (4.1),
E[|det H_u|1{ind H_u < d}] ≤ (E(uM + ‖Z‖)^{2d})^{1/2}P(‖Z‖ ≥ uμ)^{1/2} ≤ 2^d(M^du^d + m_{2d}^{1/2})·2^{d²/4}e^{−u²μ²/(8τ²)},
using (a + b)^{2d} ≤ 2^{2d−1}(a^{2d} + b^{2d}). Multiply by φ_Λ(0)φ_σ(u). ∎ [proved]

**Corollary 4.2.** Let ℓ_0 ≥ u_1 be such that C_2(1+u)^de^{−c_2u²} ≤ (c_1/2)u^d for u ≥ ℓ_0. Then for u ≥ ℓ_0,

  p_d(u) − Σ_{k<d}p_k(u) ≥ (c_1/2) u^d φ_σ(u).

ℓ_0 depends only on q (through d, σ², Λ and the law of Z). ∎ [proved]

## 5. Assembly of (a)–(c), and the extension to 2 ≤ α < d

### 5.1 Part (a)

**Theorem 5.1 (Morse inequalities, finite R).** Assume (H′). For R ≥ 1, ℓ ∈ ℝ and δ > 0,

  E N_ES(R; ℓ) − E N_ES(R; ℓ+δ) ≥ (2R)^d∫_ℓ^{ℓ+δ}(p_d − p_{d−1}) − C_∂(1+|ℓ|+δ)^{d−1}R^{d−1}δ,
  E N_LS(R; ℓ) − E N_LS(R; ℓ+δ) ≥ (2R)^d∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − p_0) − C_∂(1+|ℓ|+δ)^{d−1}R^{d−1}δ,

and both hold with p_d − Σ_{k<d}p_k in the integrand. Dividing by (2R)^d and letting R → ∞:

  ν_ES(ℓ) − ν_ES(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1}),  ν_LS(ℓ) − ν_LS(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − p_0).

*Proof.* E N_⋆(R; t) < ∞ for every t [LV, Lemma 4.2]. Take expectations in Prop 2.8; E M_k is given by Lemma 3.2 (with
O := Q_R, I := (ℓ, ℓ+δ)), E B is bounded by Lemma 3.3. The limit is the definition of ν_⋆ (§1.1). ∎ [proved]

### 5.2 Part (b)

**Theorem 5.2.** Assume (H′), let ℓ_0 be as in Corollary 4.2 and put c_ℓ := (c_1/2)ℓ^dφ_σ(ℓ + 1) for ℓ ≥ ℓ_0.
- (i) For ⋆ ∈ {ES, LS}, ℓ ≥ ℓ_0 and 0 < δ ≤ 1: ν_⋆(ℓ + δ) − ν_⋆(ℓ) ≤ −c_ℓδ. Hence D⁺ν_⋆(ℓ) ≤ −c_ℓ < 0 and ν_⋆ is
  strictly decreasing on [ℓ_0, ∞).
- (ii) ν_LS(−ℓ) = ν_LS(ℓ) for all ℓ, so for ℓ ≤ −ℓ_0 and 0 < δ ≤ 1, ν_LS(ℓ) − ν_LS(ℓ − δ) ≥ c_{−ℓ}δ, and
  D₋ν_LS(ℓ) ≥ c_{−ℓ} > 0.
- (iii) (finite R) There is R_1(ℓ) such that for R ≥ R_1(ℓ) and 0 < δ ≤ 1:
  E N_⋆(R; ℓ) − E N_⋆(R; ℓ+δ) ≥ (c_ℓ/2)(2R)^dδ (ℓ ≥ ℓ_0, both counts), and
  E N_LS(R; ℓ) − E N_LS(R; ℓ−δ) ≥ (c_{−ℓ}/2)(2R)^dδ (ℓ ≤ −ℓ_0).
- (iv) The bounds on p_d, p_0 + p_{d−1} of Lemma 4.1 hold for u ≥ u_0 := u_1.

*Proof.* (i) For u ∈ [ℓ, ℓ+δ] ⊂ [ℓ_0, ∞), Corollary 4.2 gives p_d − Σ_{k<d}p_k ≥ (c_1/2)u^dφ_σ(u) ≥ c_ℓ (u ≥ ℓ, and
φ_σ is decreasing on [0, ∞) with u ≤ ℓ + 1). Integrate and use Theorem 5.1 (crude form). Strict decrease: for
ℓ_0 ≤ a < b, split [a, b] into steps of length ≤ 1.
(ii) −F has the law of F (centred Gaussian), and N_LS(R; ℓ)(F) = N_LS(R; −ℓ)(−F) since {F = ℓ} = {−F = −ℓ}. So
E N_LS(R; ℓ) = E N_LS(R; −ℓ) and ν_LS is even. Then ν_LS(ℓ) − ν_LS(ℓ−δ) = ν_LS(−ℓ) − ν_LS(−ℓ+δ) ≥ c_{−ℓ}δ by (i).
(iii) By Theorem 5.1, for ℓ ≥ ℓ_0 and δ ≤ 1, the difference is ≥ (2R)^dc_ℓδ − C_∂(2+|ℓ|)^{d−1}R^{d−1}δ, which is
≥ (c_ℓ/2)(2R)^dδ once R ≥ R_1(ℓ) := max(1, 2C_∂(2+|ℓ|)^{d−1}/(2^dc_{|ℓ|})). The LS statement at ℓ ≤ −ℓ_0 follows from
E N_LS(R; t) = E N_LS(R; −t) (proof of (ii)) and the case −ℓ ≥ ℓ_0, with R_1(ℓ) = R_1(−ℓ). ∎ [proved]

### 5.3 Part (c): the variance at explicit levels, from item (9)

**Invoked statement (sheet item (9) = [LV, Theorem S(a), (c), (d)], verified with audit fixes F1–F3).** *Let d ≥ 2 and
F = q∗W with q ∈ C³ real, q ≢ 0, |∂^γq(x)| ≤ A(1+|x|)^{−β} for |γ| ≤ 3, β > d/2. Assume
K(x) = |x|^{−α}L(|x|)(Θ(x/|x|) + o(1)) (|x| → ∞) with 0 < α < min(2, d), L slowly varying and Θ continuous and positive on
the unit sphere. For ⋆ ∈ {LS, ES}: at every level ℓ with D⁺ν_⋆(ℓ) < 0, D₊ν_⋆(ℓ) > 0, D⁻ν_⋆(ℓ) < 0 or D₋ν_⋆(ℓ) > 0,
there are c > 0 and R_0 with Var N_⋆(R) ≥ cR^{2d−α}L(R) for R ≥ R_0. If moreover q ∈ C⁴ with the same decay for
|γ| ≤ 4, and the support of |q̂(ξ)|²dξ contains a non-empty open set, then Var N_⋆(R) ≍ R^{2d−α}L(R) at these levels.
For q = (1+|x|²)^{−β/2} with d/2 < β < d/2 + 1 all hypotheses hold with α = 2β − d and L ≡ 1.*

**Theorem 5.3 (= Theorem M(c)).** Assume the hypotheses of item (9) (with α < min(2, d)), and let ℓ_0 = ℓ_0(q) be as in
Corollary 4.2. Then there are c(ℓ) > 0 and R_0(ℓ) such that Var N_⋆(R; ℓ) ≥ c(ℓ)R^{2d−α}L(R) for R ≥ R_0(ℓ) in each of
the cases: ⋆ = ES, ℓ ≥ ℓ_0; ⋆ = LS, |ℓ| ≥ ℓ_0; and for the number N_≤(R; ℓ) of components of {F ≤ ℓ} contained in Q_R,
ℓ ≤ −ℓ_0. Under the additional hypotheses of (9) (q ∈ C⁴ with decay to order 4, and the spectral support condition),
Var ≍ R^{2d−α}L(R) in all these cases; for q = (1+|x|²)^{−β/2}, d/2 < β < d/2 + 1, Var ≍ R^{3d−2β}.

*Proof.* Item (9)'s hypotheses on q are (H′) plus (RV), so Theorem 5.2 applies. ES or LS at ℓ ≥ ℓ_0: D⁺ν_⋆(ℓ) < 0
(Theorem 5.2(i)), one of the four Dini conditions of (9). LS at ℓ ≤ −ℓ_0: D₋ν_LS(ℓ) > 0 (Theorem 5.2(ii)). {F ≤ ℓ} with
ℓ ≤ −ℓ_0: N_≤(R; ℓ)(F) = N_ES(R; −ℓ)(−F), and −F has the law of F, so Var N_≤(R; ℓ) = Var N_ES(R; −ℓ), and −ℓ ≥ ℓ_0. The
upper bound and the example are the last two sentences of (9). ∎ [proved, conditional on item (9) as verified]

What is new here relative to (9) is only the identification of explicit levels; Theorem 5.4 below goes further.

### 5.4 The same levels for 2 ≤ α < d (d ≥ 3), with no sandwich

In the proof of (9) the restriction α < 2 enters in two places ([LV, §5, Remark 1]): the sandwich error R^{d−1} for the mean
count must be o(R^dσ_{κR}), and the crude derivative bounds |∂^γ(s m_T)| ≤ C/(T^{|γ|}σ_T) must be o(1). At the levels of
Theorem 5.2, the first is not needed: Theorem 5.2(iii) compares E N_⋆ at two levels at finite R, with a boundary error
proportional to δ. The second is replaced by the sharper bound of Lemma 5.5, which uses (RV) directly.

**(RV_d).** As (RV) in (9), but with 0 < α < d instead of 0 < α < min(2, d).

Notation of [LV, §1]: fix ψ ∈ C_c^∞(ℝ^d), ψ ≥ 0, ∫ψ = 1, supp ψ ⊂ B(0, ρ_ψ); ψ_T := T^{−d}ψ(·/T); g_T := q̃∗ψ_T with
q̃ := q(−·); σ_T² := ‖g_T‖₂² = ∫∫ψ_T(x)ψ_T(y)K(x−y)dxdy; m_T := (K∗ψ_T)/σ_T²; η(κ, T) := sup_{|x|_∞≤T/κ}|m_T(x) − m_T(0)|;
|f|_2 := |f| + |∇f| + ‖∇²f‖.

**Lemma 5.5 (the low-frequency shift under (RV_d)).** Assume (H′) and (RV_d). Put I := ∫∫ψ(x)ψ(y)V(x−y)dxdy with
V(w) := |w|^{−α}Θ(w/|w|). Then 0 < I < ∞, and:
- (i) T^αL(T)^{−1}σ_T² → I; in particular σ_T → 0;
- (ii) m_T(0) → U(0)/I ∈ (0, ∞), U := V∗ψ; so λ_*σ_T ≤ |m_T(0)|σ_T ≤ λ^*σ_T for T ≥ T_0, with λ_* := U(0)/(2I),
  λ^* := 2U(0)/I;
- (iii) lim_{κ→∞}limsup_{T→∞}η(κ, T) = 0;
- (iv) for 1 ≤ |γ| ≤ 2 there are C_γ, T_γ with sup_{|x|≤T}|∂^γ(K∗ψ_T)(x)| ≤ C_γT^{−|γ|−α}L(T) for T ≥ T_γ. Hence for
  |s| = σ_T: sup_{|x|≤T}|∂^γ(s m_T)(x)| ≤ (2C_γ/I)σ_T T^{−|γ|} → 0 for T large.

*Proof.* (i)–(iii) are [LV, Prop 7.1(i)–(iii) and its consequences (LF1)–(LF3)]. Their proofs use only α < d: the
dominations are by |w|^{−α−δ} with δ ∈ (0, d − α), integrable near 0 ([LV, Remark after Prop 7.1]: "Prop 7.1(i)–(iii)
hold for every α ∈ (0,d)"). (iv): differentiating under the integral (K is bounded and continuous, ψ_T ∈ C_c^∞),
∂^γ(K∗ψ_T) = K∗∂^γψ_T, and with x = Tz, ∂^γψ_T(y) = T^{−d−|γ|}(∂^γψ)(y/T):

  ∂^γ(K∗ψ_T)(Tz) = T^{−|γ|}∫K(T(z−w))(∂^γψ)(w)dw = T^{−|γ|−α}L(T)∫τ_T(z−w)(∂^γψ)(w)dw,

with τ_T(v) := T^αL(T)^{−1}K(Tv). For |z| ≤ 1 and |w| ≤ ρ_ψ, |z − w| ≤ D := 1 + ρ_ψ, and Claim B in the proof of
[LV, Prop 7.1] (Potter's bounds; valid for α < d) gives |τ_T(v)| ≤ C_B|v|^{−α−δ} for 0 < |v| ≤ D, T ≥ T_B. So the
integral is at most ‖∂^γψ‖_∞C_B∫_{|v|≤D}|v|^{−α−δ}dv =: C_γ. Finally |s|·|∂^γ(K∗ψ_T)|/σ_T² ≤ C_γT^{−|γ|}·T^{−α}L(T)/σ_T,
and T^{−α}L(T)/σ_T = σ_T·T^{−α}L(T)/σ_T² ≤ 2σ_T/I once T^αL(T)^{−1}σ_T² ≥ I/2. ∎ [proved, conditional on [LV, Prop 7.1]
and its Claim B as verified]

**Theorem 5.4 (= Theorem M(c), extended to 0 < α < d).** Assume (H′) and (RV_d), and let ℓ_0 be as in Corollary 4.2.
For ⋆ = ES with ℓ ≥ ℓ_0, ⋆ = LS with |ℓ| ≥ ℓ_0, and for N_≤(R; ℓ) with ℓ ≤ −ℓ_0, there are c(ℓ) > 0 and R_0(ℓ) with

  Var N_⋆(R; ℓ) ≥ c(ℓ) R^{2d−α} L(R)  (R ≥ R_0(ℓ)).

If moreover q ∈ C⁴ with |∂^γq(x)| ≤ A(1+|x|)^{−β} for |γ| ≤ 4, and the support of |q̂|²dξ contains a non-empty open set,
then Var ≍ R^{2d−α}L(R) at these levels. For d ≥ 3 and q = (1+|x|²)^{−β/2} with d/2 < β < d, Var ≍ R^{3d−2β} at these
levels; for d/2 + 1 ≤ β < d (α = 2β − d ∈ [2, d)) this is outside item (9).

*Proof.* Fix the case. Let ε := +1 if ℓ ≥ ℓ_0 and ε := −1 if ⋆ = LS and ℓ ≤ −ℓ_0 (the N_≤ case reduces to ES at −ℓ as in
Theorem 5.3). By Theorem 5.2(iii), with c′ := c_{|ℓ|}/2:

  |E N_⋆(R; ℓ + εδ) − E N_⋆(R; ℓ)| ≥ c′(2R)^dδ for R ≥ R_1(ℓ), 0 < δ ≤ 1.  (5.1)

If Var N_⋆(R; ℓ) = ∞ there is nothing to prove; assume it is finite. Let κ ≥ √d, to be fixed below, T := κR, and

  s := −ε·sgn(m_T(0))·σ_T,  δ_T := |m_T(0)|σ_T,

so that s m_T(0) = −εδ_T, and λ_*σ_T ≤ δ_T ≤ λ^*σ_T for T ≥ T_0 (Lemma 5.5(ii)).

*Step 1 (Cameron–Martin).* Let U be an open cube containing Q̄_R, E := C²(Ū), and Φ := N_⋆(Q̄_R; ·; ℓ) on the set Reg of
functions ℓ-regular on Q̄_R, extended by 0 off Reg (Borel, [LV, §5 Step 1]). A.s. F and F + s m_T lie in Reg
([LV, Lemma 3.2(a)]). [LV, Cor 2.3] with φ := s g_T/σ_T² (‖φ‖₂ = |s|/σ_T = 1, q∗φ = s m_T) gives

  |E N_⋆(Q̄_R; F + s m_T; ℓ) − E N_⋆(R; ℓ)| ≤ √(e−1)·√Var N_⋆(R; ℓ).  (5.2)

*Step 2 (level shift).* N_⋆(Q̄_R; F + s m_T(0); ℓ) = N_⋆(R; ℓ + εδ_T). If δ_T ≤ 1 and R ≥ R_1(ℓ), (5.1) gives

  |E N_⋆(R; ℓ + εδ_T) − E N_⋆(R; ℓ)| ≥ c′λ_*(2R)^dσ_T.  (5.3)

*Step 3 (sensitivity).* [LV, Prop 3.1] on Λ := Q̄_R (closed cube of side 2R ≥ 1) at level ℓ with the constant
u_0 :≡ s m_T(0) and u_1 := s m_T ∈ C^∞ ([LV, Remark 3.4]); since Q̄_R ⊂ {|x|_∞ ≤ T/κ}, sup_{Q̄_R}|u_1 − u_0| ≤ σ_Tη(κ, T):

  |E N_⋆(Q̄_R; F + s m_T; ℓ) − E N_⋆(R; ℓ + εδ_T)| ≤ C_1(1 + |ℓ| + M_T)^d(2R + 2)^dσ_Tη(κ, T),  (5.4)

with M_T := max(|s m_T(0)|, sup_{Q̄_R}|s m_T|_2). On Q̄_R ⊂ {|x| ≤ √dR} ⊂ {|x| ≤ T}: |s m_T| ≤ σ_T(λ^* + η(κ, T)), and the
derivatives are ≤ (2C_γ/I)σ_TT^{−|γ|} (Lemma 5.5(iv)). As σ_T → 0, M_T ≤ M_* := 2 + λ^* once T is large and η(κ, T) ≤ 1.

*Step 4 (conclusion).* Put C_6 := 4^dC_1(1+|ℓ|+M_*)^d (note 2R + 2 ≤ 4R). By Lemma 5.5(iii) fix κ ≥ √d with
limsup_{T→∞}η(κ, T) < min(1, c′λ_*2^d/(2C_6)). Then for R large (so that T = κR ≥ T_0, T_γ; η(κ, κR) ≤ that bound;
δ_{κR} ≤ λ^*σ_{κR} ≤ 1; M_{κR} ≤ M_*; R ≥ R_1(ℓ)), (5.2)–(5.4) give

  √(e−1)·√Var N_⋆(R; ℓ) ≥ c′λ_*(2R)^dσ_T − C_6R^dσ_Tη(κ, T) ≥ (c′λ_*/2)(2R)^dσ_{κR}.

By Lemma 5.5(i), σ²_{κR} ≥ (I/2)(κR)^{−α}L(κR) ≥ (I/4)κ^{−α}R^{−α}L(R) for R large (L(κR)/L(R) → 1). Hence
Var N_⋆(R; ℓ) ≥ (c′λ_*)²4^d I κ^{−α}/(16(e−1)) · R^{2d−α}L(R).

*Upper bound.* The proof of [LV, Prop 8.1] uses α < d only (Karamata's theorem with d − 1 − α > −1, and
R^{d−α}L(R) → ∞): [BMM25, Theorem 4] under [BMM25, Assumption 1], checked in [LV, Prop 8.1] from q ∈ C⁴, the decay to
order 4 and the spectral condition, gives Var N_⋆ ≤ cR^d∫_{Λ_{4R}}K̃ ≤ CR^{2d−α}L(R) (side-2R cube).

*Example.* [LV, Prop 7.2] holds for d/2 < β < d: (i) and (iii) do not involve β, and in (ii) c_{d,β} < ∞ needs exactly
β < d (integrability at w = 0, −e_1) and 2β > d (at ∞). So (RV_d) holds with α = 2β − d ∈ (0, d), L ≡ 1, Θ ≡ c_{d,β}, K is
radial and positive, and [BMM25, Corollary 2(1)] (index α ∈ (0, d)) applies directly for the upper bound. ∎
[proved, conditional on the verified [LV] statements cited and on [BMM25, Thm 4 / Cor 2(1)] as in item (9)]

*Remarks.* (1) For d = 2, (RV_d) is (RV), and Theorem 5.4 adds nothing to Theorem 5.3. For d ≥ 3, it covers 2 ≤ α < d at
the levels |ℓ| ≥ ℓ_0 (LS) and ℓ ≥ ℓ_0 (ES), a case listed as "Not covered" in (9). (2) The only inputs of Step 2 are
Theorem 5.2(iii), i.e. Prop 2.8 (two jump signs: +1 at local maxima and |J| ≤ 1 elsewhere), Lemma 3.2, Lemma 3.3 and
Lemma 4.1; no superadditivity, no ν_⋆ and no sandwich are used.

## 6. Optional parts

### 6.1 Part (d): an explicit threshold (no isotropy needed)

Let s² := E‖Z‖_F² = Σ_{i,j}Var Z_{ij} (Frobenius norm), μ = λ_min/σ², M = λ_max/σ² as in §4, and

  ℓ_* := (s/μ)·max(2√2, (2^{d+1}(1 + M/μ)^d(2d−1)!!)^{1/(2d)}).

**Proposition 6.1.** Assume (H′). For every u > ℓ_*, p_d(u) > Σ_{k<d}p_k(u). The functions p_k are continuous. Hence all
conclusions of Theorems 5.2–5.4 hold with ℓ_0 replaced by any ℓ > ℓ_*, with c_ℓ := min_{[ℓ, ℓ+1]}(p_d − Σ_{k<d}p_k) > 0;
in particular ν_ES and ν_LS are strictly decreasing on [ℓ_*, ∞), D⁺ν_⋆(ℓ) < 0 for ℓ > ℓ_*, and D₋ν_LS(ℓ) > 0 for ℓ < −ℓ_*.

*Proof.* Let u > 0 and r := uμ. On {‖Z‖ < r/2}, |det H_u| ≥ (r/2)^d and ind H_u = d (§4). On {ind H_u < d}, ‖Z‖ ≥ r,
so u ≤ ‖Z‖/μ and |det H_u| ≤ (uM + ‖Z‖)^d ≤ (1 + M/μ)^d‖Z‖^d. Moreover ‖Z‖ ≤ ‖Z‖_F, and ‖Z‖_F² = Σ_i w_ig_i² with g_i
i.i.d. standard and w_i ≥ 0 the eigenvalues of the covariance of vec Z, Σw_i = s²; by Jensen,
E‖Z‖_F^{2d} ≤ s^{2d}E g^{2d} = (2d−1)!!s^{2d}. So, with Markov's inequality,

  E[|det H_u|1{ind H_u = d}] − E[|det H_u|1{ind H_u < d}] ≥ (r/2)^d(1 − 4s²/r²) − (1 + M/μ)^d(2d−1)!!s^{2d}r^{−d}.

With ρ := r/s, the right side is s^d[(ρ/2)^d(1 − 4/ρ²) − (1+M/μ)^d(2d−1)!!ρ^{−d}], which is > 0 if ρ ≥ 2√2 and
ρ^{2d} > 2^{d+1}(1+M/μ)^d(2d−1)!!, i.e. if u > ℓ_*. Multiply by φ_Λ(0)φ_σ(u) > 0. Continuity: for every ω,
u ↦ |det H_u|1{ind H_u = k} is continuous (where det H_u ≠ 0 the index is locally constant; where det H_u = 0 both
one-sided values tend to 0), and it is dominated by (|u|M + ‖Z‖)^d on compacts. The rest is the proof of Theorems 5.2–5.4
with Corollary 4.2 replaced by this positivity on [ℓ, ℓ + 1]. ∎ [proved]

*Isotropic case.* If K(x) = k(|x|²) with k(0) = 1, then σ² = 1, Λ = −2k′(0)I, E ∂_i∂_jF ∂_k∂_lF = 4k″(0)(δ_{ij}δ_{kl} +
δ_{ik}δ_{jl} + δ_{il}δ_{jk}), so μ = M = −2k′(0), Var Z_{ii} = 12k″(0) − 4k′(0)², Var Z_{ij} = 4k″(0) (i ≠ j), and

  ℓ_*^{iso} = (√(d(d+2)k″(0) − dk′(0)²)/|k′(0)|) · 2(2·(2d−1)!!)^{1/(2d)}

(the second term of the max is the larger one for d ≥ 2). For the Bargmann–Fock field (k(t) = e^{−t/2}) in d = 2 this gives
ℓ_* ≈ 7.7, far from the planar isotropic threshold √2/λ = √2 of [BMM18, Corollary 1.19] (and 1.03 of [BMM20, Prop 2.21]).
No optimisation was attempted.

### 6.2 Part (e): balls

D_R := B̄(0, R), stratified by B(0, R) and the sphere S_R; N^∘_⋆(R; ℓ) := the number of components of X_⋆(F; ℓ) contained in
the open ball B(0, R). Stratified critical points, ℓ-regularity and strong non-degeneracy on D_R are as in [LR, §8].

**Theorem 6.2 (balls).** Assume (H′).
- (i) For R ≥ 1, ℓ ∈ ℝ, δ > 0: E N^∘_⋆(R; ℓ) − E N^∘_⋆(R; ℓ+δ) ≥ |B_R|∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − 1{⋆ = LS}p_0)
  − C(d, λ_0, Λ_0)(1+|ℓ|+δ)^{d−1}R^{d−1}δ, and the same with p_d − Σ_{k<d}p_k.
- (ii) For ℓ ≥ ℓ_0 (both counts) and ℓ ≤ −ℓ_0 (LS, level ℓ − δ instead of ℓ + δ) the conclusion of Theorem 5.2(iii)
  holds with (2R)^d replaced by |B_R|.
- (iii) Under (RV_d), the conclusion of Theorem 5.4 (lower bound) holds for N^∘_⋆(R; ℓ) at the same levels:
  Var N^∘_⋆(R; ℓ) ≥ c(ℓ)R^{2d−α}L(R) for R ≥ R_0(ℓ).

*Proof.* (i) Prop 2.8 holds with Q̄_R replaced by D_R and B := #{stratified critical points on S_R with value in (ℓ, ℓ+δ)}:
- Lemmas 2.1, 2.3 are domain-free. Lemma 2.2 and the level form of Morse continuity use only "Morse continuity on D" and
  P ⊂ D°: use [LR, Lemma 8.1] (same form as [BMM25, Lemma 12]). Lemma 2.4: its |J| ≤ 1 part uses [LR, Lemma 8.3] (= [WN,
  Lemma 5.4] on D_R), and the representation N = #{components of X ∩ D_R not meeting S_R} is [LR, §8, Step 5].
- Lemma 2.7: [LR, Lemma 8.5] (= [WN, Cor 6.3] on D_R) with the same substitutions (Φ := F, ψ :≡ 1, χ :≡ 0, s_0 := −δ,
  t := 0). Ties: the proof of Lemma 2.6, for pairs of strata among {B(0, R), S_R}, with S_R parametrised by the graph charts
  φ of [LR, Lemma 8.5]; Y := (∇F(x) or ∇_y(F∘φ)(y), the same for the second point, difference of values) is a linear
  image of (F, ∇F)(x), (F, ∇F)(z) of full rank (σ_min(Dφ) ≥ 1), with C¹ paths, and the dimension count m + m′ < m + m′ + 1
  holds.
- Boundary jumps: [LR, Lemma 8.3] with k ≡ 1, r = 1.
Expectations: E N^∘_⋆(R; t) ≤ E #meet_⋆(F; Λ_R) < ∞ ([LR, §8, proof of Theorem Ball, item (4)]); E M_k = |B_R|∫p_k
(Lemma 3.2, O := B(0, R)); E B ≤ C(d, λ_0, Λ_0)(1 + |ℓ| + 2δ)^{d−1}|S^{d−1}|R^{d−1}δ by [LR, Lemma 8.6] with Φ := F,
ψ :≡ 1, χ :≡ 0, I := [−δ, 0] at level ℓ (events (s, x) ↔ stratified critical points x ∈ S_R with value ℓ − s ∈ (ℓ, ℓ+δ);
|k_*| = 1, |μ_s − ℓ| + |μ_s|_2 ≤ |ℓ| + 2δ), and 1 + |ℓ| + 2δ ≤ 2(1 + |ℓ| + δ).
(ii) As Theorem 5.2(iii).
(iii) The proof of Theorem 5.4 with Q̄_R replaced by D_R ⊂ {|x| ≤ R} ⊂ {|x|_∞ ≤ T/κ}. Step 1: Φ := N^∘_⋆(D_R; ·; ℓ) on the
C¹-open set of functions ℓ-regular on D_R, on which it is locally constant ([LR, §8], after Lemma 8.1), hence Borel;
a.s. F and F + s m_T are ℓ-regular on D_R ([LR, Lemma 8.5(a)]); [LV, Cor 2.3] with U an open cube containing D_R.
Step 2: part (ii). Step 3 (sensitivity on the ball), for the constant u_0 :≡ c and u_1 ∈ C³ with C² norms ≤ M on D_R:
E|N^∘_⋆(D_R; F + u_1; ℓ) − N^∘_⋆(D_R; F + c; ℓ)| ≤ C(1 + |ℓ| + M)^d(R + 1)^d sup_{D_R}|u_1 − c|. This is the proof of
[LV, Prop 3.1] on D_R: genericity [LR, Lemma 8.5] (Φ := F, ψ := u_1 − c, χ :≡ 0, s_0 = 0, t = 1, level ℓ − c);
counting by [LR, Lemma 8.1] between event times and [LR, Lemma 8.3] at event times, so the change is at most the number
of path events; Kac–Rice: events in B(0, R) by the computation of [WN, Lemma 7.2] with m = d over the open set B(0, R)
(as in [LR, §8, proof of Theorem Ball, item (6)]), events on S_R by [LR, Lemma 8.6]. Step 4 is unchanged (the volume
factor (2R)^d becomes |B_R|). ∎ [proved, conditional on the verified [LR] ball lemmas and [LV] statements cited]

The matching upper bound for balls is not claimed: [BMM25, Theorem 4] is stated for boxes.

### 6.3 Numerical evidence on the threshold (evidence only)

`code_A/index_densities_mc.py` (output in `code_A/output.txt`; 4·10⁵ samples of Z per dimension, grid step 0.01 on [0, 8])
estimates p_k(u) for the Bargmann–Fock field K(x) = e^{−|x|²/2}, for which σ² = 1, Λ = I and Z has independent entries with
Var Z_ii = 2, Var Z_ij = 1. The last sign change of p_d − Σ_{k<d}p_k is at u ≈ 1.02 (d = 2), 1.76 (d = 3), 2.37 (d = 4)
(±0.01 at three standard errors), and those of p_d − p_{d−1} and p_d − p_{d−1} − p_0 are within 0.01 of these; the explicit
ℓ_* of Proposition 6.1 is 7.67, 12.21, 17.45. For d = 2 the value 1.02 for p_2 − p_1 − p_0 matches the level 1.03 of
[BMM20, Proposition 2.21] for this field, obtained there from the same inequality c′_LS ≤ p_{m−} + p_s − p_{m+} (their
(5.14)) with the exact planar densities. The script also checks Σ_k(−1)^kE[|det H_u|1{ind H_u = k}] = E det H_u =
(−1)^dHe_d(u) (maximal relative deviation 0.02). [numerical]

A remark explains the values: since (−1)^{ind H}|det H| = det H, Σ_k(−1)^{d−k}p_k(u) = φ_Λ(0)φ_σ(u)(−1)^dE det H_u, and
p_d − Σ_{k<d}p_k ≤ Σ_k(−1)^{d−k}p_k. For the Bargmann–Fock field (−1)^dE det H_u = E det(uI − Z) = He_d(u): by Wick's
formula only permutations made of fixed points (contributing u) and transpositions (contributing −E Z_ij² = −1) survive,
which gives the matching polynomial of the complete graph, He_d. So the crude inequality p_d > Σ_{k<d}p_k can only hold
above the largest zero of He_d (1, 1.73, 2.33 for d = 2, 3, 4); the numerical thresholds sit just above these zeros.
[proved (the inequality); numerical (the comparison)]

## 7. Literature and novelty

**What was read (local copies in /tmp).** [BMM18] §1 (Theorems 1.2, 1.3, 1.9, Remark 1.11, Corollary 1.19) and the proof
of Corollary 1.19; [BMM20] Theorem 2.16 and Propositions 2.20–2.22; [BMM22] §2 (Theorem 2.7, Corollaries 2.12, 2.14, 2.17);
[BMM24] §1; [BMM25] §1 (Theorem 4, Corollary 2); [Gay22] (arXiv v1) §1 (Theorems 1.2, 1.7, 1.11, Remark 1.12) and the proof
of Theorem 1.11; [McA26] §1.1; [AW09] Chapter 6 (Theorems 6.2, 6.4, and the hypotheses of both); [AD22] §3 and Appendix A;
[KMI26] abstract and §1; the coordinator's copy of the Muirhead–Wigman paper on giant components of spherical ensembles
(scanned for Morse/Kac–Rice statements on level derivatives: none).
**Web searches** (21 December 2026): (1) mean number of components of excursion sets in higher dimensions, strict decrease
in the level, Morse inequality with index d − 1 critical points; (2) derivative of the Nazarov–Sodin constant in the level,
higher dimensions, monotonicity, 2025–2026; (3) excursion-set components and index-(d−1) critical points ("upper/lower
connected" saddles in higher dimensions), Kac–Rice density in the height; (4) variance of the number of excursion-set
components of long-range fields in d ≥ 3, lower bound R^{2d−α}, high levels; (5) Kac–Rice with marks (index, height) in
[AW09]; (6) bibliographic data of [AW09], [Gay22], [AD22]. Two arXiv API queries from this machine returned empty files; the
coordinator's saved arXiv listing (abstract search for excursion sets and components) was scanned by title.
**Not accessed:** the text of [AT07] and of [MM25] (relied on the sheet's description of [MM25]).

**Verdicts.**
- (a) Morse inequalities. d = 2: KNOWN in a stronger form. [BMM18, Theorem 1.9] gives, under their Conditions 1.1, the
  identities c_LS(ℓ) = ∫_ℓ^∞(p_{m+} − p_{s−} + p_{s+} − p_{m−}) and c_ES(ℓ) = ∫_ℓ^∞(p_{m+} − p_{s−}), where p_{m±} are the
  densities of maxima/minima and p_{s+} + p_{s−} = p_s splits the saddle density into upper and lower connected saddles; (a)
  follows since p_{s−} ≤ p_s = p_1 and p_{s+} ≥ 0. d ≥ 3: NEW AS FAR AS WE CAN TELL.
  [BMM18, Remark 1.11] anticipates it: "We also believe Theorems 1.2, 1.3 and 1.9 could be generalised to higher dimensions,
  with the analogues of (2) and (3) still valid once the saddle points defining p_{s+} and p_{s−} are replaced with critical
  points of index 1 and d−1 respectively ... in the interest of simplicity we do not pursue this generalisation here." The
  inequality form avoids the classification of index-1 and index-(d−1) points; Step 1 is elementary Morse theory, the work is
  in counting components contained in a box (the jump table, ties, boundary terms). [Gay22] uses constructive Morse theory
  for asymptotics, not for level increments.
- (b) High levels. d = 2, isotropic: KNOWN, with far better thresholds: [BMM18, Corollary 1.19] (strict decrease of c_ES and
  c_LS for ℓ > √2/λ) and [BMM20, Propositions 2.21–2.22]. d = 2, non-isotropic: follows from [BMM18, Theorem 1.9] and
  Lemma 4.1 (not stated in the papers read). d ≥ 3: NEW AS FAR AS WE CAN TELL. [Gay22, Theorem 1.11] gives, for stationary
  ergodic fields, the asymptotics c_Z(u) = (2π)^{−(n+1)/2}(det d²_{x,y}e(0))^{1/2}H_{n−1}(u)e^{−u²/2}(1 + O(e^{−cu²})) of
  the nodal density as u → ∞ (as we read the formula in the arXiv text; e is the covariance, unit variance), and his
  Remark 1.12(4) the same for c_E where it exists; this controls ν_⋆(ℓ) − ν_⋆(ℓ+δ) only for δ ≫ e^{−cℓ²}, not the Dini
  derivatives.
- (c) Variance at explicit levels. d = 2: KNOWN for isotropic fields: [BMM22, Theorem 2.7] with [BMM18, Corollary 1.19]
  (the sheet's comment on (9)); short-range and plane-wave versions are [BMM22, Corollaries 2.12, 2.14, 2.17]. d = 2,
  non-isotropic: follows from (9) (or [BMM22, Theorem 2.7]) with [BMM18, Theorem 1.9] and Lemma 4.1. d ≥ 3: NEW AS
  FAR AS WE CAN TELL; the sheet lists "explicit levels in d ≥ 3" as not covered. [McA26, §1.1] states, for K(x) ~ |x|^{−α},
  α ∈ (0, d), and "some additional regularity assumptions", c_1R^{2d−α} ≤ Var ≤ c_2R^{2d−α}, "the lower bound requires some
  condition which should hold for generic ℓ", citing [BMM22] (planar) and [BMM25].
- Theorem 5.4 (2 ≤ α < d for fields on ℝ^d, d ≥ 3, at |ℓ| ≥ ℓ_0): NEW AS FAR AS WE CAN TELL. For the lattice Gaussian free
  field ([MM25], α = d − 2) the order R^{d+2} is proved by a chaos expansion at levels with μ′(ℓ) ≠ 0.
- (d) Explicit threshold: crude; NEW only in the trivial sense (d ≥ 3 or non-isotropic). For isotropic fields the index
  densities are explicit in any dimension ([CS18], [AD22, §3], [KMI26]), so the true threshold of Proposition 6.1's
  inequality p_d > Σ_{k<d}p_k is computable numerically; not attempted.
- (e) Balls at explicit levels: NEW AS FAR AS WE CAN TELL (the sheet lists balls as not covered by (9); [BMM22] uses
  rectangles).

**Credit.** The strategy (Morse theory gives the sign of the level derivative of the mean density; a Cameron–Martin level
shift then gives the variance) is that of [BMM18] and [BMM22]; the first-moment variant and all white-noise lemmas used are
from items (3), (8), (9) of the sheet. Kac–Rice: [AW09, Theorems 6.2, 6.4]; the index-restricted form follows the pattern of
[AD22, §3]. The conditional decomposition H_u = −uσ^{−2}Λ + Z is standard Gaussian regression.

## 8. Steps an auditor should attack hardest

1. **Lemma 2.2 (reduction to the exact quadratic form and to a bump).** Check that the homotopy creates no stratified
   critical point with a value in the window (interior annulus and boundary strata), and that the bump replacement leaves
   every other critical value outside the window.
2. **Lemma 2.3 (local pieces) and Lemma 2.4 (jump table).** In particular ES at k = d − 1 and LS at k = 1 and k = d − 1
   for d ≥ 3; the planar saddle for LS; the gluing Lemma 2.1 (quasi-components of compact sets) and the identification of
   components of X ∩ D not meeting ∂D with components contained in D°.
3. **Lemma 2.6 (no ties) and Lemma 2.7.** Full rank of the two-point vector on pairs of strata of different dimensions,
   and the dimension count.
4. **Lemma 3.2.** The application of [AW09, Theorem 6.4] with marks Y^t = (F(t), ∇²F(t)) and a bounded continuous g, the
   monotone passage to indicators of open sets/intervals, and the use of independence (Lemma 3.1) to remove the conditioning.
5. **Lemma 3.3 and Theorem 6.2(i).** The correspondence between path events (s, x) of [WN, Lemma 7.2] / [LR, Lemma 8.6] and
   boundary stratified critical points with values in the window; the factor δ.
6. **Theorem 5.4 for 2 ≤ α < d.** Its inputs are [LV, Prop 7.1(i)–(iii)] and Claim B for α < d (the [LV] constructor's
   remark; the audit of (9) needed only α < 2), [LV, Prop 3.1] on a cube of side 2R, and Lemma 5.5(iv) on {|x| ≤ T} with
   κ ≥ √d. The upper bound for α ≥ 2 uses [BMM25, Theorem 4] and Karamata as in [LV, Prop 8.1].
7. **Theorem 6.2(iii) (balls).** The transplant of the sensitivity bound [LV, Prop 3.1] to D_R and of Lemma 2.6 to pairs of
   strata involving the sphere.
8. **Proposition 6.1.** The moment bound E‖Z‖_F^{2d} ≤ (2d−1)!!s^{2d} and the continuity of p_k.

## 9. Proposed N225 sheet text

Item (N) (to follow (9) in "Our progress"):

```latex
\item[(N)] \emph{Morse inequalities and explicit levels.} Let $q$ be as in (8). Put $\sigma^2=K(0)$,
$\Lambda=\operatorname{Cov}\nabla F(0)$, $Z=\nabla^2F(0)+\sigma^{-2}F(0)\Lambda$ (a Gaussian matrix independent of
$(F(0),\nabla F(0))$), $H_u=-u\sigma^{-2}\Lambda+Z$, and for $0\le k\le d$
\[
p_k(u)=\frac{\phi_\sigma(u)}{(2\pi)^{d/2}(\det\Lambda)^{1/2}}\,\mathbb E\bigl[|\det H_u|\,\mathbf 1\{\operatorname{ind}H_u=k\}\bigr],
\]
the Kac--Rice density, in the height $u$, of critical points of index $k$ (the number of negative eigenvalues of the
Hessian); $\phi_\sigma$ is the $N(0,\sigma^2)$ density.
(a) For all $\ell\in\R$ and $\delta>0$,
$\nu_{\mathrm{ES}}(\ell)-\nu_{\mathrm{ES}}(\ell+\delta)\ge\int_\ell^{\ell+\delta}(p_d-p_{d-1})$ and
$\nu_{\mathrm{LS}}(\ell)-\nu_{\mathrm{LS}}(\ell+\delta)\ge\int_\ell^{\ell+\delta}(p_d-p_{d-1}-p_0)$.
(b) Let $s^2=\mathbb E\|Z\|_F^2$ and let $\mu\le M$ be the extreme eigenvalues of $\Lambda/\sigma^2$. Then
$p_d>p_0+\dots+p_{d-1}$ on $(\ell_*,\infty)$, where
$\ell_*=(s/\mu)\max\bigl(2\sqrt2,(2^{d+1}(1+M/\mu)^d(2d-1)!!)^{1/(2d)}\bigr)$; moreover
$p_d(u)\ge cu^d\phi_\sigma(u)$ and $p_0(u)+\dots+p_{d-1}(u)\le C(1+u)^de^{-cu^2}\phi_\sigma(u)$ for $u\ge u_0$.
Consequently, for every $\ell>\ell_*$ there is $c_\ell>0$ with $\nu_\star(\ell+\delta)-\nu_\star(\ell)\le-c_\ell\delta$ for
$0<\delta\le1$ and both $\star$; in particular $D^+\nu_\star(\ell)<0$ for $\ell>\ell_*$ and
$D_-\nu_{\mathrm{LS}}(\ell)>0$ for $\ell<-\ell_*$. For isotropic $K(x)=k(|x|^2)$,
$\ell_*=2\,(2\,(2d-1)!!)^{1/(2d)}\sqrt{d(d+2)k''(0)-dk'(0)^2}/|k'(0)|$.
(c) Assume (RV) of (9) with $0<\alpha<d$ in place of $0<\alpha<\min(2,d)$. Then
$\operatorname{Var}N_\star(R;\ell)\ge c(\ell)R^{2d-\alpha}L(R)$ for $R\ge R_0(\ell)$, for $\star=\mathrm{ES}$ with
$\ell>\ell_*$, for $\star=\mathrm{LS}$ with $|\ell|>\ell_*$, and for the number of components of $\{F\le\ell\}$ with
$\ell<-\ell_*$; the same holds for the numbers of components contained in the ball $B(0,R)$. Under the additional
hypotheses of (9) ($q\in C^4$, the decay bound for $|\alpha|\le4$, and the spectral condition) the cube counts satisfy
$\operatorname{Var}N_\star(R;\ell)\asymp R^{2d-\alpha}L(R)$ at these levels; for $q(x)=(1+|x|^2)^{-\beta/2}$ with
$d/2<\beta<d$ this is $R^{3d-2\beta}$.

\emph{Proof in brief.} For a generic $C^2$ function the counts in a closed box change only when the level crosses a
stratified critical value. As the level decreases through the value of an interior non-degenerate critical point of
index $k$ whose value is not shared by another stratified critical point, $N_{\mathrm{ES}}$ changes by $+1$ if $k=d$, by
$0$ or $-1$ if $k=d-1$, and by $0$ otherwise; $N_{\mathrm{LS}}$ changes by $+1$ if $k=d$, by $-1$ if $k=0$, by at least
$-1$ if $k=d-1$, and by at least $0$ if $1\le k\le d-2$; a boundary stratified critical point changes either count by at
most $1$. This is proved from Morse continuity \cite[Lemma~12]{BMM25}: deform the function to its exact quadratic part near
the critical point, replace the change of level by a local bump, describe the local pieces, and glue. Ties have probability
$0$ by a two-point Bulinskaya argument. By the Kac--Rice formula with marks \cite[Theorems~6.2 and 6.4]{AW09} and the
independence of $\nabla F(0)$ and $(F(0),\nabla^2F(0))$, the expected number of index-$k$ critical points in the cube
$(-R,R)^d$ with values in an interval $I$ is $(2R)^d\int_Ip_k$, and boundary stratified critical points with values in
$(\ell,\ell+\delta)$ number $O((1+|\ell|+\delta)^{d-1}R^{d-1}\delta)$ in expectation. Hence
$\E N_\star(R;\ell)-\E N_\star(R;\ell+\delta)\ge(2R)^d\int_\ell^{\ell+\delta}(p_d-p_0-\dots-p_{d-1})
-C(1+|\ell|+\delta)^{d-1}R^{d-1}\delta$, which gives (a) and the finite-$R$ form of (b). For (b): if $\|Z\|<u\mu/2$ the
Hessian $H_u$ is negative definite with $|\det H_u|\ge(u\mu/2)^d$, and $\operatorname{ind}H_u<d$ forces
$\|Z\|\ge u\mu$; Gaussian moments of $Z$ finish. For (c), the proof of (9) applies with one change: the comparison of mean
counts at two levels is made at finite $R$ by the inequality above, whose error is proportional to the level shift, so the
sandwich of (9), the only place where $\alpha<2$ was needed besides crude derivative bounds, is not used; under (RV) the
first two derivatives of the shift $s\,m_T$ are $O(\sigma_T/T)$ on $\{|x|\le T\}$ for every $\alpha<d$. Balls: the same
proof with the ball lemmas of (8). The upper bound and the example are as in (9), whose proofs use only $\alpha<d$.

\emph{Novelty and credit.} In the plane, (a) follows from the identities of \cite[Theorem~1.9]{BMM18}, (b) for isotropic
fields is \cite[Corollary~1.19]{BMM18} with the much better threshold $\sqrt2/\lambda$ (for the Bargmann--Fock field
$\ell_*\approx7.7$ against $\sqrt2$), and (c) for planar isotropic fields is (9) (or \cite[Theorem~2.7]{BMM22}) combined
with \cite[Corollary~1.19]{BMM18}.
\cite[Remark~1.11]{BMM18} anticipates (a) in higher dimensions. For $d\ge3$, \cite[Theorem~1.11]{Gay22} gives the
asymptotics of the nodal density $\nu_{\mathrm{LS}}(u)$ as $u\to\infty$ (and of $\nu_{\mathrm{ES}}$ where it exists, his
Remark~1.12), which does not control its increments. We found no statement of (a)--(c) for $d\ge3$, of (c) for balls, or of
(c) for $2\le\alpha<d$ for fields on $\R^d$ (\cite[\S1.1]{McA26} states the two-sided bound for $\alpha\in(0,d)$, with the
lower bound under a condition expected for generic levels). Kac--Rice as in \cite[\S3]{AD22}; the index densities of
isotropic fields are explicit in every dimension \cite{CS18,AD22,KMI26}.
```

Change to the last bullet of the comments on (9):

```latex
\item Not covered: $\alpha\ge2$ (except at the levels of (N)); levels at which no one-sided Dini derivative of
$\nu_\star$ has the required sign (presumably including the nodal level of $N_{\mathrm{LS}}$); explicit levels in $d\ge3$
and balls are covered by (N) for $|\ell|>\ell_*$.
```

Change to the long-range bullet of "What remains":

```latex
\item For long-range white-noise fields, the order of the variance. When the covariance is regularly varying with index
$\alpha<2$, (9) gives a lower bound of order $R^{2d-\alpha}L(R)$ on sets of levels of positive measure in every half-line,
and (N) gives it at all levels $|\ell|>\ell_*$ for every $\alpha<d$; this is the exact order under the additional
hypotheses of (9). Open: $\alpha\ge2$ (possible for $d\ge3$) at levels $|\ell|\le\ell_*$, where for fields on $\R^d$ only
(8) and the upper bounds of \cite{BMM25} are known, although for the lattice Gaussian free field ($\alpha=d-2$) the order
$R^{d+2}=R^{2d-\alpha}$ is proved in \cite{MM25}; the remaining levels, including the nodal level of the level-set count;
sharp thresholds in $d\ge3$ (the threshold $\ell_*$ of (N) is crude).
```

New bibitems (data checked on the publishers' pages or arXiv, 21 December 2026):

```latex
\bibitem{AW09} J.-M.~Aza\"is, M.~Wschebor, \emph{Level Sets and Extrema of Random Processes and Fields}, John Wiley \& Sons,
Hoboken, NJ, 2009. DOI~10.1002/9780470434642.
\bibitem{Gay22} D.~Gayet, \emph{Asymptotic topology of excursion and nodal sets of Gaussian random fields}, J.\ Reine Angew.\
Math.\ \textbf{790} (2022), 149--195. DOI~10.1515/crelle-2022-0027; arXiv:2104.05276.
\bibitem{AD22} J.-M.~Aza\"is, C.~Delmas, \emph{Mean number and correlation function of critical points of isotropic Gaussian
fields and some results on GOE random matrices}, Stochastic Process.\ Appl.\ \textbf{150} (2022), 411--445.
DOI~10.1016/j.spa.2022.04.013; arXiv:1911.02300.
\bibitem{CS18} D.~Cheng, A.~Schwartzman, \emph{Expected number and height distribution of critical points of smooth isotropic
Gaussian random fields}, Bernoulli \textbf{24} (2018), no.~4B, 3422--3446. DOI~10.3150/17-BEJ964.
\bibitem{KMI26} S.~Kuriki, T.~Matsubara, S.~Iso, \emph{Expected number density of critical points of smooth Gaussian random
fields in arbitrary dimensions}, arXiv:2607.23903 (2026).
```

The audit record line would add the path of this target's audit.

## 10. References

- [AW09] J.-M. Azaïs, M. Wschebor, Level Sets and Extrema of Random Processes and Fields, Wiley, 2009. Theorems 6.2, 6.4.
- [AD22] J.-M. Azaïs, C. Delmas, Stochastic Process. Appl. 150 (2022) 411–445; arXiv:1911.02300.
- [AT07] R. J. Adler, J. E. Taylor, Random Fields and Geometry, Springer, 2007 (background only; not cited for any step).
- [BMM18] D. Beliaev, M. McAuley, S. Muirhead, On the number of excursion sets of planar Gaussian fields, PTRF 178 (2020);
  arXiv:1807.10209.
- [BMM20] —, Smoothness and monotonicity of the excursion set density of planar Gaussian fields, EJP 25 (2020), paper 93;
  arXiv:1905.09759.
- [BMM22] —, Fluctuations of the number of excursion sets of planar Gaussian fields, PMP 3 (2022); arXiv:1908.10708.
- [BMM24] —, A central limit theorem for the number of excursion set components of Gaussian fields, AOP 52 (2024);
  arXiv:2205.09085.
- [BMM25] —, A covariance formula for the number of excursion set components of Gaussian fields and applications, AIHP 61
  (2025); arXiv:2303.07823.
- [CS18] D. Cheng, A. Schwartzman, Bernoulli 24(4B) (2018) 3422–3446.
- [Gay22] D. Gayet, J. Reine Angew. Math. 790 (2022) 149–195; arXiv:2104.05276.
- [KMI26] S. Kuriki, T. Matsubara, S. Iso, arXiv:2607.23903 (2026).
- [McA26] M. McAuley, arXiv:2601.04002 (2026).
- [MM25] M. McAuley, S. Muirhead, arXiv:2501.14707.
- [WN] `targets/whitenoise-variance-lower/constructor_A.md` (item (3)); [LR] `targets/whitenoise-longrange/constructor_A.md`
  (item (8)); [LV] `targets/longrange-variance-order/constructor_A.md` with its AUDIT (item (9)).
