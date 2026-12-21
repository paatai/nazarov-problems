# Hostile audit A — target `plane-wave-level` (problem N225, the random plane wave at levels ℓ ≠ 0)

Curated by Paata Ivanisvili.

Role: hostile auditor A (with literature duty). File audited: `targets/plane-wave-level/constructor_A.md`,
md5 2900714b346291151fbd75cad51272d5, 1030 lines (not edited), and `code_A/` (obstruction.py, euler_check.py, islands_sim.py
with outputs). Also read: `targets/ROLES.md`, `targets/plane-wave-level/AUDIT.md`, `blind_statements_A.md`, and the
transplanted nodal proof [Nodal] = `targets/plane-wave-variance/constructor_A.md` with its `AUDIT.md` and
`audit_hostile_A.md` (fix M1). Not read: `blind_reconstruction_A.md`, `code_blind_A/`. Third-party sources only in /tmp.
Executable checks: `code_audit_A/` (2 threads at most, `nice -n 10`).

## 0. Status log (PT)
- 2026-12-21 05:47 — audit started; protocol, AUDIT.md, blind statements, constructor_A.md (all 1030 lines) read.
- 2026-12-21 05:58 — [Nodal] constructor, AUDIT.md and hostile audit read; code_A read. File created (skeleton).
- 2026-12-21 06:04 — literature checked against the arXiv TeX (BMM22, BMM25, Priya, Muirhead); Theorem C chain re-checked
  line by line; §2 written.
- 2026-12-21 06:13 — `code_audit_A/check_bessel_box.py` run (Prop. O Bessel facts, box/disc circle integrals, Lemma U_0
  constant): all consistent.
- 2026-12-21 06:16 — Theorems A and D, Prop. O, Prop. S and Theorem B re-checked; forward-citation and keyword searches done
  (one uncited relevant paper found, DST24, R1); §§1, 3–8 written. Verdict: no fatal error, no must-fix.
- 2026-12-21 06:19 — DST24 re-read. Their φ is exactly χ_int, and their Prop. th:variance holds for every u ∈ ℝ. The
  missing citation is therefore upgraded to the attribution must-fix F1 (no mathematical must-fix), and the optional
  items are renumbered R1–R5. Table rows added for ledger #2, #23, #24, #27–#29, #35.

## 1. Verdict summary

No fatal error found. Every claim tagged "proved" or "proved — audit pending" in the ledger (§8 of the constructor) is
VALID or VALID WITH FIXES. There is no mathematical must-fix.
- The one must-fix item, F1, is an attribution. Lemma K, for squares, is a published result (DST24, Prop. th:variance)
  that the constructor does not cite.
- The optional items (R1–R5) are two typo-level constant slips, a sign convention for ℓ < 0, one over-strong wording, and
  cosmetics.

| Ledger # | Claim | Verdict |
|---|---|---|
| 1 | Literature readings (Priya, BMM25, BMM22, "nothing better in print") | VALID WITH FIXES (checked in TeX); add one citation (F1) |
| 2 | Complete list of uses of ℓ = 0 in [Nodal] (analysis) | Consistent; I found no hidden use |
| 3 | P5_ℓ (ℓ regular a.s.; E^ℓ_sing Borel) | VALID |
| 4 | Lemma T; N_ℓ = N^< + N^> | VALID |
| 5 | Lemma P3^− (Faber–Krahn, pits have area ≥ πj_{0,1}²) | VALID (the test function is in H¹_0) |
| 6 | Lemma I | VALID |
| 7 | Proposition O and its consequences | VALID WITH FIXES (R4: wording of "no function Φ") |
| 8 | Lemma 2^± | VALID |
| 9 | Measurability (with fix M1) | VALID |
| 10 | Lemmas G_ℓ, 3′_−, B_−, 5′_ℓ, 7′_−, 8′_ℓ, 9′_ℓ, Prop. 11′_− | VALID |
| 11 | **Theorem A(a)** | VALID |
| 12 | **Theorem A(b)** | VALID |
| 13 | Same for N_ES at ℓ ≤ 0; convex windows, boxes, rectangles (Remarks A.1–A.2) | VALID WITH FIXES (R2: layer width) |
| 14 | **Corollary A′** | VALID (BMM22 lower bound confirmed in TeX) |
| 15 | Lemma E | VALID |
| 16 | Lemma MF | VALID |
| 17 | Lemma K | VALID WITH FIXES (F1: for squares this is DST24 Prop. th:variance; cite it) |
| 18 | Lemma ∂, Lemma ∂′ | VALID WITH FIXES (R3: \|ℓ\| for ℓ < 0) |
| 19 | **Theorem C** | VALID |
| 20 | Remark C.2 (boxes, rectangles); **Corollary C′** | VALID WITH FIXES (R1: typo R → R²) |
| 21 | Proposition R | VALID |
| 22 | Proposition S | VALID |
| 25 | **Theorem B** (conditional on Lemma M_ℓ) | Conditional statement and reduction correctly stated |
| 26 | E[N^>_{≤t}(R)²] ≤ c(R⁴t² + R²t) | VALID (Muirhead Thm t:smb, hypotheses checked) |
| 30 | Lemma U_0 (E S_t ≤ 0.2tR²) | VALID (numerically the sup is ≈ 0.100) |
| 31 | Lemma H; Lemma M^H | VALID |
| 32 | **Theorem D(i)** | VALID |
| 33 | **Theorem D(ii)** | VALID |
| 34 | Theorem D(iii) | VALID |
| 28, 29 | Numerical items | Evidence only; outputs read and consistent with the claims |
| 23, 24, 27, 35 | Lemma χ, Lemma M_ℓ, Lemma U (open); height truncation (failed) | Correctly labelled; not audited as claims |

Novelty (§6): Theorems A, C, D and Corollaries A′, C′ are NEW AS FAR AS WE CAN TELL.
- One caveat: the R³ variance of the interior Euler characteristic χ_int, i.e. the content of Lemma K, is known for
  squares at every level. The source is Di Bernardino–Shevchenko–Todino, arXiv:2406.01725, ALEA 2026, Prop.
  th:variance; their CLT excludes u ∈ {0, ±1}.
- The constructor does not cite this paper (F1).
- The theorems themselves are not affected, because their content is the transfer to component counts (Lemma E plus
  Theorem A).

## 2. Theorem C chain

**Lemma T (tree bijection; §4.2) — VALID.** Surjectivity via the x_1-maximizer x* of V̄ is correct: Γ* ⊂ ∂V by the
open-and-closed argument; the half-plane {x_1 > x*_1} lies in ext(Γ*); the tangent at x* is vertical, so the half-disc on the
e_1 side misses V and the other one lies in V ∩ ins(Γ*); hence Ω(Γ*) = V. Injectivity and Ω(Γ) ⊂ ins(Γ) ⊂ conv(Γ) come from
[Nodal] P6(a)–(c), which use only ∇(u − ℓ) ≠ 0 on Γ. "Γ ⊂ D(R) ⟺ cl Ω(Γ) ⊂ D(R)" holds (conv(Γ) ⊂ D(R); Γ ⊂ ∂Ω(Γ)).
Hence N_ℓ = N^< + N^> for regular ℓ.

**Lemma E (N^> − N^< = χ(E_R) − P_R; §6.1) — VALID.** I checked each step against the hypotheses actually available
(u ∈ 𝒮 real-analytic, ℓ regular, transversality on ∂D(R)).
- (0) Finitely many level curves meet D̄(R), each crossing ∂D(R) transversally, hence finitely often. So E_R is a compact
  semi-analytic set (a finite CW complex), and Alexander duality in S² applies. It needs Q compact, locally contractible and a
  proper subset (Hatcher Thm 3.44): H̃_0(S² ∖ Q) ≅ H̃¹(Q), and H²(Q) ≅ H̃_{−1}(S² ∖ Q) = 0. So rank H¹(Q) = h(Q) and χ(Q) = 1 − h(Q).
- (1) A component Q of E_R missing ∂D(R) is relatively open in its component Q′ of {u ≥ ℓ}: for small B ∋ x the connected set
  {u ≥ ℓ} ∩ B lies in Q. So Q = Q′, and Q′ = Ū for an island U, because for regular ℓ the components of {u ≥ ℓ} are exactly
  the closures of the components of {u > ℓ}. The converse direction also holds. So #{Q : Q ∩ ∂D(R) = ∅} = N^>, and the other
  components number P_R.
- (2) Pits → holes: the inner collar of the outer curve Γ_0 lies in V ⊂ {u < ℓ}, so Q(V) ∩ ins(Γ_0) is clopen in Q(V),
  hence empty, and ins(Γ_0) is a component of ℝ² ∖ Q(V). Holes → pits: H ⊂ D(R); ∂H ⊂ Q ∩ D(R) ∩ {u = ℓ}. The boundary case
  |x| = R, u(x) = ℓ is handled by transversality, and the case u(x) < ℓ is impossible since ∂H ⊂ Q. Via the x_1-maximizer of
  H̄ and Lemma T, H = ins(Γ*) with V_H = Ω(Γ*) a pit. The two maps are mutually inverse.

  I found no gap. In particular, components of E_R that meet ∂D(R) are handled correctly. Their holes are pits, because a hole
  cannot touch ∂D(R) (step (ii)), and they themselves are counted by P_R, not by N^>.

**Lemma MF (genericity and the Morse formula; §6.2) — VALID.**
- (g1), (g3), (g5) follow from AW Prop. 6.11 (a C¹ field from d parameters into ℝ^{d′}, d′ > d, bounded densities): for
  (∇F, F − ℓ) from ℝ² to ℝ³, and for (F − ℓ, ∂_τF) and ∇F on the circle from ℝ to ℝ².
- (g2), (g4) follow from AW Prop. 6.12 (no degenerate zeros of a C² field ℝ^d → ℝ^d with bounded densities): for ∇F, and
  for s ↦ ∂_τF(Re^{is/R}), whose zeros are exactly the critical points of F|_{∂D(R)}, non-degeneracy meaning d/ds ∂_τF ≠ 0.
- All densities used are bounded: F(x) is independent of ∇F(x), and F(y) of ∂_τF(y).
- Sign convention of Adler–Taylor Thm 9.3.2 as used:
  - Interior critical points contribute (−1)^{#neg. eigenvalues of −∇²F} = sgn det ∇²F.
  - Boundary critical points count iff ∇F points outward (∂_rF > 0), with +1 at local maxima and −1 at local minima of
    F|_{∂D(R)}.
  - The two worked checks in the file pin this down. F = x_1, ℓ = ½ on the unit disc gives χ = 1, whereas an inward
    convention would give 0. F = |x|² + δx_1, ℓ = ¼ gives +1 − 1 = 0, an annulus.
  - The Morse hypotheses of AT §9.3 hold: non-degenerate on each stratum, ∇F not tangent at boundary critical points (g5),
    ℓ not a critical value of either stratum (g1), (g3).
- `code_A/euler_check.out` confirms both identities exactly in 60/60 samples (evidence only).

**Lemma K (Var χ_int ≤ C_ℓR³; §6.3) — VALID; attribution fix F1 (for squares it is DST24 Prop. th:variance, §6.2).**
Checked items:
- Σ_0 = ½I_2 ⊕ [[3/8,0,1/8],[0,1/8,0],[1/8,0,3/8]] and det Σ_0 = 1/256 (spectral moments of the uniform measure on S¹).
  The Hessian vector H is non-degenerate even though (F, H) is degenerate (F = −tr H). The marks only use H, so this is fine.
- Non-degeneracy of (∇F(0), ∇F(z)) for z ≠ 0. The real and imaginary parts of (a·λ) + (b·λ)e^{iz·λ} = 0 give
  (b·λ) sin(z·λ) = 0, so b = 0 on an arc, hence b = 0 and then a = 0.
- Rice formula with marks (AW Thm 6.4 / AT Thm 11.2.1). It is applied on U = {x ≠ y} ⊂ ℝ⁴ with B = {|x − y| ≥ L_0}, so
  B̄ ⊂ U is compact. det ∇Z = det H(x) det H(y) ≠ 0 at zeros by (g2).
  - The marks are differences of indicators of the open sets O_± = {±det h > 0, −tr h > ℓ}. The identity
    w = 1_{O_+} − 1_{O_−} is exact (both sides vanish when det h = 0). Monotone approximation of 1_O by continuous functions
    is legitimate.
  - Each piece has finite expectation by Muirhead (T1).
- Muirhead (T1), checked in the arXiv source (`Second_moment_bound.tex`, Conditions c:1, c:2 and Thm t:smb). Condition 1:
  κ ∈ C⁶; (f(0), f(x), ∇f(0), ∇f(x)) non-degenerate for x ≠ 0; max_{|α|≤2}|∂^ακ| → 0. Condition 2: supp ρ is not in two
  lines. The paper states explicitly that both hold for κ = J_0(|x|), and I re-derived the non-degeneracy: the analytic
  continuation of e^{ix·λ} grows doubly exponentially, a rational function of e^{iψ} does not. The theorem gives
  E N_R[a,b]² ≤ c min{R⁴(b−a)² + R²(b−a), R⁴}, so E N(D(r))² < ∞ by monotone convergence.
- Near-diagonal term ≤ Σ_i E N(D(z_i, L_0+1))² ≤ 9C_{L_0}R² (stationarity).
- First moment: Eχ_int = πR²K_1, using p_{∇F}(0) = 1/π and ∇F(x) ⊥ H(x).
- Φ is C² on {‖C‖ ≤ c_0} with bounded D²Φ:
  - Σ(C) ≥ c_0I, and the second C-derivatives of φ_{Σ(C)} are bounded by a degree-4 polynomial times a Gaussian;
  - the indicator does not depend on C, so differentiating under the integral is legitimate;
  - Φ(0) = K_1².
- Remainder: ‖C(z)‖² ≤ C|z|^{−1}, and ∫∫_{D(R)²}|x−y|^{−1} ≤ 4π²R³.
- Linear term: Fubini gives ∫_{S¹}P_{ab}|1̂_R|²dσ with 1̂_R = 2πRJ_1(R) on |λ| = 1, so it is O(R). The excised part
  |x − y| < L_0 is O(L_0²R²). Small R are handled by E N(D(R_0))² < ∞.

The orders are consistent with the chaos heuristics: first chaos O(R), second chaos ≍ R³.

**Lemma ∂ — VALID; Lemma ∂′ — VALID.**
- |χ_∂| ≤ N_1, and P_R ≤ max(1, N_2): each component meeting the circle contains a whole arc of ∂D(R) ∩ {F ≥ ℓ}.
- Jensen on {|w| ≤ 2} for g_j − ℓ and for g_j′ (Cauchy from {|w| ≤ 3}) is correct. The log² moments are finite, and
  Minkowski over k = ⌈2πR⌉ arcs gives E N_1² + E N_2² ≤ CR².
- For Lemma ∂′:
  - the pigeonhole step (one of ≤ 14R terms exceeds εR/30) is correct;
  - the Markov and small-ball bounds are correct;
  - X_j, Y_j ≥ 0 by the maximum principle;
  - the union bound gives C R 2^{−εR/60}.
- Minor: for ℓ < 0, "+ℓ" in X_j should read "+|ℓ|" (R3).

**§6.5 assembly — VALID.**
- A.s. N^> = N^< + χ_int + χ_∂ − P_R and N_ℓ = 2N^< + χ_int + χ_∂ − P_R.
- For ℓ ≥ 0, Theorem A(b) bounds Var N^<. For ℓ < 0, the relation N^>_ℓ(R;F) = N^<_{−ℓ}(R;−F) bounds Var N^>, and the
  identity is solved for N^<. Lemma K and Lemma ∂ hold at every ℓ, so this is legitimate.
- Var(ΣY_j) ≤ 4ΣVar Y_j.
- Small R: N^< ≤ 0.18R² (P3^−) and N^> ≤ #local maxima, so the second moments are bounded by Muirhead.
- The step from Theorem A(a) to (b) (R^{4−2/(3+γ)}, plus the deterministic cap 0.18R²) is correct.

**Theorem C — VALID** (given Theorem A(b), §3 below).

**Proposition R — VALID.**
- Both directions are just the identity plus Theorem A(a) for N^< and Lemma ∂′ for B_R.
- The case analysis "εR ≥ 180 log R / εR < 180 log R or εR² < 2" is correct. 167 log R would suffice:
  R·2^{−εR/60} ≤ e^{−εR/180} iff log R ≤ 0.006εR.
- The median comparison (|m_R − a| ≤ 4εR² once δ(ε) < ½) is correct.

**Remark C.2 (boxes and rectangles) — VALID, with one typo (R1).**
- Strata (interior, open sides, corners), genericity at corners, and corner contributions bounded by 4: correct.
- For Λ_R = [−R/2,R/2]²: |1̂_{Λ_R}(λ)| ≤ R² min(1, 2/(R|λ_1|)) min(1, 2/(R|λ_2|)). The file writes "C R·min·min".
- The conclusion ∫_{S¹}|1̂_{Λ_R}|²dσ ≤ CR is nevertheless right: on S¹ one coordinate is ≥ 1/√2, so the integrand is
  ≲ R² min(1, (Rλ_1)^{−2}) near λ_1 = 0, whose integral is O(R). Numerically confirmed in `code_audit_A/` (see §5).
- Lemma T, Lemma E and the BMM counting convention transfer verbatim, since the open box is convex. BMM's convention is
  "components of {f ≥ ℓ} (resp. {f = ℓ}) contained in D, i.e. which intersect D but not its boundary" (BMM25 l. 83,
  BMM22 l. 205). For regular ℓ these are exactly the closures of islands, resp. the level curves, in the open box.

## 3. Theorem A and its lemmas

**P5_ℓ — VALID.**
- Y = (F − ℓ, ∇F): ℝ² → ℝ³ has a bounded density, and AW Prop. 6.11 applies.
- Borelness is fix M1(i) of the nodal audit, applied verbatim to the closed set {u(x) = ℓ, ∇u(x) = 0, x ∈ D̄(n)}.
- The small-ball bounds P(|F(x) − ℓ| ≤ A) ≤ A and P(|∇F(x)| ≤ B) ≤ B² hold uniformly in ℓ.

**Lemma P3^− — VALID (the coordinator's question: yes, the test function is in H¹_0(V)).**
- v_δ = (w − δ)_+ on V, 0 elsewhere, with w = ℓ − u, is globally Lipschitz.
- Its support {w ≥ δ} ∩ V̄ is a compact subset of V, because w = 0 on ∂V (∂V ⊂ {u = ℓ}). A Lipschitz function with compact
  support in V lies in H¹_0(V).
- Integration by parts against the smooth w is legitimate. −Δw = w − ℓ, which gives ∫|∇v_δ|² = ∫v_δ² − (ℓ − δ)∫v_δ.
- Hence λ_1(V) < 1 for ℓ > 0 (any δ < ℓ), and λ_1(V) ≤ 1 for ℓ = 0 (δ ↓ 0, with v_δ → w in L¹ and L²).
- Faber–Krahn holds for open sets of finite area, so |V| ≥ πj_{0,1}².
- No regularity of ℓ is used, and boundedness of V is the only geometric input.
- The count N^< ≤ R²/j_{0,1}² ≤ 0.18R² follows.

**Lemma I — VALID.** (i) Each island contains an interior maximum point, so distinct islands give distinct local maxima.
(ii) Taylor expansion at a critical point gives D(x_U, min(1, (2t_U/K)^{1/2})) ⊂ U.

**Lemma 2^± — VALID.**
- (i) Each of L_± is connected and misses Γ. A_Γ is an open neighbourhood of Γ = ∂ins = ∂ext, so it meets both sides.
- (ii) The winding-number argument works:
  - Loops γ_s, s ∈ [0, s_+], avoid q ∈ L_−(Γ) and q ∈ ext(Γ) ∖ Ψ(Γ × (0, s_+]), by injectivity of Ψ.
  - This gives (∗): ins(γ^+) ⊂ ins(Γ) ∪ A_Γ, and L_−(Γ) ⊂ ins(γ^+).
  - V′_Γ misses γ^+, where F_1 + G > 0, so V′_Γ ⊂ ins(γ^+) and V′_Γ is bounded.
- Injectivity: the argument "Γ_1 ⊂ ins(Γ_2) and Γ_2 ⊂ ins(Γ_1) is impossible" is correct.
- No regularity of F_1 + G is needed, and none is used.

**Measurability — VALID.**
- For a pit count N^<(R;u_0) ≥ k with ℓ regular for u_0, there is a sup-norm ball in C(D̄(R)) on which N^< ≥ k, by
  Lemma 2^−(ii) with W_{Γ_j} ⊂ D(R). The choice μ = ν·min(r_0, ½d(∪Γ_j, ∂D(R))) makes (a) and (b) hold.
- So {N^< ≥ k} ∩ (Ω_0 ∖ E^ℓ_sing) is the trace of an open set, and N^< is Borel.
- N_ℓ is handled the same way with [Nodal] Lemma 2, and N^> with Lemma 2^+.
- Together with P5_ℓ this is exactly what fix M1 requires: E^ℓ_sing Borel, and U_+ := {N > m} ∪ E^ℓ_sing Borel.

**Lemma G_ℓ, Lemma 3′_−, Lemma B_− — VALID.**
- G_ℓ: Jensen for w ↦ u(k, w) − ℓ; adding ℓ to the bound costs nothing once R ≥ log(1 + ℓ).
- 3′_− and B_−: the "small" parts use Faber–Krahn for pits (P3^−). The "large" parts count all curves through grid
  crossings, which is type-blind.

**Proposition 5′_ℓ — VALID.**
- Steps 1–3 involve only ∇²u and h.
- Step 4 is Taylor's formula for u − ℓ.
- Step 5 uses P(|F − ℓ| ≤ A, |∇F| ≤ B) ≤ AB², uniform in ℓ.

**Lemma 7′_− — VALID.**
- (i) At most one pit fits in D(z, r), since 9π < 2A_0 ≈ 36.3.
- (ii)–(iii) are type-blind; the circle zero count comes from Lemma J.

**Lemmas 8′_ℓ, 9′_ℓ — VALID.**
- 8′_ℓ: the N(0, Σ) density is bounded on the cube centred at (ℓ, …, ℓ), uniformly in ℓ.
- 9′_ℓ: the proof uses only the 1-Lipschitz property of s^ℓ_A in h, Lemma 8′_ℓ and (Lévy′).

**Proposition 11′_− — VALID.**
- Good cells give at most k_0 pits each (Lemma 7′_−).
- The Bad cells (|Bad| < 2θ³R²) are handled by Lemma 3′_−: ≤ C_7(2θ³R²)^{1/3}R^{4/3} ≤ 1.26C_7θR².

**Theorem A(a) — VALID.**
- The stability claim maps every (−)-type Γ ⊂ D(R−1) far from B injectively to a pit of f + g.
- The remaining losses are Lemma B_− (C_BR^{3/2}) plus Prop. 11′_− with S = B (≤ εR²/4).
- The concentration step is the one of [Nodal] with fix M1.
  - The one-sided claim gives the lower tail by applying it at ζ + a with shift −a. This is legitimate because E is
    included in the target set.
  - The F_− bound with a set of probability ≤ ¾ changes only constants in (Lévy′).
- Exponents: ρ² ≍ θ³R/log², P(E^ℓ_nd) ≍ exp(−cε³R/log⁵), and P(E^ℓ_ML) ≍ exp(−cε^{3+6/m}R/log^{3+6/m}). These give the
  stated exponent 3 + 6/m.

**Theorem A(b) — VALID.** This is [Nodal] Corollary V verbatim. Its only nodal input, the deterministic cap 0.18R², holds
for pits at every ℓ ≥ 0 by P3^−. 4 − 2/p = 10/3 + 4/(3m + 6).

**Remarks A.1–A.3 — VALID; A.2 has a constant slip (R2).**
- A.2(1) is right: (R − t)D + D(0, t r_D) ⊂ RD with t = 1/r_D.
- A.2(3) states the layer as RD ∖ (R − 1/r_D − L)D. A curve of diameter < L that leaves (R − 1/r_D)D lies outside
  (R − (1 + L)/r_D)D, so the layer should be RD ∖ (R − (1 + L)/r_D)D. Its area is still ≤ C_D R L, so nothing changes.
- A.3: "contained in RD, not meeting ∂(RD)" = closure in the open set RD, and N_ES(RD, ℓ) at ℓ < 0 equals the pit count of
  −F at −ℓ. Both readings are correct.

**Corollary A′ — VALID.** BMM22 Corollary c:Variance RPW (l. 408–409 of `BMM.tex`) states fluctuations of order at least
R^{3/2} for N_ES(D_R, ℓ) when ℓ ∈ (−∞,0) ∪ (0,0.87) ∪ [1,∞). Here D is an open rectangle centred at 0, and κ = J_0(|x|),
the same normalization as the constructor. By BMM22 Def. d:fluctuations (l. 248–253) this implies Var ≥ cR³ for all large R.
The step "for every sequence R_n → ∞" ⇒ "for all R ≥ R_0" holds by contradiction on a sequence with Var/R³ → 0.

## 4. Theorem D

**Lemma U_0 — VALID.**
- Rice formula with the open mark {ℓ < −tr h < ℓ + t}; p_{∇F}(0) = 1/π.
- E[∇²F | F = v] = −(v/2)I, and E|Y|²_HS ≤ 1. Since |det h| ≤ |h|²_HS/2, (1 + v²/2)e^{−v²/2} ≤ 1.
- So E S_t ≤ tR²/(2√(2π)) ≤ 0.2tR².
- Monte Carlo (`code_audit_A/check_bessel_box.out`): sup_v E[|det H| 1{F ∈ dv}]/dv ≈ 0.100, a factor 2 below the bound.

**Lemma H — VALID (the coordinator's questions: the retraction is well defined and continuous, and the curves stay in U).**
- On O = {x ∈ U : ℓ < f < ℓ + μ}, |∇f| > ν by (h1). X = ∇f/|∇f|² is smooth there, |X| < 1/ν, and f increases at unit
  speed along its flow lines.
- For x ∈ U with f(x) < ℓ + s, the trajectory is a connected subset of {f > ℓ} containing x, so it stays in U.
- On [0, τ_x) it stays in the compact set K_x = Ū ∩ {f(x) ≤ f ≤ ℓ + s} ⊂ O (points of K_x have f > ℓ, so they are not on
  ∂U). By the escape lemma it therefore exists up to τ_x = ℓ + s − f(x).
- Continuity of r:
  - on the open sets {f < ℓ + s} and {f > ℓ + s} it is standard;
  - at points with f = ℓ + s (which lie in O, since s < μ) it follows from |r(x) − x| ≤ τ_x/ν → 0.
- So Ū_s = r(U) is connected and contains x_U (t_U > μ > s).
- Steps (2)–(3):
  - L′ = Ψ(Γ × (μ′, μ)) ⊂ L_+(Γ) ⊂ U meets Ū_s along Ψ(Γ × {s}), since s > β ≥ μ′;
  - f + g > ℓ on L′ ∪ Ū_s;
  - hence x_U ∈ V′_Γ and the height is ≥ t_U − β.

**Lemma M^H — VALID.**
- (i) The discs D(x_U, ρ), ρ = min(1, (2t_0/K_j)^{1/2}), are disjoint and lie in D(z_j, 2), so their number is
  ≤ 4/ρ² ≤ 4 + 2K_j/t_0.
- (ii) The same argument in D(z,3) with K over D(z,4).

**Theorem D(i) — VALID.** I re-derived each item.
- **(7.5.1)** Ñ ≤ N^> ≤ Ñ + S_{2t_0}, since 1 − w(t_U) > 0 only when t_U < 2t_0.
- **Good islands:**
  - every point of Ū ∪ W_Γ (W_Γ = {d(·,Γ) < 1}) lies in a cell D_i with d(z_i, Ū) < 2, i.e. i ∉ B;
  - so (h1) and (h2) hold with μ = ν = α, and Lemma H applies;
  - the images V′_U are distinct islands of f + g with closure in conv(W_Γ) ⊂ D(R), using Ū ⊂ D(R−1).
- **(∗)** w is nondecreasing and (1/t_0)-Lipschitz, w = 0 on [0, t_0] ∋ α, and good islands with α < t_U ≤ t_0 have
  weight 0. So (∗) is exact.
- **(T0)** Lemma P1 gives K_j ≤ C_0H^{(3)}_f(z_j), and Σ H² ≤ 49·60R² off E_L2. By Cauchy–Schwarz with θ″ = (εt_0/(3000C_0))²,
  the total is ≈ 0.036εR² ≤ εR²/16.
- **(T1)** follows cell by cell from Lemma M^H(i), with K_j < K_* off B_big(θ″).
- **(L3)** #{t_U > t_0} ≤ 55K_*R²/t_0, and α ≤ εt_0²/(880K_*) gives ≤ εR²/16.
- **(L1a)** Islands meeting ∂D(z_i, r):
  - each contains a whole arc of ∂D(z_i, r) ∩ {f > ℓ}, and there are ≤ max(1, Z_r) ≤ k′_0 arcs;
  - Lemma 7′_−(iii) is type-blind, with sup_{D(z_i,20)}|f| < C_0K_3(θ³) since i ∉ Bad;
  - islands inside D(z_i, r) with t_U > t_0 are bounded by M^H(ii);
  - the sum over |B| ≤ θR² is ≤ εR²/16, because θK_*/t_0 ≍ ε log^{−1/2}(e/ε)/A.
- **(L1b)** Large islands go through outer curves and grid crossings: ≤ 2C_GR²/L ≈ 2.52C_GθR². For small ones,
  |J| ≤ 2θ³R²(2L + 7)² ≤ 18θR² (2L + 7 ≤ 3/θ for θ ≤ 0.19), then (T1).
- **(L2)** Diameter ≥ √R costs ≤ 2C_GR^{3/2} by the constructor's range condition (R1). Diameter < √R costs
  ≤ 16R^{3/2}(4 + 2K_*/t_0) ≤ εR²/16 by its range condition (R2). These range conditions are not my fix labels.
- **Total:** 8εR²/16. The case split (good / near B∖Bad / near Bad / boundary layer) is exhaustive.
- **Lower semicontinuity of Ñ and Borelness:**
  - Lemma H with ν = α_0 and μ = α_0 min(1, ½ min_j d(Ū_j, ∂D(R))) gives Ñ(u) ≥ Ñ(u_0) − kμ/t_0 for sup_{D̄(R)}|u − u_0| < μ;
  - the conditions are monotone in μ, so any smaller μ also works, which is lower semicontinuity;
  - new islands of u only increase Ñ;
  - Ñ ∘ (ζ ↦ u_ζ) is then Borel on Ω_0 ∖ E^ℓ_sing.
- **Lévy step:** the one-sided claim gives both tails, by the reverse-shift trick at ζ + a ∉ E, as in Theorem A(a).
- **Exponents:**
  - θ ≍ ε²/log, and α ≍ ε³/log^{1/2} (the second term of the min is the smaller one);
  - ρ² ≍ ε⁸R/log²;
  - P(E^ℓ_ML(θ)) with m = 6 gives θ⁴ ≍ ε⁸/log⁴, which is the binding term;
  - P(E^ℓ_nd) ≍ exp(−cε⁶R/log⁵), P(E_big(θ″)) ≍ exp(−cε⁴R), and P(E_L2) ≤ e^{−R/28} (GC′ with Lipschitz constant (14R)^{1/2};
    3.51R + 108 ≤ 4.9R for R ≥ 80);
  - the stated ε⁸/log⁴ is correct;
  - the range ε ≥ C_1R^{−1/4}log^{1/4}(eR) is right for range condition (R2); below it the bound is trivial.

**Theorem D(ii)–(iii) — VALID.** I checked the median comparisons line by line:
- if q < ¼, P(N < M − εR²/4) ≤ q gives m ≥ M − εR²/4;
- P(N > M + εR²/2) ≤ q + 1/80 < ½ gives m ≤ M + εR²/2;
- the resulting tail inclusions are as written.

Theorem A(a) with m = 6, i.e. exp(−cε⁴R/log⁵), is dominated by the ε⁸/log⁴ bound. For N_ℓ, Lemma T gives
Ñ_ℓ = N^< + Ñ ≤ N_ℓ ≤ Ñ_ℓ + S. The statement for ℓ ≤ 0 follows from F ↦ −F.

## 5. Proposition O; Theorem B and Proposition S

**Proposition O — VALID WITH FIXES (R4).** All numerical facts were re-computed with scipy (`code_audit_A/check_bessel_box.out`):
- j_{1,2} = 7.015587, J_0(r_0) = 0.300116, 1/J_0(r_0) = 3.3320 < 3.34.
- J_0(r_0 ∓ ½) = 0.262458 and 0.264202, both ≤ J_0(r_0) − 0.035 = 0.265116. The margins are 0.0027 and 0.0009: thin but
  positive.
- J_0 ≤ J_0(r_0) on [r_0 − ½, r_0 + ½].
- J_0(r_0) − J_0(r_0 − 2.5) = 0.6170 ≥ 0.61.
- 3.76^{20}/20! = 1.31·10^{−7} < 2·10^{−7}, and 2.26^{20}/20! = 5·10^{−12}.
- 0 < J_n ≤ (r/2)^n/n! on the relevant range, with j_{20,1} = 25.4 > 7.52.
- The k-count is ≥ n/17 − 2 for 20 ≤ n ≤ 5000.
- The sector S_k lies in D(z, 1.47) ⊂ D(z, 2).

The topological part of (iii) is correct: U_k ⊂ S_k, and each S_k contains a level component. (iv) and (v) are correct:
Cameron–Martin quasi-invariance plus the support of a centred Gaussian measure on C(K) being a closed subspace.

Wording issue in Consequence 1 (R4). "No function Φ satisfies K_0^ℓ ≤ Φ(sup|u|, s_A)" is stronger than what is proved. The
pairs (sup_{D(z,20)}|u_n|, s_A) vary with n, and the neighbourhoods in (iv) shrink, so a Φ that is finite everywhere but
unbounded near some point is not excluded. What is proved, and what refutes Lemma 7′ / Prop. 11′ at ℓ ≠ 0, is weaker: no Φ
is bounded on {sup|u| ≤ 1.2c, s_A ≥ 0.5c} (equivalently, no Φ that is monotone in both arguments). Consequences 2–3 are fine;
3 needs R ≥ r_0 + 2 ≈ 9.02, so "R ≥ 10" is fine.

**Proposition S — VALID.** Same flow-box argument as Theorem A(a): [Nodal] Lemma 2 for curves, Lemma 2^+(ii) for islands,
Lemma T for the conversion.

**Theorem B — conditional statement correctly stated, reduction correct.**
- Every loss term is accounted for:
  - pits near B (Prop. 11′_−);
  - (+)-type curves near good cells: arcs ≤ k_0, and islands inside D(z_i, 3) via Lemma M_ℓ with Σr_i² ≤ 9θR² ≤ θ_MR²;
  - near Bad: large ones via Lemma G_ℓ; small ones via Lemma M_ℓ with Σ(L + 2)² ≤ 15.7θR²;
  - boundary layer: 16R^{3/2} discs of radius 2, Σ r_i² = 64R^{3/2} ≤ 25θR² once θ ≥ 2.56R^{−1/2}.
- Each use of Lemma M_ℓ is separate and within its hypotheses: radii in [1, R], and L + 2 ≤ 2.8/θ ≤ R.
- The exponent p = max(3 + 6/m, q), up to logs, is right.
- For ℓ < 0 the N^>_ℓ statement is in fact unconditional (it is Theorem A for −F), which is consistent with what is stated.
- Lemma M_ℓ, Lemma χ and Lemma U are correctly labelled open.

**§7.3 item 1 (ledger 26) — VALID.** Islands of height ≤ t have their maxima among the critical points with values in
[ℓ, ℓ + t]. Muirhead's Thm t:smb (hypotheses checked, §2) gives c(R⁴t² + R²t).

## 6. Literature and novelty

### 6.1 Readings checked against the arXiv TeX sources (all in /tmp only)

**Priya (arXiv:2012.10302, `18Dec_Paper1_final.tex`) — reading CONFIRMED.**
- Theorem 1.6 (label thmrpw) concerns N_R(F_ν), "the nodal component count in B(R)" (l. 300), and its tree-type
  refinement.
- The string "level" occurs 0 times in the source.
- The lower bound (label thmlowerbound) is also nodal.

**BMM25 (arXiv:2303.07823 v2, `BMM_VarianceFormula.tex`) — reading CONFIRMED.**
- Assumption a:gen (l. 100–106): C³ paths; max_{|α|≤2}∂^αK → 0; the spectral support contains an open set or a sphere.
- Theorem t:vub (l. 423–430) holds for every ℓ ∈ ℝ and ⋆ ∈ {ES, LS}. The following remark says c can be c′(1 + ℓ^{2d}).
- Corollary c:vf2(2) (l. 439–446): for the monochromatic random wave, Var ≤ cR^{(3d+1)/2}, i.e. R^{7/2} in d = 2.
- Λ_R = [−R/2, R/2]^d (l. 289). The counting convention "contained in D (i.e. which intersect D but not its boundary)"
  is at l. 83.
- The quote "the proof does not extend to general levels/fields" (about Priya) is at l. 324. The claim that R^{7/2}
  "is valid at all levels" is at l. 457.
- Minor: the constructor's parenthetical "(in fact a C^{3+} condition)" is not in v2, which says "C³-smooth almost
  surely". This is immaterial.

**BMM22 (arXiv:1908.10708, `BMM.tex`) — reading CONFIRMED.**
- Corollary c:Variance RPW (l. 408–409): ES for ℓ ∈ (−∞,0) ∪ (0,0.87) ∪ [1,∞); LS for |ℓ| ≥ 1. Windows are open rectangles
  centred at 0 (D_R = RD), and κ = J_0(|x|) (l. 393).
- Theorem t:fluctuations RPW (l. 399) is the general version under a Dini-derivative condition at ℓ ≠ 0.
- The counting convention is at l. 205, and "fluctuations of order at least ⇒ variance of order at least" at l. 248–253.

**Muirhead (arXiv:1901.11336, `Second_moment_bound.tex`) — reading CONFIRMED.** Conditions c:1 and c:2, the explicit
statement that they hold for the RPW (l. 90), and Theorem t:smb (l. 95–99) are as quoted in constructor §2.5.

### 6.2 Search for later work

- **Forward citations (OpenAlex citation index, 2026-12-21):**
  - all 16 works citing BMM22, the 5 citing BMM25, the 5 citing Priya (published version), the 7 citing Muirhead 2020,
    and the 18 citing BMM24 (CLT for excursion components);
  - none gives a variance bound below R^{7/2}, or concentration at speed R, for component counts of the RPW at any ℓ ≠ 0.
- **Keyword searches** (arXiv API; OpenAlex 2022–2026): "random plane wave" with excursion, level set and variance;
  monochromatic waves with excursion; "excursion set components"; component count; Euler characteristic and random waves;
  concentration with excursion and components.
- **Relevant items found, and how they relate to the file:**
  - **Di Bernardino–Shevchenko–Todino, arXiv:2406.01725 (ALEA 23 (2026)), "DST24".** Their Theorem TCL is a CLT for the
    Euler–Poincaré characteristic φ(f, T_N, u) of RPW excursion sets in squares T_N of side 2N, at u ∉ {0, ±1}. The
    normalization is √(½L_1L_2) ≍ N^{3/2}, i.e. Var φ ≍ N³, with explicit V(u) ∝ φ(u)²u²(u² − 1)², which vanishes at
    u = 0, ±1.
    - Their φ(f, T, u) is the "modified Euler characteristic", #{local extrema above u in the interior} −
      #{saddles above u in the interior} (l. 107–109). This is exactly the constructor's χ_int, on squares
      T_N = [−N, N]².
    - Their Proposition th:variance (l. 237–245) holds "for any u in ℝ":
      (2N)^{−3}Var φ(f, T_N, u) = υ(u)(8π²)^{−1}((1 − √2)/3 + ln(1 + √2)) + O(N^{−1/2}).
    - So Lemma K, for squares and every level, is in print, with the exact constant. The constructor's Lemma K is an
      independent proof of the upper bound for discs.
    - The constructor does not cite it (F1). It does not touch component counts.
  - **Gass–Peccati–Stecconi, arXiv:2606.07842 (2026).** Local observables only: squared field, critical points, local
    maxima, level-set length and excursion area as Hausdorff measures. FGF_{1/2} limits. No component counts and no Euler
    characteristic (grep).
  - **Beliaev–Hegde, arXiv:2606.15630 (2026).** Excursion volumes only.
  - **Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076.** Uniform (norm-constrained) random waves. They state
    their definition "is intrinsically finite-dimensional, and hence it cannot include Berry's random waves on Euclidean
    spaces" (l. 263 of `1_2_intro.tex`).
  - **Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226.** Cumulants of critical points. They state "the Berry field …
    does not satisfy (ND_2)" (l. 513), so the RPW is excluded. This matters because a speed-R concentration of the signed
    count χ_int would give target (a) via Proposition R, and nothing of the kind is available.
  - **McAuley, arXiv:2601.04002.** Integrable covariance; excludes the RPW.
  - **Cheng–Liu–Shao–Xu, arXiv:2610.37240, and McAuley (AAP 2026).** The unbounded component only.
  - **Hirsch–Lachièze-Rey (AAP 2026).** Betti numbers under covariance decay; excludes the RPW.
  - **Hegde, arXiv:2612.12353.** Critical-point holes.

### 6.3 Novelty verdict
| Result | Verdict |
|---|---|
| Theorem A (speed-R concentration of pits at ℓ ≥ 0 / of N_ES at ℓ ≤ 0; Var ≤ R^{10/3+γ}) | NEW AS FAR AS WE CAN TELL |
| Corollary A′ (R³ ≲ Var N_ES(RD, ℓ) ≲ R^{10/3+γ}, ℓ < 0) | NEW AS FAR AS WE CAN TELL (the lower bound is BMM22) |
| Theorem C (Var N_ℓ, N^>, N^< ≤ R^{10/3+γ} at every ℓ; boxes via C.2) | NEW AS FAR AS WE CAN TELL (the Var χ_int ≍ R³ ingredient is DST24 for squares, F1) |
| Corollary C′ (R³ ≲ Var ≲ R^{10/3+γ} at BMM22's levels) | NEW AS FAR AS WE CAN TELL (the lower bound is BMM22) |
| Theorem D (speed-R lower tail of N_ℓ, N^>_ℓ at ℓ ≥ 0) | NEW AS FAR AS WE CAN TELL |

The identity N^> − N^< = χ(E_R) − P_R is elementary. I found no prior use of it to transfer variance bounds between
component counts, which agrees with the constructor's §2.5.

## 7. Fixes

**Must-fix (F).** There is no mathematical must-fix. One attribution must-fix:
- **F1 (attribution of Lemma K).** In §2.5 ("Euler characteristic"), next to Lemma K, and in Remark C.2, cite
  Di Bernardino–Shevchenko–Todino, arXiv:2406.01725, ALEA Lat. Am. J. Probab. Math. Stat. 23 (2026).
  - Their φ(f, T, u) = #{local extrema above u in the interior} − #{saddles above u in the interior} is exactly χ_int.
  - Their Proposition th:variance gives, for every u ∈ ℝ, (2N)^{−3}Var φ(f, [−N, N]², u) → υ(u)·c_0 with
    υ(u) = φ(u)²u²(u² − 1)² (so the leading term vanishes at u = 0, ±1).
  - Wording to add: Lemma K is an independent proof of the upper bound for discs. For squares (Remark C.2), the R³ bound
    for χ_int is DST24 Prop. th:variance and can be cited instead of re-proved.
  - The current text ("Lemma K below is a self-contained proof of the upper bound Var ≲ R³ for the planar RPW") lets a
    reader think this bound was not in print.
  - No theorem changes. The novelty of Theorems A, C and D is unaffected, because DST24 does not touch component counts.

**Optional (R):**
- **R1 (Remark C.2 typo).** The bound should read |1̂_{Λ_R}(λ)| ≤ C R²·min(1, (R|λ_1|)^{−1})·min(1, (R|λ_2|)^{−1}), not
  "C R·…". The conclusion ∫_{S¹}|1̂_{Λ_R}|²dσ ≤ CR is right: numerically ∫/R ∈ [1.7, 15.7] for R ∈ [10, 3000].
- **R2 (Remark A.2(3)).** The boundary layer should be RD ∖ (R − (1 + L)/r_D)D, not RD ∖ (R − 1/r_D − L)D. The area bound
  C_D R L is unchanged.
- **R3 (Lemma ∂ / ∂′ at ℓ < 0).** Replace "+ℓ" by "+|ℓ|" in log₂((2e^{870}M_j + ℓ)/|F(y_j) − ℓ|) and in X_j. The same
  applies to "+ℓ" in Lemma 7′_− and k′_0 if one ever uses them at ℓ < 0; the file uses them only at ℓ ≥ 0.
- **R4 (Proposition O, Consequence 1).** Replace "no function Φ" by "no Φ bounded on {sup_{D(z,20)}|u| ≤ 1.2c,
  s_A(u − ℓ; z) ≥ 0.5c}" (equivalently, no Φ nondecreasing in sup|u| and nonincreasing in s_A). That is what is proved, and
  it is what Lemma 7′ and Prop. 11′ would need.
- **R5 (cosmetic).** Proposition R: "180 log R" can be "167 log R". Lemma U_0: the constant 0.2 is about twice the true
  sup (≈ 0.100). `code_A/islands_sim.out` at ℓ = 1.0 reports 1113 islands but 1112 cells with one island (one maximum
  outside the cell grid, presumably). Evidence only; no change needed.

## 8. What I did not check

- **Book statements I did not have verbatim:** Adler–Taylor Thm 9.3.2 and Thm 11.2.1; Azaïs–Wschebor Props. 6.11–6.12 and
  Thm 6.4.
  - I checked the hypotheses as the constructor states them, and I recalled that AW Thm 6.4 allows marks that are
    continuous functions of a jointly Gaussian field such as the Hessian.
  - The sign convention of the Morse formula was validated by the two worked examples and by `code_A/euler_check.out`.
- **[Nodal] ingredients used verbatim** were taken as verified by the nodal audit (with fix M1): Lemmas P1, P2, P4,
  Lemma 2, Lemma J, Lemmas 4′, 10′, the internals of Prop. 5′, and (Iso), (Lévy′), (GC′). I checked only that each
  substitution u ↦ u − ℓ is legitimate and that no further use of ℓ = 0 is hidden; constructor §3 lists them, and I found
  none missing.
- **No constant chasing**, except where a main claim depends on a constant: Proposition O margins, Lemma U_0, the
  pigeonhole in Lemma ∂′, (T0), (L1b), (L2), and the median comparisons.
- **Theorem B** is conditional. Lemma M_ℓ, Lemma χ and Lemma U are open and were not audited as claims. The §7.3 items 2–3
  (heuristic, simulation) and §7.4 (failed routes) were not audited.
- **The Gass–Stecconi quote** (arXiv:2305.17586, about the Berry model) was not re-checked; it is not load-bearing.
- **DST24's proofs** were not checked; I read only the definitions and statements (φ = χ_int on squares; the variance
  proposition for every u ∈ ℝ). F1 is about attribution and does not depend on their proofs.
- **`code_A/`** scripts and outputs were read but not re-run. My own numerics are in `code_audit_A/check_bessel_box.py`
  (1 thread, nice 10); they are evidence only.
- **Literature search limits:** OpenAlex citation index plus the arXiv API (rate-limited during the search). No
  MathSciNet or zbMATH. Works not indexed by these services could have been missed.

## 9. Confirmation of version 2

Time: 2026-12-21 06:42 PST (from `TZ=America/Los_Angeles date`).

**Versions compared:**
- Version 2: `constructor_A.md`, md5 1f55fd59ae0ff493c881276e94e32bd7, 1052 lines (verified).
- Version 1: commit 867f83aa, md5 2900714b346291151fbd75cad51272d5, 1030 lines (verified with `git show`).
- Method: read-only `git diff 867f83aa -- targets/plane-wave-level/constructor_A.md`. It has 13 hunks (+44 / −22 lines),
  and I read every hunk. I read no blind_* file and nothing in code_blind_A/.

**Verdict: CONFIRMED.** Version 2 applies F1 and R1–R5 as specified in §7. It makes no other change of mathematical
content: no theorem, proof step, constant (other than 180 → 167 in R5) or tag changed.

**Fix by fix:**
- **Changelog** (new, after the preamble). It lists F1 and R1–R5 accurately.
- **F1** is applied in all three places.
  - §2.5 cites DST24 (arXiv:2406.01725; ALEA 23 (2026)). It defines their φ(f, T, u) as #extrema − #saddles above u in
    the interior, which is χ_int on squares. It states their variance limit for every u ∈ ℝ, with the factor
    φ(u)²u²(u² − 1)², where φ(u) is the Gaussian density (checked in the TeX). It says Lemma K is in print for squares
    and is an independent proof for discs.
  - Lemma K now carries a parenthetical pointing to DST24.
  - Remark C.2 says the square-box bound "can be cited instead of re-proved".
  - The constant c₀ ≈ 0.0094 > 0 is left unnamed and is distinguished from Lemma K's c_0. That is correct.
- **R1** (Remark C.2): C R → C R². The added clause "where one coordinate has modulus ≥ 1/√2" is true and is the reason
  ∫_{S¹}|1̂_{Λ_R}|²dσ ≤ CR. It is within R1's scope.
- **R2** (Remark A.2(3)): the layer is now RD ∖ (R − (1 + L)/r_D)D, exactly as specified.
- **R3** (Lemmas ∂ and ∂′): "+|ℓ|" now appears in all five places.
  - Lemma ∂: the Jensen bound, and the second moment E log²(2e^{870}M_j + |ℓ| + 1).
  - Lemma ∂′: X_j; the event "2e^{870}M_j + |ℓ| > 2^{s/2}"; and the condition 2^{s/2} ≥ 2|ℓ|.
  - No "+ℓ" is left in either lemma. The remaining "+ℓ" in Lemma G_ℓ, Lemma 7′_−, k_0, A.1 and Theorem D are used only at
    ℓ ≥ 0, as §7 R3 said, so no change is needed there.
- **R4** (Proposition O, Consequence 1): it now reads "no Φ bounded on {sup_{D(z,20)}|u| ≤ 1.2c, s_A ≥ 0.5c}".
  - It adds "in particular, no Φ nondecreasing in sup|u| and nonincreasing in s_A". "In particular" is the correct
    logical relation, and the "equivalently" in §7 R4 overstated it. A finite monotone Φ is bounded on that set by
    Φ(1.2c, 0.5c), so the first statement implies the second. The converse can fail, because a monotone Φ must also work
    outside the set.
  - The same weakening is applied to the restatements in §1 (Proposition O summary; Theorem B paragraph), §7.1 and §9
    item 1. This is declared in the changelog and only brings over-strong wording down to what is proved.
  - §9 item 1 still says "the local Bezout bound must use more than (sup|u|, s^ℓ_A)". This is an informal outlook
    sentence. Read as "a bound of the form of [Nodal] Lemma 7′", it is correct, so no change is needed.
- **R5** (Proposition R proof): 180 log R → 167 log R, in both cases.
  - 167 ≥ 1/(ln 2/60 − 1/180) ≈ 166.75, so CR·2^{−εR/60} ≤ Ce^{−εR/180} holds.
  - The trivial case still gives ε^pR ≤ (167 log R)³/R² ≤ C′.
  - The other two R5 remarks were marked "no change needed", and none was made.
- Everything else in the diff is line re-wrapping of the edited sentences.

**Informational, no change needed.** DST24 take N to be a positive integer. For real R, compare Λ_R with Λ_{2⌊R/2⌋}. The
frame between them has area O(R), so its critical-point count has second moment O(R²) by Minkowski over O(R) unit discs.
So the citation in Remark C.2 covers all R. Remark C.2 also keeps its own proof.

**Updated verdicts for version 2.** Ledger items #1, #7, #13, #17, #18 and #20 move from VALID WITH FIXES to VALID. All
other verdicts in §1 carry over unchanged, because the diff touches no other proof. The novelty verdict of §6.3 is
unchanged. There are no open F or R items.
