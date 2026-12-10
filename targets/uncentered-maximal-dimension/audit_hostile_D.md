# Hostile audit D (fourth pass) — uncentered-maximal-dimension (N029 = P107-Q1)

Curated by Paata Ivanisvili.

Claims audited: `constructor_D.md`, 301 lines, md5 `edcef88418de47e9986134fa973f82d8` (checked on 2026-12-10 at 15:17 UTC), code in
`code_D/`. Context read: `ROLES.md`, `NOTE.md`, `AUDIT.md`, `constructor_C.md`, and `paper/uncentered-maximal-dimension/main.tex`
(version 3: Section sec:cover, lem:transport, eq:polar, lem:ray, thm:coverage, lem:density, lem:levelset, Theorem DF, Open problems).
My scripts are in `code_hostile_D/`. Every run was single-threaded and finished in under 40 s.

## 0. Verdict

| Claim | Verdict | Notes |
|---|---|---|
| Lemma D1 (∫ρ_U^q ≤ A^q\|U\| when ‖M₀^K‖_{q'} ≤ A) | **VALID** | The proof is correct line by line. The duality mechanism is classical (Boman covering lemma, see §5), so novelty needs fix F1. |
| Proposition D2 (weak gain at each level) | **VALID** | I re-derived it independently. The level sets and the countable exceptional set are handled correctly. |
| Lemma D3 (levels) | **VALID** | It is also a one-line consequence of Markov's inequality (§2.3). |
| Theorem D4 (main) | **VALID** | Constants recomputed. The bound is uniform in n and K because it uses only κ_n > ½ and A_K ≤ A₀. |
| Corollary D5 (answer to Question (a) for every p) | **VALID** | Cosmetic fix F4. |
| Theorem D4(s), Corollary D5(s) | **VALID** | The cited L^s bounds are stated correctly. |
| Proposition D6 (coverage unbounded on slabs) | **VALID** | Formula, integral and tail all re-derived. |
| Proposition D7 (two-sided coverage ⟹ (M2)) | **VALID** | Known in substance (IJN §2). Cosmetic fix F5. |
| Remark D8 | **VALID** | |
| §6 numerics | **REPRODUCED** | Both scripts rerun, outputs identical. |
| §7 novelty paragraph | **VALID WITH FIXES** | F1: credit the Boman/Bojarski duality. The main theorem is NEW AS FAR AS WE CAN TELL (§5). |
| Cited theorem (Bourgain 1986) | **CORRECTLY STATED** | Independent of n and K. No normalisation is needed in the statement. Details in §3. |

**No fatal or serious error found.** Theorem D4 with Corollary D5 is proved, given Bourgain's published L² theorem, whose
hypotheses (K compact, convex, with non-empty interior, K = −K) are exactly those of the problem. **Question (a) of the source
(IJN 2017, §1.1) is therefore answered for every p ∈ (1, ∞): for every n, every centrally symmetric convex body K and every p > 1,
c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²) and ε*_K(n,p,1) ≥ 1/(66A₀²p³), where A₀ is Bourgain's absolute constant.** With an explicit value
of the constant (A₀ ≤ κ₂ < 140, Deleaval–Guédon–Maurey, §3), the bound is completely explicit.

## 1. Facts used from the third pass (T1–T4), re-checked

- (T1) lem:transport: the integrand 1_{S(c)}(y)|S(c)|^{-1} is Borel on U × ℝⁿ, because {‖y − c‖ ≤ δ(c)} is relatively closed and δ is
  continuous. Tonelli then gives ∫gρ_U = ∫_U⟨g⟩_{S(c)}dc for Borel g ≥ 0. Correct for every K.
- (T2) The paper's proof writes "B(c) ⊂ Ū" only for the cube. For general K the same one-line argument works: the interior of
  c + δ(c)K is {‖y − c‖ < δ(c)}, which lies in U by the definition of δ. Constructor D states (T2) in this general form. Correct.
- (T3) thm:coverage with λ = 1 gives ρ_U ≥ γ_n(1) = κ_n at every y ∈ U, for every open U ⊊ ℝⁿ and every symmetric K.
  I re-derived the ray step: g_θ(s) = δ(y + sθ) is 1-Lipschitz; y ∈ S(y + sθ) iff s ≤ g_θ(s), using ‖−θ‖ = 1; at R = s*,
  g(s) ≤ 2R − s; and ∫₀¹ n t^{n−1}(2 − t)^{−n} dt = κ_n under u = t/(2 − t). Correct.
- (T4) lem:density: |M₁f − M₁g| ≤ M₁|f − g| and ‖M₁‖_{p→p} < ∞ for each fixed n. So f ↦ ‖M₁f‖_p is Lipschitz on L^p, and a lower
  bound proved on C_c^+ passes to every 0 ≤ f ∈ L^p by approximation. Correct.

## 2. Line-by-line checks

### 2.1 Lemma D1 — VALID
- **⟨g⟩_{S(c)} ≤ M₀^K g(c).** S(c) = c + δ(c)K is a dilate of K centred at c with radius r = δ(c) > 0 (since c ∈ U).
  M₀^K g(c) = sup_{r>0}⟨|g|⟩_{c+rK} includes r = δ(c). Closed and open bodies have the same average because |∂K| = 0.
  The inequality is exact. No "almost centred" loss occurs: the centre of S(c) *is* the transport variable c.
- **Measurability.** For g ∈ L¹_loc, x ↦ ⟨|g|⟩_{x+rK} = (|g| * |rK|^{−1}1_{rK})(x) is continuous, and r ↦ ⟨|g|⟩_{x+rK} is continuous.
  So M₀^K g is a supremum over rational r, lower semicontinuous, hence Borel. Measurability of c ↦ ⟨g⟩_{S(c)} is part of (T1).
- **Truncation.** ρ_N = min(ρ_U, N) is Borel and satisfies ρ_N^q ≤ N^{q−1}ρ_U, so ∫ρ_N^q ≤ N^{q−1}|U| < ∞, and g = ρ_N^{q−1} ∈ L^{q'}
  because (q − 1)q' = q. The chain ∫ρ_N^q ≤ ∫ρ_N^{q−1}ρ_U = ∫_U⟨g⟩_{S(c)} ≤ ∫_U M₀^K g ≤ |U|^{1/q}‖M₀^K g‖_{q'} ≤ A|U|^{1/q}(∫ρ_N^q)^{1/q'}
  is correct (Hölder on U with exponents q and q'). Dividing is legitimate since the quantity is finite, and if it is 0 there is
  nothing to prove. Then N → ∞ by monotone convergence. Correct.
- **Tail.** (ρ − Λ)₊ ≤ ρ(ρ/Λ)^{q−1} pointwise. Correct.
- Operator form (equivalent): with Tg(c) = 1_U(c)⟨g⟩_{S(c)}, we have |Tg| ≤ M₀^K|g|, hence ‖T*‖_{q→q} ≤ A, and ρ_U = T*(1_U).

### 2.2 Proposition D2 — VALID (re-derived independently)
Fix f ∈ C_c^+, 0 < t < max f, U = U_t = {Mf > t}, E = E_t = {f > t}.
- **The level sets used.** The transport is built on U_t = {Mf > t}, never on {f > t}. U_t is open, because Mf is continuous;
  I checked both semicontinuity arguments of §4(a), including the case r_k → 0, which uses uniform continuity of f and S_k ⊂ x_k + 2r_kK.
  U_t is bounded by §4(c). It is non-empty because Mf ≥ f and t < max f, and it is not ℝⁿ. E_t ⊂ U_t because Mf ≥ f *everywhere*
  for continuous f. So D1 and (T3) apply to U_t.
- **⟨f⟩_{S(c)} ≤ t.** z_c ∉ U_t gives Mf(z_c) ≤ t, and z_c ∈ S(c) (a closed body of 𝒦), so S(c) is admissible for the
  *uncentered* operator at z_c. Hence ∫fρ = ∫_U⟨f⟩_{S(c)} ≤ t|U| = t∫ρ, and both sides are finite.
- **Right side.** ρ vanishes off Ū by (T2). On ∂U ⊂ {Mf = t}, (t − f)₊ can be as large as t and is not controlled by D.
  So the hypothesis |∂U_t| = 0 is genuinely needed. It holds for all t outside a countable set, because the sets {Mf = t} are
  disjoint and ∂U_t ⊂ {Mf = t} by continuity; the layer-cake integral ignores that countable set. On U ∖ E, 0 ≤ (t − f)₊ ≤ t
  (f ≥ 0), and on E it is 0. So ∫(t − f)₊ρ ≤ t∫_{U∖E}ρ. Correct.
- **Left side.** (f − t)₊ vanishes off E ⊂ U, and ρ ≥ κ_n on U. Correct.
- **Second inequality.** ∫_{U∖E}ρ ≤ ΛD + ∫_U(ρ − Λ)₊ ≤ ΛD + A_K²|U|/Λ, and |U| = φ + D. Correct.
- An equivalent form via Cauchy–Schwarz: κ_nΦ(t)/t ≤ ∫_{U∖E}ρ ≤ A_K√(D(φ + D)).

### 2.3 Lemma D3 — VALID (simpler proof)
- The log-derivative proof is correct. ψ = t^{p−1}Φ is Lipschitz on each [a, b] ⊂ (0, T); ψ' = t^{p−2}Φ[(p−1) − tφ/Φ] a.e.; ψ(b) ≥ 0;
  ψ(a) ≤ a^{p−1}‖f‖₁ → 0; monotone convergence; J_G ≤ J < ∞. It gives mJ_B ≤ (p−1)J_G with m = 1/η − (p−1), i.e. J_B ≤ η(p−1)J.
- **Markov form (auditor).** Put w(t)dt = t^{p−2}Φ(t)dt on (0, T), of total mass J, and h = tφ/Φ. Then
  ∫hw = ∫t^{p−1}φ = ‖f‖_p^p/p = (p−1)J, so w({h > 1/η}) ≤ η(p−1)J. This is J_B ≤ η(p−1)J for **every** η > 0, and it gives
  J_G ≥ J/2 when η(p−1) ≤ ½. The selected levels G ∩ (0, max f) carry at least half of J = ∫t^{p−2}Φ = ‖f‖_p^p/(p(p−1)). Correct.

### 2.4 Theorem D4 and Corollary D5 — VALID
- Choices: ε = κ_n/(4(p−1)), Λ = A_K²/ε, η = 2ε/κ_n = 1/(2(p−1)), so η(p−1) = ½ and Lemma D3 applies.
  On G: εφ ≤ (ε/η)Φ/t = κ_nΦ/(2t), so (Λ + ε)D ≥ κ_nΦ/(2t). For t ≥ max f, Φ = 0, and D ≥ 0 elsewhere.
- Layer cake: ‖Mf‖_p^p − ‖f‖_p^p = ∫pt^{p−1}D (both norms finite, E_t ⊂ U_t)
  ≥ (κ_np/(2(Λ+ε)))J_G ≥ κ_npJ/(4(Λ+ε)) = κ_n‖f‖_p^p/(4(p−1)(Λ+ε)).
  And 4(p−1)(Λ + ε) = 16(p−1)²A_K²/κ_n + κ_n. **Constants recomputed: the gain is κ_n²/(κ_n² + 16(p−1)²A_K²).**
- Uniformity: s ↦ s/(s + a) is increasing, κ_n² > ¼ and A_K ≤ A₀, so c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²).
  Nothing else depends on n or K.
- ε* bound: (1 + x)^{1/p} ≥ 1 + log(1 + x)/p ≥ 1 + x/(p(1 + x)), and 2 + 64A₀²(p−1)² ≤ 66A₀²p². Correct. It holds for every
  p > 1, so the restriction "p ≥ 2" is unnecessary (F4).
- Consistency: 1 + 1/(1 + 64A₀²(p−1)²) ≤ p/(p−1), as required by Theorem A for cubes, since 64x² − x + 1 > 0.
  There is no conflict with the centred fixed points (D4 concerns M₁ only) or with Theorem G(b) (λ → 0 is not covered, Remark D8(1)).

### 2.5 Theorem D4(s) and Corollary D5(s) — VALID
- q = s', so q' = s, 1/(q−1) = s − 1 and q(s − 1) = s. Λ = (4(p−1)A^q/κ_n)^{s−1} gives 4(p−1)Λ = (4(p−1))^sA^sκ_n^{1−s},
  and the gain is κ_n^s/(κ_n^s + (4(p−1)A_{K,s})^s). Correct.
- D5(s): with x = 2^{−s} ≤ y = (4(p−1)A_s)^s (true for p ≥ 2 and A_s ≥ 1), x/(x + y) ≥ x/(2y) = ½(8(p−1)A_s)^{−s}. Correct.
- Cited L^s bounds, checked against the sources and recent surveys:
  - balls, every s > 1: Stein, Bull. AMS 7 (1982) 359–376; Stein–Strömberg, Ark. Mat. 21 (1983) 259–269;
  - cubes, every s > 1: Bourgain, Israel J. Math. 203 (2014) 275–293;
  - all symmetric bodies, s > 3/2: Bourgain, Israel J. Math. 54 (1986) 257–265; Carbery, Bull. AMS 14 (1986) 269–273.

  Carbery's all-p statement concerns the *lacunary* operator and is not used. Statements correct.
- "(p−1)^{−1−o(1)}" should be read as: for each δ > 0 the gain is ≥ c_δ(p−1)^{−1−δ}. Fine.

### 2.6 Proposition D6 — VALID
I re-derived δ(c) = d(c₁) on the relevant centres, the reduction to a one-dimensional integral, the admissible interval
[h/2, (1 + h)/2], and ρ = ½log(1/(h(1 − h))). Using ∫₀¹log²h = 2 and ∫₀¹ log h log(1 − h) = 2 − π²/6, ∫ρ² = (8 − π²/3)/4 = 1.1775.
The level set is {h(1 − h) < e^{−2λ}}, of measure 1 − √(1 − 4e^{−2λ}) ≤ 4e^{−2λ}. In dimension 1 every open U of finite measure has
∫ρ_U² = 1.1775|U| exactly (each component is a scaled copy). Compare A² ≥ ‖M₀1_{[0,1]}‖₂² = 1.5 on ℝ.

### 2.7 Proposition D7 and Remark D8 — VALID
In D7, (ii) already removes the complement of U, so the hypothesis |{Mf = t}| = 0 is only needed to verify (ii) for the IJN family
(F5, cosmetic). The mechanism is IJN §2 ("known in substance" is the right label). D8(1) correctly identifies why λ < 1 fails:
S_λ(c) ⊄ Ū.

## 3. Citation check: Bourgain 1986

- **Precise citation.** J. Bourgain, *On high-dimensional maximal functions associated to convex bodies*, Amer. J. Math. 108 (1986),
  no. 6, 1467–1476, DOI 10.2307/2374532. Preprint IHES/M/84/58 (November 1984).
- **Exact statement.** The abstract of IHES/M/84/58 reads: "For a centrally symmetric convex body B in ℝⁿ, define the corresponding
  maximal function [M_B f(x) = sup_{r>0} Vol(B_r)^{−1}∫_{B_r}|f(x + y)|dy], where B_r = r·B. It is proved that there is a numerical
  constant D (independent of B and the dimension n), such that ‖M_B f‖₂ ≤ D‖f‖₂."
  - The operator is the *centred* one, with all r > 0 (not lacunary).
  - The bound is **independent of both n and K**.
  - The hypotheses are only: K compact, convex, with non-empty interior, K = −K.
- **Corroboration.** Bourgain, Israel J. Math. 54 (1986), §1, recalls "the main result of [2] asserts … an absolute constant D".
  Remark 3 there: "the numbers ‖M_B‖_{p,p} are preserved when replacing the body B by an affine image v(B), v ∈ GL(ℝⁿ)", via
  M_{v(B)}f = M_B(f∘v)∘v^{−1}. Carbery (Bull. AMS 14 (1986)) writes that Bourgain proved "the L² operator norm of M is bounded by an
  absolute constant independent of the body and the dimension". Deleaval–Guédon–Maurey, *Dimension free bounds for the
  Hardy–Littlewood maximal operator associated to convex sets*, Ann. Fac. Sci. Toulouse Math. (6) 27 (2018), DOI 10.5802/afst.1567,
  arXiv:1602.02015, Theorem 5.1: "There exists a universal constant κ₂ such that for every integer n ≥ 1 and every symmetric convex
  body C ⊂ ℝⁿ, ‖M_C f‖₂ ≤ κ₂‖f‖₂". Their §5.1 proves the GL(n)-invariance of the operator norm, and their second proof gives
  κ₂ < 140.
- **Normalisation.** The proof puts K in isotropic position, which is allowed by the GL(n)-invariance just quoted. The *statement*
  needs no normalisation, and the isotropic constant L_K does not enter the bound (it only fixes the scale, and the maximal operator
  is dilation invariant). Constructor D's §3 states all of this correctly.
- **How D1 uses it.** D1 needs exactly ‖M₀^K g‖₂ ≤ A‖g‖₂ for g ∈ L² with the same K as M₁. This is Bourgain's operator, since
  ⟨|g|⟩_{x+rK} = ⟨|g|⟩_{x−rK}. **Verdict: the cited theorem is correctly stated and correctly applied.**

## 4. Numerics (evidence only; `code_hostile_D/`)

1. **Reruns of `code_D/`** (outputs sent to /tmp, nothing in `code_D/` modified). `check_D2_1d.py`: 478 levels, transport excess
   max −1.815·10⁻⁴, minimum D2 ratio 2.4593, identical to the stored output. `cube_coverage.py`: identical to the stored output
   (centre values = κ_n to 10 digits for n ≤ 40; n = 1 closed form; Monte Carlo table), 39 s.
2. **`lemma_D3_markov.py`** (output `lemma_D3_markov_out.txt`, 9 s). The test uses distribution functions of finitely-valued f
   (1 to 60 values, masses spread over 6 orders of magnitude), p ∈ {1.2, …, 100}, 400 random cases per p, plus a 1500-step
   adversarial random search minimising J_G/J. At η = 1/(2(p−1)), min J_G/J = 0.79–0.88 (the claim is ≥ 0.5). The identity
   ∫t^{p−1}φ = (p−1)J holds to quadrature accuracy (2·10⁻⁴). The Markov form J_B ≤ η(p−1)J held in all 2000 random (p, η, f),
   with maximal excess −1.28·10⁻².
3. **`chain_2d.py`** (output `chain_2d_out.txt`, 27 s). K = square in ℝ², 5 random f (bumps, half with flat tops) on a 112² grid.
   M₁ is computed exactly over grid-aligned squares. The *continuum* coverage ρ_{U_t} is computed at 160 + 160 random points per level
   by the polar formula with exact ℓ^∞ distance (64 cone-measure rays, bisection for s*, Gauss–Legendre). On the 26 levels with
   |U| ≥ 30 cells:
   - min sampled ρ = 0.6178 ≥ κ₂ = 0.6137;
   - ∫ρ/|U| ∈ [0.970, 1.036] (exact value 1);
   - ∫_Uρ²/|U| ≤ 1.257, far below A_K² ≤ (1+√2)⁴ = 33.97;
   - D2 first-inequality ratio ∫_{U∖E}ρ/(κ₂Φ/t) ≥ 4.346;
   - tD/Φ ≥ 2.51 on the good levels at p = 2.

   The transport inequality ∫(f − t)ρ ≤ 0 shows a positive excess of about 10⁻³ (1.7 and 4 s.e.) on two small top levels.
   The cause is the grid model: Mf over aligned squares only underestimates the continuum Mf, so continuum bodies S(c) can have
   average slightly above t. In the continuum the inequality is exact (§2.2), and the D2 ratio on those levels is still ≥ 10.
   Four small top levels (|U| ≤ 26 cells; in one of them U = E on the grid, which is impossible in the continuum by D2) are
   artefacts of the same kind and are listed as skipped.
   L^p ratios: ‖M₁f‖_p^p/‖f‖_p^p = 1.42–6.16 for p ∈ {1.5, 2, 4, 10}, against the D4 bound 1.000009–1.0028.
   The bound is far from sharp, as expected; nothing came close to violating it.

What the numerics do not show: they cannot test the dimension-free content, which rests on Bourgain's theorem, nor sharpness.
Every step was checked by hand (§2).

## 5. Novelty

Searches done (2026-12-10):
- works citing IJN: OpenAlex (5 works), Semantic Scholar (8), zbMATH (4). These are Lerner BLMS 2026 (arXiv 2601.19272),
  Ivanisvili–Zbarsky 2019, Zbarsky 2019/2021, Pérez Lázaro 2020, Pan–Dong arXiv 2210.00526, Pan arXiv 2211.15147, and an
  Orlicz-space paper;
- arXiv API full-text searches on combinations of "uncentered maximal", "lower bound(s)", "dimension(-free)", "reverse", "Lerner";
- seven web searches with different phrasings: dimension-free reverse/lower L^p bounds; Lerner's inequality in high dimensions;
  use of the centred dimension-free theorem for lower bounds; averaging inscribed centred bodies with duality;
- the 2016–2026 survey and thesis literature on dimension-free maximal bounds: Deleaval–Guédon–Maurey 2018; a 2019 Kiel
  dissertation; a June 2026 Zurich thesis; arXiv 2607.06041 on high-dimensional limits of maximal norms.

Findings:
- Every reverse inequality found for uncentered operators has a Besicovitch-type constant: IJN (B(n)); Pan–Dong (Besicovitch
  constant L, or the strict Hadwiger number H*); Lerner 2026 (B_n). IJN state that they do not know the true dependence on n.
  The 2026 works on high-dimensional maximal functions concern operator *norms* (upper bounds, and lower bounds for the norm),
  not reverse inequalities. No work found gives a lower bound ‖M₁f‖_p ≥ (1 + c(p))‖f‖_p independent of n for p ≥ 2, nor uses the
  centred dimension-free maximal theorem to bound the uncentered operator from below.
- **Known in substance: the duality in Lemma D1.** Controlling the L^q norm of an overlap function Σ w_j 1_{B_j}/|B_j| by Hölder's
  inequality and the L^{q'}-boundedness of a maximal operator is the **Boman covering lemma** mechanism: Boman 1982 (Stockholm
  report); B. Bojarski, *Remarks on Sobolev imbedding inequalities*, Lecture Notes in Math. 1351 (1988), Lemma 4.2;
  J. M. Aldaz, *Variations on the Boman covering lemma*, arXiv:1812.01876, Thms 3.2, 3.6 (uncentered) and 3.12 (centred, small
  dilations). Lemma D1 is the continuous, exactly centred limit of this mechanism (the "small sets" shrink to the centres c), which
  is why the centred operator suffices.
- Lemma D3 is elementary (Markov's inequality for the weight t^{p−2}Φ dt). It is in the spirit of layer-cake/good-λ bookkeeping.
  I did not find this exact statement and would label it elementary, possibly folklore.

**Novelty verdict.**
- **Theorem D4 / Corollary D5** (a dimension-free and body-free lower bound c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²) for every
  p > 1, answering IJN's Question (a)): **NEW AS FAR AS WE CAN TELL.**
- **Theorem D4(s)**, and the combination "centred transport + centred maximal theorem by duality + level selection":
  **NEW AS FAR AS WE CAN TELL.**
- **Lemma D1**: mechanism **KNOWN IN SUBSTANCE** (Boman–Bojarski duality); its application to the third-pass transport is new as
  far as we can tell.
- **Proposition D7**: **KNOWN IN SUBSTANCE** (IJN §2).
- **Proposition D6**: new and elementary.

Each ingredient is short, so a folklore version cannot be excluded, but none was found.

## 6. Required fixes (all minor and fully specified)

- **F1 (novelty, §7 of constructor_D).** Replace the claim that the duality observation is new with: "the duality (Hölder plus
  the L^{q'} bound of a maximal operator controls the L^q norm of the overlap) is the mechanism of the Boman covering lemma
  [Bojarski, LNM 1351 (1988), Lemma 4.2; Aldaz, arXiv:1812.01876, Thms 3.2, 3.12]; new here is its application to the average of
  maximal centred bodies, whose centres are the transport variables, so that the *centred* operator, and hence Bourgain's
  dimension-free bound, applies."
- **F2 (optional, Lemma D3).** Add the one-line Markov proof: ∫₀^T (tφ/Φ)·t^{p−2}Φ dt = ∫t^{p−1}φ = (p−1)J, hence J_B ≤ η(p−1)J for
  every η > 0.
- **F3 (optional, §3).** Add the corroborating references: Deleaval–Guédon–Maurey 2018, Theorem 5.1 (universal κ₂; explicit
  κ₂ < 140; GL(n)-invariance in §5.1), and Bourgain, Israel J. Math. 54, Remark 3. With A₀ < 140 the constant in D5 is explicit.
  Owner directive: no constant chasing, so quote only.
- **F4 (cosmetic, Corollary D5).** The bound ε*_K(n,p,1) ≥ 1/(66A₀²p³) holds for every p > 1, not only p ≥ 2.
- **F5 (cosmetic, Proposition D7).** Note that the hypothesis |{Mf = t}| = 0 is used only to verify (ii) for the IJN family;
  the general statement follows from (i)–(v) alone.

For the paper and NOTE (coordinator, not a fix to D): version 3 says "For p ≥ 2 the question is open" (Open Problem 2, §1.2,
Remark rem:compare). If D4 is adopted after the blind reconstruction, these must change. Question (a) is then answered for every p:
ε*_K(n,p,1) ≥ c(p) > 0 uniformly in n and K, and ε*_cube(n,p,1) ≍_p 1. What stays open: the sharp per-level (M2) / (TSC_β), the true
order of c_K − 1 as p → ∞ ((p−1)^{−1} vs (p−1)^{−s}), λ < 1, sharp values, and growth for balls.

## 7. Most dangerous step

The load-bearing step is the **double role of the bodies S(c) = c + δ(c)K** in Proposition D2 with Lemma D1:
- each S(c) touches the complement of U_t = {Mf > t}, so it is admissible for the *uncentered* operator at a point where Mf ≤ t
  (giving ∫fρ ≤ t|U|);
- each S(c) is centred at the transport variable c, so the adjoint of the transport is dominated by the *centred* operator,
  bringing in Bourgain's dimension-free L² bound.

I checked that both properties hold simultaneously and exactly, with no "almost centred" loss and no use of the uncentered L² norm
(which grows exponentially in n).

The second danger was the right-hand bound in D2, which needs ρ = 0 off Ū and |∂U_t| = 0. Both hold, the latter for all t outside a
countable set. The third was the absorption of the error term ∝ |{f > t}|, which Lemma D3 handles correctly (Markov).

No gap found.
