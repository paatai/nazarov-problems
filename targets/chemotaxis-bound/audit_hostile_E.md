# Hostile audit E — chemotaxis-bound (N178), fifth pass (constructor_E.md v2)

Audited file: `constructor_E.md` (335 lines, md5 `3e4201391b61cb0091b516ccca134f36`, checked before starting), code `code_E/`.
Context read: `ROLES.md`, `NOTE.md`, `AUDIT.md`, `constructor_A.md` (Lemma 4 drawup, Theorem A, Proposition C), `constructor_C.md`
(Theorems 2.2, 4.1, 5.1, Cor. 4.2, Lemmas 4.3–4.5, Remark 2.3, Prop. 3.1), `constructor_D.md`, `audit_hostile_D.md`, `blind_statements_E.md`,
`code_blind_D/radial_modes.py`, the paper `paper/chemotaxis-bound/main.tex` v4 (lem:rep, lem:radial, eq:inward, eq:firstpassage, rem:kernel,
rem:route, prob:exponent, rem:M2D, the verification paragraph). Not read: any blind reconstruction of pass 5. Auditor code and outputs:
`code_hostile_E/` (two scripts, one thread, every run under 70 s). For the coordinator to append to `AUDIT.md`.

## Overall verdict

**Theorem E (‖P_t‖_{1→∞} ≤ Cγ^{1/2} log γ, γ ≥ 100, t ≥ 2, C absolute) is VALID WITH FIXES; Corollary E1 (β₂ = ½) is VALID.**
I found no fatal, serious or moderate error. I re-derived every step and every displayed constant, and the logical chain closes. Every cited
result is used within its exact hypotheses. Every region of starts and targets is covered by a bound of order at most γ^{1/2} log γ. The
fixes (§9) are all minor and fully specified: an a.e.-quantifier in the proof of Lemma E4, a normalisation slip and a wording slip in two
explanatory remarks (not used in any proof), a dependency note on (C4.5), and one numerical row. Independent numerics (§7) confirm Lemma E4
with a margin of at least 25. They also confirm that the exact quantity diverges like ½ log(1/α) on the circle, which is the (M2D)
divergence regularised by α. Finally, they confirm max_x sup_y p_2 = 0.057, 0.054, 0.055 × γ^{1/2} for γ = 100, 400, 1600, which is consistent
with Theorem E. Novelty: NEW AS FAR AS WE CAN TELL.

## 1. Per-claim verdicts

| id | claim | verdict |
|---|---|---|
| E0 | reduction (2.1)–(2.3): angular weight ϑ(A_2) at the final time; strong Markov property of R at τ_a | VALID (optional citation F6) |
| E-S | shells S_a: (S1) cover [r_1/2, ∞); (S2) H(ρ) − H(a) ≤ ½, ρ ≥ a/2.3 | VALID |
| E2 | upcrossing P_r(τ_{2c} < V) ≤ ε(γ,V) ≤ Cγ²e^{−3γ/32} (V ≤ 2), c ≥ 1, r ≤ c | VALID |
| E3 | D_v(a,ρ) ≤ 2.954(8/a² + 4/(a√v)), ρ ∈ S_a, all v > 0, all γ ≥ 100 | VALID |
| E4 | (3.1), (3.2): integrated angular-weighted kernel from the circle | VALID WITH FIXES (F1; F2 for the explanatory paragraph) |
| E5 | 2a ≤ \|x\| < 2√(2γ), targets in S_a: M_a ≤ C(γ^{1/2} log γ + γ^{1/4}a) | VALID |
| **E** | **γ ≥ 100, t ≥ 2: ‖P_t‖_{1→∞} ≤ Cγ^{1/2} log γ** | **VALID WITH FIXES** (F1, F4; F3, F5 cosmetic) |
| **E1** | **lim log N(γ,2)/log γ = ½** (with Theorem A1 at T = 2, γ ≥ 4·10⁸) | **VALID** |
| E-Q2b | delay: coefficient of log γ on the route of rem:route equals 1/c, up to (2/c) log log γ | VALID as a conditional statement (wording note in F7) |
| E-const | C = 4.3·10³ (C_A = 60) | arithmetic spot-checked (12 constants re-derived, all pass); not essential (owner directive) |
| E-num | 0.057, 0.054, 0.052 × γ^{1/2} | the γ = 1600 value is a start-grid underestimate: the true maximum is ≥ 0.0550γ^{1/2} at \|x\| ≈ 39.3 (F5) |
| §6, §8 | open items, novelty discussion | correct as statements of what is not proved; one wording slip (F3) |

## 2. The reduction and the two clocks (task item: strong Markov property + skew product)

- (2.1) is (L2.1) with s = t = 2. Lemma 2.1 of D, verified for t > 0 by both fourth-pass checks, gives the conditional law
  Θ_2 − θ_x | σ(R) ~ N(0, 2A_2). The wrapped-normal density is bounded by ϑ(A_2)/2π. Hence P_x(X_2 ∈ E) ≤ (1/2π)E_{r_0}[ϑ(A_2) g_E(R_2)].
  **After this step the angle has been integrated out.** Everything that follows is a functional of the radial path alone.
- So the worry "is the pre-hit angular variance independent of the post-hit angular increment given the radial path?" does not arise. The
  argument never conditions on angular increments. It only splits the radial functional A_2 = A_τ + A_{2−τ}∘θ_τ, with τ = τ_a. (The
  decomposition would also be correct for the angle: given σ(R), Θ is a Gaussian process with independent increments of variances 2(A_t − A_s).)
- (2.3) is the strong Markov property of the one-dimensional diffusion R, which is the pathwise unique strong solution, for the functional
  G(τ, A_τ, θ_τω) with G(s,α,ω′) = ϑ(α + A_{2−s}(ω′)) h(R_{2−s}(ω′)) 1_{s<2}. Here G is jointly measurable, because A and R are continuous in time.
  The pair (τ, A_τ) is F_τ-measurable and R_τ = a. This is the standard "strong Markov property with an F_τ-measurable parameter". A one-line
  reference would help (F6).
- Ω′ ∈ F_τ for Ω_2 = G ∩ {½ ≤ τ < 2}: F ∩ {τ ≥ ½} ∈ F_τ for F ∈ F_{1/2}. Checked: for t < ½ the set F ∩ {½ ≤ τ ≤ t} is empty; for t ≥ ½ it lies
  in F_t. Correct.
- {h(R_2) ≠ 0} ⊂ {τ_a < 2} for supp h ⊂ (0,a) and r_0 > a, by continuity. The three events Ω_1, Ω_2, Ω_3 cover {τ < 2}. They are not disjoint,
  which is harmless because all terms are nonnegative.

## 3. Lemma E2 (upcrossing)

Re-derived line by line.
- The reduction to r = c uses the strong Markov property at τ_c.
- On [σ, τ′] (σ is the last visit of c before τ′ = τ_{2c}) we have c ≤ R ≤ 2c with c ≥ 1, so 2RH′(R) = −γ/2 and the drift of Z = R² is −β₀.
  Also d⟨N⟩ = 8Z du ≤ 32c² du.
- Dambis–Dubins–Schwarz on an extension: Y(S₂) − Y(S₁) ≥ 3c², because λ(S₂ − S₁) ≤ β₀(τ′ − σ). Also S₂ ≤ 32c²τ′ < u = 32c²V, because
  R ≤ 2c on [0, τ′]. σ is not a stopping time, but the argument is pathwise, so this is fine.
- A's Lemma 4 was re-checked. The scale function of V_s = √2W_s − βs is e^{βv}, the crossing probability is (e^{βδ} − 1)/(e^{βh} − 1), and the
  union bound over K = ⌈m/δ⌉ levels gives βm/(e^{βh} − 1) as δ → 0. The second term follows from −I_u ≤ βu + √2 sup(−W) and reflection. Its
  hypotheses (β, h, u, m > 0 and m ≥ βu) hold.
- Arithmetic: βh = 6λc² = 3β₀/16. With m = βu + 2√(uL): βm = 2λ²u + 2√2λ√(uL) = (β₀/16c²)(β₀V + 8c√(VL)) ≤ (β₀/16)(β₀V + 8√(VL)) for c ≥ 1.
  With L = 3β₀/16 this is the numerator of ε. The second term is e^{−L}.
- ε(100, ½) = 0.0206 (recomputed: 0.02064), ε(100, 3/2) = 0.0507, and β₀ ∈ [γ/2.2, γ/2] for γ ≥ 88.

**VALID.**

## 4. Lemma E3 and the shells

- (C4.2) with z = a and y = ρ ≤ a: e^{2H(ρ)}q² ≤ e^{H(ρ)−H(a)} D(a,a) D(ρ,ρ). This is an exact identity of factors, re-checked.
- (C4.1) holds for all x, u, γ > 0 (verified by both third-pass checks). It applies at a and at ρ.
- 8/ρ² + 4/(ρ√v) ≤ 2.3²(8/a² + 4/(a√v)) because a/ρ ≤ 2.3.
- (S2): for a = a_1, a_1/(r_1/2) = 2 + 2√2γ^{−1/2} ≤ 2.2829 and H(ρ) − H(a_1) ≤ H(0) − H(a_1) ≤ ½. For a > a_1, |H′| ≤ γ/4 on [r_1, ∞),
  because γ(r² − r_1²)/(2r) increases to γ/4 at r = 1. So H(ρ) − H(a) ≤ (γ/4)(2/γ) = ½, and a/ρ ≤ 1 + 2/(γa_1) ≤ 1.0248.
- (S1): every ρ ≥ a_1 has a rational a ∈ (ρ, ρ + 2/γ), and then ρ ∈ [max(a_1, a − 2/γ), a).

E3 is uniform in γ and pointwise in ρ ∈ S_a (continuous version of q). **VALID.**

*What exactly is the shell (task item).* For a > a_1, S_a = [max(a_1, a − 2/γ), a) is a shell of width ≤ 2/γ just inside the circle |z| = a.
For a = a_1 = r_1 + γ^{−1/2} it is the thick shell [r_1/2, a_1), which contains the rim layer and part of the plateau. In both cases the
level lies within H-distance ½ of every target. This is what makes the Cauchy–Schwarz factor e^{(H(ρ)−H(a))/2} ≤ e^{1/4} harmless.

## 5. Lemma E4 (task item: is the diagonal singularity really removed?)

- *(3.1).* The split on {τ_b ≥ v} and {τ_b < v} is correct. On {τ_b ≥ v}, R ≤ b on [0,v], so A_v ≥ v/b² and ϑ(α + A_v) ≤ ϑ(α + v/b²) ≤
  1 + √π(α + v/b²)^{−1/2}. On {τ_b < v}, ϑ(α + A_v) ≤ ϑ(α). The strong Markov property at τ_b and Tonelli complete the argument. b = 2max(a,1) > a
  always.
- *(3.2), first part.* Lemma E3 is a pointwise bound for every ρ ∈ S_a, so it holds for every h supported in S_a, uniformly in γ.
  - ∫_0^V(α + v/b²)^{−1/2} dv ≤ 2b√V.
  - ∫_0^V(α + v/b²)^{−1/2}v^{−1/2} dv = 2b arcsinh √(V/(b²α)). The substitution v = b²α sinh²θ turns the integrand into 2 dθ (re-checked).
  - The resulting coefficients √π·16b√V/a² and √π·(8b/a)·arcsinh are correct.
- *(3.2), second part.* ∫_0^V g_ρ ≤ P_a(τ_b < V) ∫_0^V D_w(b,ρ) dw is correct (Tonelli, w = v − τ_b). Lemma E2 then applies with c = max(a,1)
  and r = a ≤ c, so 2c = b.
  - The step "by (FP), for a.e. ρ ∈ (0,a) **and all w**, D_w(b,ρ) = E_b[D_{w−τ_a}(a,ρ); τ_a < w]" is not what (FP) gives. (FP) gives a.e. ρ for
    each fixed w, with a null set that may depend on w.
  - Two minor repairs work, either one: (a) by joint measurability and Tonelli, the identity holds for a.e. ρ and a.e. w, which is all a dw-integral
    needs; or (b), cleaner, argue at the level of h. Strong Markov at τ_a from b gives ∫_0^V E_b h(R_w) dw ≤ ∫_0^V E_a h(R_u) du, and Lemma E3
    bounds the right-hand side. (F1.)
  - The final inequality (3.2) is unaffected.
- *Is the diagonal singularity removed for every h in the shell?* Yes. The integrand is bounded by const·(α + v/b²)^{−1/2}(a√v)^{−1}, which is
  integrable at v = 0 for α > 0. The bound depends on h only through ∫hρ dρ, and on γ only through ε(γ,V). As α → 0 it grows like
  (8b/a)·2.954√π·½ log(1/α). This is consistent with the (M2D) counterexample: at α = 0 (start at a point of the circle) the time integral
  diverges, and p_v(y,y) ≥ 0.008/v is the 2D diagonal behind it. **The numerics in §7.1 show that the exact quantity on the circle grows
  asymptotically by ½ ln 10 = 1.15 per decade of 1/α, the free-space rate.** So (3.2) has the correct logarithmic form, with a larger constant.
  Inside the shell (ρ < a) the exact quantity saturates as α → 0.
- *Near v = 0 and for α ≍ 1/|x|².* The bound holds for every α > 0 and V > 0, with no restriction near v = 0. In E5, α_0 = 1/(8r_0²) and V = 3/2.
  Then z = √(V/(b²α_0)) = √12·r_0/b ≥ 1 in all cases (a ≥ 1: r_0/b ≥ 1; a < 1: r_0 ≥ 2a_1 > 1.41, b = 2), so arcsinh z ≤ log 3z applies, and
  z² < 24γ.
- *Summary form* "C(1 + log⁺(V/α) + ϑ(α)ε(γ,V))" for V ≤ 2: correct, because J(V) ≤ 8V/r_1² + 8√V/r_1, b/a² ≤ 4 and b/a ≤ 2√2 for a ≥ a_1.

**VALID WITH FIXES (F1).** The explanatory paragraph "Why (3.2) is the right replacement of (M2D)" contains a normalisation slip.
The planar density at (ρ, angle 0) from the initial law "radius a, wrapped-normal angle of variance 2α" equals
(1/2π)E_a[ϑ(α + A_v); R_v ∈ dρ]/(ρ dρ), i.e. Φ_h/(2π∫hρ dρ) for h concentrated at ρ, **not** 2πΦ_h/∫hρ dρ. The derivation: the wrapped normals
convolve, φ_{2α} * φ_{2A_v} = φ_{2(α+A_v)}, and φ(0) = ϑ/2π. This is not used in any proof (F2).

## 6. Proposition E5, the case split and the assembly (task items: case split, Lemma 4.5, coverage, origin of log γ)

- *(i) G^c.* The Markov property at ½ on the F_{1/2}-event G^c, (D1a), and (C5.1) at time 3/2 ≥ 1.
  - Cauchy–Schwarz with ϑ² ≤ 2 + 2π/α and A_{1/2} ≥ ½M_{1/2}^{−2}.
  - E M² ≤ (r_0 + 6.3/√2)² = (r_0 + 4.455)².
  - √(2 + 4π(r_0 + 4.46)²) ≤ 1.415 + 3.545(r_0 + 4.46) ≤ 17.3 + 3.55r_0.
  - G^c ⊂ {τ_{2r_0} < ½} and Lemma E2 with c = r_0 ≥ 2a_1 > 1.
  - The term K_γ(17.3 + 10.1γ^{1/2})ε(γ,½)^{1/2} ≍ γ^{7/4}e^{−3γ/64} is decreasing for γ ≥ 100 (its maximum is near γ ≈ 37), hence bounded.
    Correct.
- *(ii) τ < ½.* Monotonicity in α gives Φ_h(v, A_τ) ≤ Φ_h(v, 0) with v = 2 − τ ∈ (3/2, 2]. Then (D1a) from a at s = v − 1 ∈ (½, 1], (C5.1) at
  time 1, and (L3.1) (valid for every s > 0): E_aϑ(A_s) ≤ 12.2 + 1.78a/√s ≤ 12.2 + 2.52a. This is the term K_γ(12.2 + 2.52a) = O(γ^{1/4}(1 + a)),
  which is O(γ^{1/2}) only because §5(c) removes targets with |y| ≥ γ^{1/4}, so that a < γ^{1/4} + 2/γ in E5. Correct.
- *(iii) the main term.* On Ω_2, A_τ ≥ A_{1/2} ≥ 1/(8r_0²) = α_0. Then (2.3) and monotonicity give the bound E[Φ_h(2 − τ, α_0); ½ ≤ τ < 2].
  After this step only the **marginal** law of τ matters, and (C4.5) bounds its density on [½, 2) by 𝖠(γ). Hence the term is at most
  𝖠(γ)∫_0^{3/2}Φ_h(v, α_0) dv. Every constant was re-derived:
  - J(3/2) ≤ 37.86;
  - 16b√(3/2)/a² ≤ 78.38;
  - (8b/a) arcsinh ≤ 11.31 log(216γ);
  - ϑ(α_0) ≤ 1 + 14.18γ^{1/2}.
- *Case split τ ≥ ½ versus τ < ½.* The split is complete. The only place where τ < ½ needs separate treatment is (C4.5), which gives no density
  bound on [0, ½). The fixed-time split of (ii) covers it, because 2 − τ − 1 > ½. Correct at t = 2. The constructor correctly says that this is
  what breaks for T < 2 (§6.2).
- *(C4.5): which constant, which starts.* The hypotheses are γ ≥ 100, a ≥ a_1 and r_0 > a, with any start beyond the level. They hold, since
  a ∈ 𝓛 ⊂ [a_1, ∞) and r_0 ≥ 2a > a. I re-derived the three-case proof of C's Lemma 4.5:
  - a ≥ 1: Theorem 2.2 and BESQ scaling give density ≤ C_Fγ^{1/2}/s ≤ 2C_Fγ^{1/2} on [½, ∞);
  - a < 1, r_0 ≤ 1: Prop. 3.1;
  - a < 1 < r_0: τ_a = τ_1 + σ with independent parts, and the split according to which part exceeds ¼.
  With the blind-third-pass constant 570 for Prop. 3.1, 𝖠(γ) ≤ 4C_Fγ^{1/2} + 570 ≤ 60γ^{1/2}, so "some absolute C_A" holds.
  *Dependency note (F4).* The paper (v4, verification paragraph) marks this lemma (lem:densitya) as one-pass: hostile C audited it, but blind C did
  not reproduce it. Both fourth-pass checks used it with an absolute constant. Its proof is the short three-case argument above, whose
  ingredients (Theorem 2.2; Prop. 3.1 with an absolute constant) were reproduced by blind C. E should say this in §1, because **the factor γ^{1/2}
  in Theorem E comes entirely from (C4.5)**.
- *Where log γ arises.* The logarithm is ∫_{b²α_0}^{3/2} dv/v from the product of the angular factor (α_0 + v/b²)^{−1/2} and the radial factor
  4/(a√v). The cutoff b²α_0 = b²/(8r_0²) ≳ 1/γ comes from the pre-hit clock. log(V/(b²α_0)) = log(12r_0²/b²) < log(24γ). No other logarithm
  enters.
- *Coverage of starts and targets.* Fix x with r_0 = |x|.
  - r_0 ≥ 2√(2γ): (P4.3) at t = 2, whose hypothesis is exactly |x| ≥ 2(γt)^{1/2}, gives O(γ^{1/4}).
  - r_0 < 2√(2γ) and |y| ≤ r_1/2: (PC), with fix F3 of D, gives 320.
  - |y| ≥ γ^{1/4} ≥ √10: D1's first inequality with s = 1. E ϑ(A_1) ≤ 12.2 + 5.04γ^{1/2}, and sup_ρ D_1(ρ,|y|) = O(1) from four sub-cases:
    - ρ > r: (Cδ) at t = 1, which uses Lemma 4.4 on [½, 1) ⊂ [½, ∞);
    - ρ = r: (C4.1);
    - r/2 ≤ ρ < r: eq:inward and (Cδ) with target ρ ≥ r/2 > a_1;
    - ρ < r/2: eq:inward, H(r) − H(r/2) = −(γ/4) log 2 because r/2 ≥ 1.58 ≥ 1, and (C5.1).
    These four sub-cases cover all ρ > 0, and (4/r)·2√𝖠 ≤ 8√C_A for r ≥ γ^{1/4}.
  - r_1/2 < |y| < γ^{1/4}: disjointify the cover (S1). On a piece |y| ∈ S′_a we have a < γ^{1/4} + 2/γ, because |y| ≥ a − 2/γ for a > a_1.
    - If r_0 < 2a, (D1′) gives κ_γ(12.2 + 1.78r_0) = O(γ^{1/4}·γ^{1/4}). This includes every target with |y| > r_0.
    - If 2a ≤ r_0 < 2√(2γ), E5 applies.
  - Countable additivity over the pieces, Step 0 (D's duality fix F2) and the null set {x = 0}.

  **No start region and no target region is left uncovered, and none is covered only by a weaker bound.** The worst bound outside E5 is
  O(γ^{1/2}).
- *Corollary E1.* Theorem A at T = 2 needs γ ≥ 4·10⁸ (hostile D, F1), which E states. Then N(γ,2) ≥ 1.2·10⁻⁴γ^{1/2} (the paper even has
  2.25·10⁻⁴ at t = 2 exactly) and N(γ,2) ≤ Cγ^{1/2} log γ. So log N/log γ → ½: the limit exists. **VALID.**
- *Q2(b) remark.* log(K_*²) = log γ + 2 log log γ + O(1), so the coefficient is 1/c, and Theorem A1 forbids any global constant below cγ^{1/2}.
  This is correct as a statement conditional on rem:route (start time 2), for the route with a global L^∞ constant (F7).

## 7. Numerics (evidence only; `code_hostile_E/`)

### 7.1 Lemma E4 against exact mode Green's functions (`e4_green.py`, output `e4_green_out.txt`, 4 s)

Method:
- I computed the resolvent proxy 𝓡(α,ρ) = Σ_l e^{−l²α} e^{H(ρ)} g^{(l)}_{1/V}(a,ρ), where g^{(l)} is the Green's function of the radial
  diffusion killed at rate l²/r². This satisfies ∫_0^V Φ ≤ e𝓡.
- Discretisation: vertex-centred finite volumes with Scharfetter–Gummel conductances, grid step 2·10⁻⁵ around a, up to 6325 modes, V = 3/2.
- Grid: γ ∈ {100, 1600}; a ∈ {a_1, 1.5, 3}; ρ ∈ {a, a − 10⁻⁴ or a − 1/γ, a − 2/γ} and, for a_1, ρ ∈ {r_1, 0.5, r_1/2}; α = 10⁻¹, …, 10⁻⁶.

Findings:
- **e𝓡 ≤ 0.04 × bound (3.2) in every case.** The worst ratio is 0.035, at γ = 1600, ρ = r_1, α = 10⁻².
- **On the circle (ρ = a) the exact quantity grows by ½ ln 10 = 1.151 per decade of 1/α as α → 0.** At α = 10⁻⁶ the per-decade increment is
  1.148–1.154 for γ = 100 (a = a_1, 1.5, 3) and for γ = 1600, a = a_1. For γ = 1600, a ∈ {1.5, 3} it is still rising (0.98 at α = 10⁻⁶). There
  the inward drift γ/(4a) ≥ 133 removes the particle from the circle before the small angular scale a²α is reached. This is the
  logarithmic divergence that kills (M2D), now finite for α > 0, as Lemma E4 asserts. The bound's slope is 131.7 per decade at γ = 1600,
  a = a_1, which matches 2.954√π(8b/a)·½ ln 10 = 131.7.
- For targets strictly inside the shell the growth saturates, e.g. ρ = r_1: 21.38 → 21.41 for α = 10⁻⁴ → 10⁻⁶.
- At γ = 100 the bound itself grows like α^{−1/2} for small α through ϑ(α)ε(γ,V) (ε(100, 3/2) = 0.05). It remains valid there, and this term is
  exponentially small for large γ.

### 7.2 Independent peaks of p_2 (`peaks_bdf2.py`, outputs `peaks_*_out.txt`)

The scheme differs from blind D's code (which constructor E imported) in three ways: vertex-centred volumes, Scharfetter–Gummel
conductances instead of Gauss–Legendre integrals, and BDF2 instead of backward Euler. The output is the exact mode sum for sup_y p_2(x,y),
with modes added until the relative contribution falls below 10⁻⁷.

| γ | dt | max over the start grid of sup_y p_2 | / γ^{1/2} | maximizing \|x\| | blind D / constructor E |
|---|---|---|---|---|---|
| 100 | 5·10⁻⁴ | 0.5743 | 0.0574 | 8.5–9.0 | 0.573 (0.057) |
| 400 | 2.5·10⁻⁴ | 1.0833 | 0.0542 | 19.0 | 1.079 (0.054) |
| 1600 | 2.5·10⁻⁴ | 2.1984 | 0.0550 | 39.25–39.5 | 2.084 (0.052) at \|x\| = 38 |
| 1600 | 1.25·10⁻⁴ | 2.1977 (\|x\| = 39.5), 2.1562 (\|x\| = 39) | 0.0549 | — | — |

- At γ = 100 and 400 the agreement with blind D is within 0.4%.
- At γ = 1600, halving dt changes the values by less than 10⁻⁴ relative.
- Constructor E's γ = 1600 row (2.084 at |x| = 38) comes from the coarse start grid {34, 36, 38, 40}. The maximum lies near |x| ≈ 39.3 and is
  ≥ 2.198 = 0.055γ^{1/2}.
- So the ratio is flat (0.057, 0.054, 0.055) rather than decreasing. This is consistent with Theorem E (C ≈ 10³ is far above the truth), and it
  says nothing about whether log γ is needed, as E correctly states.

## 8. Novelty

- OpenAlex `filter=cites:W4302571180` (KNRY, the journal record), re-run 2026-12-10: still **17** citing works.
- I read all titles and the abstracts of the closest ones: anomalous-diffusion chemotaxis (2026), 1D chemotactic reaction enhancement (2024),
  Keller–Segel–Navier–Stokes mass threshold (2026). The flux-limited chemotaxis record (2026) has no abstract. None treats the L¹→L^∞ constant
  of this Fokker–Planck flow.
- A web search for the source's Remark 6.3 together with L^∞, γ^{1/2} and the flat-top potential finds only the source. The source has only the
  Carlen–Loss bound Cγ (Theorem 3.1).
- **Theorem E (γ^{1/2} log γ for all data, t ≥ 2) and Corollary E1 (β₂ = ½): NEW AS FAR AS WE CAN TELL.**
- The ingredients are KNOWN or standard: the skew product (Galmarino; Itô–McKean; Pauwels–Rogers); the first-passage and strong Markov
  decompositions; Dambis–Dubins–Schwarz; the drawup bound. Their combination, the "two-clock" decomposition at a level chosen within
  H-distance ½ of the target, is new for this problem as far as we can tell.

## 9. Required fixes (all minor and fully specified)

- **F1** (proof of Lemma E4, second part, l. 160–161). Replace "for a.e. ρ ∈ (0,a) and all w, D_w(b,ρ) = E_b[D_{w−τ_a}(a,ρ); τ_a < w], so
  ∫_0^V D_w(b,ρ)dw ≤ ∫_0^V D_u(a,ρ)du" by:
  "for h ≥ 0 supported in (0,a), the strong Markov property at τ_a from b and Tonelli give
  ∫_0^V E_b h(R_w) dw = E_b[∫_{τ_a}^V E_a h(R_{w−τ_a}) dw; τ_a < V] ≤ ∫_0^V E_a h(R_u) du ≤ 2.954 J(V)∫hρ dρ (Lemma E3)."
  Alternatively, say "for a.e. ρ and a.e. w" (Tonelli). The inequality (3.2) is unchanged.
- **F2** (paragraph after Lemma E4, l. 164). Replace "2πΦ_h(v,α)/∫hρ dρ is the planar density at radius ρ" by "Φ_h(v,α)/(2π∫hρ dρ), for h
  concentrated at ρ, is the planar density at the point of radius ρ and angle 0 (convolution of wrapped normals)".
- **F3** (§8, l. 309). "for a level at bounded H-distance" should read "for a level at distance of order 1 from the target (H-distance of
  order γ)".
- **F4** (§1, item (C4.5)). Add that C's Lemma 4.5 is one-pass in the paper's ledger (lem:densitya): hostile C audited it, and both fourth-pass
  checks used it. Its three-case proof uses only Theorem 2.2 and Prop. 3.1 with an absolute constant, both reproduced by blind C. Also state
  that the factor γ^{1/2} of Theorem E comes entirely from it.
- **F5** (§0 numerical bullet, §6.1 "evidence against", §7 table). The γ = 1600 maximum is ≥ 2.198 = 0.055γ^{1/2} at |x| ≈ 39.3 (not 2.084 = 0.052γ^{1/2},
  which is a start-grid artifact). The sequence is flat, 0.057, 0.054, 0.055, not decreasing. Rephrase "(0.057, 0.054, 0.052) … do not grow"
  accordingly.
- **F6** (optional, §2 Step 2). Cite the strong Markov property with an F_τ-measurable parameter (for example Revuz–Yor, Ch. III, §3, or
  Kallenberg's form E[F(Z, θ_τω) | F_τ] = E_{R_τ}F(z,·)|_{z=Z}), and the joint measurability of Φ_h.
- **F7** (optional, Q2(b) bullet). "on this route the coefficient is exactly 1/c" should say "on the route with a global L^∞ constant K_*". The
  paper's rem:route notes that the argument uses K_* only on B̄_{r_1}, while Theorem A1's lower bound concerns a rim region that extends
  slightly outside B̄_{r_1}.

With F1–F5 (F6 and F7 optional), Lemma E4 and Theorem E are VALID. E0, E-S, E2, E3, E5 and Corollary E1 need no fix.

## 10. The most dangerous step

The load-bearing input is not new. It is (C4.5): a density O(γ^{1/2}) for the hitting time τ_a on [½, ∞), uniformly over every level
a ≥ a_1 and every start r_0 > a. It is the only source of the factor γ^{1/2}, and in the paper's ledger it is a one-pass item (re-derived here;
F4). Among the new steps, the most delicate is (2.3) followed by (iii). The pre-hit clock is bounded below deterministically (A_τ ≥ α_0 on G),
which is legitimate because ϑ is decreasing and G ∩ {τ ≥ ½} ∈ F_τ. That reduces the joint law of (τ, A_τ) to the marginal law of τ. Both steps
check out.
