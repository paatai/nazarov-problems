# Hostile audit B — poincare-cube-lp (N205), second pass: Problem prob:gauss

Auditor: hostile auditor B (second pass), 2026-12-10. Audited file: `constructor_B.md`, Version 2 (519 lines, md5
2a056e745747573464a6a81fccc58e66), code `code_B/`. Auditor's code and outputs: `code_hostile_B/`. Not read:
`blind_reconstruction_B.md`, `code_blind_B/`. Numerics are evidence only; the verdicts below rest on the line-by-line check.

STATUS: FINAL (2026-12-10).

## 0. Overall verdict

**VALID WITH FIXES.** No fatal and no serious error found. Every step of Theorem 1, Lemma 4.1, Theorem 2E and Corollary 3E
was checked line by line, together with the exact hypotheses of every cited tool. All explicit constants of §2–§4 were
recomputed in interval arithmetic. Only one stated constant is wrong: Lemma 2.6 claims c_A = 0.0228 for p ∈ [1.9, 2), but its
proof gives only 0.022797 at p = 1.9. This is not used where it fails: Theorem 2E needs δ ≤ 10⁻⁶, where the same proof gives
0.02484, and Theorem 2 needs only δ → 0. A one-line fix also restores the statement. The remaining fixes are rounding, credit
and wording (all minor; §3). Theorem 1 is classical (Ehrhard's principle) and must be credited. Theorem 2E and Corollary 3E,
that is (G) for all n and all p ∈ [2 − 10⁻⁶, 2), are NEW AS FAR AS WE CAN TELL. They answer Problem prob:gauss positively.
Nothing about prob:main (the cube) is claimed as proved, correctly.

## 1. Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Lemma 1.1 (equimeasurability, signed u) | VALID | (1.1) checked, including μ(t) ∈ {0, 1}. u^♯ = F_u^{-1}∘Φ checked. |
| Lemma 1.2 (Lipschitz preserved) | VALID | (GI) is applied to the open set {u > t}, γ_n > 0. The case μ(t) = 1 is trivial. Closed and open enlargements agree for the inequality. |
| Lemma 1.3 (Gaussian Pólya–Szegő for C_c^∞, 1 ≤ p < ∞) | VALID | All five sub-steps checked (§2.1 below). |
| Lemma 1.4 (L^p nonexpansivity) | VALID | Quantile coupling is optimal for convex costs on ℝ (Villani 2003, Thm 2.18). |
| Lemma 1.5 (density of C_c^∞) | VALID | Standard. |
| Theorem 1 (reduction to n = 1, nondecreasing) | VALID; **KNOWN** | Weak-limit argument checked. This is Ehrhard's principle; credit needed (fix F3). |
| (E1), (E2), (E3) | VALID | Every case of each proof re-derived. 150-digit spot checks at t near −1, −2/3, −2, −4.85 and \|t\| down to 10⁻³⁰ show no violation. |
| Lemma T (Gaussian Hardy), (2.1), Mills ratio | VALID | Constants (q/R)^q and (2(q−1))^{q−1} ≤ 2 checked. |
| Lemma P, C^⊥_q = ½(8√(π/2))^{2−q} | VALID | Riesz–Thorin exponents checked. The L² gap ½ requires E[ZG] = EG′ = 0, which holds. |
| Lemma 2.4 (Eψ′ = 0, p ≥ 1.769) | VALID | Threshold δ ≤ 0.231174. |
| Lemma 2.5 (large perturbations) | VALID WITH FIXES | Rounded numbers give 0.916029 > 0.916; the exact factor is 0.915981 (fix F2, cosmetic). |
| (2.3) | VALID | c_p ≥ 0.797743 for p ≥ 1.9. |
| Lemma 2.6 (A_p(a) ≥ 0.0228δ, p ∈ [1.9, 2)) | VALID WITH FIXES | The proof gives 0.0227974 at p = 1.9; the claim holds only for p ≥ 1.900132 (fix F1). |
| Lemma 2.7 (linear term ≤ 45.1 δ‖g‖_p) | VALID | \|θ\| ≤ 13δ(1+z²) re-derived in all cases. Observed maximum ratio 1.80. |
| Identity (2.4) | VALID | Exact. All terms finite. |
| Lemma 3.1 (blow-up, limsup ≤ ½) | VALID | Two harmless slips in the tail constants (F6). |
| Theorem 2 (gain 1 − 0.00285δ, δ₀ non-explicit) | VALID | Only δ_k → 0 is used, where c_A ≥ 0.0248 − o(1). |
| Lemma 4.1 (E D_w(w+g) ≤ 0.79ε, δ ≤ 10⁻⁶, ε ≤ 399) | VALID | Every inequality and constant checked (§2.3, table A). |
| Theorem 2E (Φ_p ≥ 0 for p ∈ [2 − 10⁻⁶, 2)) | VALID | C₂ ≤ 127.5624, C₂²/0.84 ≤ 19383.05, margin ≥ 0.0034δ. The admissible δ goes up to 1.177·10⁻⁶. |
| Corollaries 3, 3E (all n, φ ∈ W^{1,p}(γ_n)) | VALID | Theorem 1 and Theorem 2/2E; equimeasurability gives Ent_p(φ) = Ent_p(φ^♯). |
| §5 failed routes | VALID as [failed]/[numerical] | (HL) ratios reproduced at 40 digits: 1.000855399, 1.00995798, 1.04243054, 1.097414544. |
| §8 (cube) | VALID WITH FIXES | Nothing on prob:main is claimed as proved. The [proved] tag on the CLT paragraph should be a remark (F4). |
| §4 Remark (1) ("δ ≈ 10⁻³–10⁻⁴ with observed constants") | unsupported | Lemma 4.1's own structure limits δ (F5). Labelled "not checked", so minor. |

## 2. Line-by-line notes (what was checked)

### 2.1 Theorem 1
- **(1.1).** For c ∈ (0, 1), {t : μ(t) ≤ c} is a closed half-line [t_c, ∞): it is an up-set because μ is nonincreasing, closed
  by right-continuity, nonempty because μ(+∞) = 0 < c, and bounded below because μ(−∞) = 1 > c. Hence u^♯(s) > t iff
  μ(t) > 1 − Φ(s), and γ₁(u^♯ > t) = μ(t) for all t, including μ(t) ∈ {0, 1}. Lemma 1.1 follows.
- **Lemma 1.2.** {u > t}_r ⊆ {u ≥ t − Lr} for L-Lipschitz u. (GI) is applied to the open set {u > t} with γ_n > 0. The
  passage γ_n(u ≥ τ) = lim_η μ(τ − η) and the strict inequality are fine.
- **Lemma 1.3.**
  - (a) Sard (C^∞) and Lebesgue differentiability give a null exceptional set. For t ≠ 0 regular, u^{-1}(t) is a compact
    smooth hypersurface inside supp u. ∂E_t = Σ_t, because ∇u ≠ 0 there. Σ_t ≠ ∅ by connectedness.
  - (b) Coarea (Evans–Gariepy 3.11) is used for a nonnegative Borel integrand on U = {∇u ≠ 0}, extended by monotone
    convergence. Then ∫_a^b m̃ ≤ μ(a) − μ(b) makes m̃ ∈ L¹, and −μ′ ≥ m holds a.e. on 𝒯 (Lebesgue points).
  - (c) dist(x, E_t) = dist(x, Σ_t) for x ∉ Ē_t, and γ_n(Σ_t) = 0. For r below the reach, the tubular map onto the exterior
    shell is a bijection: each normal segment stays in one component of ℝⁿ∖Σ_t. Its Jacobian is 1 + O(τ) uniformly, so the
    shell measure is rP(t) + o(r). (GI) gives the expansion μ + rI(μ) + o(r).
  - (d) Hölder with exponents (p′, p); m(t) > 0, so −μ′(t) > 0.
  - (e) Area formula for a Lipschitz map on ℝ. The discarded sets are null: plateau values (countable), v(ℝ∖D) (Lipschitz
    image of a null set), v({v′ = 0}) (by |v(N)| ≤ ∫_N |v′|). μ′(t) = −φ(s_t)/v′(s_t) was checked via σ(τ). The range of v
    is J up to endpoints (u continuous, φ_n > 0).
  - The two integrals have the same integrand on a common full-measure subset of J. For p = 1 the argument also works.
- **Lemma 1.4.** u^♯ = F_u^{-1}∘Φ. Optimality of the monotone coupling for the convex cost |x − y|^p on ℝ.
- **Lemma 1.5, Theorem 1.** ‖u∇χ_R‖_p ≤ (2/R)‖u‖_p. Mollification works on a bounded set, where φ_n is bounded above and
  below. Weak-limit argument: η/φ, η′/φ ∈ L^{p′}(γ₁), reflexivity for 1 < p < ∞, and lower semicontinuity of the norm. It is
  correct.
- **Theorem 1 is known:** it is the Gaussian Pólya–Szegő inequality, or "Ehrhard's principle". See Ehrhard, Ann. Sci. ÉNS
  17 (1984) 317–332, and Math. Scand. 53 (1983) 281–301; Carlen–Kerce, Calc. Var. PDE 13 (2001) 1–18. A 2024 Trans. AMS paper
  on a conjectural symmetric Ehrhard inequality restates it as its Lemma 2.1: ∫ϕ(|∇u|)dγ ≥ ∫ϕ(|∇u*|)dγ for locally Lipschitz u
  and convex increasing ϕ, citing Carlen–Kerce and Ehrhard. Ehrhard's rearrangement acts on arbitrary measurable (signed) u,
  as in §1.1. The constructor's Remark (2) mentions Ehrhard but the result is not labelled as known (fix F3). Numerical
  evidence (`check_rearrangement.py`) on u = |x|², x + 2 sin y and xy in ℝ², for p ∈ {1.2, 1.5, 1.9, 1.999999, 2, 3}: strict
  inequality in all cases, with gaps 0.16–14.4. A monotone 1D control reproduces equality to 10⁻¹⁵.

### 2.2 Step 2, explicit lemmas
- **(E1).** The case analysis was re-derived. k″ changes sign at 2/3 on (0, 1) and at 2 on [1, ∞). k′(0⁺) = 0, k′(2) = 0,
  k(2) = 4 − 2q, k(1) = 1 − q + 2^{2−q} ≥ 2 − q.
- **(E2).** The substitution s = 1 + t gives s² − |s|^q + (2 − q)(1 − s) ≥ 0. All four ranges were checked, including
  r_* = (q/2)^{1/(2−q)} ≤ e^{−1/2} and the mean value step on (½, 1).
- **(E3).** Taylor with integral remainder is valid because |x|^q is C¹ with locally integrable second derivative (q > 1).
- **Lemma T.** Integration by parts with φ′ = −xφ, then Hölder. The bound ∫₀^R φ^{−r} ≤ (2π)^{r/2}(2/(rR))e^{rR²/2} for
  rR² ≥ 2 was checked, including the piece x ≤ √(2/r).
- **Lemma P.** (i) ‖Sv‖₁ ≤ 4√(π/2)‖v‖₁ by (2.1). (ii) G ∈ W^{1,2}(γ), c₀ = c₁ = 0, so ‖G‖₂² ≤ ½‖G′‖₂²; complex v is handled
  by splitting into real and imaginary parts. (iii) Riesz–Thorin with θ = 2(q − 1)/q gives C^⊥_q = (4√(π/2))^{2−q}2^{1−q}
  = ½(10.0265)^{2−q}. (iv) g = Sg′.
- **Lemma 2.5.** Re-verified on 200 δ-subintervals of [0, 0.1] (interval arithmetic) with exact constants. The only issue is
  the rounding noted in F2.
- **Lemma 2.6.** B₂ ≥ (pδκ₀/2^{4+δ/2})(1 + a²)^{−δ/2}, with κ₀ = 2κ₂ = 0.3974960862 (also checked by quadrature). B₁ ≥ 0, and
  B₁ ≥ 1 − (p/2)|a|^{−δ} for a ≠ 0. Case 1 gives pκ₀/2^{5+δ/2}, which is **0.0227974 < 0.0228** at p = 1.9 (F1). Case 2 is
  fine (0.517632 < 0.518).
- **Lemma 2.7.** Case |a| ≤ 2: 9δ(1 + z²). Case |a| > 2, |z| ≤ |a|/2: δz²/2. Case |z| > |a|/2: the log bounds and the
  integral 2δ[1/(1−δ)² + log|a|/(1−δ)] over (−1, 1) were checked. Also |z|log(3|z|) + 4log(2|z|) ≤ z² + 4.0986|z| for |z| > 1,
  and the discriminant −0.03 < 0 gives 4.1|z| + 8 ≤ z² + 12.21. ‖1 + Z²‖₃ ≤ 1 + 15^{1/3} = 3.4662, and 13·3.4662 = 45.061.
  40-digit spot checks near a + z = 0, |a| = 2 ± 0.001 and large z give a maximum ratio of 1.79985.

### 2.3 Lemma 3.1, Theorem 2, Lemma 4.1, Theorem 2E
- **Lemma 3.1.**
  - (3.1) follows from (E3) after rescaling.
  - Compactness: uniform L^{3/2} bound, Hölder-1/3 equicontinuity on [−R, R], weak L^{3/2} limit.
  - Step 3(c): the convex truncation Ψ_M, the two regimes, and weak lower semicontinuity.
  - Step 4: the bound min(W(A+B)², K|A+B|^p) ≤ 4WA² + 2^pK|B|^p, and 2^{p+δ} = 4.
  - Slips: in tail (i) the factor 4 of d_k is not carried, and in (ii) the factor "3" stands where 2δ/(1−δ) ≤ 0.23. Both only
    enlarge or shrink constants that tend to 0 as R → ∞; harmless (F6).
- **Theorem 2.**
  - The negation is formulated correctly. Lemma 2.4 excludes Eψ′ = 0 for small δ, and Lemma 2.5 gives ε < 399. The case
    ε = 0 is handled.
  - The final inequality 0 > (7/8)c_Aδ_k − 2C₂²δ_k² is correct.
  - c_A enters only as δ_k → 0, where Lemma 2.6's own case 1 gives ≥ 0.0248 − o(1). So the stated gain 1 − 0.00285δ stands.
- **Lemma 4.1.** Every line was checked:
  - Splitting g = Sv₁ + Sv₂ (S is linear on L¹).
  - (E3) gives E v₁² ≤ (2/(p(p−1)))(1+Λ)^δ ε₁ and E|v₂|^p ≤ c_p^{−1}ε₂; also E|v₂| ≤ Λ^{1−p}E|v₂|^p.
  - E A² ≤ ½E v₁²: Lemma P(ii) applies since v₁ is bounded.
  - sup_x A²φ ≤ (πφ(0) + 2√2)E v₁²: (2.1) at 0, and Cauchy–Schwarz with φ(x)∫₀^{|x|}φ^{−1} ≤ √2.
  - E[WA²] ≤ EA² + sup(A²φ)·2δ/(1−δ), by (3.3).
  - sup_{[−R,R]}|B| ≤ (φ(R)^{−1} + R + 2√(π/2))E|v₂|.
  - Tail Hardy bound with ‖v₂ − Ev₂‖_p ≤ 2‖v₂‖_p.
  - The two assembly inequalities with η = ¼.
  - The final step needs only max(0.787, 0.0801 + 10^{−800}) ≤ 0.79.

  Table A gives the interval enclosures; all pass. Numerical evidence (`check_remainder.py`): an adversarial L-BFGS search over
  piecewise-linear g (360 cells on [−7, 7], E g = E g′ = 0, four values of a, 9 starts each) gave a maximum of
  E D_w(w+g)/E Q_p(g′) of 0.5259 (δ = 0.3), 0.4982 (0.1), 0.4994 (0.01), 0.4999 (10⁻³) and 0.4999 (10⁻⁶). This is consistent
  with ½ in Lemma 3.1 and well below 0.79 in Lemma 4.1. Spike families g′ = λ(1_{[x₀, x₀+J/λ]} − mean), with λ up to 10⁸,
  give ratios ≤ 0.10.
- **Theorem 2E.** The case split is complete:
  - Eψ′ = 0: Lemma 2.4.
  - ε ≥ 110: Lemma 2.5, which needs δ ≤ 0.1.
  - ε < 110: (2.4), Lemma 2.6, Lemma 2.7 (which needs E[Zg] = 0, true by integration by parts), Lemma P, (2.3) with E = 399,
    and Lemma 4.1.
  - The quadratic minimization gives c_Aδ − C₂²δ²/0.84. The arithmetic is confirmed (table A).
  - Density of C_c^∞ and continuity of Φ_p on W^{1,p}(γ₁) give the general case.

## 3. Findings and required fixes

No **fatal** or **serious** findings.

**Moderate**
- **F3 (credit for Theorem 1).**
  - Problem: Theorem 1 is Ehrhard's principle (Gaussian Pólya–Szegő inequality), stated with ϕ(s) = s^p.
  - Fix: label it "[proved; KNOWN]" in the summary, §1 and the ledger. Cite Ehrhard (Ann. Sci. ÉNS 17 (1984) 317–332; Math.
    Scand. 53 (1983) 281–301) and Carlen–Kerce (Calc. Var. PDE 13 (2001) 1–18). The self-contained proof is correct and may
    be kept as a convenience for the reader. The independence of κ^G_p from n is a corollary of it.

**Minor**
- **F1 (Lemma 2.6 constant).**
  - Problem: for p ∈ [1.9, 1.900132) the proof does not give 0.0228.
  - Fix: split at |a| = 1 instead of at (1 + a²)^{δ/2} = 2.
    - If |a| ≥ 1, then A_p ≥ B₁ ≥ 1 − (p/2)|a|^{−δ} ≥ 1 − p/2 = δ/2.
    - If |a| < 1, then (1 + a²)^{−δ/2} ≥ 2^{−δ/2}, so A_p ≥ B₂ ≥ (pκ₀/2^{4+δ})δ ≥ (1.9·0.397496/2^{4.1})δ ≥ 0.0440δ
      (interval value 0.0440416 at δ = 0.1).
  - Result: Lemma 2.6 holds with c_A = 0.044, hence with c_A = 0.0228, on all of [1.9, 2). No downstream change.
- **F2 (Lemma 2.5 rounding).**
  - Problem: "1.0372(1.7935 + 0.7935x) ≤ 0.916x for x ≥ 20" is false with the rounded numbers (0.916029x).
  - Fix: replace 0.916 by 0.9161 (then 0.9161^{1.9} ≤ 0.8467 ≤ 0.85), or keep unrounded constants (exact factor 0.915981).
- **F4 (§8 tag and wording).**
  - Problem: the CLT paragraph is a remark, not a proved statement.
  - Fix: retag it [remark], and add: "for each fixed non-constant φ ∈ C² with bounded second derivatives, R_p(f_n) → (Gaussian
    ratio of φ) ≥ (1 − 0.00285δ)^{−1}, so R_p(f_n) > 1 for n ≥ n₀(φ, p). This is not uniform in φ and gives nothing on
    prob:main."
  - Note: the statement that nothing about prob:main is proved, and that a mixed cube–Gaussian Pólya–Szegő inequality is
    missing, is correct.
- **F5 (§4 Remark (1)).**
  - Problem: "With the observed constants the same argument would give δ ≈ 10⁻³–10⁻⁴" is not supported. In Lemma 4.1 the
    Hardy term costs about 2^δ(1 + η^{−1})^p 2^{p−1}(2p/R)^p ≈ 800/R² at η = ¼. Keeping it ≤ 0.2 needs R ≳ 63, hence
    log Λ ≳ R²/2 ≈ 2000. Then the A-part factor (1+η)²·½·(1+Λ)^δ ≈ 0.78e^{2000δ} forces δ ≲ 10⁻⁵, whatever the constants of
    Lemmas 2.6 and 2.7.
  - Fix: delete the estimate, or state that Lemma 4.1 itself must be restructured to go beyond δ ≈ 10⁻⁵.
- **F6 (cosmetic).**
  - (2.2): add "E[Zg] = Eg′ = 0 (Gaussian integration by parts)", which is used in Lemma 2.7.
  - Lemma 3.1, Step 4: carry the factor 4 in tail (i), and replace "3(…)" by "0.23(…)" in (ii).
  - Lemma 2.6: κ₀ = 0.3974961 (the code uses 0.3974965; immaterial).

## 4. Literature and novelty

| Claim | Label | Basis |
|---|---|---|
| Theorem 1 (Ehrhard rearrangement, Pólya–Szegő, dimension reduction) | **KNOWN** | Ehrhard 1983/1984; Carlen–Kerce 2001; restated as Lemma 2.1 in the 2024 Trans. AMS paper above |
| (E1)–(E3), Lemma T, (2.1), Lemma P, Lemma 2.4 | elementary/standard | Elementary inequalities, a Gaussian Hardy inequality, Riesz–Thorin; Lemma 2.4 is a direct corollary |
| Theorem 2, Theorem 2E, Corollaries 3, 3E: (G) with constant 1 for p ∈ [2 − 10⁻⁶, 2), all n (and with gain 1 − 0.00285δ near 2) | **NEW AS FAR AS WE CAN TELL** | searches below |

Searches done:
- INV18 §3.5.2. Its Corollary 3.5 gives (G) only with s_{p′}^p < 1. The sharp Gaussian constant is discussed only at p = 1,
  where it is √(2/π) (Ledoux).
- OpenAlex citing works of INV17 (9 works) and INV18 (7 works). None treats κ^G_p for 1 < p < 2.
- Beckner-type inequalities ∫f² − (∫|f|^p)^{2/p} ≤ (2−p)∫|∇f|²: Beckner 1989, Latała–Oleszkiewicz 2000,
  Arnold–Bartier–Dolbeault 2007. Different functional, L² gradient.
- Φ-entropy inequalities (Chafaï 2004, Bolley–Gentil). Weighted L² gradient Φ″(f)|∇f|², not E|∇f|^p.
- Pisier/Maurey–Pisier type E|f − Ef|^p ≤ (π/2)^p E|Z|^p E|∇f|^p. Constant about 2.47 at p = 2, not sharp.
- E. Milman 2009 (equivalence of Poincaré-type inequalities for log-concave measures, constants not sharp).
- Ivanisvili–Volberg, "Poincaré inequality 3/2 on the Hamming cube", with its Gaussian analogue: the functional
  Re E(f + i|∇f|)^{3/2} is different.
- Web and arXiv searches for sharp Gaussian L^p-Poincaré or p-Laplacian constants near p = 2. Nothing found.

The result is not a trivial corollary of known sharp L^p-Poincaré bounds. The pointwise route Ent_p ≤ K_p E|f − c|^p loses
at first order: K_p ≈ 1 + 0.53δ against λ_p ≈ 1 + 0.36δ (constructor §5.2). The auditor's own computation
(`check_spot.py`, part 4) gives K_q = sup_t (|1+t|^q − 1 − qt)/|t|^q = 1.053837 at q = 1.9, with (K_q − 1)/δ → 0.524 as
q → 2.

## 5. Explicit constants: interval-arithmetic recomputation (table A)

`code_hostile_B/check_constants.py` (mpmath `iv`, 40 digits, outward rounding; δ-ranges as subdivided intervals), output
`check_constants_output.txt`. All PASS except the two items marked.

| Claim (constructor_B) | Recomputed enclosure | Verdict |
|---|---|---|
| κ₂ = 2Φ(1)−1−2φ(1) = 0.198748, κ₀ = 2κ₂ = 0.397496 | κ₀ = 0.3974960862 (also by quadrature) | OK |
| Lemma 2.6, case 1: p κ₀ / 2^{5+δ/2} ≥ 0.0228 for p ∈ [1.9, 2) | **0.0227974 at p = 1.9**; equals 0.0228 at p = 1.900132 | **FAILS on [1.9, 1.90013)** (F1) |
| Lemma 2.6, case 1, δ ≤ 10⁻⁶ | ≥ 0.024843 | OK (so c_A = 0.0228 is valid in Theorem 2E) |
| F1 repair: p κ₀ / 2^{4+δ}, δ ≤ 0.1 | ≥ 0.0440416 | OK |
| Lemma 2.6, case 2: (p/4)2^{δ/2} ≤ ½·2^{0.05} < 0.518 | 0.517632 | OK |
| Lemma 2.4: log 2 / log(16√(π/2)) = 0.2312 | 0.2311739 | OK (p ≥ 1.7689) |
| Lemma P: 8√(π/2) ≤ 10.027 | 10.026513 | OK |
| Lemma 2.5: Ent^{1/p} < x at 1+ε = 111; (·)^p ≤ 0.85 at 1+ε = 400, all δ ∈ [0, 0.1] | checked on 200 δ-subintervals | OK |
| Lemma 2.5: "1.0372(1.7935/20 + 0.7935) ≤ 0.916" as written | **0.916029** (exact unrounded factor 0.915981) | cosmetic (F2) |
| (2.3): c_p ≥ 0.797 for p ≥ 1.9 | 0.797743 | OK |
| Lemma 2.7: 1 + 15^{1/3} ≤ 3.467, 13·3.467 ≤ 45.1; δ/(e(1−δ)) < δ; 4.1²−4·4.21 < 0 | 3.466212; 45.0608; 0.7358; −0.03 | OK |
| Lemma 4.1: c_p ≥ 0.99999; (1+Λ)^δ ≤ 1.00602; 2/(p(p−1)) ≤ 1.000002; E v₁² ≤ 1.0061 ε₁; 1/c_p ≤ 1.00001 | 0.9999978; 1.0060187; 1.0000015; 1.0060202; 1.0000022 | OK |
| Lemma 4.1: Λ^{1−p} ≤ e^{−5999.99}; πφ(0)+2√2 ≤ 4.1; ½ + 4.1·2δ/(1−δ) ≤ 0.50001; 2√(π/2) ≤ 2.51 | −5999.994; 4.08174; 0.5000082; 2.50663 | OK |
| Lemma 4.1: τ ≤ e^{−999} ε₂ | log of coefficient ≤ −999.075 | OK |
| Lemma 4.1: (2p/R)^p ≤ 0.0016001; 2^δ5^p2^{p−1} ≤ 50.0001; 5(1 + 2δφ(0)/(1−δ)) ≤ 5.0001 | 0.00160000363; 50.0000017; 5.000004 | OK |
| Lemma 4.1: 1.5625·0.50001·1.0061 ≤ 0.787; 50.0001·0.0016001·1.00001 ≤ 0.0801; τ-terms ≤ 10^{−800} ε₂ | 0.786031; 0.080006; ≤ 10^{−863} | OK; final 0.79 OK |
| Theorem 2E: (C^⊥_p)^{1/p} ≤ 0.70712; C₁(399) ≤ 2.0001; C₂ ≤ 127.6; C₂²/0.84 ≤ 19400; 0.0228 − 19400·10⁻⁶ ≥ 0.0034 | 0.7071075; 2.0000037; **127.5624**; 19383.05; 0.0034 (equality at δ = 10⁻⁶; 0.003428 with the exact C₂) | OK |
| Admissible δ from the final inequality, c_A·0.84/C₂² | 1.177·10⁻⁶ (≥ 10⁻⁶) | OK, small margin |

## 6. Auditor's code (`code_hostile_B/`)
- `check_constants.py` → `check_constants_output.txt`: interval arithmetic for table A.
- `check_rearrangement.py` → `check_rearrangement_output.txt`: Theorem 1 sanity checks on explicit functions on ℝ².
- `check_remainder.py` → `check_remainder_output.txt`: adversarial search for the remainder ratio, and spike families.
- `check_spot.py` → `check_spot_output.txt`: (HL) ratios; (E1)–(E3) at 150 digits; Lemma 2.7 near singular points;
  pointwise constant K_q; 0.9161^{1.9}.
All runs used at most 2 threads at `nice -n 10`.
