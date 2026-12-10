# Hostile audit G — chemotaxis-bound (N178), seventh pass (constructor_G.md)

Curated by Paata Ivanisvili

Audited file: `constructor_G.md` (438 lines, "version 2, final for this pass", md5 `a75da2795f9c4964ee1962a0efc9f1ff`, checked before starting and again
before writing), code `code_G/` (`check_G.py`, `out_check_G.txt`).
Context read: `ROLES.md`, `NOTE.md`, `AUDIT.md` (passes 1–6), `constructor_A.md`, KNRY = arXiv:2004.06441v1 (TeX `data/src/P126/main.tex`), and the
committed paper version 5 (`git show HEAD:paper/chemotaxis-bound/main.tex`, read-only; `lem:rep`, `lem:W`, `lem:lyap`, Theorem D, Corollary E).
Auditor code and outputs: `code_hostile_G/` (three scripts, three outputs; one thread per run, nice 10, every run under one minute). No git write command was run.

## Overall verdict

**No main statement fails.** Theorem A, Lemmas B1 and B2, Theorem B, Proposition T0 and the conditional Theorem T are correct as stated. Proposition P and
Corollaries C and D are correct; they need minor, fully specified fixes:
- Proposition P: state the regularity of u and give a precise Harnack citation.
- Corollaries C and D: an attribution fix, one missing threshold, and one wording fix.

**The one substantive finding is about novelty.** KNRY already remove the additive log γ themselves:
- KNRY Theorem 7.3 (`mainalt1`, TeX l. 2895–2898), announced in Remark 4 after Theorem 1.1 (l. 507–508), shows that a quarter of ρ₂ reacts by time C₁L²/γ;
- the remark after it (l. 2900–2905) sketches the half-time with an additional time of order 1.

`constructor_G.md` presents "the additive log γ in (1.7) is never needed" (Corollary D, §0 item 4, §6) as a new answer and does not cite this. Its genuinely
new content is elsewhere:
- the lower bounds;
- the diffusion-dominated upper bound L²/(4a) + 2;
- the two-sided formula;
- a complete, explicit proof of the half-time version, with a repaired Harnack chain.

Independent numerics (§9) agree with every proved statement and give wide margins. The trapping probability in Lemma B2 is about 0.45, against a tiny proved
constant c₃ > 0. In the coupled system, τ_C behaves like L²/log(εM₀) in the diffusion-dominated regime and is independent of ε on the arrival branch.

## 1. Per-claim verdicts

| # | claim (constructor_G lines) | verdict |
|---|---|---|
| 1 | Lemma A1, Theorem A, Remarks A (l. 114–166) | **VALID** |
| 2 | Lemma B1 and (K5) (l. 101–107, 175–186) | **VALID** |
| 3 | Lemma B2 (l. 192–229) | **VALID** (two optional wording points, O1) |
| 4 | Proposition P (l. 233–264) | **VALID WITH FIXES** (R2, R3) |
| 5 | Theorem B (l. 266–299), with (K1) for general η | **VALID** |
| 6 | Corollaries C, D and the "log γ never needed" claim (l. 304–328, 41–44, 406) | **VALID WITH FIXES** (R1 attribution, R4, R5) |
| 7 | Proposition T0 (l. 342–343) | **VALID** |
| 7 | Theorem T, §5.4 (l. 356–386) | **VALID as conditional statements**; tags correct; heuristic slip R6 |
| 8 | Novelty | removal of log γ: **KNOWN** in substance (KNRY Thm 7.3 and the remark after it); the rest: **NEW AS FAR AS WE CAN TELL** (§10) |

## 2. Claim 1: Lemma A1 and Theorem A — VALID

I re-derived each step.
- **Lyapunov inequality.** For φ = exp(−λ(|x|² + κs)):
  - ∂_sφ = −λκφ and Δφ = (4λ²|x|² − 4λ)φ in ℝ²;
  - ∇Φ·∇φ = −2λ(x·∇Φ)φ ≤ λγωφ by (S6), since x·∇Φ ≥ −γω/2;
  - the sum is λ(4λ|x|² − 4Λ − 4)φ ≤ 4λ(λ|x|² − Λ)φ.

  This is ≤ 0 for |x| ≤ L. For |x| > L it is ≤ 4λ·λ|x|²e^{−λ|x|²} ≤ 4Λ²L⁻²e^{−Λ}, because ue^{−u} decreases on u ≥ Λ ≥ 1.
- **Values.**
  - φ(·, 0) ≤ e^{−Λ/4} on {|x| ≥ L/2}.
  - On B₂ × [0, t_Λ], λ(|x|² + κs) ≤ λ(4 + L²/16) ≤ Λ/8, because L ≥ 8.
- **Branch εθt.** 4Λ²L⁻²t_Λ = Λ²/(4κ) ≤ Λ/16, because κ ≥ 4Λ, and Λe^{−3Λ/4}/16 < 1. Hence ∫_{B₂}ρ₁(t) ≤ 2M₀e^{−Λ/8}. With 0 ≤ ρ₂ ≤ θχ_{B₂} and (S5), D(t) ≤ 2εθM₀te^{−Λ/8}.
- **New branch 1.**
  - w = e^{Λ/8}φ ≥ 1 on B₂ × [0, t_Λ], which contains supp ρ₂(s) × {s}.
  - The weak form (2.1) with ψ = w gives ε∫∫ρ₁ρ₂w = ∫ρ₁(0)w(0) − ∫ρ₁(t)w(t) + ∫∫ρ₁(∂_s + Δ + ∇Φ·∇)w ≤ M₀e^{−Λ/8} + e^{Λ/8}·4Λ²L⁻²e^{−Λ}M₀t.
  - D(t) ≤ ε∫∫ρ₁ρ₂w, because w ≥ 1 there.
  - The same arithmetic then gives D(t) ≤ 2M₀e^{−Λ/8}.

  The justification of (2.1) (cut-off ψ_n = φζ(·/n), bounded φ, ∇φ, ∂_sφ, Δφ, and (S1)–(S3)) is the paper's and is adequate.
- **Theorem A.**
  - (A) is equivalent to 2εθM₀t_Λe^{−Λ/8} < πθ/2, since 2/(16κ) = 1/(8κ).
  - (B) is equivalent to 2M₀e^{−Λ/8} < πθ/2.
  - With Λ = Λ_A, either e^{Λ_A/8} ≥ max{1, εM₀L²} and 4πκ ≥ 16π > 1, or e^{Λ_A/8} ≥ 2M₀/θ > 4M₀/(πθ).
  - t_{Λ_A} ≥ L²/(16(ω + 4)Λ_A), because γ ≤ Λ_A.
  - Continuity of D gives the strict inequality τ_C > t_Λ.
  - The second statement (Λ = γ ≥ 1) is (A) or (B) verbatim.
- **Special cases.**
  - εθ ≥ 1: Λ_A ≤ max{1, γ, 8 log⁺(2M₀/θ)}, uniformly in L (Remark A(c) is correct).
  - Numerically (coupled cases 5 and 6, §9.3), τ_C = 2.374 for both ε = 100 and ε = 10⁴. Theorem A's bound, 0.078, is likewise ε-independent, while the bound of paper Theorem D(ii) drops from 0.031 to 0.023. This is evidence that the arrival branch is the binding mechanism there.
- Remark A(a) (non-radial data): only the drift bound changes. Remark A(b): the Bessel dimension 2 − γω_t/2 with ω_t ∈ (ω − ½, ω] is correct.

## 3. Claim 2: Lemma B1 — VALID

- **Identification (K5).**
  - d|X|² = (4 + 2X·∇H)dt + 2√2|X|dβ, and 2rH′ = −γ/2 for r ≥ 1. So Y = |X|²/2 satisfies dY = (2 − γ/4)dt + 2√Y dβ on [0, τ₁].
  - The BESQ equation dŶ = δdt + 2√|Ŷ| dβ has a pathwise unique strong solution (Yamada–Watanabe). It solves the same equation as Y up to τ₁, so Ŷ = Y on [0, τ₁].
  - So τ₁ = T_{1/2}(Ŷ) ≤ T₀(Ŷ).
  - **Direction:** {T₀ ≤ s} ⊂ {τ₁ ≤ s}, which is the direction needed.
- **Gamma law.**
  - For BESQ^δ_x with δ < 2, T₀ has the law of x/(2G_{1−δ/2}) [Göing-Jaeschke–Yor]. Here 1 − δ/2 = γ/8 = μ and x = |y|²/2, so P(T₀ ≤ s) = P(G_μ ≥ |y|²/(4s)).
  - Sanity check: δ = 0 gives P(T₀ ≤ s) = e^{−x/(2s)}, the known Feller-diffusion formula.
- **(i)** G_μ = G₁ + G′ in law, with G′ ≥ 0, so P(G_μ ≥ A) ≥ e^{−A}.
- **(ii)** If s ≥ 4|y|²/γ, then A ≤ μ/2. Paley–Zygmund with EG² = μ² + μ ≤ 2μ² (μ ≥ 1) gives a probability ≥ 1/8.
- Numerics (§9.1): Euler–Maruyama for the planar flat-top SDE reproduces Eτ₁ and the GJY law (KS p-values 0.77 and 0.65). The chain P_MC(τ₁ ≤ s) ≥ P(T₀ ≤ s) ≥ e^{−|y|²/(4s)} holds at every tested s.

## 4. Claim 3: Lemma B2 — VALID

**Step 1 (density floor).**
- Comparison:
  - Both radial drifts b = H′ + 1/r and 1/r are Lipschitz on [ϱ/2, ∞), since H′′ is bounded, and b ≤ 1/r because H′ ≤ 0.
  - The comparison (Revuz–Yor IX.3.7) is used only up to S ∧ S̄, above ϱ/2. So the singular point r = 0 never enters.
  - The stopped argument gives T_ϱ ≤ T_ϱ(R̄): either R hits ϱ/2 < ϱ first, or R_{T̄} ≤ R̄_{T̄} = ϱ.
- R̄ has the law of |e₁ + √2W′| (radial part of Δ). So P(T_ϱ ≤ ¼) ≥ P(|e₁ + √2W′_{1/4}| < ϱ) ≥ ϱ²e^{−(1+ϱ)²} = 0.0275, since the covariance is ½I.
- **Localization.** ∇H = 0 on B̄_{r₁}, and ∇H is bounded and Lipschitz, so X^w = w + √2W up to the exit from D = B_{r₁} (pathwise uniqueness). Hence the law of X^w_v dominates the Dirichlet heat kernel p^D_v(w, ·).
- c_D > 0, because the minimum is taken over the compact set [¼, ½] × {|w| = ϱ} × {|x| ≤ ϱ′} inside (0, ∞) × D × D.
- The strong Markov property at T_ϱ, with ½ − T_ϱ ∈ [¼, ½] on {T_ϱ ≤ ¼}, is used correctly.

**Step 2 (invariance).**
- ∇e^H − e^H∇H ≡ 0, so e^H is a stationary nonnegative distributional solution of (5.1).
- e^H ∈ L¹ iff γ/4 > 2.
- It lies in the uniqueness class of `lem:rep`(b): nonnegative, in C([0, ∞); L¹), with bounded Lipschitz drift [BKRS, Ch. 9].
- Hence ∫e^{H(x)}P(X^x_v ∈ A)dx = ∫_A e^H.

**Step 3.**
- The Markov property at time ½ gives φ(u) ≥ c₄∫_{B_{ϱ′}}P(|X^x_v| < ½)dx.
- With H ≤ H(0) and P ≤ 1, the bracket is ≥ π/4 − e^{−H(0)}∫_{B^c_{ϱ′}}e^H.
- r₁² − ϱ′² = 0.5 − 0.4225 = 0.0775.
- h(r) ≤ −(3/2)(r − r₁)², from h(r₁) = h′(r₁) = 0 and h′′ ≤ −3.
- The outer tail gives (2/e)^{γ/8}·8π/(γ − 8).
- At γ = 1000: E_γ ≤ π√(8π/3000) + O(e^{−38}) = 0.09153π ≤ 0.0916π, decreasing in γ. At γ = 100 the same bound is 0.291π, so the hypothesis γ ≥ 1000 is needed for this arithmetic.
- 0.25 − 0.0775 − 0.0916 = 0.0809 ≥ 0.08.

**Numerics (§9.2).** φ(u) = 0.4474, 0.4729, 0.4828 at γ = 1000, 4000, 10⁴, for every u ∈ [0.5, 5] and for starts r = 1, 1.5 and 3.
- It equals q/2, with q = πr₁²/∫e^{H−H(0)} = 0.895 and 0.965 from `code_G/out_check_G.txt`. So the flow is already at its invariant split by time ½.
- The claimed uniformity in u ≥ ½ is confirmed; the margin over the proved c₃ = 0.08πp₀c_D is enormous.

**O1 (optional).**
- Name the extensions below ϱ/2: for example, constant extensions of both drifts. They agree at ϱ/2, because H′ = 0 on [0, r₁], so the order is preserved.
- Step 2 needs only ∇e^H = e^H∇H, not C^{1,1}.

## 5. Claim 4: Proposition P — VALID WITH FIXES

- **(K2) and the u-equation.**
  - The flux ∫_{∂B_r}(∂_rρ₁ − ρ₁∂_rΦ) = u_r − u/r − u∂_rΦ gives (K2).
  - Differentiating in r gives u_t − u_rr + (1/r + ∂_rΦ)u_r + (−1/r² + ∂²_rΦ + ερ₂)u = 0, since ε·2πrρ₁ρ₂ = ερ₂u.
  - Both signs check.
- **(3.1).**
  - Integration over r ∈ (a, s) drops −u(a), −∫u/r and the reaction term (all ≤ 0), and uses 0 ≤ −∂_rΦ ≤ γr/2 ≤ γ/2.
  - M(r, T) − M(r, t′) ≥ m on I, because M is nondecreasing in r.
  - (|I|²/2)m ≤ (1 + γ|I|/2)∫∫ = 2∫∫, so ∫_{t′}^T∫_I u ≥ m/γ².
- **Coefficients**, for r ∈ (¼, 5/4), the region covered by the (K3) cylinders:
  - |β| ≤ 4/γ + 5/8 < 1 (the constructor's ≤ 2 is weaker but correct);
  - |ζ| ≤ γ⁻²(16 + 3γ/2) + εθ/γ² ≤ 1 + 1/c, with εθ/γ² = ε/(χγ) ≤ 1/c;
  - |∂²_rΦ| ≤ 3γ/2 holds for all r, since 0 ≤ ρ₂ ≤ θ.
- **Cylinders.**
  - The (K3) domain (r₀ ± 4/γ) × (t_j − γ⁻², t_j + 3γ⁻²] lies in (¼, 5/4) × [0, ∞) for γ ≥ 12 and t_j ≥ t′ ≥ γ⁻².
  - In rescaled form, (K3) has the standard Harnack geometry at unit scale: spatial radius 1 inside radius 4, a margin of 1 below the lower cylinder (τ₀, τ₀ + 1), and a gap (τ₀ + 1, τ₀ + 2) before the upper one. Every textbook version reduces to it by rescaling and a finite covering.
- **Chain.**
  - u(r, t) ≥ C_H⁻¹ sup_{I×K_j}u ≥ C_H⁻¹(γ³/2)∫_{K_j}∫_I u on K_{j+2}.
  - The K_{j+2} (j < n) are disjoint and lie in (t′, T + 3γ⁻²).
  - The K_j cover (t′, T) a.e.
  - Hence ∫_{t′}^{T+1}u(r, t)dt ≥ m/(2C_Hγ).
- **Consequence.** ∫ρ₁dt ≥ m/(4πC_Hγ) on ½ < |x| < 1, so ρ₂(T + 1) ≤ θ/3 there. Then D(T + 1) ≥ (2θ/3)(3π/4) = πθ/2, so τ_C ≤ T + 1.
- **KNRY's Lemma 8.2 (TeX l. 3091–3100)** compares adjacent time intervals [t₀, t₀ + γ⁻²] and [t₀ + γ⁻², t₀ + 2γ⁻²] on the same I. Its chain (l. 3129–3157) starts at t₀ = 0, contrary to its own hypothesis t₀ ≥ γ⁻².
  - As a local statement (which is how KNRY prove it: coefficient bounds and the Harnack inequality on (γ/2, γ) only), the adjacent form is false, even with spatial and temporal margins. For the heat equation (the admissible case β = ζ = 0), take u = Γ(y − y₁, τ − τ_s), which is smooth and nonnegative in the cylinder:
    - put y₁ just outside the spatial domain, at distances d₁ < d₂ from the two ends of I′, and τ_s = τ* − δ, where τ* is the common time;
    - then u(far end, τ*) / (average over the lower cylinder) ≤ Cδ⁻²e^{−(d₂² − d₁²)/(4δ)} → 0.
  - So the gap form in (K3) is a necessary repair, not only a presentational one (Remark P(b)). It costs the +1 in time and the constant only.
- **R2 (required, minor): regularity.** Add: "u = 2πrρ₁ ∈ W^{2,1}_{2,loc}((¼, 5/4) × (0, ∞)). This follows from:
  - ρ₁ ∈ C([0, ∞); H²) (S1);
  - ∂_tρ₁ = Δρ₁ − ∇ρ₁·∇Φ + χρ₁ρ₂ − ερ₁ρ₂ ∈ L^∞_loc([0, ∞); L²), by (S3) and H² ⊂ L^∞ in ℝ².

  So (K2) holds a.e., and u is a strong solution in the class W^{2,1}_{n+1} (n = 1) of the Krylov–Safonov theory."
- **R3 (required, minor): Harnack citation.** Replace "e.g. Lieberman Thm 6.27 or Cor. 7.42" by one precise statement:
  - either the Krylov–Safonov Harnack inequality for nonnegative W^{2,1}_{n+1,loc} solutions with bounded measurable coefficients (Lieberman 1996, Ch. VII), in the R = 1 form above;
  - or Aronson–Serrin/Moser for the 1D equation w_τ = (w_y)_y − βw_y − ζw, whose lower-order coefficients are bounded and measurable.

  Then say how the stated geometry follows (rescaling and a finite covering), and that the time gap is essential.

## 6. Claim 5: Theorem B — VALID

- **(K1) for general η.**
  - θη − ρ₂(t) ≥ 0 gives ∫_{B_r}ρ₂(t) ≥ θ∫_{B_r}η − D(t).
  - While D ≤ πθ/2, this is ≥ θπ(r² − ½)⁺ = ∫_{B_r}g for r ≤ 1, and ≥ πθ/2 = ∫_{B_r}g for r ≥ 1.
  - So g is less concentrated than ρ₂(t), which is the only property KNRY's proof of Prop 4.2/4.3 uses (it gives ∂_rΦ ≤ ∂_rH).
  - At t = τ_C, D(τ_C) = πθ/2 by continuity, so (K1) also holds there. This is used in Prop T0.
  - The correction term satisfies ½‖ρ₂(0)‖₁ = πθω/2 ≥ D(t), and it is ≤ 2πθ.
  - KNRY's ρ is P_tρ₁(0) by `lem:rep`(b).
- **Use at time T.** The proof first assumes τ_C > T, so (K1) is applied at T < τ_C.
- **Strong Markov at τ₁.**
  - |y| ≥ L/2 ≥ 4 > 1, and |X_{τ₁}| = 1.
  - On {τ₁ ≤ s}, T − τ₁ ≥ ½, so Lemma B2 applies (γ₀ ≥ 1000).
  - Rotation invariance makes φ independent of the hitting point.
- **Early slab.**
  - Λ = L²γ²/64 − ωγ/4 gives κ = L²γ²/16 and t_Λ = γ⁻².
  - Λ ≥ L²γ²/128 ⟺ L²γ ≥ 32ω, which holds since L²γ ≥ 128 ≥ 32ω.
  - Lemma A1(i) then gives M(1, t′) ≤ M(2, t′) ≤ 2M₀e^{−L²γ²/1024}.
- **Choice 1.** Lemma B1(ii) gives an integral ≥ M₀/8, and c₃/8 = κ₀. The condition a′ ≥ 0 gives κ₀M₀/2 ≥ m_* + 2πθ, and 2e^{−γ²/16} ≤ κ₀/2.
- **Choice 2.**
  - Lemma B1(i) gives e^{−L²/(4s)} = e^{−a₀}.
  - (κ₀/2)M₀e^{−a₀} ≥ m_* + 2πθ, since a₀ ≤ a′.
  - (κ₀/2)e^{−a₀} ≥ 2e^{−L²γ²/1024}, from the second term of a₀.
  - If a₀ < a′, then a₀ ≥ L²γ²/2048 (using log(4/κ₀) ≤ γ²/32 ≤ L²γ²/2048), so L²/(4a₀) ≤ 512γ⁻² ≤ ½.
  - If a = 0, the bound reduces to 4L²/γ + 2.
- **Arithmetic.** C₀ = max{8π(log 3)C_H, 4π}/κ₀ gives 2m_* + 4πθ ≤ κ₀C₀(γ/ε + θ), hence a′ ≥ a.
- Numerics are for γ < γ₀ only (§9.3), so they are scaling evidence, not a test of the theorem's constants.

## 7. Claim 6: Corollaries C and D — VALID WITH FIXES

- **(a).** θ = γ/χ ≤ γ²/(cε) and γ/ε ≤ γ²/ε give a ≥ log(εM₀) − 2 log γ − C₁, with C₁ = log(C₀(1 + 1/c)).
  - **Case log(εM₀) ≤ γ:** max{γ/4, 4a} ≥ Q/4.
  - **Case log(εM₀) > γ:** 4a ≥ 4 log(εM₀) − 2(4 log γ + 2C₁) ≥ 4 log(εM₀) − 2γ ≥ 2 log(εM₀) ≥ Q/4.

  Once B is large, 4 log γ + 2C₁ ≤ γ holds for all γ ≥ B. (1.6) gives M₀ ≥ (B/2)(γ/ε + θ), so a ≥ 0 if B ≥ 2C₀.
- **(b).**
  - εM₀ ≥ B ≥ 1, so log⁺(εM₀L²) = log(εM₀) + 2 log L, and log⁺(2M₀/θ) ≤ log(εM₀) + log⁺(2/(εθ)).
  - max{1, γ, 8X} ≤ 8 max{γ, X}, and 16(ω + 4) ≤ 128.
- **(c).** min{L², 2/(εθ)} ≤ (εM₀)^K gives min{2 log L, log⁺(2/(εθ))} ≤ K log(εM₀).
- **Corollary D.** 20π ≤ 4π(ω + 4), because ω ≥ 1, and 4L²/γ + 2 ≤ 6L²/γ for L² ≥ γ.
- **R1 (required: attribution).** KNRY already state the removal of the additive log γ:
  - Remark 4 after Theorem 1.1;
  - Theorem 7.3 (a quarter of ρ₂ reacts by C₁L²/γ, under the hypotheses of Theorem 1.1, via the comparison-principle transport of KNRY §7, Cor 7.2: mass ≥ cM₀ in B_{6/7} for t ≥ C₁L²/γ);
  - the remark after Theorem 7.3, which sketches the half-time with an additional time of order 1 (mass in B_{1/√2}, then pass-through).

  `NOTE.md` l. 65 records Theorem 7.3; constructor_G does not cite it. Fix §0 item 4, Remarks B2(a) and B(a), the paragraph after Corollary D, §6 (last bullet) and the ledger:
  - (i) cite KNRY Thm 7.3 and the remark after it;
  - (ii) replace "the additive log γ in (1.7) is never needed" (as a finding) by "as KNRY indicate (Thm 7.3 and the remark after it), the additive log γ is not needed. Corollary D proves the half-time statement completely, with explicit constants. Lemma B2 replaces the step sketched in that remark, and Proposition P's gap-form chain replaces KNRY Lemma 8.2";
  - (iii) in Remark B2(a), add after "the only source of the additive log γ in (1.7)": "(in the proof of Theorem 1.1; KNRY §7 avoids it)".

  The diffusion-dominated bound and the two-sided statements are not affected.
- **R4 (required, minor).** "This enlarges the regime of the paper's Corollary E" holds when (1.6) is imposed with B ≥ max{B(c), B₁(c)}: Corollary E uses KNRY's B(c), Corollary D uses B₁(c). State this. The other hypotheses of Corollary D are genuinely weaker:
  - supp η ⊂ B₂ instead of B_{1.04};
  - L² ≥ γ (with L ≥ 8) instead of L² ≥ max{64, γ log γ};
  - the added alternative M₀/θ < (π/4)e^{γ/8}.

  The different constants (1/128 against 1/82) are immaterial (owner directive).
- **R5 (minor wording, §0 item 5, l. 47).** Replace "super-polynomially large compared with εM₀" by "super-polynomially large compared with max{εM₀, e^γ}". By (b) with Q ≥ γ, the bounds also match when min{L², 2/(εθ)} ≤ e^{Kγ}. §5's description (l. 334–336) is already correct.
- The "two-sided formula in the polynomial regime" (Cor C(c)) is correct, including the additive constant 2 (relevant only when L² ≲ Q).

## 8. Claim 7: Proposition T0 and Theorem T

**Proposition T0 — VALID.**
- Ingredients: (K1) at t ≤ τ_C, Lemma B1(i) with s = t − ½ > 0, and Lemma B2 with T − τ₁ ≥ ½.
- It needs only γ ≥ 1000 and the support hypotheses, not γ₀ or a ≥ 0. "Under the hypotheses of Theorem B" is more than needed but correct.

**Theorem T — VALID as a conditional statement.** Checks:
- w = L²/(16a²) ≥ 2.
- t − ½ ≥ (3/4)L²/(4a) on [s − w, s], so T0 gives M(½, t) ≥ (c₃/2)M₀e^{−4a/3} (first term of a_T).
- s − w ≥ 6a + ½ ≥ 1.
- The ⌊w⌋ ≥ w/2 unit intervals lie in [s − w, s].
- D(s + 1) ≥ (κc₃C₂/64)θℓ²/a² = (π/2)θ(ℓ/a)² ≥ πθ/2, since a_T ≤ (3/4)log(εM₀L²) ≤ ℓ (take κ ≤ 1 so that C₂ ≥ 1).

The tags are correct:
- §0 item 5 says "granting Lemma T";
- §5.4 is tagged [conditional on Lemma T];
- §6 says "Conditional on Lemma T".

So the claim that the belief fails is made only conditionally.

**§5.4 example.** Its arithmetic is correct:
- (1.6) gives B, B and B²e^N;
- χγ/ε = B²e^N;
- the proved window is L²/(1024(N + 2 log B + 1)) < τ_C ≤ 4L²/B + 2;
- given Lemma T, a_T = (3/4)N − O(log N) − O_B(1).

**R6 (minor; heuristic only, §5.1, l. 346).** "A factor ≍ L²/a² larger than for pure diffusion" should read "a factor ≍ L²/a ≍ t". The comparison is:
- trapped mass: ∫₀^t M₀e^{−L²/(4s)}ds ≈ M₀e^{−a}t/a;
- pure diffusion: ∫₀^t M₀e^{−L²/(4s)}/(4s)ds ≈ M₀e^{−a}/(4a);
- the ratio is 4t = L²/a.

The window length L²/(16a²) in Theorem T's proof is a different quantity and is correct.

## 9. Numerics (evidence only)

### 9.1 Lemma B1 — `b1_gamma_mc.py` → `out_b1_gamma_mc.txt`

Method: planar Euler–Maruyama for dX = ∇H dt + √2dW with 20000 paths.

| γ, \|y\| | Eτ₁: MC / exact (\|y\|² − 1)/(γ/2 − 4) | KS test of τ₁ + S against \|y\|²/(4G_μ) | P_MC(τ₁ ≤ 4\|y\|²/γ) (claim ≥ 1/8) |
|---|---|---|---|
| 40, 4 | 0.9309 / 0.9375 | D = 0.0049, p = 0.77 | 0.907 |
| 200, 8 | 0.6568 / 0.6562 | D = 0.0055, p = 0.65 | 0.999 |

At the 1%, 5%, 20%, 50% and 80% quantiles of s, P_MC(τ₁ ≤ s) ≥ P(T₀ ≤ s) ≥ e^{−|y|²/(4s)}.

### 9.2 Lemma B2 — `b2_trapping_ie.py` → `out_b2_trapping_ie.txt`

Method: radial Fokker–Planck equation for the flat-top H, Scharfetter–Gummel fluxes with V = H + log r, and implicit Euler on the resulting positive, mass-preserving M-matrix. Mass is 1.000000 throughout. An eigendecomposition variant lost precision at γ = 4000 and was discarded.

| γ | P(\|X_u\| < ½) for u = 0.5, …, 5 (starts r = 1, 1.5, 3) | q/2 from `code_G` |
|---|---|---|
| 1000 | 0.4474 at every u, every start | 0.4475 |
| 4000 | 0.4729 | — |
| 10⁴ | 0.4828 | 0.4825 |

### 9.3 Coupled system (1.4) — `coupled_radial.py` → `out_coupled_radial.txt`

Method: radial finite-volume scheme, n = 2πrρ₁, Scharfetter–Gummel fluxes with V = Φ + log r, lagged drift, implicit Euler, and the exact exposure formula for ρ₂. η is a smooth step from 1 to 0 on [1, 1.1] (ω = 1.103). ρ₁(0) is uniform on {8 ≤ |x| ≤ 16} (L = 16). Mesh-halving changes τ_C by at most 1.3%.

| case | γ | ε | M₀ | τ_C (h = 0.0025) | Theorem A lower bound | remarks |
|---|---|---|---|---|---|---|
| 0 | 20 | 1 | e¹⁵ | 0.9189 | 0.0250 | τ_C·log(εM₀)/L² = 0.0538 |
| 1 | 20 | 1 | e³⁰ | 0.4545 | 0.0128 | 0.0533 |
| 2 | 20 | 1 | e⁶⁰ | 0.2229 | 0.0065 | 0.0522 |
| 3 | 200 | 1 | e⁸ | 0.3174 | 0.0157 | τ_Cγ/L² = 0.248 (4L²/γ + 2 = 7.1) |
| 4 | 200 | 1 | e¹⁵ | 0.2085 | 0.0157 | 0.163 |
| 5 | 40 | 100 | 10 | 2.3733 | 0.0784 | arrival-limited; paper Thm D(ii) bound 0.0315 |
| 6 | 40 | 10⁴ | 10 | 2.3735 | 0.0784 | same τ_C; paper Thm D(ii) bound 0.0230 |

Reading:
- **Cases 0–2.** τ_C·log(εM₀)/L² varies by 3.1% while log(εM₀) quadruples. This is the diffusion-dominated scaling of Theorem B and Corollary C(c), at a γ below γ₀.
- **Cases 3–4.** τ_C ≈ L²/(4γω) up to a factor of 2, well inside [L²/(128γ), 4L²/γ + 2].
- **Cases 5–6.** The prediction from deterministic arrival of the needed 15.7% of ρ₁ under the drift d|X|²/dt = 4 − γω is (94.2 − 1)/40.1 = 2.32, against 2.37 computed. τ_C does not depend on ε, as the arrival branch of Theorem A predicts.

## 10. Literature and novelty

Searches done (December 2026):
1. **OpenAlex** `filter=cites:W4302571180` (KNRY, journal record): 17 citing works, the same set as passes 1–6. I read the main theorems of the three closest:
   - **Gong–Kiselev**, one dimension (arXiv:2103.14623; CMS 2024): upper bound T_C ≲ L/γ, and a lower bound only for T_D (χ = 0).
   - **An–Kiselev–Yao**, flux-limited chemotaxis (arXiv:2508.13704; J. Math. Biol. 2026): upper bounds only, in three regimes, for drift ≤ v₀ ≤ 1. It quotes KNRY's τ_D lower bound.
   - **Andrade–Kiselev**, anomalous diffusion (arXiv:2412.19940; SIAM 2026): the single-density Kiselev–Ryzhik model with a fractional Laplacian. It has L¹ decay bounds and no half-time for the two-density system.
2. **A second scholarly citation index**: 16 citing works of the arXiv record, all in the OpenAlex list apart from 2020 lecture notes. Nothing new is relevant.
3. **arXiv API**:
   - `ti:chemotaxis AND ti:reaction` (13 records since 2020-04);
   - `abs:chemotaxis AND abs:fertilization`;
   - `abs:chemotaxis AND abs:spawning`;
   - `ti:chemotactic AND ti:reaction`;
   - `all:Kiselev AND abs:chemotaxis AND abs:reaction` (7 records, all known);
   - phrase queries "half-time" and "reaction enhancement" returned nothing.
4. **Two web searches**:
   - half-time lower bound or removal of log γ for the KNRY system, 2025–2026;
   - two-sided half-time bounds for radial Keller–Segel with absorbing reaction.

   Both returned only KNRY, the flux-limited and one-dimensional papers, and the 2012 Kiselev–Ryzhik papers.
5. **KNRY itself**: Remark 4 after Theorem 1.1 (l. 507–508), Theorem 7.3 (l. 2895–2898) and the remark after it (l. 2900–2905).

Verdicts:
- **KNOWN (in substance):**
  - **Removal of the additive log γ** (Corollary D's first statement; the chemotaxis branch 4L²/γ + 2 of Theorem B). Source: KNRY Theorem 7.3 proves it for a quarter of ρ₂, and the remark after it sketches the half-time with +O(1). What is new in constructor_G is a complete half-time proof with explicit constants and the repaired Harnack chain.
  - **Lemma B2.** It is a rigorous and simple version of the step sketched in that remark. Its technique (invariant measure plus a density floor) is standard.
- **NEW AS FAR AS WE CAN TELL:**
  - Theorem A's arrival branch, which is new relative to paper Theorem D. KNRY contain no lower bound on τ_C with chemotaxis, and no citing work does.
  - Theorem B's diffusion-dominated branch, L²/(4a) + 2.
  - Corollary C(c): τ_C ≍ L²/max{γ, log(εM₀)} in the polynomial regime.
  - Corollary D's two-sided τ_C ≍ L²/γ for L² ≥ γ.
  - Proposition T0.

## 11. Required fixes (all minor and fully specified; none changes a main statement)

| fix | where | what |
|---|---|---|
| **R1** | §0 item 4, Remarks B2(a) and B(a), after Corollary D, §6, ledger | cite KNRY Thm 7.3 and the remark after it; reword "never needed" as in §7 |
| **R2** | Proposition P | state u ∈ W^{2,1}_{2,loc}((¼, 5/4) × (0, ∞)) and why (§5) |
| **R3** | (K3) | one precise Harnack statement (Krylov–Safonov for W^{2,1}_{n+1}, or Aronson–Serrin/Moser), with the rescaling and covering to the stated geometry; call the time gap necessary |
| **R4** | Corollary D, l. 43–44 and 327 | "enlarges Corollary E" needs (1.6) with B ≥ max{B(c), B₁(c)} |
| **R5** | §0 item 5 | "compared with εM₀" → "compared with max{εM₀, e^γ}" |
| **R6** | §5.1 | factor L²/a² → L²/a (heuristic only) |
| O1 | Lemma B2 | optional: name the Lipschitz extensions; Step 2 needs only ∇e^H = e^H∇H |

## 12. Most dangerous step

1. **Proposition P's Harnack application** (most dangerous). The pass-through bound needs three things:
   - u to be a nonnegative strong solution on (¼, 5/4) × (0, ∞), which follows from (S1) but is not stated (R2);
   - a time gap between the cylinders, because KNRY's adjacent form fails for general solutions (§5);
   - coefficient bounds on the enlarged region r ∈ (¼, 5/4), which use |∂²_rΦ| ≤ 3γ/2 for all r and εθ ≤ γ²/c.

   All three hold.
2. **KNRY Prop 4.3 used for general η at time T < τ_C.** The less-concentration hypothesis holds for every η with χ_{B₁} ≤ η ≤ 1 while D ≤ πθ/2 (§6).
3. **Most exposed statement (not a math step):** the novelty of "log γ never needed" (R1).
