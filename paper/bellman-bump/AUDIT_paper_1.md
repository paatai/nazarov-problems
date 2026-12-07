# AUDIT_paper_1 — paper/bellman-bump (independent paper auditor 1)

Audited version: `main.tex` md5 f25ab31f1c6de023a23019a10a1a9344 (632 lines), `main.pdf` md5 f44b7dcb2530b1770b81d07538325e35
(13 pp.), `STATUS.md`, `code/check_cycles.py` (+ `code/check_cycles.txt`). `AUDIT_paper_2.md` was not read. Line numbers refer to
`main.tex`; statement numbers to the compiled PDF (checked against `main.aux`). Scratch work: `/tmp/audit1_build` (build),
`/tmp/audit1_code` (reruns and my own exact checks `thm12_check.py`, `thm12_quick.py`, `thm12_mid.py`).
Status of this file: FINAL (2026-12-07, about 2 h of audit).

## Summary

The mathematics is correct. I checked every step of the interpretation (Definition 2.1, Lemma 2.2) and of Theorems 1.1, 1.2,
1.3 and Corollary 1.4, as well as Remark 2.3, Lemma 2.4, Lemma 2.5 and (2.5). I also checked, beyond the task list, Proposition 3.1
with Remarks 3.2–3.3, Proposition 6.1 with Remark 6.2, Propositions 7.1 and 7.3, and Remark 7.2. I found no mathematical error.

**Theorem 1.2** (𝒲_K = ∅ for K > 0, 0 ≤ δ₁ < 4c/K, without (b)) had never been hostile-checked. I read its proof in §4
adversarially and found it **VALID**:
- every point at which B is evaluated lies in Ω°, and every half-open segment used lies in Ω°;
- every use of (a), (c_K), (d) and (e) has the right shape and direction (including the gain-region condition);
- the cycle closes on R_{Λ/ε}y, and the constants are right; the final inequality reduces to the polynomial identity
  θ³ + θ(1 − τ/2) − 2(1 − τ) − τ/2 = τ²(20 − τ)/64 ≥ 0.

I also confirmed it with my own exact-rational implementation, written from the text: 20 parameter sets with δ₁/c = (4/K)(1 − τ),
τ from 1 (δ₁ = 0) down to 1/2000, K from 1/4 to 100 (including K = 4 with δ₁/c = 999/1000), c ≠ 1, and s₀ limited by δ in some
sets and by P in others. The project's `code/check_cycles.py` also reproduces: 66361 exact checks, output identical to the
committed file. **Corollary 1.4** follows at once: **VALID**.

The build is clean, the committed PDF is current, and the metadata, author line and acknowledgment line are as required.

Three small wording corrections are required, none of them mathematical:
- **R1, R2:** two sentences about the open ranges call δ₁ ≥ 4c/K "not useful", which is false for K > 4 (that range then
  overlaps the useful range 4c/K ≤ δ₁ < c of Question 8.1).
- **R3:** one sentence says the unrefereed preprint [NRV] "proves" the conjecture for its class of Young functions. Lerner's
  refereed paper [Ler22] counts only logarithmic bumps as confirmed, so this should be phrased neutrally.

## FINAL VERDICT: **PASS WITH MINOR REVISIONS** (R1–R3, wording only)

Theorem 1.2: **VALID** (hostile). Corollary 1.4: **VALID**. Remark 2.3, Lemma 2.4, Lemma 2.5, (2.5): **VALID**.

## Detailed checks

### Task 1 — mathematics of the verified part

**Interpretation and classes (lines 87–88, 155–175).**
- Ω° (line 157) is exactly int Ω̂. A point with u = 0 forces L = 0 and has points with u < 0 nearby. Equality in any of
  A ∈ {0,1}, v = 0, L = 0, uv = δ or L = P√(uv) can be broken by a small move that leaves Ω̂. Conversely, all strict
  inequalities define an open set.
- (c_K) and (d) are the integrated forms of B'_A ≥ cuL (on L ≥ Kuv, which does not depend on A) and uvB'_L ≥ −δ₁uL ⟺
  B'_L ≥ −δ₁L/v (for uv > 0). The two points involved always span a segment inside Ω°: at fixed (u, v, L) the A-section is
  (0, 1), and at fixed (u, v, A) the L-section is (0, P√(uv)).
- (e) is the only possible meaning of −d²B ≥ 0 on a nonconvex domain (Remark 2.3).
- The reading is genuinely the weakest of the natural ones: B lives only on Ω°, and every condition is imposed only at
  interior points and on segments in Ω°. Any stronger reading (B on Ω̂, B ∈ C², concavity on the convex hull, …) gives a
  subclass, so nonexistence transfers. The phrase "the weakest reading we know" (line 87) is appropriately modest.

**Lemma 2.2 (lines 177–196).**
- (i) is correct. The A-segment and the L-segment lie in Ω°, and the A-segment lies in the gain region. Integration of B'_A ≥ cuL
  and B'_L ≥ −δ₁ℓ/v gives (c_K) and (d). For a closed segment in the open set Ω°, φ is C² on a neighbourhood of [0, 1] with
  φ'' = d²B[z−y, z−y] ≤ 0.
- (ii) is trivial.
- (iii) is correct. The closed segments [z + t₀(y−z), y] lie in Ω°, so φ is concave on (0, 1]. Then
  φ(t) ≥ μφ(1) + (1−μ)φ(t₀) ≥ μφ(1) with μ = (t−t₀)/(1−t₀) → t. Only φ ≥ 0 (lower half of (a)) is used.

**Section 2.3 (lines 210–225).**
- The rescaling claim checks condition by condition: (a), (b), (c_K), (d), (e) are all preserved by x ↦ μ⁻¹B(R_μx), because R_μ
  preserves uv, L, A and the gain region, and (d)'s right-hand side scales correctly (v ↦ v/μ).
- (2.6), (2.7) and (2.8) follow by dividing by u. (2.7) uses u(z + t(y−z)) = t·u(y) when u(z) = 0.
- The transfer of (2.6)–(2.8) to R_μ-images holds simply because R_μ maps valid configurations to valid configurations and
  preserves L, A, uv and the ratios u(y)/u(x).

**Theorem 1.1 (lines 90–93, proof lines 274–292).** Checked every line.
- The parameters exist: δ₁(λ+1)/(2λ) ↓ δ₁/2 < c, then θ, then ℓ.
- uv = λℓ < (λ+1)²ℓ/4 < δ, since (λ−1)² > 0. L ≤ λℓ < P√(λℓ) ⟺ λℓ < P².
- Z_w + t(Y_w − Z_w) = (tλw, (λ+1−tλ)ℓ/w, tλℓ, tθ), with uv = τ'(λ+1−τ')ℓ ≤ (λ+1)²ℓ/4 < δ.
  The L-constraint is equivalent to tλℓ < P²(λ+1−tλ), which holds.
- At t = 1/λ the point is X_w.
- The three moves are legitimate:
  - split toward Z_w (u = 0);
  - (c_1) at Y_w, where L = λℓ = uv, from θ/λ to θ;
  - (d) at (λw, ℓ/w, ·, θ/λ), from λℓ down to ℓ.
- Net increment: cθ(λ−1)ℓ − δ₁(λ²−1)ℓ/(2λ) = (λ−1)ℓη'.
- B is evaluated only at X_w, Y_w, Y'_w, X_{λw} ∈ Ω°. The only boundary contact is the discarded endpoint Z_w of a half-open
  segment, which Lemma 2.2(iii) handles. Hence, with Lemma 2.2(i), **every B ∈ C²(int Ω̂) satisfying (27) in int Ω̂ is covered**,
  which is the purpose of fix A1 in `targets/bellman-bump/AUDIT.md`. The paper does not reproduce the interior chain of fix A1;
  it uses the blind reconstruction's cycle T1 with θ < 1, which achieves the same thing more simply (STATUS.md says so
  correctly).
- The cycle is re-checked exactly by `check_cycles.py` (rerun, see Task 2).
- **VALID.**

**Theorem 1.3 (lines 102–104, §5 lines 360–458).** Checked every line.
- q = 5 − 2(λ + 1/λ) ∈ (0, 1]. α ∈ [½, 1] and a ∈ [¼, ½), using d ≥ 1.
- The identities (5.1) and (5.2) hold: 2^d(1−2a) = α, u_E = κ/2, s_E = 4^d qσ, L_E = (2^d(K−1)+α)σ, A_E = αθ.
  For X̄ = ½(R_λX + Y₀) and Ē = ½(R_κX + E_R), add the coordinates.
- Lemma 5.1:
  - (i): uv ∈ {σ, 4^i qσ} ≤ s_E < δ/2; Kσ < P√(qσ) ⟺ K²σ < P²q.
  - (ii): Lemma 2.4 with products σ, qσ, σ gives uv ≤ 2σ < 2·4^d qσ < δ.
  - (iii): uv = t(1−t)(4s_E − σ) + t²σ ∈ [t²σ, s_E + σ].
- (5.3): (2^d − ½)(K−1) + a_E = a_E·4^d q by the definition of a_E.
- Moves (1)–(6) and the combination into (5.4) are correct.
  - (1) cKσ·aθ.
  - (2) −δ₁aσ(K − a/2).
  - (3) weights λ/2 and (2−λ)/2.
  - (4) radial splits toward 0.
  - (5) (b) needs A_E = αθ ≥ θ/2; then (d) from L_E down to Kσ/2 ≤ L_E.
  - (6) split toward E_R, whose u = 0.
- The rescaled recursion and the induction β ≥ rσΓ are correct, so Γ ≤ 0.
- Limit:
  - λ_d ∈ (1, 2) exists uniquely; 4^d q_d = 2^d t > 1; a_E → (K−1)/t < ½.
  - (2 − λ_d)/q_d → 2/3, which gives the term (K−1)²/6.
  - D → ½(K − ¼) + (K−1)²/6 = (2K+1)²/24 = (K+½)²/6, hence ρ → 3K/(K+½)².
  - For K = 1, ρ = 1/(1 − a/2) → 4/3, as in Remark 5.2.
- All points are interior because θ < 1.
- **VALID.**

**Statements in §1.3 (line 110).**
- 3K/(K+½)² < 4/K ⟺ K² + 4K + 1 > 0, true for K > 0.
- For K ≤ 1 the gain region of (27)_K contains that of (27), so 𝒲_K ⊆ 𝒲₁.
- 3K/(K+½)² ≥ 1 ⟺ K ∈ [1 − √3/2, 1 + √3/2].
- **Correct.**

**Verbatim quotation (lines 64–84).**
- Compared with `data/src/P087/main.tex` lines 1051–1078 and the compiled arXiv text (`data/pdf/P087_arxiv.txt` lines 795–819).
  Word for word identical.
- The only differences have identical meaning or output:
  - macro renamings with identical output (`\ep` = `\varepsilon` → `\eps`; `\widehat\Om` → `\Oh`);
  - `{\it without}` → `\emph{without}`; the `\medskip`s are dropped;
  - cross-references are rendered as in the compiled PDF: (9), (27), Theorem 6.1, (8), "Remark 5";
  - ``almost" → ``almost''. The source uses T1 encoding, so its closing quote prints straight; negligible.
- "Pages 14–15", Theorem 9.1 and (31) (line 85) match the compiled PDF. Hypothesis (31) is described correctly.
- Line 151 (B₂ of NRV Theorem 6.1 has threshold L ≥ uv/ε(1/(uv))) matches NRV (15).
- NRV's (8) has a normalization slip (1/|J| on the left, u(J) on the right). The paper's (2.3), "in the normalization of the
  proof of Theorem 6.2", is the consistent version.

### Task 2 — HOSTILE CHECK of Theorem 1.2 and Corollary 1.4

Statement (line 98–100): K > 0, δ, P, c > 0, 0 ≤ δ₁ < 4c/K ⟹ 𝒲_K(δ, P, c, δ₁) = ∅. The proof is in §4, lines 299–351.

**Parameters (lines 302–307).**
- τ = 1 − δ₁K/(4c) ∈ (0, 1], ε = τ/2 ∈ (0, ½], θ = 1 − τ/4 ∈ [¾, 1), λ = 1/θ ∈ (1, 4/3].
- n exists since λ > 1, and Λ = λⁿ ≥ 4/τ ≥ 4.
- s₀ = Λ⁻² min{ε(1−ε)δ, P²/(2K²)}, L₀ = KΛs₀. Nothing depends on u₀.

**Identities (4.1) (line 319), recomputed by hand.**
- (1−ε)y₋ + ε(x₀, θ): the second coordinate is (Λ² − ε²)v₀/Λ + ε²v₀/Λ = Λv₀. The other coordinates are Λu₀, εL₀, εθ.
- (x_k, θ/λ) = λ⁻¹(x_{k+1}, θ) holds coordinatewise.
- R_{Λ/ε}y = (Λ²u₀/ε, εv₀, εL₀, εθ) = y*.
- (x_n, εθ) = (Λ²u₀/ε, εv₀, ΛL₀, εθ), so it differs from y* only in L, and εL₀ ≤ ΛL₀.
- y* is y built with u₀Λ/ε in place of u₀: (Λ·u₀Λ/ε, Λs₀ε/(u₀Λ), …) = y*. So the cycle iterates.

**Memberships (lines 323–332).**
- (i) uv(x_k) = λ^{2k}s₀ ≤ Λ²s₀ ≤ ε(1−ε)δ ≤ δ/4.
  - L/(uv) = KΛ/λ^k ≥ K, so x_k is in the gain region for every A.
  - L < P√(uv) ⟺ K²Λ²s₀ < P², which holds since K²Λ²s₀ ≤ P²/2.
- (ii) uv(y) = Λ²s₀ < δ; εL₀ < L₀ = KΛs₀ < PΛ√s₀ = P√(uv(y)).
- (iii)
  - Along (y₋, (x₀, θ)]: q(t) = t(1−t)(Λ² − ε²)s₀/(ε(1−ε)) + t²s₀ ≤ δ/4 + δ/4.
    The second term uses s₀ ≤ Λ²s₀ ≤ δ/4, which the text leaves implicit but is obvious.
  - The L-constraint holds since (tL₀)² = t²K²Λ²s₀² < t²P²s₀ ≤ P²q(t).
  - All coordinates are positive (v₋ > 0 because Λ > ε), and tθ < 1.
- (iv) Multiplication by t ∈ (0, 1] maps Ω° into itself.
- B is evaluated only at y, (x_k, θ), (x_k, θ/λ), (x_n, εθ) and y*, all in Ω°. The points y₋ and 0 are only discarded endpoints of
  half-open segments (Lemma 2.2(iii)).

**Moves (lines 334–341).**
- Split toward y₋, with u(y₋) = 0, y = y₋ + ε((x₀, θ) − y₋) and t = ε ∈ (0, 1]: (2.7) gives g(y) ≥ g(x₀, θ).
- For 0 ≤ k < n:
  - (c_K) at (x_k, ·) from θ/λ to θ, in the gain region by (i): increment cλ^kL₀θ(1 − λ⁻¹).
  - Radial split toward 0 with t = 1/λ: g(x_k, θ/λ) ≥ g(x_{k+1}, θ).
- (c_K) at (x_n, ·) from εθ to θ: cΛL₀θ(1 − ε).
- (d) at (Λ²u₀/ε, εv₀, ·, εθ), with uv = Λ²s₀, from ΛL₀ down to εL₀: −δ₁(Λ² − ε²)L₀²/(2Λ²s₀).
- Every move has the right shape (same coordinates except one), the right direction (A' ≤ A, L' ≤ L) and both endpoints in Ω°.
  (b) is never used.

**Constants (lines 342–351).**
- (1 − λ⁻¹)Σ_{k<n}λ^k = (Λ − 1)/λ and L₀/(Λ²s₀) = K/Λ, which gives the displayed η.
- (1 − Λ⁻¹)/λ ≥ θ², since 1/λ = θ and 1/Λ ≤ τ/4 = 1 − θ.
- The loss factor satisfies (δ₁K/2)(1 − ε²/Λ²) ≤ δ₁K/2 = 2c(1 − τ).
- Hence η/(cΛL₀) ≥ θ³ + θ(1 − τ/2) − 2(1 − τ). This exceeds τ/2 by exactly τ²(20 − τ)/64 ≥ 0, checked symbolically; the paper
  uses Bernoulli, (1 − τ/4)³ ≥ 1 − 3τ/4, which is also correct.
- So η ≥ cΛL₀τ/2 > 0 and η does not depend on u₀.
- After m cycles, g(y) ≥ mη + g(R^m_{Λ/ε}y) ≥ mη, which is a contradiction.

**Hostile probes.**
- Degenerate parameters, all fine:
  - δ₁ = 0 (τ = 1, n = 5);
  - K → 0: s₀ is limited by δ, and L₀ → 0 harmlessly;
  - K → ∞: s₀ is limited by P;
  - K < 1 and K > 4.
- No quantifier problem: λ, n, Λ, s₀ and L₀ are fixed before u₀, and u₀ ranges over (0, ∞).
- No limit interchange other than the one inside Lemma 2.2(iii).
- At δ₁ = 4c/K exactly, ε = 0 and the construction degenerates, as it should.
- Consistency with known constructions: NRV's B₂ has the variable threshold uv/ε(1/(uv)), which is unbounded relative to uv as
  uv → 0, and Proposition 7.3 excludes its ansatz for fixed K. So there is no clash.

**Numerics.**
- `code/check_cycles.py` rerun: 66361 exact checks, "all exact checks passed", 67.7 s. Output identical to the committed
  `code/check_cycles.txt`.
- My own independent exact check `thm12_check.py` is written from the text, not from `check_cycles.py`. For each parameter set it:
  - verifies each move's shape, endpoints in Ω° and gain region;
  - decides each half-open segment exactly (each constraint is a polynomial of degree ≤ 2 in t; it strips the factor t^r and
    counts roots exactly). The checker was validated on four bad segments, all rejected;
  - accumulates the guaranteed increment step by step and compares it with the paper's closed form η;
  - verifies η ≥ cτΛL₀/2, η independent of u₀, and explicit chaining of consecutive cycles.

  Results:

| K | c | δ₁/c = (4/K)(1−τ) | δ, P | τ | n | η/(cΛL₀) (≥ τ/2) |
|---|---|---|---|---|---|---|
| 1 | 1 | 18/5 | 1, 1 | 1/10 | 146 | 0.05329 |
| 4 | 2/3 | 49/50 | 1/1000, 3 | 1/50 | 1058 | 0.01015 |
| 1/4 | 5 | 392/25 | 9, 1/7 | 1/50 | 1058 | 0.01015 |
| 20 | 1 | 9/50 | 1, 1 | 1/10 | 146 | 0.05329 |
| 7/2 | 5 | 38/35 | 9, 1/7 | 1/20 | 349 | 0.02588 |

  (Further rows near τ = 1/100, 1/250, 1/1000: see "Numerics, continued" below.) In every case all identities, memberships,
  move shapes and gain-region conditions hold exactly, and the increment equals the closed form.

**Verdict on Theorem 1.2: VALID.** No fix is needed. The presentation is complete; the two implicit one-line steps (s₀ ≤ δ/4 in
(iii), and K√s₀ < P in (ii)) are immediate.

**Corollary 1.4 (lines 106–108, 354).** For 0 < K ≤ 4, δ₁ < c ≤ 4c/K, so Theorem 1.2 applies. **VALID.** The weaker version from
Theorems 1.1 and 1.3 alone (K ≤ 1 + √3/2, with (b) when K > 1; line 110) is also correct.

### Task 3 — Remark 2.3, Lemma 2.4, Lemma 2.5, (2.5)

- **Remark 2.3 (line 199). VALID.**
  - Both points have uv = δ, A = L = 0, so they lie in Ω̂.
  - Their midpoint is (5√δ/4, 5√δ/4, 0, 0) with uv = 25δ/16 > δ.
  - {u, v ≥ 0, L ≤ P√(uv)} is convex because the geometric mean is concave.
  - The Bellman points can lie on ∂Ω̂ (A_J = L_J = 0 when there are no charges inside J).
  - One sentence is slightly loose: "the proofs … use only points and segments of Ω°". The discarded endpoints Z_w, y₋, E_R
    and 0 are outside Ω°; B is never evaluated there. See O1.
- **Lemma 2.4 (lines 202–208). VALID.**
  - Case h₁h₂ ≥ 0: f(τ) = (m₁ + τh₁)(m₂ + τh₂) has f'' = 2h₁h₂ ≥ 0, so the maximum is at p or q.
  - Case h₁h₂ < 0: τh₁ and τh₂ have opposite signs, so (WLOG) r₁ ≤ m₁ and r₂ ≤ m₂ + |h₂| ≤ 2m₂, because
    m₂ − |h₂| = min{p₂, q₂} ≥ 0.
  - Nonnegativity of r gives r₁r₂ ≤ 2m₁m₂.
  - Also re-checked exactly by the script on 3000 random rational segments.
- **Lemma 2.5 (lines 230–243). VALID.**
  - m = ½(x_{J₊} + x_{J₋}) = x_J − a e(x_J) by (2.2).
  - L_J ≥ a_J u_J v_J and A_J ≥ a_J, because these are the J' = J terms of the sums. So m, p ∈ Ω̂.
  - The segment [x_{J₋}, x_{J₊}] ⊂ Ω̂ by Lemma 2.4 (uv ≤ max{δ/2, δ/2, 2u_Jv_J} ≤ δ) and convexity of the other constraints.
  - (e) on Ω̂ gives B(m) ≥ average.
  - (d), with v_J > 0: −δ₁au_J(L_J − au_Jv_J/2) ≥ −δ₁au_JL_J.
  - (c_K) gives the gain ca u_JL_J if L_J ≥ Ku_Jv_J; (b) gives ≥ 0 otherwise.
  - The case a = 0 needs only (e).
- **(2.5) (lines 146–150). VALID.**
  - It is Lemma 2.5 with K = 1. The hypothesis v_{J'} > 0 of the lemma is not repeated at line 146, but it is automatic there,
    because v is a weight (positive a.e.).
  - The first-order reading (B'_A + uvB'_L ≥ (c − δ₁)uL, the derivative in the direction e) is correct.

### Task 4 — attribution and openness

- **What the result says.**
  - Abstract (line 41): "they say nothing about the conjecture itself".
  - §1.4 (line 113): "They do not say anything about the one-sided bump conjecture itself".
  - §8 (line 574): "This paper does not address the one-sided bump conjecture itself".
  - The dyadic example is correctly presented as consistent with the conjecture (unbounded bump constant; Remark 3.2(1)
    checked).
  - "Close this Bellman route for the stated thresholds" is accurate. The route needs B ∈ 𝒲̄ᵇ_K with δ₁ < c (Proposition 6.1,
    checked below); Corollary 1.4 with Lemma 2.2(ii) excludes it for K ≤ 4.
- **Precision of the open ranges.**
  - Line 113 calls "the cases δ₁ ≥ 4c/K" "not useful for the argument of [NRV]". For K > 4 these cases include
    4c/K ≤ δ₁ < c, which is useful and is exactly Question 8.1. The same issue occurs in line 587 after Question 8.2.
  - This is a wording error, not a mathematical one. See R1 and R2.
- **Novelty.**
  - §1.6 (line 118): "We are not aware of any work after [NRV] that discusses the function (27), and the results are new as far
    as we can tell." This is consistent with `targets/bellman-bump/AUDIT.md` ("NEW AS FAR AS WE CAN TELL; NRV was never
    published beyond arXiv; none of its 7 citing works treats (27)").
  - Theorem 1.2 is not covered by that literature check explicitly, but it concerns the same function (27), so the same
    conclusion applies.
- **Unrefereed preprints.**
  - [Zho] (line 57 and bibliography): neutral ("claims a proof … we have not checked it, and nothing in this paper depends on
    it"). Verified online: arXiv:2610.35949, "The Separated Orlicz Bump Theorem in L²", Zhou Yuekai. The abstract matches the
    description (separated Orlicz bump estimates for a class of doubling Young functions via positive operators; the final
    section outlines removal of the doubling assumption).
  - [NRV] is labelled "preprint (2013)" in the bibliography, but line 57 says "the preprint [NRV] proves it for the class of
    Young functions described in [NRV, Theorem 3.1]". That asserts the correctness of an unrefereed work, which the present
    paper did not verify; the paper itself corrects a slip in NRV §8, see Remark 6.2(1). Lerner's refereed [Ler22] (§6.3,
    verified online) says "This conjecture is still open. In the particular case when A(t) = t^p/log^{1+ε}(e+t) it was
    confirmed in [2, 5, 6]", that is [CRV], Hytönen–Pérez (JMAA 2015) and [La], and does not cite [NRV] at all. See R3.
  - [Ler22] quote verified: arXiv:2008.05866, §6.3 "On the separated bump conjecture": "This conjecture is still open."
- **Attribution of the problem.**
  - Correct: NRV §9, pp. 14–15, (27) and Remark 5.
  - NRV Theorem 9.1 with hypothesis (31) is described accurately.
  - Theorem 1.1's statement "the function asked for in [NRV, §9] does not exist" (line 96) is justified: NRV ask for
    "sufficiently small δ₁", and the argument needs δ₁ < c.

### Task 5 — build and metadata

- Three passes of `pdflatex -interaction=nonstopmode` in `/tmp/audit1_build`:
  - no errors, warnings, undefined references or citations, and no over- or underfull boxes;
  - the only "warning" match in `main.log` is the package name `infwarerr`.
- The committed PDF is current:
  - the rebuilt PDF has the same size (415296 B), 13 pages and identical `pdftotext -layout` text;
  - the 66 differing bytes are exactly `/CreationDate`, `/ModDate` and `/ID`.
- `pdfinfo`: Author exactly "Curated by Paata Ivanisvili"; Creator and Producer empty. Line 35 is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and line 5 sets `pdfauthor`, `pdfcreator={}` and `pdfproducer={}`.
- The last line before `\begin{thebibliography}` (line 596, under `\subsection*{Acknowledgments}`) is, character for character,
  the required acknowledgment sentence specified in the audit task. Per the writing rule it is not repeated here.
- A case-insensitive scan of `main.tex`, `STATUS.md` and `code/` for company, lab, product and agent words finds nothing outside
  line 596 (the "llm" hits are inside "Bellman"). STATUS.md line 16 mentions "software agents" generically, with no company names.

### Additional checks (not in the task list)

- **Proposition 3.1, Remarks 3.2–3.3. VALID.**
  - ∫_{I_k}v = s4^{−k}, A_{I_k} = 1, L_{I_k} = s, and the sum is (N/2 + 1)s; also exact in the script.
  - Bump constant: 2^{−N}Φ(2^N/M) ≤ 1 for all N contradicts Φ(t)/t → ∞.
  - Remark 3.2(2): the hypotheses of Lemma 2.5 hold with s = min{δ/2, P²}; the telescoping bound is correct.
  - Remark 3.3: x_{I_k} = Y_{2^{k−1}}, x_{J_k} = Z_{2^k}, and the midpoint is X_{2^k}; δ₁ < 4c/3 at λ = 2, θ = 1.
- **Proposition 6.1 (lines 473–507). VALID.**
  - h' = G + 1/Ψ is nondecreasing, so h is convex; the perspective argument for T is correct.
  - 0 ≤ T(A+1, N) ≤ N.
  - (6.2): the interval lies in (0, N], since A + 1 − a ≥ 1, and has length ≥ Na/4.
  - Cauchy–Schwarz step correct; M/4 · au_J²v_J/(C_Φβ) = cKau_J·u_Jv_J.
  - The two cases are combined with Lemma 2.5; the constant (1 + 2M)/(c − δ₁) is right.
- **Remark 6.2(2).** The map B(u, v/t, L/t, A) ∈ 𝒲̄ᵇ_K(tδ, P√t, c/t, δ₁/t) checks condition by condition.
- **Proposition 7.1. VALID.**
  - (i): infima preserve inequalities of the form B(x) − B(x') ≥ r(x, x') and concavity; μB*(R_{1/μ}x) = B*(x).
  - (ii): the α-maximization and the case F_s = 0 are correct; identity (7.1) is checked symbolically by the script.
  - Remark 7.2: see O2.
- **Proposition 7.3. VALID.**
  - Steps (1)–(6) are each checked. In (4) the segment lies in Ω̂ because uv(τ) ≥ τδ and τL² ≤ P²δ.
  - The bootstrap h(L, 1) ≥ jcL²/K contradicts h ≤ CL²/P².
- **STATUS.md.** Accurate: status table, code run time, reference count (10), and the dependency list in case Theorem 1.2 were
  rejected. Not needed now.

## Hostile verdicts (summary)

| Item | Verdict | Fixes |
|---|---|---|
| Theorem 1.2 (𝒲_K = ∅, δ₁ < 4c/K, no (b)) | **VALID** | none |
| Corollary 1.4 (K ≤ 4, δ₁ < c) | **VALID** | none |
| Remark 2.3 | **VALID** | optional O1 (wording) |
| Lemma 2.4 | **VALID** | none |
| Lemma 2.5 and (2.5) | **VALID** | none |
| Definition 2.1, Lemma 2.2, Theorems 1.1, 1.3 (re-check) | **VALID** | none |

## Required changes

- **R1 (line 113, §1.4).** The open-range sentence is wrong for K > 4.
  - Replace "as do the cases $\delta_1\ge4c/K$, which are not useful for the argument of \cite{NRV}, and Theorem~9.1 …"
  - with "as do the range $\delta_1\ge\max\{c,4c/K\}$, which is not useful for the argument of \cite{NRV}, and
    Theorem~9.1 …".
  - Together the two clauses then cover exactly δ₁ ≥ 4c/K for every K, and only the second is called not useful.
- **R2 (line 587, after Question 8.2).**
  - Replace "Such functions would not be useful for the argument of \cite{NRV}, but the answer …"
  - with "For $\delta_1\ge c$ such functions would not be useful for the argument of \cite{NRV} (for $K>4$ the range
    $4c/K\le\delta_1<c$ is Question~\ref{q:large}), but the answer …".
- **R3 (line 57, §1.1), neutral citation of an unrefereed preprint.**
  - Replace "and the preprint \cite{NRV} proves it for the class of Young functions described in \cite[Theorem~3.1]{NRV};"
  - with "and the unrefereed preprint \cite{NRV} gives a proof for the class of Young functions described in
    \cite[Theorem~3.1]{NRV};".
  - Any equivalent neutral wording is fine (e.g. "presents a proof … (not published in a journal)").
- After the edits, recompile 3× and update the md5s in STATUS.md.

## Optional suggestions

- **O1 (line 199, Remark 2.3).**
  - Replace "The proofs of Theorems~1.1--1.3 use only points and segments of $\Oi$."
  - with "The proofs of Theorems~1.1--1.3 evaluate $B$ only at points of $\Oi$ and use (e) only on closed segments contained in
    $\Oi$; the endpoints with $u=0$ of the half-open segments in Lemma~2.2(iii) lie outside $\Oi$ and are never evaluated."
- **O2 (line 545, Remark 7.2).** The example F = A shows that the conditions F_L = F_A = 0 in (2) cannot be dropped. That case (2)
  as a whole cannot be omitted is shown already by F = const.
  - Replace "The case (2) cannot be omitted:" with "The conditions $F_L=F_A=0$ in (2) cannot be omitted:".
- **O3 (line 357, Remark 4.1).**
  - Replace "whose third coordinate decreases from $K\Lambda$ times to $K$ times the product of the first two"
  - with "at which the ratio $L/(uv)$ decreases from $K\Lambda$ to $K$". The third coordinate itself increases.
- **O4 (line 60).** "which is then proved with a Bellman function" could read "which is then proved, under an additional
  condition on $\Phi$, with a Bellman function", matching the next sentences and R3.
- **O5 (observation; no change recommended without a separate check).** None of the proofs of Theorems 1.1–1.3 uses the upper
  bound B ≤ u in (a). The cycles give g(y) ≥ mη + g(R^m y) ≥ mη, which contradicts the finiteness of g(y); Lemma 2.2(iii) uses only
  B ≥ 0. So the theorems hold with (a) replaced by B ≥ 0. If the coordinator wants to state this, it should be recorded as a
  separate claim and checked.
- **O6.** Once both paper audits accept Theorem 1.2, the abstract and §1.3 could lead with δ₁ < 4c/K. For K = 1 that is δ₁ < 4c,
  and Theorem 1.1 becomes the simpler special cycle. This is a presentation choice for the coordinator; the current layering
  (verified 2c first) is honest.
- **O7 (line 607, [LS]).** Lerner's bibliography in [Ler22] gives the page range "47–52" for Lacey–Spencer, Concr. Oper. 2 (2015),
  no. 1. If the publisher's page confirms it, add "47--52"; Crossref has none, as STATUS.md notes.

## Numerics, continued (my `thm12_check.py`; all checks exact)

δ₁/c = (4/K)(1 − τ) in every row, i.e. at distance τ·4/K below the threshold.

| K | c | δ₁/c | δ, P | τ | n | Λ | η/(cΛL₀) (≥ τ/2) | per-k checks |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 18/5 | 1, 1 | 1/10 | 146 | 40.30 | 0.053290 | all k |
| 20 | 1 | 9/50 | 1, 1 | 1/10 | 146 | 40.30 | 0.053290 | all k |
| 7/2 | 5 | 38/35 | 9, 1/7 | 1/20 | 349 | 80.64 | 0.025876 | all k |
| 4 | 2/3 | 49/50 | 1/1000, 3 | 1/50 | 1058 | 200.99 | 0.010149 | all k |
| 1/4 | 5 | 392/25 | 9, 1/7 | 1/50 | 1058 | 200.99 | 0.010149 | all k |
| 1/4 | 1 | 396/25 | 1, 1 | 1/100 | 2394 | 400.41 | 0.0050338 | all k |
| 1 | 2/3 | 99/25 | 1/1000, 3 | 1/100 | 2394 | 400.41 | 0.0050338 | all k |
| 2 | 5 | 99/50 | 9, 1/7 | 1/100 | 2394 | 400.41 | 0.0050338 | all k |
| 4 | 1 | 99/100 | 1, 1 | 1/100 | 2394 | 400.41 | 0.0050338 | all k |
| 6 | 2/3 | 33/50 | 1/1000, 3 | 1/100 | 2394 | 400.41 | 0.0050338 | all k |
| 1/4 | 5 | 1992/125 | 9, 1/7 | 1/250 | 6905 | 1000.7 | 0.0020057 | endpoints + monotonicity |
| 1 | 1 | 498/125 | 1, 1 | 1/250 | 6905 | 1000.7 | 0.0020057 | endpoints + monotonicity |
| 2 | 2/3 | 249/125 | 1/1000, 3 | 1/250 | 6905 | 1000.7 | 0.0020057 | endpoints + monotonicity |
| 4 | 5 | 249/250 | 9, 1/7 | 1/250 | 6905 | 1000.7 | 0.0020057 | endpoints + monotonicity |
| 6 | 1 | 83/125 | 1, 1 | 1/250 | 6905 | 1000.7 | 0.0020057 | endpoints + monotonicity |
| 1 | 1 | 999/250 | 1, 1 | 1/1000 | 33173 | 4000.95 | 0.00050037 | endpoints + monotonicity |
| 4 | 1 | 999/1000 | 1, 1 | 1/1000 | 33173 | 4000.95 | 0.00050037 | endpoints + monotonicity (Corollary 1.4 boundary) |
| 5/2 | 7 | 1999/1250 | 2, 1/3 | 1/2000 | 71894 | 8000.92 | 0.00025009 | endpoints + monotonicity |
| 1 | 1 | 0 | 1, 1 | 1 | 5 | 4.214 | 0.80402 | all k (δ₁ = 0) |
| 100 | 3 | 1/26 | 1/2, 2 | 1/26 | 481 | 104.31 | 0.019720 | all k |

- "All k": every step k = 0, …, n of every cycle was checked: identities, both A-move points in Ω° and in the gain region,
  and the landing point.
- "Endpoints + monotonicity": k ∈ {0, 1, 2, n−2, n−1, n} were checked exactly, plus the facts used for the other k. These are
  uv = λ^{2k}s₀ increasing, L/(uv) = KΛ/λ^k decreasing to K, and the L-constraint ⟺ K²Λ²s₀ < P², independent of k. For these
  rows the A-move gains are summed with the geometric-series formula; for the "all k" rows the sum is direct and matches η
  exactly.
- In every row:
  - every identity, membership (points and half-open segments, decided exactly), move shape and gain-region condition holds;
  - the increment equals the paper's closed form η;
  - η ≥ cτΛL₀/2;
  - η is the same for two values of u₀;
  - two or three consecutive cycles chain exactly (end of cycle j = start of cycle j+1).
- Two regimes of s₀ are covered: limited by δ (δ = 1/1000) and limited by P (P = 1/7, 1/3).
- Both scripts finished with exit code 0:
  - `thm12_quick.py`: the rows with τ ∈ {1/10, 1/20, 1/50} and the τ = 1/1000 (K = 1) and τ = 1/2000 rows; "41897 exact
    checks passed".
  - `thm12_mid.py`: the τ = 1/100 and 1/250 rows, the K = 4 / 999/1000 row, δ₁ = 0 and K = 100; "190489 exact checks passed".
  - The larger `thm12_check.py` duplicates these rows and was stopped before finishing, since it adds nothing.

## Re-review (round 1)

Revised version: `main.tex` md5 44bb4d99dbfbfed8c1022edb41cc20a2 (632 lines; identical to `git show 897c78a:paper/bellman-bump/main.tex`;
the working tree is clean), `main.pdf` md5 0acd347e63447ee3c46cab827e9f5d75 (13 pp.). It was compared with the audited version
f25ab31f… = `git show b36a24b:paper/bellman-bump/main.tex`. `REVISIONS.md` and `AUDIT_paper_2.md` (for its R1) were read.

**Verdict: PASS.**

### 1. Diff against the audited version
`diff` reports exactly four changed lines, `57c57`, `113c113`, `271c271` and `587c587`. Each is a replacement inside an existing
line; the line count is still 632 and no other byte of `main.tex` changed.

| Line | Edit | Applied as specified? | Correct? |
|---|---|---|---|
| 57 (§1.1) | my R3: "the preprint [NRV] proves it for" → "the unrefereed preprint [NRV] gives a proof for" | yes, verbatim | yes: neutral, and consistent with the treatment of [Zho] in the same paragraph |
| 113 (§1.4) | my R1: "as do the cases δ₁ ≥ 4c/K, which are not useful" → "as do the range δ₁ ≥ max{c, 4c/K}, which is not useful" | yes, verbatim | yes: with the preceding clause (K > 4, 4c/K ≤ δ₁ < c) it covers exactly δ₁ ≥ 4c/K for every K > 0, and only δ₁ ≥ c is called not useful. "as do …, and Theorem 9.1 …" has a compound subject, so the plural verb is right |
| 271 (Remark 3.2(2)) | audit 2's R1: "three respects: …; the condition (b) is not used; and …" → "two respects: …; and δ₁ < c is replaced by δ₁ < 2c. Neither argument uses the condition (b)." | yes, verbatim (compared with `AUDIT_paper_2.md` lines 414–418) | yes, see below |
| 587 (after Question 8.2) | my R2: "Such functions would not be useful …" → "For δ₁ ≥ c such functions would not be useful … (for K > 4 the range 4c/K ≤ δ₁ < c is Question~\ref{q:large}) …" | yes, verbatim | yes. `q:large` renders as "Question 8.1" |

On line 271: Remark 3.2(2) is carried out for B ∈ 𝒲̄₁, the class without (b). It uses only two conclusions of Lemma 2.5: ≥ 0
when a_J = 0, and ≥ (c − δ₁)a_Ju_JL_J when L_J ≥ u_Jv_J, which holds with equality at the charged intervals I_k. Neither
conclusion involves (b); only the "in all cases" bound of Lemma 2.5 does. So the old clause wrongly listed "(b) is not used" as an
improvement of Theorem 1.1, and the new text is accurate. I missed this clause in round 1 (my additional check of Remark 3.2
verified the argument but not this sentence); audit 2 was right to require the fix.

### 2. Build (`/tmp/audit1_rebuild`, 3 × `pdflatex -interaction=nonstopmode`)
- All passes exit 0. The log has no warnings, errors, undefined references or citations, and no over- or underfull boxes. The
  only grep hits are the package names `infwarerr` and `rerunfilecheck`, the latter reporting "File `main.out` has not changed".
- `pdftotext` shows no "??".
- The committed PDF is current. The rebuilt PDF has the same length (415573 B), 13 pages and identical `pdftotext -layout`
  text; the 62 differing bytes are exactly `/CreationDate`, `/ModDate` and `/ID`.
- All four edits render as intended (PDF text lines 43–44, 141, 391–392, 802–803).
- Metadata is unchanged: Title "Nonexistence of a Bellman function for one-sided bumps"; Author exactly "Curated by Paata
  Ivanisvili"; Creator and Producer empty.
- Lines 1–40 (preamble, `\hypersetup`, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`) and lines 595–598 (the
  acknowledgment block before `\begin{thebibliography}`) are byte-identical to the audited version. So the required last line is
  unchanged, and there is still no other mention of companies or agents.

### Optional (bookkeeping, not in the paper)
- `STATUS.md` line 17 (the "Paper:" bullet) still gives the audited md5s (f25ab31f…, f44b7dcb…) without saying so. The history
  entry at line 75 has the current ones (44bb4d99…, 0acd347e…). Update line 17, or label its values "audited version".

No further changes are required.
