# Hostile audit C (third pass) — flotation-homothety (N123): constructor C's C⁴ local rigidity

Curated by Paata Ivanisvili

Auditor role: hostile referee (`targets/ROLES.md`). Date: 2026-12-09. No git write command was run. Files written: this file and
`code_hostile_C/` (scripts and their `*.txt` outputs, all small). All runs used `nice -n 10`, `timeout 600` and one or two cores.

## 0. Version audited

- `targets/flotation-homothety/constructor_C.md`, 801 lines, md5 `c3362979bd3b9b75232202b28a1bbf2f`, last commit `387cc494`
  (2026-12-09 02:33 UTC, "constructor C (C^4 local rigidity, unaudited)").
- `code_C/`: `constants_C.py` (md5 `8546af50…`), `lemmaI_symbolic.py` (`a9f386b2…`), `numerics_C.py` (`5a44f672…`),
  `xi_fd_check.py` (`c5e3cd0d…`), `xi_sampling_check.py` (`90bee4f8…`), with their shipped outputs.
- References:
  - `paper/flotation-homothety/main.tex` (version 2): `thm:local` l.126; `prop:reform` l.211; `prop:limit` l.232;
    `lem:chord` l.314; `lem:psi2` l.335; `lem:FFpsi` l.411; the standing assumptions l.530; `lem:chordseg` l.550;
    `lem:functionals` l.638; `lem:multipliers` l.694 and its proof l.707–713; `lem:normalise` l.751–776;
    the proof of `thm:local`(b) l.840–846; `rem:defect` l.890; `prob:m2` l.916–920; `rem:m5` l.922–927; the summary l.930.
  - Earlier verified material: `AUDIT.md` (second-pass verdicts), `audit_hostile_B.md`, `blind_reconstruction_B.md`,
    `constructor_B.md`.

## 1. Verdicts

| Claim (ledger row of constructor_C.md §12) | Verdict |
|---|---|
| **Theorem C4(a)** (row 15): (N), ‖v‖_{C⁴} ≤ 1.37·10⁻⁴, K^D = λK, λ ≤ 0.4 ⇒ K = B | **VALID** |
| **Theorem C4(b)** (row 16): GL(2) form, D ∈ (½ − 1/9, ½), γ₄ = 3.8·10⁻⁷ | **VALID** |
| **Variant** (row 17): λ₀ = ½, ε = 0.152, γ₄ = 1.95·10⁻⁷ | **VALID WITH FIXES** (m1: two rounded constants are mutually inconsistent; the true values close) |
| **Theorem C5** (row 20), first proof (γ₅ = γ₄) | **VALID** |
| Theorem C5, second proof (Prop A + Landau + Prop C, γ₅′ = 2.38·10⁻⁹) | **VALID WITH FIXES** (m3, m4) |
| **Normalisation constants** (row 21): C₄ ≤ 357.6, C₅ ≤ 1394, C₉ ≤ 1.74·10⁸ (η ≤ 0.01) | **VALID WITH FIXES** (m2: C₅ ≤ 1394 holds at s = 2.742, not at the quoted s = 2.75) |
| **Paper's m = 9 theorem with explicit γ ≥ 1.15·10⁻¹⁴** (row 22) | **VALID** (m12 is a clarity point only) |
| Lemma I (row 2) | **VALID** (novelty wording, m8) |
| (B1) (row 4) | VALID |
| Lemma D, C_* = 0.607 (row 5) | VALID |
| Lemma S, C_S = 7.83 (row 6) | VALID WITH FIXES (m5: hypothesis should read d₀ ≤ η₀) |
| Lemma X (interval arithmetic) (row 7) | VALID (m7: float endpoints; no effect, independently re-enclosed) |
| Lemma E, (E2)–(E4) (row 8) | VALID (C₃ conservative, m10) |
| Prop A, d₂ ≤ 189.3λ²d₄ (row 9) | VALID |
| Lemma L (row 10) | VALID WITH FIXES (m6: one line justifying `lem:chordseg`(c) at C²) |
| Multiplier facts (§7) | VALID |
| Lemma R′ (a)–(e) (row 11) | VALID |
| **Prop C′** (row 12): d₂ ≤ min{0.01, 0.026λ²} ⇒ v = 0, no condition on d₁/λ³ | **VALID** (new; uses Lemma L with fix m6) |
| Prop C (row 14), c₀ = 0.2424 | VALID WITH FIXES (m4: add d₂ ≤ η₀ to the statement) |
| C⁴ on (D₁, ½) via the earlier two-results paper (row 18) | VALID (that theorem is used within its hypotheses) |
| C³ versions of (E3)/(E4) false (row 23) | VALID (exact linearisation; asymptotics re-derived) |
| Rows 19, 24, 25, 27 [sketch]; rows 26, 28 [conjecture]/[failed]; rows 3, 13 [numerical]; row 1 [bibliographic] | Labels are honest. Row 13's test lies outside (SA) (m11). My in-(SA) test confirms the λ⁻² scaling. |

**Overall verdict: VALID WITH FIXES.** I found no fatal or serious issue. All thirteen fixes are minor and fully specified in §2.
The main results stand as stated. Theorem C4(a), C4(b), Prop C′ and the explicit m = 9 constant need no change to their
statements or constants; Prop C′ only needs the one-line regularity remark m6 in its input, Lemma L. The variant, Theorem C5's
second proof and the normalisation constants need rounding or statement fixes only.

## 2. Findings by severity

### Fatal
None.

### Serious
None.

### Minor (each with location and concrete fix)

**m1. The variant's rounded constants are inconsistent** (constructor_C.md l.538–541; `code_C/constants_C_lam05.txt` l.10–13).
- C_A′ is quoted as 310.0, but the computed value is 310.0226, which is rounding in the unsafe direction.
- With the quoted c₀′ = 0.0217 the C4(a) step gives C_A′Γ₄ = 310.0226·7.0·10⁻⁵ = 0.0217016 > 0.0217.
- The conclusion is true: the computed c₀′ = 0.02173 gives contraction 0.4964 and 310.0226·7·10⁻⁵ ≤ 0.02173. Prop C′ at λ₀ = ½
  in fact closes for every c₀′ ≤ 0.0429 (`code_hostile_C/hostile_chain.txt`).
- **Fix:** quote "C_A′ ≤ 310.1, c₀′ = 0.02173" (or c₀′ = 0.0218).

**m2. C₅ is quoted at the wrong strip parameter** (l.35, l.611, l.582).
- "C₅ ≤ 1394 (s = 2.75)" is not right as stated: at s = 2.75 the bound is 1394.0085.
- The bound ≤ 1394 holds at s = 2.742 (1393.888). Both values come from my independent re-implementation and agree with `code_C`.
- **Fix:** write "C₅ ≤ 1394 (s = 2.742)" or "C₅ ≤ 1394.01 (s = 2.75)".

**m3. γ₅′ does not follow from the quoted rounded numbers** (l.33, l.578–582, ledger row 20; `code_C/constants_C.txt`).
- From the quoted Γ₅ = 3.31·10⁻⁶ and C₅ ≤ 1394 one gets 2.3745·10⁻⁹ < 2.38·10⁻⁹. This breaks the file's own rule
  (l.155–157) that every final threshold is rounded in the safe direction.
- The claim is true with the unrounded Γ₅ ≥ 3.31858·10⁻⁶ (interval enclosure): 3.31858·10⁻⁶/1394.0085 = 2.3806·10⁻⁹.
- Separately, `constants_C.txt` prints "γ₅ ≥ 9.871·10⁻⁸ (via C₅)", which is a weaker route. The md's γ₅ = γ₄, by monotonicity of
  the norms, is correct.
- **Fix:** quote Γ₅ = 3.318·10⁻⁶, or lower γ₅′ to 2.37·10⁻⁹, and relabel the script's γ₅ line.

**m4. Prop C omits the hypothesis d₂ ≤ η₀** (l.500–507).
- The hypothesis d₂ ≤ c₀λ² allows d₂ up to 0.0388 at λ₀ = 0.4 (0.0516 at λ₀ = ½). All three bounds of Prop C′(i) use (B1) and
  Lemma R′, which require d₂ ≤ η₀ = 0.01.
- The only application (Theorem C5, second proof) has d₂ ≤ Γ₅ ≪ η₀, so nothing downstream changes.
- **Fix:** state Prop C under "(N), λ ≤ λ₀, d₂ ≤ min{η₀, c₀λ²}, d₁ ≤ c₀λ³".

**m5. Lemma S states the wrong hypothesis** (l.219–222).
- The hypothesis "6.0401·5.3146·d₀ < 1" allows d₀ up to 0.031. But c_nl = 6.0401 = 6 + 4η₀ + η₀² presupposes d₀ ≤ η₀.
- **Fix:** assume d₀ ≤ η₀ (then 32.10d₀ ≤ 0.321 < 1), or write c_nl(d₀) = 6 + 4d₀ + d₀².

**m6. Lemma L cites `lem:chordseg`(c) outside its stated hypotheses** (Lemma L l.373–381, used by Prop C′ with v ∈ C², l.435).
- The paper states `lem:chordseg` under its standing assumptions (f ∈ C⁴, ‖f‖_{C⁴} ≤ 1/10, λ ≤ 1/5; main.tex l.530).
- The needed formula ∂_t b_t = v(β₊^t)/S, with β₊^t of class C¹, needs only h_t ∈ C² and r_t ≥ 1 − η₀ > 0. It follows from the
  implicit function theorem for G = h_t(β)C − h_t′(β)S − u, since ∂_βG = −r_tS ≠ 0 and ∂_tG = v(β)C − v′(β)S.
- **Fix:** add this sentence. The derivative rules of §3 cite `lem:chord`, which is general, so they are fine.

**m7. Lemma X's interval arithmetic has two small rigour gaps** (`code_C/constants_C.py`, `sup_abs` and the chain).
- The α-range endpoints arccos C₊ are computed in floating point and not rounded outward. The uncovered sliver is ≲ 10⁻¹⁶ rad.
  Each cell's sup is taken as float(endpoint)·(1 + 10⁻¹²), which is safe.
- The downstream chain (C₂ … γ₄) is evaluated in floating point, not in intervals. No floating-point sampling is passed off as a
  bound: the sampling script is labelled as a check.
- My independent outward-enclosed recomputation reproduces everything (§3.2, §3.3).
- **Fix:** widen the α-interval outward (for example by 10⁻¹²) and evaluate the chain in `iv`, or cite
  `code_hostile_C/hostile_chain.py`, which does this.

**m8. The novelty wording for Lemma I is inaccurate** (§11 l.738–740, against §2 l.117–121 and §0 l.29–30).
- §11 says "New: the polar form q∘ψ = g⁶/(g² + 2g′² − gg″)", but §2 itself correctly says this is the classical centro-affine
  polar formula.
- The identity q·(q∘ψ) = F⁴/(1 + e₁), with the same e₁ and the same proof idea (invariance of ϰ, y = (F/h)e′, the two
  determinants), is already outlined in the paper's `rem:m5` (main.tex l.922–927), not only in the blind reconstruction.
- **Fix:** replace "New:" by "Also checked:", and credit `rem:m5` for Lemma I. The complete symbolic proof is a genuine addition.

**m9. Notation clashes.**
- "C₄" denotes both the (E4) constant 2.5690 (l.292, ledger row 8) and the normalisation constant 357.6 (§8).
- c₉ = 3.3953 and C_A = 188.9 clash with the paper's Table, where c₉ ≈ 359.7 and C_A ≈ 8.690.
- **Fix:** rename the (E4) constant C_{E4}, and add "(not the paper's c₉, C_A)" or rename.

**m10. The (E3) constant is conservative** (l.291).
- C₃ = Ξ₀h₊η₀ + Ξ₀h₊² + 2c₉h₊²η₀ + c₁₀h₊³/6 overcounts two terms by a factor 2. Integrating the four terms gives
  Ξ₀h₊η₀ + Ξ₀h₊²/2 + c₉h₊²η₀ + c₁₀h₊³/6 = 1.6758 instead of 2.3935.
- This errs on the safe side. **Fix (optional):** correct the formula. That would also slightly lower C_A′.

**m11. The N2 scaling test lies outside (SA)** (l.495–498; `numerics_C.py`, N2).
- The test vector has d₂ = 0.15 > η₀, so it shows the λ-scaling only.
- **Fix:** say so. My test T5 (§3.5) stays inside (SA) and confirms the λ⁻² scaling.

**m12. C₉ is proved for η ≤ 0.01, not η ≤ 0.06** (l.590–591, l.613–614).
- C₉ ≤ 1.74·10⁸ is proved for η ≤ 0.01, while the paper's C_M is for η ≤ 0.06.
- The explicit γ = min{0.06, 2·10⁻⁶/C₉} = 1.150·10⁻¹⁴ is still valid, because the proof of `thm:local`(b) (l.841) applies
  `lem:normalise` only with η < γ ≤ 1.15·10⁻¹⁴ < 0.01.
- **Fix:** write "γ = 2·10⁻⁶/C₉ ≥ 1.15·10⁻¹⁴, where C₉ is the constant for η ≤ 0.01; the minimum with 0.06 is then inactive".

**m13. The script's λ-bound line differs from the md's, harmlessly** (`constants_C.txt`, "lam ≤ 0.3633"; `constants_C_lam05.txt`, "0.4970").
- The script uses (1+η₀)/(1−η₀) instead of (1+Γ₄)/(1−Γ₄). This is conservative and still ≤ λ₀.
- The md's values 0.3493 and 0.4777 are also right. Cosmetic.

*Out of scope (nothing for constructor C to fix):* the paper's acknowledgments line (main.tex, "Acknowledgments") names products,
which the writing rule of `targets/ROLES.md` forbids.

## 3. Independent verification

### 3.1 Reruns of `code_C/`
All five scripts were rerun in `code_hostile_C/` (copies `rerun_*.py`). Every output, including `constants_C_lam05.txt`, is
**byte-identical** to the shipped file. Lemma I: all five sympy identities are True, and the numerical residuals are 3.4·10⁻¹⁰ and
2.7·10⁻¹⁰.

### 3.2 Lemma X, independently (`hostile_lemmaX.py` → `hostile_lemmaX_0.01_0.4.txt`, `…_0.5.txt`)
- **Formulas.** I derived ∂_θΞ, ∂_θ²Ξ and ∂_u²Ξ from scratch. The jet calculus in h_j = h^{(j)}(β) uses only G(β,θ,u) = 0 and
  the implicit function theorem. The results agree symbolically (difference = 0) with the constructor's (P, P₁, P₂, B, E)
  calculus. The denominator of ∂_θ²Ξ is P⁵S⁷, a monomial, so the "no constant term, polynomial in (P₁,P₂,B,E)" structure holds.
- **Rigorous bounds** (own evaluator on mpmath `iv`, α-domain enclosed outward with C₊ + 10⁻¹⁵):

| constant | code_C | own per-monomial bound (400 / 2000 cells) | own whole-expression bound | corner-sampled lower bound |
|---|---|---|---|---|
| c₉ (λ₀ = 0.4) | 3.3953 | 3.395340649 / 3.395340649 | 3.4647 (cruder) | 3.3953406 |
| c₁₀ (λ₀ = 0.4) | 5.5006 | 5.500642 / 5.500562 | 5.8370 (cruder) | 5.4964 |
| c₁₁ (λ₀ = 0.4) | 100.8607 | MVT bound, 1000 cells: 99.338 | — | 90.59 |
| c₉, c₁₀, c₁₁ (λ₀ = ½) | 5.0452, 8.3879, 214.6487 | 5.045242, 8.38791 (400 cells); c₁₁ ≤ 211.66 | — | 5.0452, 8.3800, 191.75 |

  So c₉ is attained at a box corner (P = 0.99, |P₁| = |B| = η₀, α = arccos C₊): the constant is sharp for the box method.
  c₁₀ is within 0.1% of the box supremum. c₁₁'s mean-value-theorem box is legitimate: the segment from the actual point to the disc
  point (1, 0, 0, arccos u) lies in the convex box P ∈ [r₋, r₊], |P₁|, |P₂| ≤ η₀, |cos α| ≤ C₊, and the disc value is ∂_u²Ξ^B.

### 3.3 The constant chain in interval arithmetic (`hostile_chain.py` → `hostile_chain.txt`)
This is a re-implementation from the md's formulas (not from the code), with Lemma X inputs rounded up. Every number below is an
upper endpoint.

| quantity | λ₀ = 0.4 | md | λ₀ = ½ | md |
|---|---|---|---|---|
| C_* | 0.606893 | 0.6069 | 0.606893 | — |
| C₂ / C₃ / C_{E4} | 1.26610 / 2.39348 / 2.56918 | 1.2661 / 2.3935 / 2.5690 | 1.68435 / 3.19547 / 5.23265 | (code) same |
| C_S (σ₀² = 0.0168709, σ₁² = 0.4424835) | 7.82726 | 7.83 | 7.82726 | — |
| A₁, E₁, κ₃, A₂, A₃, A₄ | 15.4735, 2.6258, 4.0228, 11.2637, 15.0492, 24.1737 | 15.472, 2.626, 4.0228, 11.264, 15.049, 24.173 | 31.499, 3.513, 4.0476, 15.128, 26.496, 39.608 | (code) same |
| C_A′ | 189.2138 | 189.3 (safe) | 310.0226 | **310.0 (unsafe, m1)** |
| C_A (d₄ + d₃² form) | 188.9057 | 188.9 | 309.477 | — |
| C_ℓ, C_α, C_w, C_{αω}, n₁₂ at c₀′ | 3.26291, 1.53799, 5.77954, 9.03444, 2.67964 | 3.2629, 1.5380, 5.7795, 9.0345, 2.680 | 3.78782, 1.74990, 6.77848, 10.58196, 2.96524 | (code) same |
| K_low, high-mode factor | 17.2206, 1.9597 | 17.22, 1.960 | 19.8093, 3.0341 | (code) same |
| Prop C′ contraction at the quoted c₀′ | 0.49869 (c₀′ = 0.0260) | 0.499 | 0.49570 (c₀′ = 0.0217) | 0.496 |
| largest c₀′ with contraction < 0.999 | 0.0514 | — | 0.0429 | — |
| C4(a): C_A′Γ₄ ≤ c₀′ | 189.3·1.37·10⁻⁴ = 0.025934 ≤ 0.0260 ✓ | ✓ | 0.0217016 ≤ 0.02173 ✓ (fails against the quoted 0.0217, m1) | — |
| C4(b): C₄γ₄ ≤ Γ₄ | 357.6·3.8·10⁻⁷ = 1.35888·10⁻⁴ ≤ 1.37·10⁻⁴ ✓ | ✓ | 357.6·1.95·10⁻⁷ = 6.973·10⁻⁵ ≤ 7.0·10⁻⁵ ✓ | ✓ |
| D-range: π((1+Γ₄)/(1−Γ₄))²ε | 0.34926 < 0.4 ✓ | < 0.35 | 0.47766 ≤ ½ ✓ | 0.4777 |
| Prop C contraction at c₀ | 0.49543 (c₀ = 0.2424) | ½ | 0.49527 (c₀ = 0.2064) | — |
| Γ₅ = c₀(9.25C_A)^{−3/2} (lower endpoint) | 3.31858·10⁻⁶ | 3.31·10⁻⁶ | 1.34758·10⁻⁶ | (code) 1.348·10⁻⁶ |
| γ₅′ = Γ₅/C₅ | 2.3806·10⁻⁹ (true); 2.3745·10⁻⁹ from the md's rounded numbers | 2.38·10⁻⁹ (m3) | 9.667·10⁻¹⁰ | — |

### 3.4 Normalisation constants (`hostile_normalise.py` → `hostile_normalise.txt`)
- **Re-implementation.** I used interval arithmetic and my own Bell-polynomial recurrence
  B_{n,k} = Σ_i C(n−1,i−1)x_iB_{n−i,k−1}, not sympy's. Results:
  - C₄ ≤ 357.5727 (s = 2.65);
  - C₅ ≤ 1394.0085 (s = 2.75), and 1393.888 at s = 2.742;
  - C₉ ≤ 1.738959·10⁸ (s = 2.80).

  All three are identical to `code_C`. The bound divided by η is monotone in η; spot-checked at η = 10⁻³, 10⁻⁵ and 10⁻⁷.
- **Derivation, re-checked by hand.**
  - a² = cosh2ν + sinh2ν cos(2θ − 2χ), and |w| ≤ (cosh2ν − 1) + sinh2ν cosh s on |Im θ| ≤ s/2. Re√(1+w) ≥ √(1−W) gives
    |a − 1| ≤ W/(1+√(1−W)), and ϑ′ = 1/a² gives |ϑ′ − 1| ≤ W/(1−W).
  - Cauchy estimates are used with radius s/2. Faà di Bruno is used with nonnegative Bell coefficients. The Leibniz rule gives L_M.
  - The bound ‖f‖ ≤ [‖a−1‖_{C^M} + L_Mβ_Mη + m₀]/(1 − m₀) follows from f = t(h_{TL} − 1) + (t − 1) and
    |t⁻¹ − 1| ≤ ‖h_{TL} − 1‖_∞ ≤ m₀.
  - This matches the paper's Step 1, h_{TL} = |Te|(1 + f₁∘ϑ_T). ‖Y‖ ≤ 3η is the paper's Step 2 (needs η ≤ 0.06).
- **Ingredients against true values.** At ν = 0.03 and s = 2.65, the true sup norms of (a − 1)^{(j)} and (ϑ′ − 1)^{(j)}, j ≤ 5,
  are 2–7 times below the Cauchy bounds.
- **End-to-end.** I normalised 30 random smooth bodies exactly as the paper does: a zero of the index-2 coefficient, then mean 1.
  The true ratios ‖f‖_{C^M}/η are 1.02 (M = 4), 1.00 (M = 5) and 1.36 (M = 9). The bounds are valid and very pessimistic.

### 3.5 Adversarial numerics (`hostile_numerics.py` → `hostile_numerics.txt`)
These are evidence only. They use `code_B/nb.py` (exact chord geometry by Newton's method, 40-point Gauss–Legendre in σ) and
1024-point grids, all inside (SA).

| test | content | worst actual/bound |
|---|---|---|
| T1 Lemma D | 60 random bodies including mode 2, d₂ = η₀: F − F∘ψ ≥ 0, and (F − F∘ψ)/F′² ≤ C_* | min(F − F∘ψ) = 0, max ratio 0.528 against 0.607 (87%: C_* is nearly sharp) |
| T2 Lemma S | 200 random bodies with (N), plus single modes 4…40 | d₂/‖q − κ*‖ ≤ 1.88 against 7.83 |
| T3 (E2)–(E4) | 25 bodies with d₄ = η₀, λ ∈ {0.4, 0.2, 0.05} | at most 0.151/1.266, 0.151/2.394, 0.0144/2.569 |
| T4 Lemma R′ (a)–(e) | 40 bodies × 3 values of λ, d₂ = η₀ | at most 0.62 |
| T5 Prop C′ | 528 perturbations v: single modes including k near π/β₀, pairs whose difference lies in S_low, random; λ ∈ {0.4, 0.2, 0.1, 0.05}; d₂ = η₀ and d₂ = 0.026λ² | ‖N‖ against the full-remainder bound (i): at most 0.26. ‖M⁻¹P_low N‖ against the duality bound (iii): at most 0.006. λ²‖M⁻¹P_low N‖/(d₂‖v‖) = 0.010, 0.025, 0.029, 0.030 for λ = 0.4, 0.2, 0.1, 0.05, against K_low = 17.22: bounded as λ → 0, which confirms the λ⁻² (not λ⁻³) scaling inside (SA). |

## 4. Line-by-line checks (what was verified by hand)

- **(B1).** C − u = h′(β)S − v(β)C. arccos is 1/S₋-Lipschitz on [−C₊, C₊]. |S − S^B| = |C² − u²|/(S + S^B). The bounds on B, E,
  P − 1, P₁ and P₂ hold in the sum norm. ✓
- **Lemma I.** Checked by hand and symbolically:
  - det(x,x′) = rh and det(x′,x″) = r²;
  - y = ge′ with det(y,y′) = g² and det(y′,y″) = g² + 2g′² − gg″;
  - ϰ is reparametrisation-invariant with factors ψ′³/ψ′³;
  - (b) is a polynomial identity, and (c) follows.

  The hypotheses (h ∈ C³, F ∈ C²) are met in Prop A, since h ∈ C⁴. ✓
- **Lemma D.**
  - The paper's `rem:defect` is applied in 𝒦(h₋, R_x, 1−η₀, 1+η₀); `lem:FFpsi` gives the lower bound 0.
  - Constants: γ₀ = arccos(h₋/R_x), c₁ = sin2γ₀/(2γ₀) and L = R_x²/(r₋h₋) give C_* = 0.606893. ✓
- **Lemma S.**
  - q = 1 + 4v + v″ + Q_nl, with |Q_nl| ≤ (6 + 4d₀ + d₀²)d₀(|v| + |v″|).
  - Under (N), 4v + v″ = Pg, with ‖Pg‖_∞ ≤ 4‖g‖ and ‖Pg‖_{L²} ≤ ‖g‖.
  - Closed forms: σ₀² = (ζ(2)/2 − 11/16)/8 and σ₁² = 3/8 + 4σ₀², both re-derived by partial fractions.
  - s_tot = 4 + 5σ₀ + σ₁, using v″ = Pg − 4v. ✓ (m5 concerns the statement only.)
- **Lemma X and Lemma E.**
  - The derivative rules re-derive from G = 0.
  - (E2): ✓.
  - (E3): ✓, conservative (m10).
  - (E4): ∫₀^h(h−σ)²σ² dσ = h⁵/30, which gives c₁₁λ²h⁵d₄/120.
  - |D^B(w)| ≤ M₄^Bw²/2, M₄^B = sup|∂_u⁴ℓ^B| = 6(1+4u²)(1−u²)^{−7/2} at u₀, and G_B′ ≤ λ²M₄^BH⁴/48. ✓
- **Prop A.**
  - Step 1: 𝓔∘ψ − 𝓔 = (F − F∘ψ)/λ² ∈ [0, C_*λ²‖𝓔′‖²], using `lem:functionals`(a), `lem:FFpsi` and `rem:defect`.
    Ψ₂∘ψ − Ψ₂ splits as written, and d₃² ≤ η₀d₄.
  - Step 2: Q·Q∘ψ = F³(1 + e₁∘ψ)/(F∘ψ), from Lemma I at ψ(θ) and Q = F³/(q∘ψ) (`lem:psi2`).
    The bound |x³/y − 1| ≤ κ₃δ holds because ((1+δ)³/(1−δ) − 1)/δ is increasing and dominates the lower side.
    E₁ is as written.
  - Step 3: the identity Q(Q∘ψ) − c′² = Q(Q∘ψ − Q) + (Q − c′)(Q + c′), with |Q + c′| ≥ Q₋ + F₋, and
    q∘ψ − c′² = [(F³ − c′³) + c′²(c′ − Q)]/Q. ψ is a bijection.
  - Step 4: Lemma S with κ = c′². ✓
- **Lemma L.** Φ_λ(K_t) = ½∫₀^{h_t}ℓ_t(θ,λσ)dσ. The upper limit and ∂_tℓ_t = v(β₊)/S at ±u are differentiated, then
  substituted with dβ = −du/(r_tS). At t = 0 this reproduces the paper's 𝓛_λ (`lem:multipliers`(c)) via a = arccos(λv) and
  π-periodicity, with symbol m_k. ✓
- **Multipliers.**
  - m_k = (β₀/sin β₀)[sinc2β₀ − sinc kβ₀].
  - (k²−4)β₀²/(2π²) on kβ₀ ≤ π, and m_k > μ_* when kβ₀ > π, for both residues mod 4. Both are exactly the paper's proof of
    `lem:multipliers`(b), l.707–713, valid for λ ≤ ½.
  - Hence S_high has m_k ≥ μ_*. ✓
- **Lemma R′.**
  - (a): b_t = S + tvS + tv′C, and 2|√(1−u₁²) − √(1−λ²)| ≤ λ²|h_t² − 1|/S₋.
  - (b): ✓.
  - (c): (τ^∓)′ − 1 = (B ∓ λtv′)/(PS); note ∂_θ[λh_t] = λtv′, so |B ∓ λtv′| ≤ d₂(1+λ₀) holds in the sum norm.
  - (d): ∫du/(PS) against ∫du/S^B.
  - (e): θ₂ − θ₁ = (τ⁺ − τ⁻)(θ₂)/τ̄′.
  - Constants re-evaluated in intervals. ✓
- **Prop C′** (the new step).
  - From Φ_λ(K₁) ≡ c: 𝓛_λv + N = const, so m_kv̂_k = −N̂_k for k ≠ 0. The modes 0 and ±2 are removed by (N), and m_{±2} = 0.
  - (i) Schur tests. For N₂, the row length is τ⁺ − τ⁻ ≤ 2(β₀ + C_αd₁) and the column length is (τ⁻)⁻¹β − (τ⁺)⁻¹β ≤
    2(β₀ + C_αd₁)/(1−δ_b), in the same normalised measure on both sides. For N₃, the kernels lie between τ₀^± and τ_t^±, with row
    length ≤ C_αd₁ and column length |δ^±| ≤ C_αd₁. For N₁, |r_t − 1| ≤ d₂ in the sum norm.
  - (ii) ‖P_high v‖ ≤ μ_*⁻¹‖N‖.
  - (iii) Duality.
    - ‖P_low v‖ = sup|⟨N, w⟩| with w = Σ_{S_low}φ̂_k e^{ikθ}/m_k (m_k real).
    - ‖w‖ ≤ π²/(16β₀²), ‖w‖_∞ ≤ (2π²/β₀²)σ_a and ‖w′‖_∞ ≤ (2π²/β₀²)σ_b.
    - σ_a² = (2ζ(2) − 3)/128, from Σ_{j≥1}(j(j+1))⁻² = 2ζ(2) − 3 over k = ±(4j+2). σ_b² = 1/8 + 4σ_a².
    - Adjoint A_t^*w(β) = (1/(2λ))∫_{(τ_t⁺)⁻¹β}^{(τ_t⁻)⁻¹β}w. τ^∓ are increasing lifts with τ⁺ − τ⁻ < π, so the kernel does not wrap.
    - The W-expansion follows from p − s = 2β₀ and |p − s + τ(δ⁻ − δ⁺)| ≤ 2β₀ + C_{αω}λd₂.
    - Every term of K_low matches, using d₁ ≤ d₂, d₁ ≤ c₀′λ² and β₀ ≥ λ.
  - (iv) ‖v‖ ≤ ‖P_low v‖ + ‖P_high v‖ ≤ 0.4987‖v‖.

  No derivative of v beyond v″ is used, and no 1/λ is lost on N₃ against low modes. ✓
- **Prop C.** The factor (π²/16)c₀[C_ℓλ₀/2 + (β₀/λ + C_αc₀λ₀²)(1−δ_b)^{−1/2} + C_α] uses m_k ≥ 16λ²/π² on all |k| ≥ 4, since
  μ_* ≥ 16·(½)²/π². ✓ (m4 concerns the statement only.)
- **Theorem C4.**
  - (a): `prop:reform` applies, since λ ≤ 0.4 < 1 and no smoothness is needed. Prop A then gives
    d₂ ≤ 189.3λ²Γ₄ ≤ 0.0260λ² and d₂ ≤ Γ₄ ≤ η₀, so Prop C′ applies.
  - (b): `lem:normalise` with M = 4 ≥ 4 and η < γ₄ ≤ 0.01 ≤ 0.06 applies, and (TK)^D = T(K^D).
    |f| ≤ Γ₄ gives (1−Γ₄)B ⊂ L′ ⊂ (1+Γ₄)B, so `prop:limit`(b) gives λ ≤ π(R/r)²(½ − D) < 0.3493. (a) then gives L′ = B. ✓
- **Theorem C5.**
  - First proof: monotonicity of the sum norms. ✓
  - Second proof: Landau ‖g′‖ ≤ 2‖g‖^{1/2}‖g″‖^{1/2} on ℝ (sharp constant √2), iterated:
    ‖v‴‖^{3/4} ≤ 2√2‖v″‖^{1/2}‖v⁽⁵⁾‖^{1/4} gives the constant (2√2)^{4/3} = 4, and ‖v⁗‖ ≤ 4‖v″‖^{1/3}‖v⁽⁵⁾‖^{2/3}.
    Then d₄ ≤ 9d₂^{1/3}d₅^{2/3} and d₃² ≤ 25d₂^{4/3}d₅^{2/3}, using d₂ ≤ d₅. Then
    d₂^{2/3} ≤ 9.25C_Aλ²d₅^{2/3}, so d₂ ≤ c₀λ³. ✓
  - The Kolmogorov constants (9/8)^{1/3} and 3^{1/3} quoted at l.573 are the known sharp values on ℝ.
- **§9.2(a).**
  - For kβ₀ ∈ [π − 2β₀, π], m_k − 1 − i^k = −i^k + O(β₀). So ‖𝓔″‖/d₃ → (1+O(λ))/(πλ).
  - With the Ψ₂ multiplier −(1/6)[3 + i^k(k²−1)], osc(𝓔 − Ψ₂)/(λ²d₃) → 2(π²/6 − 1)/(π³λ) = 0.0416/λ. ✓
- **Remark on (D₁, ½).** The earlier two-results paper's Theorem 1.1 needs only sup-norm closeness on a compact D-interval. It is
  used exactly as in the paper's proof of `cor:uniform`. ✓

## 5. Hypotheses of the paper's results, as used

| paper result | hypotheses (main.tex) | use in constructor_C.md | within hypotheses? |
|---|---|---|---|
| `prop:reform` (l.211) | D ∈ (0,½), λ > 0; no smoothness | Thm C4(a) | yes |
| `prop:limit`(b) (l.232) | rB ⊂ K ⊂ RB, K^D = λK | Thm C4(b), D-range (r = 1−Γ₄, R = 1+Γ₄) | yes |
| `lem:normalise` (l.751) | M ≥ 4, η = ‖f₁‖_{C^M} ≤ 0.06 | M = 4, 5, 9, η ≤ 0.01; explicit C_M only for η ≤ 0.01 (m12) | yes |
| `lem:psi2` (l.335) | K ∈ 𝒦(r,R,r₋,r₊) | Prop A Steps 1–3 | yes |
| `lem:FFpsi` (l.411), `rem:defect` (l.890) | K ∈ 𝒦(r,R,r₋,r₊) | Lemma D, Prop A Step 1 | yes |
| `lem:functionals`(a) (l.640) | K ∈ 𝒦, λ ∈ (0,1) | F = c − λ²𝓔 | yes; parts (b)–(e), which need the paper's C⁴, 1/10 and λ ≤ 1/5 assumptions, are **not** used |
| `lem:chord` (l.314) | general | derivative rules, Ξ = −1/(PS³) | yes |
| `lem:chordseg`(c) (l.550) | the paper's standing assumptions (C⁴, ‖f‖_{C⁴} ≤ 1/10, λ ≤ 1/5) | Lemma L at C², λ ≤ ½ | formally no; the formula holds by the same implicit-function proof (m6) |
| `lem:multipliers`(b) and its proof (l.694, l.707–713) | 0 < λ ≤ ½ | λ₀ = 0.4 and ½; S_low bound and kβ > π case taken from the proof | yes |
| earlier two-results paper, Thm 1.1 | compact I ⊂ (0,½), sup-norm closeness | ledger row 18 | yes |

## 6. Is "m = 4" honest?

Yes.
- v⁗ enters only through P₂ = r″(β) = v″ + v⁗, inside ∂_θ²Ξ (E3) and ∂_u²Ξ (E4), and only through the sup bound |P₂| ≤ d₄.
- F ∈ C² is needed for Lemma I and holds since h ∈ C⁴.
- Prop C′ and Lemma R′ use only d₂. Lemma S uses d₂. The normalisation uses M = 4.
- No C⁵ quantity, and no interpolation, appears in the C4 chain. The only C⁵ use is Theorem C5's optional second proof.
- The C^{3,1} remark is correctly labelled [sketch].

## 7. What is new (versus the paper and the literature)

- **Versus the paper (v2).**
  - The paper proves m = 9, and m = 8 by its remark after `prob:m2`, with ε = 1/25 and non-explicit γ. It states that
    "local rigidity near ellipses in C^m with m < 8 … remain[s] open" (l.920, l.930).
  - Theorem C4 (m = 4, ε = 1/9 or 0.152, explicit γ₄) is therefore a genuine improvement on the paper.
  - So are the explicit C_M and the explicit γ ≥ 1.15·10⁻¹⁴ for the paper's own theorem: the paper says "we do not compute C₉".
  - Prop C′ (duality on the degenerate modes k ≡ 2 (mod 4), 6 ≤ |k| ≤ π/β₀) is a new technique relative to both the paper's
    sign-condition route and the blind reconstruction's Prop C.
  - Lemma I and the m = 5 idea are in the paper's `rem:m5`, which is outlined and explicitly not claimed. Constructor C supplies
    a complete proof. It also shows that the paper's normalisation (N) suffices, contrary to the remark's caveat.
- **Versus the repository.** m = 5 was obtained by blind reconstruction B, with absolute but non-explicit γ (`AUDIT.md`, second
  pass, "one proof only"). Theorem C5's second proof makes that route explicit; Theorem C4 supersedes it.
- **Versus the literature.**
  - Spot check, 2026-12-09: two web searches on the flotation homothety conjecture, local rigidity, Radon curves and D → ½.
  - They returned only the published two-results paper (compact D-intervals, sup-norm closeness, γ = γ(D)), an unrefereed
    2025 preprint on the body of flotation versus the body of buoyancy, and unrelated centro-affine or flotation work.
  - Nothing addresses C^m-closeness as D → ½.
  - Theorem C4 and Prop C′ are **NEW AS FAR AS WE CAN TELL**.
  - The polar form of the centro-affine curvature used in Lemma I(a) is classical, as §2 says (m8).

## 8. Recommendation

Accept Theorem C4(a) and C4(b) (m = 4, γ₄ = 3.8·10⁻⁷, D ∈ (½ − 1/9, ½)), Prop C′, the explicit normalisation constants, and
the explicit γ ≥ 1.15·10⁻¹⁴ for the paper's m = 9 theorem. Before recording them, apply fixes m1–m6, which are wording and
rounding only. m7–m13 are optional or cosmetic.

Per `targets/ROLES.md`, a blind reconstruction of Theorem C4 is still needed before the coordinator records it as verified.
The most useful focus for that reconstruction is Prop C′(iii), the duality bound on S_low.
