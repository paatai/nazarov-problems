# Blind reconstruction G — N178 (sharpness of the KNRY half-time bound), statements R1–R4

**Role:** blind reconstructor (as defined in `ROLES.md`). **Level: 1.** I was given hypotheses and conclusions only (`blind_statements_G.md`). All proofs below are my own reconstruction. Owner directive followed: the constants are absolute but not optimized.

**Files read.** All are in `/tmp/n178_blindG/`; nothing else was read.
- `blind_statements_G.md` (in full): the task.
- `ROLES.md` (in full): the role, the owner directive on constants, and the writing rule.
- `NOTE.md`, `AUDIT_upto_pass6.md`, `N178_problem_sheet.tex`, `constructor_A_first_pass.md` (in full): background. None of them contains a proof of R1–R4.
- `KNRY_source.tex` (in parts):
  - §1: system (1.4), Theorem 1.1, (1.5)–(1.7);
  - §3: statements;
  - §4: Lemma 4.1 and Props. 4.2–4.3 with their proofs;
  - §6: Theorem 6.2;
  - §7;
  - §8: the proof of Theorem 1.1, including (eq:Mt), (eq:int_average), (eq:Yt) and Lemma 8.2 (`prop_harnack`).
- `paper_v5_main.tex` (in parts):
  - the macros defining the marks (†) and (∗), and the verification paragraphs;
  - Theorem D and Corollary E;
  - lem:rep, (eq:b1)–(eq:b2), lem:BM, lem:arrival, lem:capture;
  - the half-time section: (S1)–(S4), lem:lyap, and the proofs of Theorem D and Corollary E;
  - rem:nonradial;
  - the problems prob:twosided and prob:delay.

**Overall verdict: VALID.** Each of R1–R4 is proved as stated, with explicit constants and no extra hypothesis.

---

## 0. Status table

| Statement | Status | Hypotheses actually used | Constants obtained |
|---|---|---|---|
| R1 | **proved** | (S); any γ > 0, ε > 0 | c = 1/2048 |
| R2 | **proved** | flat-top H, γ ≥ 16 | γ₁ = 16, c₃ = 0.004 (for every γ > 8: c₃(γ) = 0.0054·(1 − 2^{2−γ/4})) |
| R3 | **proved** | exactly those of R3 | γ₀ = 64, C₁ = 5, C₀(c) = 2000·max{2π, 14·C_H(c)} |
| R4 | **proved** | those of R3 plus (1.6) with B ≥ B₁(c) := max{64, 2C₀(c), γ*(c)} | (a) C = 10; (b) c = 1/2048; (c) c_K = 1/(2048(1+K)), C = 10 |

Definitions used in the table:
- C_H(c) := C_H(K(c)) is the constant of the Harnack inequality (Lemma K, §1.5) with coefficient bound K(c) := max{2, 1 + 1/c}.
- γ*(c) ≥ 64 is any number such that γ ≥ 2 log γ + log(C₀(c)(1 + 1/c)) for all γ ≥ γ*(c).

Only C₀, and hence B₁, depends on c, and only through C_H(c). No constant depends on γ, ε, θ, χ, M₀, L or η.

---

## 1. Notation and tools, with the requested hypothesis checks

### 1.1 Notation

Put Φ(·,t) := χ(−Δ)^{−1}ρ₂(·,t). The first equation of (1.4) then reads ∂_tρ₁ = Δρ₁ − ∇·(ρ₁∇Φ) − ερ₁ρ₂. Radial functions are written as functions of r = |x|.
- M(r,t) := ∫_{B_r} ρ₁(x,t) dx and u := ∂_r M = 2πrρ₁.
- H is the flat-top potential (4.11), i.e. (H:explicit) of the source. Also r₁ := 2^{−1/2} and b(r) := 1/r + H′(r).
- X^y solves dX = ∇H(X)dt + √2 dW with X₀ = y. P_t is its Fokker–Planck semigroup (lem:rep(b)): P_tρ₀ is the solution of (eq:fokker_planck_2) with data ρ₀.
- Γ_μ denotes a Gamma(μ,1) random variable, and log⁺s := max{log s, 0}.

Facts about H, all elementary from (4.11) (see also (eq:b1)–(eq:b2) of the paper):
- H′ = 0 on (0, r₁).
- H′(r) = −γ(r² − r₁²)/(2r) on [r₁, 1].
- H′(r) = −γ/(4r) and e^{H(r)} = r^{−γ/4} for r ≥ 1.

Hence H′ ≤ 0 and b(r) ≤ 1/r, with b(r) = (1 − γ/4)/r for r ≥ 1. Also ∇H is bounded and Lipschitz, and b is locally Lipschitz on (0, ∞).

### 1.2 Facts from §3 of the source (paper's (S1)–(S4)) and immediate consequences

- **(F1)** There is a global solution with ρᵢ ≥ 0 and ρᵢ ∈ C([0,∞); L¹ ∩ H²(ℝ²)), solving (1.4) in the sense of distributions. It is unique, hence radial for radial data. Moreover sup_t ‖∇Φ(t)‖_∞ < ∞ (source (3.5)).
- **(F2)** ∂_tρ₂ = −ερ₁ρ₂ holds pointwise, so ρ₂(x,t) = θη(x)·exp(−ε∫₀ᵗρ₁(x,s)ds). Consequently:
  - 0 ≤ ρ₂(t) ≤ θη ≤ θ·1_{B₂};
  - ρ₂ is nonincreasing in t;
  - supp ρ₂(t) ⊂ supp η ⊂ B₂.
- **(F3)** Both equations lose the same mass: ‖ρ₁(t)‖₁ = M₀ − D(t), with D(t) = ε∫₀ᵗ∫ρ₁ρ₂ dx ds (test function 1, approximated by cut-offs as in the proof of lem:lyap). So D is continuous and nondecreasing. Hence:
  - if D < πθ/2 on [0, t], then τ_C > t;
  - D ≤ πθ/2 on [0, τ_C].
- **(F4) Regularity of the radial profile.**
  - Since ΔΦ = −χρ₂, the equation gives ∂_tρ₁ = Δρ₁ − ∇Φ·∇ρ₁ + (χ − ε)ρ₁ρ₂ ∈ L^∞_loc([0,∞); L²).
  - So u is continuous and lies in W^{2,1}_2 (one space variable) on every bounded set [r′, r″] × [0, t′] with r′ > 0.
  - The radial mass equation (eq:M)/(eq:Mt) and its derivative (eq:Yt) hold a.e.:

    (M) ∂_tM = ∂_{rr}M − (1/r)∂_rM − ∂_rM·∂_rΦ − ε∫_{B_r}ρ₁ρ₂,

    (Y) ∂_tu = ∂_{rr}u − (1/r + ∂_rΦ)∂_ru − (−1/r² + ∂_{rr}Φ + ερ₂)u.
  - Check of (Y): with u = 2πrρ₁ one has 2π∂_r(r∂_rρ₁) = ∂_{rr}u − ∂_ru/r + u/r² and 2π∂_r(rρ₁∂_rΦ) = ∂_r(u∂_rΦ).
- **(F5) Drift bounds.** By Newton's theorem (source (eq:div_thm); paper (eq:radialdrift)),

  r∂_rΦ(r,t) = −(χ/2π)∫_{B_r}ρ₂(t) = −χ∫₀^r ρ₂(s,t) s ds.

  Using 0 ≤ ρ₂ ≤ θ and ‖ρ₂(t)‖₁ ≤ πθω, this gives:
  - −γω/2 ≤ r∂_rΦ ≤ 0;
  - |∂_rΦ| ≤ γr/2;
  - |∂_{rr}Φ| = |χr^{−2}∫₀^r ρ₂ s ds − χρ₂(r)| ≤ 3γ/2.

  If χγ/ε ≥ c, then εθ = (ε/χ)γ ≤ γ²/c.

### 1.3 Radial mass comparison (Props. 4.2–4.3) for a general η: hypothesis check

**Lemma C (bathtub).** Assume (S). For t ≤ τ_C and r ≥ 0, ∫_{B_r}ρ₂(t) ≥ ∫_{B_r}g, where g := θ(χ_{B₁} − χ_{B_{r₁}}) is the function (def:g) of the source.

*Proof.*
- By (F2), ρ₂(0) − ρ₂(t) ≥ 0, so ∫_{B_r}(ρ₂(0) − ρ₂(t)) ≤ D(t) ≤ πθ/2 for t ≤ τ_C, using (F3).
- Since η ≥ χ_{B₁}: ∫_{B_r}ρ₂(t) ≥ θ∫_{B_r}η − πθ/2 ≥ πθ(min{r², 1} − 1/2).
- Also ∫_{B_r}ρ₂(t) ≥ 0. Hence ∫_{B_r}ρ₂(t) ≥ πθ(min{r², 1} − 1/2)⁺ = ∫_{B_r}g. □

**Consequence (Prop. 4.3 for every admissible η).** Under (S), for t ≤ τ_C and r ≥ 0,

  (C) ∫_{B_r}ρ₁(t) ≥ ∫_{B_r}P_tρ₁(0) − D(t) ≥ ∫_{B_r}P_tρ₁(0) − πθ/2.

How the hypotheses of the source's argument are met:
1. **Concentration of ρ₂(t).** The source's proof of Prop. 4.3 needs "g is less concentrated than ρ₂(t) for t ≤ τ_C". The source justifies this only for functions supported in B₁, and says it treats ρ₂(0) as θχ_{B₁} (suggesting a time τ_α to make this rigorous). Lemma C proves it for every η with χ_{B₁} ≤ η. Lemma 4.1 of the source applies, since ρ₂(t) and g are radial, bounded and compactly supported. It gives ∂_rΦ(t) ≤ ∂_rH ≤ 0 for t ≤ τ_C.
2. **The hypothesis (oct806) of Prop. 4.2.** It is required "for all t ≥ 0", but it is known only for t ≤ τ_C.
   - Fix a finite T ≤ τ_C and replace Φ(t) by Φ(min{t, T}).
   - The solution of (eq:modified_rho1) with this frozen potential coincides with the source's ρ̃ on [0, T].
   - (oct806) now holds for all t ≥ 0, so Prop. 4.2 gives the concentration ordering ρ̃(t) ≽ P_tρ₁(0) on [0, T].
3. **The rest of the proof is unchanged.** It uses ρ̃ ≥ ρ₁ by the comparison principle, and ‖ρ₁(0)‖₁ − ‖ρ₁(t)‖₁ = D(t). It gives the loss D(t) ≤ πθ/2, which is at most the loss ½‖ρ₂(0)‖₁ = πθω/2 stated in Prop. 4.3.
4. **Identification of ρ.** The Fokker–Planck solution in Prop. 4.3 is P_tρ₁(0), by the uniqueness in lem:rep(b).

So Prop. 4.3 holds as stated for all admissible η. Below I use only the weaker loss 2πθ ≥ πθω/2.

### 1.4 Lemma L (lem:lyap, strengthened)

**Lemma L.** Assume (S), with any γ > 0 and ε > 0. Let Λ ≥ 1, κ := ωγ + 4Λ and t_Λ := L²/(16κ). Then for 0 ≤ t ≤ t_Λ:

- (L1) ∫_{B₂}ρ₁(t) ≤ 2M₀e^{−Λ/8};
- (L2) D(t) ≤ 2εθM₀·t·e^{−Λ/8};
- (L3) D(t) ≤ 2M₀e^{−Λ/8}.

*Proof.*
- **(L1)–(L2).** These are lem:lyap. lem:lyap is stated under the hypotheses of Theorem D, which include γ ≥ 1. I checked that its proof uses only Λ ≥ 1, L ≥ 8, ρ₁(0) = 0 on B_{L/2}, (F1), (F2) and the drift bound (F5), and never γ ≥ 1. So (L1)–(L2) hold for every γ > 0.
- **(L3).** Keep the reaction term that lem:lyap discards. Put λ := Λ/L² and φ(x,s) := exp(−λ(|x|² + κs)).
  - The weak form (eq:weak) with ψ = φ is justified in lem:lyap by cut-offs.
  - The Lyapunov inequality of lem:lyap is ∂_sφ + Δφ + ∇Φ·∇φ ≤ 4λ(λ|x|² − Λ)φ. The right side is ≤ 0 for |x| ≤ L, and ≤ 4Λ²L^{−2}e^{−Λ} for |x| > L.
  - Together with φ(·,0) ≤ e^{−Λ/4} on supp ρ₁(0) and ‖ρ₁(s)‖₁ ≤ M₀, these give

    ∫ρ₁(t)φ(t) dx + ε∫₀ᵗ∫ρ₁ρ₂φ dx ds ≤ M₀e^{−Λ/4} + 4Λ²L^{−2}e^{−Λ}M₀t.
  - On B₂ × [0, t_Λ] one has φ ≥ e^{−Λ/8}, as in lem:lyap: λ(|x|² + κs) ≤ λ(4 + L²/16) ≤ Λ/8, because L ≥ 8. Also supp ρ₂(s) ⊂ B₂ by (F2).
  - Hence, for t ≤ t_Λ,

    D(t) = ε∫₀ᵗ∫ρ₁ρ₂ ≤ e^{Λ/8}·ε∫₀ᵗ∫ρ₁ρ₂φ ≤ M₀e^{−Λ/8}(1 + 4Λ²L^{−2}t_Λe^{−3Λ/4}) ≤ 2M₀e^{−Λ/8}.

    The last step uses 4Λ²L^{−2}t_Λ = Λ²/(4κ) ≤ Λ/16 and Λe^{−3Λ/4} ≤ 4/(3e). □

### 1.5 Harnack inequality (Lemma K) and the rescaling check

**Lemma K (Krylov–Safonov).** For K ≥ 1 there is C_H(K) ≥ 1 with the following property. Let:
- Q := (y₀ − 2, y₀ + 2) × (τ₀ − 4, τ₀];
- v ∈ W^{2,1}_2(Q) (one space variable) with v ≥ 0;
- v_τ = v_yy + β v_y + κ v a.e. in Q, with measurable |β|, |κ| ≤ K.

Then

  sup{ v(y,τ) : |y − y₀| < 1, τ₀ − 3 < τ < τ₀ − 2 } ≤ C_H(K) · inf{ v(y,τ) : |y − y₀| < 1, τ₀ − 1 < τ < τ₀ }.

This is the Krylov–Safonov Harnack inequality for nonnegative strong solutions (in W^{2,1}_{n+1}, here n = 1) of non-divergence equations with bounded measurable coefficients:
- N. V. Krylov and M. V. Safonov, Izv. Akad. Nauk SSSR Ser. Mat. 44 (1980);
- G. M. Lieberman, *Second Order Parabolic Differential Equations* (1996), Ch. VII, cited by the source as Cor. 7.42.

Notes on the form used:
- It is the standard form, with a **time gap** between the two boxes.
- The boxes have unit size, so the constant depends only on K.
- Other normalizations of the boxes give this one after a bounded number of chaining steps.

**Rescaling.** Let γ ≥ 8, r₀ ∈ [1/2, 1] and k ≥ 1. Put y = γr, τ = γ²t and v(y,τ) := u(y/γ, τ/γ²). Then (Y) becomes v_τ = v_yy + βv_y + κv with

  β = −γ^{−1}(1/r + ∂_rΦ), κ = −γ^{−2}(−1/r² + ∂_{rr}Φ + ερ₂).

On r ∈ (r₀ − 2/γ, r₀ + 2/γ) ⊂ (1/4, 2), (F5) gives:
- |β| ≤ 4/γ + 1 ≤ 2;
- |κ| ≤ 16/γ² + 3/(2γ) + 1/c ≤ 1 + 1/c.

So Lemma K applies with K = K(c) = max{2, 1 + 1/c}; regularity is (F4). These bounds hold for **all** t ≥ 0, not only for t ≤ τ_C, since they use only 0 ≤ ρ₂ ≤ θ and χγ/ε ≥ c.

### 1.6 Squared Bessel processes and Gamma tails

- **(GJY).** Let Y be a squared Bessel process of dimension δ = 2 − 2μ, with μ > 0 and Y₀ = y₀ > 0. That is, dY = δ dt + 2√Y dβ, which has pathwise uniqueness by Yamada–Watanabe. Then T₀ := inf{t : Y_t = 0} has the law of y₀/(2Γ_μ) (A. Göing-Jaeschke and M. Yor, Bernoulli 9 (2003) 313–349).
  - Sanity check, δ = 0 (μ = 1): P(T₀ ≤ t) = e^{−y₀/(2t)}, which is Feller's extinction law.
  - Mean check: for μ > 1, E T₀ = y₀/(2(μ − 1)). This agrees with lem:arrival: E τ₁ = (s₀ − 1)/ν with ν = γ/2 − 4, plus the mean 1/ν of the time from radius 1 to 0.
- **(G1)** For μ ≥ 1 and x ≥ μ: P(Γ_μ ≥ x) ≥ e^{−x}.
  - First, P(Γ_μ ≥ x) ≥ x^{μ−1}e^{−x}/Γ(μ).
  - Second, x^{μ−1} ≥ μ^{μ−1} ≥ Γ(μ), because Γ(μ+1) ≤ μ^μ for μ ≥ 1.
  - For the latter: μ log μ − log Γ(μ+1) vanishes at μ = 1, and its derivative log μ + 1 − ψ(μ+1) is positive, because ψ(μ+1) < log(μ+1) ≤ log μ + log 2.
- **(G2)** For μ ≥ 8: P(Γ_μ ≤ μ/2) ≤ e^{μ/2}·E e^{−Γ_μ} = (√e/2)^μ ≤ 0.214. Hence P(Γ_μ ≥ μ/2) ≥ 3/4.

### 1.7 Results of the paper used as black boxes

- lem:rep (a), (b), (e), (f): strong Markov property, uniqueness for the Fokker–Planck equation, rotation invariance, the radial SDE dR = b(R)dt + √2dβ, and X^y ≠ 0.
- lem:lyap, through Lemma L.

Neither carries the mark (†) (`\onepass`) or the mark (∗) (`\twoaudits`). No result marked (†) or (∗) is used. Theorem D, lem:arrival and lem:capture are not used, and nothing from `constructor_A_first_pass.md` is used.

---

## 2. R2 (trapping): proved, with γ₁ = 16 and c₃ = 0.004

**Theorem (R2).** Let γ > 8, |z| = 1 and u ≥ 1/2. Then

  P(|X^z_u| < 1/2) ≥ 0.0054·(1 − 2^{2−γ/4}).

In particular, P(|X^z_u| < 1/2) ≥ 0.004 for γ ≥ 16.

**Step 1: order-preserving couplings of radial paths.**

*Existence and law.* For r > 0, let R^{(r)} solve dR = b(R)dt + √2 dβ with R₀ = r, for one fixed Brownian motion β.
- Since b is locally Lipschitz on (0,∞), strong existence and pathwise uniqueness hold up to the exit time from (0,∞).
- By lem:rep(f), |X^y| with |y| = r is a solution that never exits: it does not hit 0, and it does not explode because ∇H is bounded.
- So, by uniqueness in law (Yamada–Watanabe), R^{(r)} never exits and has the law of |X^y|.

*Monotone coupling.* The noise is additive, so Δ := R^{(r′)} − R^{(r)} is C¹ in t, with Δ′ = b(R^{(r′)}) − b(R^{(r)}). Let 0 < r < r′.
- Suppose Δ had a first zero σ. On [0, σ] we would have |Δ′| ≤ ℓΔ, where ℓ is a Lipschitz constant of b on the compact range of the two paths over [0, σ].
- This would give Δ_σ ≥ (r′ − r)e^{−ℓσ} > 0, a contradiction.

Hence R^{(r)}_t ≤ R^{(r′)}_t for all t, almost surely.

*Free comparison.* Let R̃^{(r)} solve dR̃ = R̃^{−1}dt + √2 dβ with R̃₀ = r. This is √2 times a BES(2) process, with the law of |x + √2W| for |x| = r.
- Δ̃ := R̃ − R satisfies Δ̃′ = (1/R̃ − 1/R) + (1/R − b(R)) ≥ −Δ̃/(RR̃), because b ≤ 1/r. Also Δ̃₀ = 0.
- So (Δ̃·exp∫₀ᵗ(RR̃)^{−1})′ ≥ 0, and therefore R^{(r)} ≤ R̃^{(r)}.

Consequences, with v(r,t) := P(|X^y_t| < 2) for |y| = r (well defined by lem:rep(e)):
- (i) r ↦ v(r,t) is nonincreasing on (0, ∞);
- (ii) for 0 < |x| < 2, P(|X^x_{1/2}| < 1/2) ≥ P(|x + √2W_{1/2}| < 1/2) = P(|x + N| < 1/2), where N ~ N(0, I₂).

**Step 2: invariance of e^H (no convergence to equilibrium is used).** Let γ > 8.
- Then e^H ∈ L¹(ℝ²), because e^H = r^{−γ/4} for r ≥ 1.
- Since H ∈ C^{1,1}, e^H ∈ W^{1,∞}_loc with ∇e^H = e^H∇H. So for φ ∈ C_c^∞:

  ∫(Δφ + ∇H·∇φ)e^H dx = ∫∇φ·(−∇e^H + e^H∇H) dx = 0.
- Thus the constant family μ_t := e^H dx is weakly continuous, finite and nonnegative, and satisfies the identity of lem:rep(b) with ρ₀ = e^H.
- By the uniqueness part of lem:rep(b), P_te^H = e^H for every t ≥ 0. That is, ∫e^{H(y)}P(X^y_t ∈ A)dy = ∫_A e^H for all Borel A.

This is exact invariance of the finite measure e^H dx. No rate of convergence, spectral gap or Poincaré inequality is used.

**Step 3: staying in B₂ at every time.** Take A = B₂. By Step 1(i), v(|y|,t) ≤ v(1,t) for |y| ≥ 1, and v ≤ 1. So

  ∫_{B₂}e^H = ∫e^{H(y)} v(|y|,t) dy ≤ ∫_{B₁}e^H + v(1,t)·∫_{ℝ²∖B₁}e^H.

Hence, for all t ≥ 0 and |z| = 1,

  P(|X^z_t| < 2) = v(1,t) ≥ ∫_{B₂∖B₁}e^H / ∫_{ℝ²∖B₁}e^H = ∫₁² r^{1−γ/4}dr / ∫₁^∞ r^{1−γ/4}dr = 1 − 2^{2−γ/4}.

**Step 4: from B₂ to B_{1/2} in time 1/2.**
- For 0 < |x| < 2, Step 1(ii) gives

  w(x) := P(|X^x_{1/2}| < 1/2) ≥ P(|x + N| < 1/2) ≥ (π/4)·(2π)^{−1}e^{−(5/2)²/2} = e^{−25/8}/8 ≥ 0.00549.

  Here the disc B_{1/2}(−x) has area π/4 and lies in B_{5/2}, where the density of N is at least (2π)^{−1}e^{−25/8}.
- For u ≥ 1/2, use the Markov property at time u − 1/2 (lem:rep(a)) and X^z_{u−1/2} ≠ 0 a.s. (lem:rep(f)):

  P(|X^z_u| < 1/2) = E[w(X^z_{u−1/2})] ≥ 0.00549·P(|X^z_{u−1/2}| < 2) ≥ 0.00549·(1 − 2^{2−γ/4}).
- For γ ≥ 16 this is ≥ 0.00549·3/4 ≥ 0.004. □

*Remarks.*
- The constant is crude. Numerics N1 (§7) give P(|X^z_u| < 1/2) ≥ 0.17 for γ ≥ 16, close to the equilibrium value π(B_{1/2}).
- For γ ≤ 8, e^H dx is an infinite measure and Step 3 does not apply. This is irrelevant for R2.

---

## 3. R3 (upper bound): proved, with γ₀ = 64, C₁ = 5 and C₀(c) = 2000·max{2π, 14·C_H(c)}

Assume the hypotheses of R3, together with γ ≥ 64 and a ≥ 0. Put

  μ := γ/8 ≥ 8, a′ := min{a, L²}, f := ½e^{−a′}, c₃ := 0.004, and write C_H for C_H(c).

**Step 1: arrival at the unit circle.**

*Claim.* There is s ∈ (0, 4L²/max{γ, a′}] such that, for every y with L/2 ≤ |y| ≤ L, the time τ₁ := inf{t ≥ 0 : |X^y_t| ≤ 1} satisfies P(τ₁ ≤ s) ≥ f.

*Proof.* Let r₀ := |y| ∈ [L/2, L] and R := |X^y|, so that dR = b(R)dt + √2dβ (lem:rep(f)).
- *BESQ identification.* For R ≥ 1, b(R) = (1 − 2μ)/R. By Itô's formula, Y := R²/2 satisfies

  dY = (Rb(R) + 1)dt + √2R dβ = (2 − 2μ)dt + 2√Y dβ on [0, τ₁].
- *Continuation.* Let Ŷ be the squared Bessel process of dimension 2 − 2μ driven by the same β, with Ŷ₀ = r₀²/2. It is pathwise unique. Put σ := inf{t : Ŷ_t ≤ 1/2}.
  - Up to σ, R̂ := (2Ŷ)^{1/2} ≥ 1 solves the R-equation, by Itô's formula.
  - So R̂ = R on [0, σ] by pathwise uniqueness, which gives τ₁ = σ ≤ T₀(Ŷ).
- *Tail bound.* By (GJY), T₀(Ŷ) has the law of r₀²/(4Γ_μ). Since r₀ ≤ L,

  P(τ₁ ≤ s) ≥ P(Γ_μ ≥ r₀²/(4s)) ≥ P(Γ_μ ≥ L²/(4s)).
- *Case A: a′ < μ + 1.* Take s := 4L²/γ. Then L²/(4s) = μ/2, so (G2) gives P(τ₁ ≤ s) ≥ 3/4 ≥ f. Here a′ < γ, so s = 4L²/max{γ, a′}.
- *Case B: a′ ≥ μ + 1.* Take s := L²/(4(a′ − 1)). Then L²/(4s) = a′ − 1 ≥ μ ≥ 1, so (G1) gives P(τ₁ ≤ s) ≥ e^{1−a′} ≥ f.
  - Since a′ − 1 ≥ μ, s ≤ L²/(4μ) = 2L²/γ.
  - Since a′ ≥ 2, s ≤ L²/(2a′).
  - So s ≤ 4L²/max{γ, a′}. □

**Step 2: trapping in B_{1/2}.** Let t₃ := s + 1/2. *Claim:* ∫_{B_{1/2}}P_{t₃}ρ₁(0) ≥ c₃·f·M₀.

*Proof.*
- By lem:rep(b),(c), ∫_{B_{1/2}}P_{t₃}ρ₁(0) = ∫ρ₁(0)(y)·P(|X^y_{t₃}| < 1/2) dy.
- For L/2 ≤ |y| ≤ L we have |X^y_{τ₁}| = 1 on {τ₁ < ∞}. By the strong Markov property at τ₁ (lem:rep(a)) and rotation invariance (lem:rep(e)),

  P(|X^y_{t₃}| < 1/2) ≥ E[1_{τ₁ ≤ s}·φ(t₃ − τ₁)], where φ(v) := P(|X^z_v| < 1/2) for |z| = 1.
- On {τ₁ ≤ s} we have t₃ − τ₁ ≥ 1/2, so φ(t₃ − τ₁) ≥ c₃ by R2 (γ ≥ 16). With Step 1, P(|X^y_{t₃}| < 1/2) ≥ c₃f.
- Integrate against ρ₁(0), which has mass M₀ and support in {L/2 ≤ |y| ≤ L}. □

**Step 3: comparison at the single time t₃, and the far field at time γ^{−2}.** Let T := t₃ + 3γ^{−2}. If τ_C ≤ T there is nothing to prove, so assume τ_C > T.
- *Comparison.* By (C) (Prop. 4.3 for general η, §1.3) at t = t₃ < τ_C, together with Step 2,

  (3.1) M(1/2, t₃) ≥ c₃fM₀ − 2πθ.

  This is the only place where t ≤ τ_C is used.
- *Far field.* Apply Lemma L (L1) with Λ := L²γ²/128 ≥ 1.
  - Then t_Λ = L²/(16(ωγ + L²γ²/32)) ≥ γ^{−2}, because L²γ ≥ 128 and ω ≤ 4.
  - Hence

    (3.2) M(1, γ^{−2}) ≤ 2M₀e^{−L²γ²/1024} ≤ 2M₀e^{−4L²} ≤ (c₃/4)·f·M₀.

    The middle step uses γ ≥ 64. The last step uses f ≥ ½e^{−L²} and e^{3L²} ≥ e^{192} ≥ 16/c₃.
- Put m′ := M(1/2, t₃) − M(1, γ^{−2}). By (3.1)–(3.2), m′ ≥ (3/4)c₃fM₀ − 2πθ.

**Step 4: averaged flux through the annulus.** Let I = (α, α + 2/γ) ⊂ (1/2, 1). *Claim:* ∫_I∫_{γ^{−2}}^{t₃} u(r,t) dt dr ≥ m′/γ².

*Proof.*
- Fix σ ∈ I and integrate (M) over r ∈ (α, σ) and t ∈ [γ^{−2}, t₃].
- Bound the terms of (M) as follows:
  - ∂_rM = u ≥ 0;
  - −(1/r)u ≤ 0;
  - −u∂_rΦ ≤ (γ/2)u for r ≤ 1, by (F5);
  - −ε∫_{B_r}ρ₁ρ₂ ≤ 0;
  - the boundary term −u(α,t) ≤ 0 is dropped.
- This gives

  ∫_α^σ [M(r, t₃) − M(r, γ^{−2})] dr ≤ ∫_{γ^{−2}}^{t₃} u(σ,t) dt + (γ/2)∫_{γ^{−2}}^{t₃}∫_α^σ u dr dt.
- M is nondecreasing in r, so the left side is ≥ (σ − α)m′.
- Integrating over σ ∈ I gives (1 + γ|I|/2)·∫_I∫u ≥ m′|I|²/2. With |I| = 2/γ, this is the claim. □

**Step 5: Harnack chain.** *Claim:* for every r ∈ (1/2, 1), ∫₀^T u(r,t) dt ≥ m′/(2C_Hγ).

*Proof.*
- Choose I = (α, α + 2/γ) ⊂ (1/2, 1) with r in the closure of I, and let r₀ := α + 1/γ. Put A_k := [kγ^{−2}, (k+1)γ^{−2}], and let n be the least integer with (n+1)γ^{−2} ≥ t₃.
- For 1 ≤ k ≤ n, apply Lemma K, rescaled as in §1.5, with y₀ = γr₀ and τ₀ = k + 3. In the original variables:
  - the cylinder Q is r ∈ (r₀ − 2/γ, r₀ + 2/γ) ⊂ (1/4, 2), t ∈ ((k−1)γ^{−2}, (k+3)γ^{−2}] ⊂ (0, T];
  - the past box is I × A_k;
  - the future box is I × A_{k+2}.
- Hence, for t ∈ A_{k+2} (and, by continuity of u, for r in the closure of I),

  u(r,t) ≥ C_H^{−1}·sup_{I×A_k} u ≥ C_H^{−1}·(γ³/2)·∫∫_{I×A_k} u.
- Integrate over t ∈ A_{k+2} and sum over k.
  - The A_{k+2} do not overlap, and they lie in [0, (n+3)γ^{−2}] ⊂ [0, T], because nγ^{−2} < t₃.
  - Also A₁ ∪ … ∪ A_n ⊃ [γ^{−2}, t₃].
- With Step 4 this gives

  ∫₀^T u(r,t) dt ≥ (γ/(2C_H))·∫_I∫_{γ^{−2}}^{t₃} u ≥ m′/(2C_Hγ). □

**Step 6: consumption.** By (F2) and η = 1 on B₁, for 1/2 < |x| < 1,

  ρ₂(x,T) = θ·exp(−ε∫₀^T u(|x|,t)/(2π|x|) dt) ≤ θ·exp(−εm′/(4πC_Hγ)).

Hence

  D(T) ≥ ∫_{1/2<|x|<1}(θ − ρ₂(x,T)) dx ≥ (3π/4)·θ·(1 − e^{−εm′/(4πC_Hγ)}).

This is ≥ πθ/2 as soon as εm′/(4πC_Hγ) ≥ log 3, i.e. m′ ≥ 4π log 3·C_Hγ/ε. Note 4π log 3 < 13.81.

**Step 7: choice of C₀, and conclusion.**
- *Size of m′.* By the definition of a, M₀e^{−a} = C₀(γ/ε + θ). Since a′ ≤ a and C₀ = 2000·max{2π, 14C_H},

  c₃fM₀ ≥ (c₃/2)·C₀(γ/ε + θ) = 4·max{2π, 14C_H}·(γ/ε + θ) ≥ 4(2πθ + 14C_Hγ/ε).

  So m′ ≥ (3/4)c₃fM₀ − 2πθ ≥ 42C_Hγ/ε > 13.81·C_Hγ/ε.
- *Conclusion.* Under the assumption τ_C > T of Step 3, Step 6 then gives D(T) ≥ πθ/2, i.e. τ_C ≤ T, a contradiction. Hence τ_C ≤ T in all cases.
- *Time bound.* Since L²/a′ = max{L²/a, 1} ≤ L²/a + 1 (with L²/0 = ∞),

  τ_C ≤ T = s + 1/2 + 3γ^{−2} ≤ 4L²/max{γ, a′} + 1 ≤ 4·min{L²/γ, L²/a} + 5.

  So τ_C ≤ C₁·min{L²/γ, L²/a} + C₁ with C₁ = 5. □

**Where each hypothesis enters.**
- **t ≤ τ_C:** only in (3.1), at the single time t₃, in the branch τ_C > T.
- **χγ/ε ≥ c:** only in the Harnack constant, through εθ ≤ γ²/c.
- **supp ρ₁(0) ⊂ {L/2 ≤ |x| ≤ L}:** in Step 1 (|y| ≤ L), Step 2, and (3.2), which uses ρ₁(0) = 0 on B_{L/2}.
- **γ ≥ 64:** in (G2) (μ ≥ 8), in (3.2), in R2 (γ ≥ 16), and in the rescaling of §1.5 (γ ≥ 8).

**Uniformity in γ.** c₃, the constants in (G1)–(G2), Lemma L and C_H(c) do not depend on γ. All other γ-dependence is explicit.

---

## 4. R1 (general lower bound): proved, with c = 1/2048, for all γ > 0 and ε > 0

Let m := min{log⁺(εM₀L²), log⁺(M₀/θ)} and Λ := max{1, γ, 8m + 8}. Lemma L applies, since Λ ≥ 1. Note that Λ/8 ≥ m + 1. On [0, t_Λ], consider the two possibilities for m.

- **If m = log⁺(εM₀L²).**
  - Then e^{Λ/8} ≥ e^{m+1} ≥ e·εM₀L².
  - Also t_Λ ≤ L²/(64Λ), because κ ≥ 4Λ.
  - So (L2) gives D(t) ≤ 2εθM₀t_Λe^{−Λ/8} ≤ θ·εM₀L²e^{−Λ/8}/(32Λ) ≤ θ/(32e) < πθ/2.
- **If m = log⁺(M₀/θ).**
  - Then e^{−Λ/8} ≤ e^{−1}θ/M₀.
  - So (L3) gives D(t) ≤ 2M₀e^{−Λ/8} ≤ 2θ/e < πθ/2.

In both cases D < πθ/2 on [0, t_Λ], so τ_C > t_Λ by (F3).

To compare with Λ_A:
- Since ω ≤ 4 and γ ≤ Λ, κ = ωγ + 4Λ ≤ 8Λ, so t_Λ ≥ L²/(128Λ).
- Since 8m + 8 ≤ 16·max{m, 1}, Λ ≤ 16·max{1, γ, m} = 16Λ_A.

Therefore

  τ_C > L²/(2048·Λ_A).

*In particular:* suppose γ ≥ 1 and either εM₀L² ≤ e^{γ/8} or M₀/θ ≤ e^{γ/8}. Then m ≤ γ/8, so Λ_A = γ and τ_C > L²/(2048γ). □

*Remarks.*
- No lower bound on γ is needed. The clause "for γ ≥ 1" serves only to make Λ_A = γ. For γ < 1 the bound reads τ_C ≥ cL²/max{1, m}.
- Compared with Theorem D(ii) of the paper, where Λ = max{γ, 8log⁺(εM₀L²)}, the new alternative log⁺(M₀/θ) comes from (L3). The consumed mass D(t) equals the mass that ρ₁ loses, and that loss happens inside B₂, which ρ₁ reaches only with weight ≤ 2M₀e^{−Λ/8} before t_Λ.

---

## 5. R4 (consequences): proved

**Hypotheses.** Those of R3, together with (1.6) of the source: M₀ε/γ ≥ B, γ ≥ B and M₀/θ ≥ B, where B ≥ B₁(c) := max{64, 2C₀(c), γ*(c)}.
- The remaining hypotheses of Theorem 1.1 hold for such data: radial data, and (1.5), since ∫_{|x|≤L}ρ₁(0) = M₀ and ∫_{|x|≤1}ρ₁(0) = 0.
- Then γ ≥ 64 and εM₀ ≥ Bγ ≥ B² ≥ 1.

**(a) Upper bound: τ_C ≤ 10(L²/Q + 1).**
- *R3 applies.* M₀ ≥ 2C₀·max{γ/ε, θ} ≥ C₀(γ/ε + θ), so a ≥ 0. R3 then gives τ_C ≤ 5L²/max{γ, a} + 5.
- *Lower bound on a.* By (F5), εθ ≤ γ²/c, and γ ≥ 1. Hence

  a = log(εM₀) − log C₀ − log(γ + εθ) ≥ log(εM₀) − 2log γ − log(C₀(1 + 1/c)) ≥ log(εM₀) − γ.

  The last step uses γ ≥ γ*(c).
- *Comparison with Q.*
  - If log(εM₀) ≤ 2γ, then max{γ, a} ≥ γ ≥ Q/2.
  - Otherwise a ≥ log(εM₀) − γ > log(εM₀)/2 = Q/2.

  So max{γ, a} ≥ Q/2 in both cases.
- *Conclusion.* τ_C ≤ 10L²/Q + 5 ≤ 10(L²/Q + 1). In particular τ_C ≤ 10(L²/γ + 1), so the additive log γ of (1.7) is not needed for such data.

**(b) Lower bound.**
- γ ≥ 1.
- Since εM₀ ≥ 1, log⁺(εM₀L²) = log(εM₀) + 2log L.
- log⁺(M₀/θ) = log⁺(εM₀·(εθ)^{−1}) ≤ log(εM₀) + log⁺(1/(εθ)).

Hence Λ_A ≤ max{γ, log(εM₀) + min{2log L, log⁺(1/(εθ))}}, and R1 gives

  τ_C ≥ L²/(2048·max{γ, log(εM₀) + min{2log L, log⁺(1/(εθ))}}).

This part uses only (S), γ ≥ 1 and εM₀ ≥ 1.

**(c) Two-sided bound.** Assume K ≥ 0 and min{L², 1/(εθ)} ≤ (εM₀)^K.
- Since L² > 1 and log⁺ is nondecreasing,

  min{2log L, log⁺(1/(εθ))} = log⁺(min{L², 1/(εθ)}) ≤ log⁺((εM₀)^K) = K·log(εM₀).
- So the denominator in (b) is at most max{γ, (1+K)log(εM₀)} ≤ (1+K)Q.
- Hence τ_C ≥ L²/(2048(1+K)Q), i.e. c_K = 1/(2048(1+K)). The upper bound is (a) with C = 10. □

---

## 6. Remarks and discrepancies

### 6.1 The three points to check

**(a) The interval on which comparison is used.**
- In R3, Prop. 4.3 (and through it Prop. 4.2) is used once, at t = t₃, and only in the branch τ_C > T > t₃. In that branch D ≤ πθ/2 on [0, t₃], which is exactly what Lemma C needs.
- Prop. 4.2's hypothesis (oct806) "for all t ≥ 0" is met by freezing the potential after T (§1.3).
- All other steps use only the equations, which hold for all t ≥ 0:
  - Lemma L;
  - the averaged flux (Step 4);
  - the Harnack chain (Step 5), whose coefficient bounds use only 0 ≤ ρ₂ ≤ θ;
  - the consumption formula (Step 6).
- R1 uses no comparison at all.

**(b) Uniformity in γ of every constant.** Each constant and where it is used:

| Constant | Value and dependence | Where used |
|---|---|---|
| c₃ | 0.004 for γ ≥ 16 | R2 |
| (G1)–(G2) | μ = γ/8 ≥ 8 | arrival |
| Lemma L | only Λ ≥ 1 and L ≥ 8 | R1, R3 |
| C_H(c) | depends on K(c) only | Harnack chain |
| 0.00549 | Gaussian bound | R2 |
| 2, 4, 1/2, 3γ^{−2}, 13.81 | elementary | §3 Steps 3–7 |

The rescaled coefficients obey |β| ≤ 2 and |κ| ≤ 1 + 1/c for every γ ≥ 8, which is why C_H(c) is uniform in γ. None of these constants depends on γ. The only thresholds are γ ≥ 16 (R2) and γ ≥ 64 (R3).

**(c) Whether a fixed fraction of the mass arriving at the unit circle stays near the origin at all later times.** It does, and this is proved without convergence to equilibrium.
- R2 uses only two ingredients:
  - the exact invariance P_te^H = e^H, from the uniqueness in lem:rep(b);
  - the order-preserving coupling of radial paths.
- These give P(|X^z_t| < 2) ≥ 1 − 2^{2−γ/4} at every t ≥ 0, and then P(|X^z_u| < 1/2) ≥ c₃ at every u ≥ 1/2.
- In R3 this is applied, through the strong Markov property at the arrival time τ₁, to the fraction f of the mass that reaches the unit circle by time s.
- R2 concerns the frozen flat-top flow. For ρ₁ itself the trapped mass is needed only at the single time t₃, where it is transferred by (C).
- No spectral gap, Poincaré inequality, or L¹ convergence (Theorem 6.2 or §7 of the source) is used.

### 6.2 Discrepancies found in the source

None of these affects R1–R4.

**(D1) Prop. 4.3 for a general η.**
- The source justifies "g is less concentrated than ρ₂(t) for t ≤ τ_C" only for functions supported in B₁, and says it treats ρ₂(0) as θχ_{B₁}, suggesting a time τ_α to make this rigorous.
- Lemma C (§1.3) closes the gap for every η with χ_{B₁} ≤ η. So Prop. 4.3 holds as stated, and even with the smaller loss D(t) ≤ πθ/2 in place of ½‖ρ₂(0)‖₁.

**(D2) The hypothesis (oct806) of Prop. 4.2.** It is assumed for all t ≥ 0, but in Prop. 4.3 it holds only for t ≤ τ_C. This is harmless: freeze the potential, as in §1.3.

**(D3) Lemma 8.2 (`prop_harnack`) has no time gap.**
- The lemma bounds the infimum over the window [t₀ + γ^{−2}, t₀ + 2γ^{−2}] from below by the integral over the adjacent window [t₀, t₀ + γ^{−2}].
- This form does not follow from the Harnack inequality cited there. It is also false for the class of equations used in its proof (|b|, |c| ≤ C after rescaling).
- *Counterexample, for v_τ = v_yy.*
  - Let I′ = (y₁, y₁ + 2) and let G be the heat kernel. Put v(y,τ) := G(y − y₁ + d, τ + 1), a source at time τ = −1 (allowed, since t₀ ≥ γ^{−2}) at distance d to the left of I′. A narrow Gaussian may replace the point mass.
  - The future infimum is at most v(y₁ + 2, 1) = (8π)^{−1/2}e^{−(d+2)²/8}.
  - The past integral, restricted to y ∈ (y₁, y₁ + 4/d) and τ ∈ (1 − 16/d², 1), is at least c·d^{−3}e^{−d²/8}.
  - So the ratio is at most C·d³e^{−(d+1)/2}. Since I′ ⊂ (γ/2, γ), one may take d ≍ γ.
- With a gap of one window (Lemma K), the source's chain works unchanged, at the cost of an extra 2γ^{−2} in time. §3 Step 5 does this.

**(D4) Where the log γ in (1.7) comes from.**
- In the source, τ_C ≤ t₃ + 1, where t₃ is a time after which M(r, t₃) ≥ M₀/4 on (1/2, 1).
- t₃ comes from the convergence results of §§6–7 of the source (Theorem 6.2, with its delay t₁ ≍ log γ), and this is where log γ enters.
- R3 replaces this step by arrival (the exact Gamma law) followed by trapping (R2). Together they bring only a fraction c₃f ≍ e^{−a} of M₀ into B_{1/2}, by the time 4L²/max{γ, a} + 1/2.
- The hypothesis a ≥ 0, i.e. M₀ ≥ C₀(γ/ε + θ), is exactly what makes this fraction enough for the consumption step: it must exceed both the comparison loss 2πθ and the Harnack threshold ≍ C_Hγ/ε.

### 6.3 Remarks on the statements

No statement needed to be changed. Some observations:
- **R1** holds for every γ > 0 and ε > 0.
- **R2** holds for every γ > 8, with c₃(γ) = 0.0054(1 − 2^{2−γ/4}).
- **R3.** C₁ is absolute. The "+C₁" comes from the trapping time 1/2 in R2 and from capping a at L². The numerics in §7 suggest that the true half-time is about 0.33L²/γ even when L²/γ ≪ 1 (L = 8, γ = 4096 gives τ_C ≈ 0.0052). So the additive constant is probably an artifact of the proof; I did not try to remove it.
- **R4(b)** uses only (S), γ ≥ 1 and εM₀ ≥ 1.
- **Relation to the paper's prob:twosided** (my reading of the consequences; not part of R1–R4):
  - R4(a) answers its first question affirmatively for data supported in {L/2 ≤ |x| ≤ L}, under (1.6) with B ≥ B₁(c): τ_C ≲ L²/γ + 1, so log γ is not needed when L² < γ log γ.
  - Under the polynomial condition of R4(c) and for L² ≥ Q, R4(c) gives τ_C ≍ L²/Q, with Q = max{γ, log(εM₀)} and constants depending on K.
  - So, within that range, a two-sided bound τ_C ≍ L²/γ holds exactly when log(εM₀) = O(γ). When log(εM₀) ≫ γ, τ_C ≍ L²/log(εM₀) ≪ L²/γ. This includes part of the range εM₀L² ≥ 20πγe^{γ/8}.
- **Literature facts used** (classical; quoted from memory, no web lookup):
  - the GJY hitting-time law;
  - the Krylov–Safonov Harnack inequality;
  - the Yamada–Watanabe theorem;
  - ψ(x) < log x;
  - the Gamma Chernoff bound.

---

## 7. Numerics (evidence only)

All runs used one thread (the thread-count environment variables of the linear-algebra libraries were set to 1), and each took under 10 seconds. The code and logs are in `out/code_blind_G/`.

### N1: trapping for the flat-top flow (`n1_trapping.py` → `n1_output.txt`)

*Method.*
- Radial Fokker–Planck equation for R = |X|, written for the radial mass density m = 2πrρ: m_t = (m_r − V′m)_r with V = log r + H.
- Finite volumes with Scharfetter–Gummel fluxes, so the scheme has the exact discrete equilibrium re^H.
- Implicit Euler in time, and reflecting walls at 0 and R_max.
- Nonuniform grid with cell faces exactly at 1/2, 1 and 2.
- Unit mass started at r = 1.

*Parameters.* The final time U, time step dt and outer wall R_max were:

| γ | U | dt | R_max |
|---:|---:|---:|---:|
| 16 | 40 | 2·10⁻³ | 30 |
| 32 | 40 | 2·10⁻³ | 12 |
| 64 | 40 | 10⁻³ | 8 |
| 256 | 20 | 5·10⁻⁴ | 6 |
| 1024 | 10 | 2.5·10⁻⁴ | 6 |

Mass is conserved to 10⁻¹⁰.

*Results.* Columns: the minimum of P(R_u < 1/2) over 1/2 ≤ u ≤ U; P(R_U < 1/2); the equilibrium mass π(B_{1/2}); the minimum of P(R_u < 2) over all u; and the bound 1 − 2^{2−γ/4} of R2 Step 3.

| γ | min_{1/2≤u≤U} P(R_u<1/2) | P(R_U<1/2) | π(B_{1/2}) | min_u P(R_u<2) | 1 − 2^{2−γ/4} |
|---:|---:|---:|---:|---:|---:|
| 16 | 0.1732 (at u = U) | 0.1732 | 0.1729 | 0.908490 | 0.750000 |
| 32 | 0.2664 (at u = 1/2) | 0.2670 | 0.2670 | 0.998371 | 0.984375 |
| 64 | 0.3256 (at u = 1/2) | 0.3256 | 0.3256 | 0.999997 | 0.999939 |
| 256 | 0.4023 (at u = 1/2) | 0.4023 | 0.4023 | 1.000000 | 1.000000 |
| 1024 | 0.4480 (at u = 1/2) | 0.4480 | 0.4480 | 1.000000 | 1.000000 |

These agree with R2: the true constant is about 0.17 at γ = 16 and grows with γ, and the Step 3 bound holds with room.

### N2: half-time of the nonlinear radial system (`n2_halftime.py`, `n2_runs.py`, `n2_diffusive.py` → `n2_output.txt`, `n2b_output.txt`)

*Method.*
- Scharfetter–Gummel fluxes for ρ₁, with the self-consistent drift ∂_rΦ(r) = −(χ/(2πr))·(mass of ρ₂ inside r).
- Implicit Euler, with the reaction treated implicitly, followed by the update ρ₂ ← ρ₂·exp(−ερ₁Δt).
- η = 1 on B₁, with a C¹ cut-off on [1, 1.05].
- ρ₁(0) has radial mass density proportional to sin² on [L/2, L].
- τ_C is found by linear interpolation of D(t).

*N2a.* Parameters θ = 1, χ = γ, ε = 1, M₀ = 20γ, so that χγ/ε = γ².

| L | γ | τ_C | τ_C·γ/L² | log γ |
|---:|---:|---:|---:|---:|
| 8 | 64 | 0.29733 | 0.297 | 4.16 |
| 8 | 256 | 0.08173 | 0.327 | 5.55 |
| 8 | 1024 | 0.02094 | 0.335 | 6.93 |
| 8 | 4096 | 0.00524 | 0.336 | 8.32 |
| 16 | 64 | 1.08955 | 0.272 | 4.16 |
| 16 | 256 | 0.31071 | 0.311 | 5.55 |
| 16 | 1024 | 0.08080 | 0.323 | 6.93 |
| 16 | 4096 | 0.02033 | 0.325 | 8.32 |

Checks:
- Refining the time step by a factor of 4 changes τ_C by a relative 5·10⁻⁴.
- Strong-reaction variant (ε = γ, M₀ = 20, L = 8): τ_C·γ/L² = 0.359, 0.380 and 0.385 for γ = 64, 256 and 1024.

So τ_C ≈ 0.33L²/γ, with no additive log γ, even far inside L² < γ log γ. This is consistent with R3 and R4(a), and with R1, whose constant 1/2048 is far from sharp.

*N2b: the branch L²/a.* Parameters γ = 64, L = 32, θ = ε = 1, χ = γ and M₀ = 2(γ/ε + θ)e^a. The outer grid was refined to h = 0.005. For comparison, the chemotactic time 0.33L²/γ is 5.28.

| a | τ_C | L²/(4a) | τ_C·a/L² |
|---:|---:|---:|---:|
| 20 | 1.513 | 12.8 | 0.030 |
| 40 | 0.923 | 6.4 | 0.036 |
| 80 | 0.503 | 3.2 | 0.039 |
| 160 | 0.215 | 1.6 | 0.034 |

So τ_C ≍ L²/a once a ≫ γ/8, as in the branch L²/a of R3. The ratio ≈ 1/30, rather than 1/4, fits the mass near r₀ = L/2 arriving first, on the scale (L/2)²/(4a). Caveat: these runs resolve a mass fraction of order e^{−a}, a deep tail, on a lattice. The values are only indicative.

---

## 8. Access disclosure

**Files read.** Only the eight allowed files in `/tmp/n178_blindG/`, listed in the header, plus my own files in `/tmp/n178_blindG/out/`.

**Shell commands run.**
- `ls -la /tmp/n178_blindG/`, `ls -la /tmp/n178_blindG/out/` and `wc -c /tmp/n178_blindG/*`: listing and file sizes of the allowed directory.
- Creation of `out/code_blind_G/`.
- The Python runs of §7, with working directory `/tmp/n178_blindG/out/code_blind_G/`.
- `md5sum` of this report.

No git command was run.

**Text searches.** Searches with the agent's search tool were restricted to `KNRY_source.tex` or `paper_v5_main.tex`, with one exception: a single search for `\label{` patterns over the directory `/tmp/n178_blindG/`, whose matches were only in those two files.

**Text not from the allowed files.** The search tool's output header shows the string `workspace_path="/workspace"`. This is tool metadata, not file content; nothing under `/workspace` was opened, listed or searched. The session preamble, supplied automatically and not opened by me, contained environment metadata: a one-line git status of `/workspace` ("main...origin/main [ahead 1]") and lists of available tools. It has no mathematical content, and I did not act on it.

**Prior passes.** `AUDIT_upto_pass6.md`, `NOTE.md` and `N178_problem_sheet.tex` (all allowed) record the passes up to the sixth. I saw no seventh-pass material: no other reconstruction or audit of R1–R4.

**Web.** Not consulted. The classical facts are quoted from memory, with references.

**Files written.** Only `/tmp/n178_blindG/out/blind_reconstruction_G.md` and files in `/tmp/n178_blindG/out/code_blind_G/`:
- `n1_trapping.py`, `n2_halftime.py`, `n2_runs.py`, `n2_diffusive.py`;
- the logs `n1_output.txt`, `n2_test.txt`, `n2_output.txt`, `n2b_output.txt`.

A `__pycache__` directory that Python created there on import was deleted.
