# Paper audit 2 (independent referee): `paper/cww-constant/main.tex`

## Verdict: PASS WITH MINOR REVISIONS

Paper: "On the Gaussian constant of a Bellman function associated with the Chang–Wilson–Wolff theorem",
Paata Ivanisvili, 17 pages. Referee: paper auditor 2, 2026-12-06. I worked independently and did not read any
other paper audit. All scratch work is in `/tmp/audit2/` (outside the repository).

Every mathematical claim of the paper checks out:

- Theorem A: c ≥ 1.286112477243 and W_* ≤ 𝔹, using only computer-free results of NVV.
- Proposition B: 𝔹 is of the form αΦ+β on no subinterval of (0, √3).
- Theorem C, conditional on NVV's computer-assisted identity 𝔹 = 1 − 𝒜⁻¹ on [0, 1]: c ≤ 1.286114748407 and
  W ≤ 𝔹 ≤ W((1−2⁻²¹)·).

Both certificates replay with output identical to the stored files. My own implementation of W_* reproduces the
paper's 3035 nodes exactly. Dense independent sampling supports every certified inequality. I re-derived
Proposition B by hand and by computer algebra. The citations of NVV, Chang–Wilson–Wolff, Ivanisvili–Treil and
SVZZ match the sources. The exact value of c is stated as open, and the numerical value 1.2861124774 is stated
as uncertified.

The required revisions below are wording, bibliography and one statement about p = 22 that can now be made
definite. None of them affects a theorem.

### Required revisions

**R1. Lines 767–771, and Remark 5.8 (lines 748–749): the case p = 22 is decided, negatively.**
Line 770–771 says "Whether W(λ·) is a supersolution for p = 22 is not decided." It is not a supersolution, and
this is easy to certify. Take (y, τ) = (1.1306860061, 0.0468089860), λ = 1 − 2⁻²². Then
m = 1.1306860055, a = 1.0850664063 and b = 1.1787871094 all lie in (1, x_v), so W = W_* at these points and
(N7) is not involved. Ball arithmetic (200 bits) gives D(y, τ) ∈ [−2.82067·10⁻¹⁰ ± 2·10⁻¹⁶] < 0. By the identity
of Lemma 5.2, this means U₂₂ = W((1−2⁻²²)·) violates the Bellman inequality at the triple (a, m, b)/λ.

All four strips that "exhaust the box budget" contain genuine violations (D < 0 certified in ball arithmetic,
in each case with m, a, b > 1):

| site (y, τ) | D for p = 22 |
|---|---|
| (1.0415914648, 0.0424947705) | −7.5657·10⁻¹¹ |
| (1.1075964258, 0.0228123908) | −4.3185·10⁻¹¹ |
| (1.1306860059, 0.0468089807) | −2.8191·10⁻¹⁰ |
| (1.1544115234, 0.0240350508) | −3.2789·10⁻¹¹ |

The "depth limit" failure near (1.0011, 0.0011) is an artefact: D > 0 there. The project's verified record
(`targets/cww-constant/AUDIT.md`, level-2 blind reconstruction) says the same on both counts.

Suggested text for lines 767–771: "For p = 22 the bound would be c ≤ 1.286113612825, but W((1−2⁻²²)·) is not a
supersolution: at (y, τ) = (1.1306860061, 0.0468089860), where m, a, b ∈ (1, x_v), ball arithmetic gives
D = −2.8207·10⁻¹⁰ ± 10⁻¹⁵. The verifier reports failures in five strips; those near (1.0416, 0.0425),
(1.1076, 0.0228), (1.1307, 0.0468) and (1.1544, 0.0240) are genuine violations of this kind, while the one near
(1.0011, 0.0011) is not (D > 0 there)."

In Remark 5.8, replace "the verification does not succeed for p = 22" by "W((1−2⁻²²)·) is not a supersolution".
Add the short ball-arithmetic check to `code/` and update `MD5SUMS.txt`.

**R2. Line 955: Chang–Wilson–Wolff is in no. 2 of volume 60, not no. 1.** The printed article carries the code
`0010-2571/85/020217-30` (issue 02, first page 217, 30 pages). Mathematical Reviews (MR0800004) and standard
citations give "Comment. Math. Helv. 60 (1985), no. 2, 217–246". The "issue 1" in the publisher's digitised DOI
metadata is a digitisation artefact. Title, volume, year and pages are correct. NVV's own bibliography garbles
the title; the paper's title is the correct one.

**R3. Lines 58, 168, 185 and 787: "lower solution" is never defined, and the word suggests a property that is
not claimed.** What is proved about W_* is exactly Theorem A(ii): W_* ≤ 𝔹 on [1, ∞) and V_{W_*} concave. No
Bellman-type inequality for W_* is claimed or used. Moreover, W_* is not a supersolution: on each cell it equals
αΦ+β with α > 0 on a subinterval of (1, √3), so the computation of Proposition B shows that it violates the
Bellman inequality for small τ inside a cell. On my samples the violation is at most about 5·10⁻¹³ (Section 4
below). Replace the term by "the lower bound W_*", as on line 124, or define it once. For example: "we call W_* a
lower solution: it is the certified lower bound of Theorem A, and numerically it satisfies the Bellman equation
at its nodes to within 10⁻¹² (Section 6)".

**R4. Line 129: grammar.** "There are no nondegenerate interval J ⊂ (0,√3) and no α, β ∈ ℝ such that 𝔹 = αΦ+β on
J" should read "There is no nondegenerate interval J ⊂ (0,√3) on which 𝔹 = αΦ+β for some α, β ∈ ℝ."

**R5. Line 145: "four elementary inequalities for the nonlinear mean M" is inaccurate for one of the four.**
NVV §§4.3, 4.4 and 4.6 are inequalities for M. NVV §4.5 is the inequality
x₋/x̃₋ ≥ (B̃(x₊) − B̃(x̃₊))/(B̃(1) − B̃(x̃₊)) with B̃(x) = 1/(1+x²), which involves splitting points and B̃.
Suggested wording: "to four elementary inequalities, three for the nonlinear mean M (§§4.3, 4.4, 4.6) and one
for M and 1/(1+x²) (§4.5)".

**R6. `code/upper_verify.py`, line 10: the docstring says "Reduction (see constructor_A.md)".** That is an
internal project file, not part of the ancillary folder. Replace it by "see Lemma 5.2 of the paper" and
regenerate `code/MD5SUMS.txt`.

### Optional suggestions

- **S1. Lines 957–958, reference [Iv]:** give a URL. The note supports no claim of the paper; it is cited for
  context only. Its title, date and scope (hand proofs of NVV §§4.3, 4.4, 4.6, not §4.5) agree with the
  description in the project's hostile audit (`targets/cww-constant/audit_hostile.md`, line 256).
- **S2. Line 239:** "Theorem A uses (N1)–(N5)" is exact for part (ii). Part (i) also uses (N6), but only to
  identify c = 𝔹(√3)/Φ(√3) with the constant in 𝔹 = cΦ on [√3, ∞). (N6) is computer-free, so nothing changes.
  Consider "(N1)–(N5), and (N6) to identify c".
- **S3. Lines 695–696 (and line 776):** "the smallest sampled value of D on the box region, 5.1·10⁻¹³ at
  (1.0012, 0.0012)" depends on the sample. On 4.3 million points of the box region, including strip
  endpoints, I find 4.908·10⁻¹³ at (1.011438, 0.0012), in the third strip. Consider "the smallest value in the
  sample of Section 5.8".
- **S4. Lemma 6.1 and Table 5 (lines 864–888):** the project's verified record certifies the chain bound
  c ≥ 1.286112477438929 in ball arithmetic. That is 2·10⁻¹⁰ above Theorem A(i). The paper correctly labels the
  chain values as uncertified (line 868). Certifying them would be a small, optional strengthening.

---

## 1. Independent plan (written before reading the paper's proofs)

Facts available without computer assistance in NVV (arXiv:2204.01336, Level 2):

- (F1) 𝔹 is the least supersolution and is itself one: continuous, non-increasing, 𝔹 = 1 on (−∞, 0],
  𝔹 ≥ 0, and 𝔹(M[a,b]) ≥ ½(𝔹(a)+𝔹(b)). Triples with a negative outer point reduce to τ ≤ x.
- (F2) 𝔹∘Ψ is concave on (0, √(2π)), where Ψ = Φ⁻¹. Hence 𝔹/Φ is non-decreasing on ℝ.
- (F3) 𝔹 = cΦ on [√3, ∞), with c = 𝔹(√3)/Φ(√3).
- (F4) 𝔹 ≥ 1 − 𝒜⁻¹ on [0, 1], 𝔹(1) = 1/2, and 𝔹 ≤ 1/(1+x²).

The identity 𝔹 = 1 − 𝒜⁻¹ on [0, 1] (its upper half) is the computer-assisted part.

**(i) Lower bound for c.** Keep a finite list of certified pairs (x_i, ℓ_i) with ℓ_i ≤ 𝔹(x_i). Start from 𝔹 = 1
on x ≤ 0, optionally with the dyadic values 1 − t at x = 𝒜(t), which are themselves finite Bellman chains from
𝔹(0) = 1 and 𝔹(1) = ½. Extend to a lower envelope L ≤ 𝔹 on all of ℝ by:

- (a) monotonicity;
- (b) Ψ-concavity: between nodes, 𝔹 ≥ the chord in the variable t = Φ(x), because a concave G ≥ ℓ at two
  points dominates the chord;
- (c) beyond the last node, 𝔹(x) ≥ ℓ_N Φ(x)/Φ(x_N), by ratio monotonicity.

A Bellman step at (x, τ) certifies 𝔹(x) ≥ ½[L(X(x,−τ)) + L(X(x,τ))]. Do finitely many sweeps (Gauss–Seidel, each
new value computed only from values certified earlier, so there is no circularity), with outward (downward)
rounding and rigorous enclosures of Φ, X and M. Conclude c ≥ max_i ℓ_i/Φ(x_i), by ratio monotonicity for
x_i ≤ √3 and by (F3) for x_i ≥ √3. A sharper finish: for x ≥ √3 and X(x,τ) ≥ √3, using (F3) in the Bellman
inequality gives the self-consistent bound c ≥ L(X(x,−τ)) / (2Φ(x) − Φ(X(x,τ))). The only proof content is the
soundness of each envelope operation; the rest is exact bookkeeping that must be replayed in interval
arithmetic.

**(ii) Upper bound via an explicit supersolution.** Since 𝔹 is the least supersolution, any explicit
supersolution B gives 𝔹 ≤ B and c ≤ inf_{x ≥ √3} B(x)/Φ(x). Candidate: B = 1 on x ≤ 0; B = 1 − 𝒜⁻¹ on [0, 1]
(conditional: this is NVV's identity); B = W(λx) on [1, x̄], the dilated lower function with λ = 1 − ε; and
B = CΦ on [x̄, ∞), with x̄ ≥ √3 and C chosen for continuity. Checks:

- (a) Monotonicity and continuity of B. The junction at x = 1 is delicate: W(λ·1) > W(1) = ½, so the dilation
  cannot be used naively up to x = 1.
- (b) Triples with x ≤ 1: reduce to NVV's supersolution (1, 1−𝒜⁻¹, 1/(1+x²)) by showing B ≤ 1/(1+x²) on
  [1, ∞).
- (c) Triples with x ≥ x̄: reduce to the Bellman inequality of CΦ on [√3, ∞) by showing B ≤ CΦ everywhere,
  i.e. B/Φ ≤ C.
- (d) Triples with 1 < x < x̄. There is a near-diagonal regime handled by Taylor expansion. On a piece
  B = αΦ(λx)+β one has xB′ + B″ = αλx(λ²−1)e^{−λ²x²/2} < 0, a strict τ² slack of size about (1−λ²). It beats
  the τ⁴ term only for τ ≲ √(1−λ²). Concave kinks of B∘Ψ give first-order slack at nodes. There is also a
  global regime, covered by finitely many boxes using monotonicity (B(sup M) ≥ ½[B(inf x₋) + B(inf x₊)]) with
  interval arithmetic, including τ → 1, where both outer points tend to ∞. The needed upper enclosures of
  1 − 𝒜⁻¹ come from monotone dyadic values of 𝒜.

Consequence: W ≤ 𝔹 ≤ B = W(λ·) on the middle range, and c ≤ C.

## 2. The paper against the plan

**(i) Lower bound (Section 4, Theorem A).** The paper follows plan (i) step by step.

- Start values: 𝔹 = 1 on (−∞, 0], 𝔹(1) = ½, and the dyadic bridge values of Lemma 2.1, which are computer-free.
- Landing (Lemma 4.1): this is my chord-in-Φ envelope (Lemma 2.2), plus monotonicity and ratio monotonicity
  beyond the last node.
- Sweeps (S1)–(S4) preserve the invariant (I) (Lemma 4.2). This is my Gauss–Seidel scheme. The replay
  recomputes every value from the stored moves and checks that the stored values are dominated, so there is no
  circularity.
- Rounding is directed (nextafter), and transcendental functions are evaluated in ball arithmetic.
- The bound c ≥ ω_N/Φ(x_v) uses ratio monotonicity (N3), as planned.
- W_* is obtained by deleting nodes until V_{W_*} is concave (Section 4.6). This is sound because every chord
  between certified points lies below V_𝔹 (Lemma 2.2). My own deletion procedure gives the same 3035 nodes and
  values.
- The paper does not use my "sharper finish" with (F3); the analogous improvement is the chain Lemma 6.1, which
  the paper leaves uncertified (see S4).

I checked Lemmas 2.1, 2.2, 4.1 and 4.2 and the bound of Section 4.5 against `check_lower.py` and
`lower_rigorous.py`, which I read in full. I found no gap.

**(ii) Upper bound (Section 5, Theorem C).** The supersolution is U = W(λ·), with W = 𝔹 on (−∞, 1] and
W = W_* on [1, ∞). It dilates the whole function, which is simpler than my spliced candidate and removes my
junction concern: U is continuous and non-increasing by Lemma 5.1(c). The parts of the proof line up with my
plan as follows.

- Lemma 5.1: V_W is concave on (0, √(2π)), with slopes in [0, c_W]. At the junction t₀ = Φ(1) the chain
  s₀ ≥ chord slope ≥ (V_𝔹)′₋(t₀) ≥ (V_𝔹)′₊(t₀) holds. This also gives |W′| ≤ c_Wγ on the bridge side, which
  the 3.72·10⁻⁷ bound needs. No (N7) is used.
- Lemma 5.2 (reduction): λ·M[x₋, x₊] = m = y/√(1+ετ²). I checked this by hand and by computer algebra. It is
  combined with (N2)(c).
- Lemma 5.3 (automatic regions): y ≤ 1 follows from (N2)(a) for 𝔹, W ≤ 𝔹 and W = 𝔹 on [0, 1]; y ≥ √3 follows
  from (N6) and V_W ≤ c_W t. These replace my checks (b) and (c); B̃ = 1/(1+x²) is not needed.
- Lemmas 5.4 and 5.5 (small τ): the ετ² margin beats the τ⁴ deficit. This is exactly the mechanism I
  anticipated, made rigorous through the sign of P in Lemma 2.3. I re-derived the monotonicity argument of
  Lemma 5.5 using m ≤ y, e^{−ρ} ≤ 1, ϑ ≥ 1, q ≤ q_h and y ≥ y₀.
- Lemma 5.6: pointwise bounds; (N7) enters only in (d), through the 2¹³+1 dyadic values.
- Lemma 5.7 (ranges): the lower range of a uses min_τ X(y₀, −τ) = √(y₀² − 1), which is correct.
- Box tests: (A) monotone; (B) second-order Taylor, with Hessian enclosures from
  ∂_i∂_j ℓ(Φ(z)) = αγ(z)(z z_i z_j − z_ij), checked by computer algebra; (C) min of lines.
- τ up to 1 is covered: boxes with τ ∈ [1 − 2⁻⁵, 1] use infinite upper ranges for a and b and the monotone
  test, as in my plan.

I read `upper_verify.py` in full against Section 5. I found no soundness gap.

## 3. Proposition B (item 1)

**By hand.** Let F = αΦ+β and γ = e^{−x²/2}. Then F′ = −αγ, F″ = αxγ, F‴ = α(1−x²)γ and F⁗ = α(x³−3x)γ.
Write δ± = X(x, ±τ) − x = ±τ + xτ²/2 ± τ³/2 + 3xτ⁴/8 + O(τ⁵). Averaging over the two signs, the odd powers
of τ cancel, so there is no τ³ term:

- avg δ = xτ²/2 + 3xτ⁴/8 + O(τ⁶);
- avg δ² = τ² + (1 + x²/4)τ⁴ + O(τ⁶);
- avg δ³ = 3xτ⁴/2 + O(τ⁶);
- avg δ⁴ = τ⁴ + O(τ⁶).

Hence

½[F(x₋)+F(x₊)] − F(x) = (xF′+F″)τ²/2 + [3xF′/8 + (1+x²/4)F″/2 + xF‴/4 + F⁗/24]τ⁴ + O(τ⁶).

The τ² coefficient vanishes, because xF′ + F″ = 0 is the differential Bellman equation. The τ⁴ coefficient is
αγ[(−3/8 + 1/2 + 1/4 − 1/8)x + (1/8 − 1/4 + 1/24)x³] = αγ(x/4 − x³/12) = αx(3 − x²)γ/12. So

h(τ) := F(x) − ½[F(x₋)+F(x₊)] = −αx(3−x²)e^{−x²/2}τ⁴/12 + O(τ⁶),

which is negative for α > 0, 0 < x < √3 and small τ ≠ 0. In the paper's form (Lemma 2.3 with ε = 0),
P(τ) = −τ²(1 − x²/3) + O(τ⁴), so h′(τ) = −αx(1 − x²/3)e^{−x²/2}τ³ + O(τ⁵). This is the "τ³" statement, and
integrating it gives the τ⁴ term above.

With the dilation, the τ² coefficient becomes εye^{−y²/2}/2 > 0, so h > 0 for τ² ≲ 6ε/(3 − y²). At y = 1 and
ε ≈ 2⁻²⁰ this means τ ≲ 1.7·10⁻³, consistent with the paper's τ₀ = 0.0012 in the first strip.

**Computer algebra** (`/tmp/audit2/cas_check.py`):

- Lemma 2.3's formula for h′ agrees with direct differentiation of h at 25 random rational points, evaluated
  with 40 significant digits. The relative difference is below 10⁻¹⁷⁰, i.e. zero to working precision. The ϑ
  series is correct.
- For ε = 0, the series of h is −τ⁴y(4τ²y⁴ − 40τ²y² + 60τ² − 15y² + 45)e^{−y²/2}/180. So the τ² coefficient
  is 0 and the τ⁴ coefficient is −y(3−y²)e^{−y²/2}/12, as derived by hand.
- For general ε, the τ² coefficient is εye^{−y²/2}/2 and the τ⁴ coefficient is
  y(2+3ε²)(y²−3)e^{−y²/2}/24.
- All first and second partial derivatives of m, a, b used in Section 5 are correct, as are the Hessian formula
  and a(y, 1/y) = √(y²−1). Two identities that the system could not simplify symbolically (M[a,b] = y, and the
  formula for τ) were checked numerically to 10⁻⁵⁰.

**The proof (Section 3)** is correct.

- α > 0 because 𝔹 is strictly decreasing (N4).
- Since x₀ ∈ J ⊂ (0, √3), we have y = x₀ > 0, and the bracket in P tends to 1 − x₀²/3 > 0.
- Hence h′ < 0 on some (0, τ₁), so h < 0 there. But (N2)(a) gives αh ≥ 0, a contradiction.
- Parts (a)–(c) follow as written; in (a) the endpoint case x₁ = 0 is covered because (0, x₂) ⊂ (0, √3).

## 4. Independent numerical tests (item 2)

**What exactly is claimed.**

- For the lower function W_*, the paper claims only W_* ≤ 𝔹 on [1, ∞) and that V_{W_*} is concave
  (Theorem A(ii)). These are proved by certified sweeps, not through a Bellman inequality for W_*.
  Section 6 (evidence only) uses the extremal splittings of W_*.
- For the upper function, the claim is that U = W((1−2⁻²¹)·) satisfies the Bellman inequality exactly at all
  (x, τ), conditionally on (N7) (Theorem C).

I tested both with my own code (`/tmp/audit2/wmodel.py`). It has its own bisection inverse of the bridge 𝒜, its
own node selection from `rf2f.npz`, and its own evaluation of W in floating point and with 40–50 digits. For
x in (0, 1), W is the exact 1 − 𝒜⁻¹ there, which corresponds to assuming (N7).

| test | sample | result |
|---|---|---|
| node set of W_* (own deletion procedure) | 4072 → 3035 nodes | identical nodes and values to the paper's; c_W = 1.2861124772433293568 |
| bridge 𝒜 | level-16 dyadics; 𝒜(2⁻ⁿ) = √(3/(4ⁿ−1)); 𝒜(3/8) in closed form | exact |
| W_*: W(M[u,v]) − ½(W(u)+W(v)) | 7.2 million pairs u < v in [0, 3.2] | min −6.7·10⁻¹⁴ |
| W_*: same, in (x, τ) form | 4497 × 3099 grid | min −5.17·10⁻¹³ at (1.24621, 0.00332); 0.05% of samples below −10⁻¹⁵ |
| W_* "subsolution at the nodes": max_τ ½[W(X(x_k,−τ))+W(X(x_k,τ))] − ω_k | all 3034 nodes k ≥ 1, τ search including kink landings | in [1.1·10⁻¹⁶, 9.4·10⁻¹⁴], never negative |
| nodes whose best splitting has τ ≥ 0.01 | 3034 nodes | 1605, matching Section 6.1 |
| U = W(λ·): Bellman inequality in (x, τ) form | 13.9 million points | min +2.3·10⁻¹⁵, at the smallest τ = 10⁻⁴, where the margin is of order ετ² |
| U: same, in (u, v) form | 7.2 million pairs | min −3.9·10⁻¹⁶ at τ ≈ 2·10⁻⁷; this is rounding, the 50-digit value is +1.65·10⁻²⁰ |
| D ≥ 0 on the box region (τ ≥ τ₀ of each of the 192 strips) | 4.3 million points | min 4.908·10⁻¹³ at (1.011438, 0.0012); no negatives |
| small-τ region: h/τ² | y ∈ [1, 1.732], τ ≤ 0.0012 | min 1.44·10⁻⁷ > 0 |
| consistency W(λx) ≥ ½[W(x₋)+W(x₊)] (necessary if both theorems hold) | (x, τ) grid | min 5.5·10⁻⁹ ≥ 0 |
| sup_x [W(λx) − W(x)] | 600 000 points plus 50-digit refinement | 3.5488·10⁻⁷ at x ≈ 1.0000006, below the proved bound 3.7197·10⁻⁷ |
| p = 22 failure sites | 5 sites | 4 certified D < 0, 1 artefact (R1) |

So W_* satisfies the Bellman inequality approximately (to 10⁻¹²), but not exactly; this is why the paper
dilates it. Its node values are reproduced by one Bellman step from W itself, to within 10⁻¹³ and from above,
so W_* is numerically a fixed point of the Bellman operator at the nodes. U satisfies the Bellman inequality
at every sample. All of this is consistent with the paper and its certificates.

## 5. Sources and bibliography (item 3)

- **NVV.** I checked the arXiv TeX (`data/src/P135/ChWW.tex`) and a compilation of it (39 pages).
  - The two quotations on lines 87–91 are verbatim, from the end of Level 1, on page 4.
  - The section numbers of (N1)–(N7) are correct.
  - (N1)–(N6) are proved without a computer. In particular, §3.1, cited in (N4), is a Cauchy–Schwarz argument.
  - The remark that the last line of NVV §2.4 should read δ → 0 is correct.
  - §0.2 ("Warning about computer assisted proofs") and §4.2 ("Non-negativity test") support the description
    on lines 145–148, apart from the wording point in R5.
  - Published version: St. Petersburg Math. J. 33 (2022), no. 4, 633–659, DOI 10.1090/spmj/1719. Correct.
- **Chang–Wilson–Wolff (1985).** I read Theorem 3.1 on page 236 of the printed article: for a dyadic
  martingale on Q₀ with ‖Sf‖_∞ < ∞, |{x ∈ Q₀ : f − f₀ ≥ λ}| ≤ exp(−½λ²/‖Sf‖²_∞). CWW note that their square
  function agrees with the standard one when d = 1. With Q₀ = [0, 1], f₀ = 0 and ‖Sf‖_∞ ≤ 1 this gives
  𝔹(x) ≤ e^{−x²/2}, as stated on lines 75–77. The consequence c ≤ e^{−3/2}/Φ(√3) = 2.138151… (lines 101–102) is
  correct. Bibliographic data: title, volume, year and pages are correct; the issue is wrong (R2).
- **Ivanisvili–Treil.** (1.3) of arXiv:1711.07084 is exactly this bound, attributed there to [CWW, Theorem 3.1]
  for the dyadic filtration, so "see also [IT, (1.3)]" is accurate. Trans. Amer. Math. Soc. 372 (2019), no. 2,
  1139–1157, DOI 10.1090/tran/7795. Correct.
- **SVZZ.** Math. Z. 302 (2022), no. 1, 181–217, DOI 10.1007/s00209-022-03064-x. Correct. The paper treats
  arbitrary discrete-time filtrations (finite σ-algebras, no regularity) and gives sharp exponential, p-moment
  and tail estimates, so the description "general filtrations; the dyadic problem is different" (lines 94–96)
  is accurate.
- **Arb (Johansson).** IEEE Trans. Comput. 66 (2017), no. 8, 1281–1292. Correct.
- **[Iv].** This note is not in citation indexes. Its title and date match the project's hostile audit, and it
  is used only as context (S1).
- **Open and uncertified statements.** Line 57 ("The exact value of c remains open"), line 166, line 868 ("we
  have not certified these values") and Question 8.1 (line 931) state that the exact value of c is open and
  that c ≈ 1.2861124774 is uncertified numerics. Section 6 is labelled "evidence only".
- **Known bounds.** 1/(2Φ(1)) = 1.2572615, 1/(4Φ(√3)) = 2.3956320 and e^{−3/2}/Φ(√3) = 2.1381510 are correct.
  "1.2572 ≤ c ≤ 2.1382" (line 50) is rounded in the safe direction.

## 6. Replay (item 4)

I copied `code/` to `/tmp/audit2/code` and ran it there with at most 4 processes. All `MD5SUMS.txt` entries
are OK.

- `check_lower.py` (lower-bound certificate): "replayed 191 sweeps; stored w dominated by replay: True;
  certified: c >= 1.286112477243329 … node x = 1.7310625". This is identical to `out_check_lower.txt` apart
  from the timing line, and took about 17 s.
- `upper_verify.py rf2f.npz 21 …` with 4 workers: 192 strips, "TOTAL {'nbox': 329369, 'nmono': 1090, 'ntay':
  164900, 'fails': 0}; VERIFIED … c <= 1.286114748407". This is identical to `out_upper_verify_p21.txt` and
  took about 20 s. It also agrees with Section 5.6: τ₀ runs from 0.00120 to 0.01424, and the maximal depth 59
  occurs in the first strip.
- `constants.py`, `enclosure_table.py`, `chain_value.py`, `negclaim.py` and `upper_selftest2.py`–`upper_selftest4.py`
  all give outputs identical to the stored `out_*.txt` files, apart from timings.
- The stored p = 22 output (`out_upper_verify_p22.txt`, 3,986,764 failed boxes in 5 strips, 393 s) matches the
  table in Section 7. The first strip has 51 failures (the depth limit). Each of the other four has about
  996,000, and these four strips contain the certified violation points of R1. Its interpretation is the
  subject of R1.
- Independently: c_W·Φ(λ√3)/Φ(√3) = 1.286114748406588 for p = 21 and 1.286113612824553 for p = 22. The width
  2.27116·10⁻⁶ equals the dilation cost c(1−λ)√3·e^{−3/2}/Φ(√3) = 2.27117·10⁻⁶. The bounds
  0.1342143200 ≤ 𝔹(√3) ≤ 0.1342145571 are correct. Tables 1 and 2 are reproduced, including the largest
  difference 3.54·10⁻⁷ at x = 1.05.

## 7. Writing rules and compilation (item 5)

- The sole author is Paata Ivanisvili, in both `\author` and `pdfauthor`.
- The permitted disclosure sentence appears exactly once: line 950, the Acknowledgments, which is the last line
  of the text before the references. No other occurrence exists in `main.tex` or `code/`.
- Apart from that sentence, no company or product names appear in `main.tex` or `code/`. The only
  internal-file reference is R6.
- All data files are under 1 MB (`rf2f.npz` 874 KB, `lr_u3200.npz` 169 KB). Third-party sources are only under
  `data/src`.
- I compiled a copy in `/tmp/audit2/compile` (pdflatex, three runs). It gives 17 pages, with no warnings, no
  undefined references and no overfull or underfull boxes. The extracted text is identical to the committed
  `main.pdf`.

## 8. Comparison with the verified record

`targets/cww-constant/AUDIT.md` has a hostile audit (VALID), a level-1 blind reconstruction (VALID, with an
independent bound c ≥ 1.286112477438929) and a level-2 blind reconstruction (VALID, with an independent
verifier for c ≤ 1.2861147484066). Every number in the paper agrees with the record. The one place where the
paper lags behind the record is the p = 22 statement (R1).

## 9. Scratch material (not part of the repository)

All files are in `/tmp/audit2/`:

- `plan.md`: the plan of Section 1.
- `cas_check.py`: computer algebra.
- `wmodel.py`: independent W.
- `test1_basic.py` … `test6_p22.py`, with outputs `test*_out.txt`: the numerics and the ball-arithmetic p = 22
  certificates.
- `code/`: the replay copy, with outputs `replay_*.txt` and `r_*.txt`.
- `compile/`: the compiled copy.
- `lit/`: page scans of CWW and the Ivanisvili–Treil PDF.
