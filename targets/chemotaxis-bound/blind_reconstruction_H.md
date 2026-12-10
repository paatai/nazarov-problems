# Blind reconstruction H — N178 (sharpness of the chemotactic half-time bound), eighth pass

**Role and level.** Blind reconstructor, **level 1**: I was given the hypotheses and conclusions of R1–R6
(`blind_statements_H.md`) and no proof, write-up or audit of the eighth pass.

**Files read** (read-only; all in `/tmp/n178_blindH/`): `blind_statements_H.md`, `ROLES.md`, `NOTE.md`,
`AUDIT_upto_pass7.md`, `N178_problem_sheet.tex`, `paper_v7_main.tex`, `KNRY_source.tex` (the last by keyword search and by
reading the statements of Theorem 3.3, Lemma 4.1, Propositions 4.2–4.3 and formula (4.11)). Nothing else was read (§7).

**Results of the paper used as black boxes**: listed in §1.2. All are verified results, none is marked (†), and each is used
within its exact hypotheses. **Not used:** Lemma `early`, Proposition `pass`, Proposition `T0` (all marked (†)) and
Remark `gap`(b)–(c) (not results). The first bound of Lemma `early` and the statement of Proposition `T0` (with πθ/2 in
place of 2πθ) are re-proved below as Lemmas G and H, from verified results and the literature.

**Literature** (classical facts only, cited from memory; no web access was used).
[Fr] A. Friedman, *Partial differential equations of parabolic type* (1964), Ch. 1–2.
[LSU] O. A. Ladyzhenskaya, V. A. Solonnikov, N. N. Ural'tseva, *Linear and quasilinear equations of parabolic type* (1968),
Ch. IV §5.
[KS] I. Karatzas, S. E. Shreve, *Brownian motion and stochastic calculus*, 2nd ed., §5.2 and Theorem 5.7.6.
[RY] D. Revuz, M. Yor, *Continuous martingales and Brownian motion*, 3rd ed., Ch. V, IX, XI.
[GJY] A. Göing-Jaeschke, M. Yor, *A survey and some generalizations of Bessel processes*, Bernoulli 9 (2003) 313–349.
[DLMF] NIST Digital Library of Mathematical Functions, §6.2 (the exponential integral E₁).

**Output.** This report, plus scripts and logs in `out/code_blind_H/` (evidence only; one thread; every run under 3 minutes).
No git command was run.

---

## 0. Status

| | Verdict | Constants (absolute) | Extra hypotheses |
|---|---|---|---|
| **R1** | **proved** | γ₁ = 200, c = 1 | none |
| **R2** | **proved** | γ₁ = 10⁴, c = 2, C = 2. In fact D(t+1) − D(t) ≥ 2.07 (1 − e^{−εθ}) M(½,t) / (γ(1 + log 2γ)); for γ ≥ 1000 the same holds with 0.74 in place of 2.07 | none |
| **R3** | **proved** | γ₀ = 1000, C = 8/c₃ (c₃ the constant of Lemma `trap`). The conclusion τ_C ≤ L²/Λ + γ/4 + ½ holds for every Λ > 0 | none |
| **R4** | **proved** | c₀ = 1/1735, C = 8/c₃, B₂(c) = max{B₁(c), 1000, m₀} (m₀ absolute, §3.5) | none |
| **R5** | **proved** | c = 4(1 − 16/γ) ≥ 3.36 for γ ≥ 100 (the proof works for every γ > 16) | none; ρ₂ need only be bounded, measurable and radial |
| **R6** | **proved** | the family γ = χ = B, θ = 1, ε = e^{−N}, M₀ = B²e^N, L = e^{N/2}, N → ∞ | none |

R2 contains the bound (T) of Remark `gap`(b) (Lemma T of the open problem): (T) holds with C = 4 and κ = min{1, c},
and with C = 2 and κ = 1 when εθ ≤ 1 (§4.3).

**Mechanism.** The whole argument rests on a pathwise identity (Lemma B). Along a particle path X of the linear flow of ρ₁,
Itô's formula for the well depth U = Φ(0,·) − Φ gives, because ΔU = χρ₂ and ∇U = −∇Φ,

  χ∫ρ₂(X_s,s)ds = ∫|∇Φ(X_s,s)|²ds + U(X_end) − U(X_start) − ∫∂_sU ds + martingale.

Here ∂_sU ≤ 0, because consumption only makes the well shallower, and U ≥ 0. So the reaction exposure is at least the
accumulated squared field strength, minus the depth of the well below the starting point; that depth is at most γ|x|²/4,
hence at most γ/16 on B_{1/2}. This is the dynamic form of the static identity ∫ρ₂dπ_Φ = χ^{−1}∫|∇Φ|²dπ_Φ (R5).

The accumulated field strength is bounded below by a dynamic Cramér–Rao inequality (Lemma D). The radial balance
d|X|² = (4 − 2μ)ds + martingale forces E∫μ ≈ 2w over a window of length w. The outer field μ ≥ γ/4 on {|x| ≥ 1}, valid up
to τ_C, keeps E∫|X|² ≲ w. Since μ = |X||∇Φ|, this gives E∫|∇Φ|² ≥ (E∫μ)²/E∫|X|² ≳ w.

- **R1.** For windows w ≥ γ/4 the gain ≳ w beats the depth loss γ/16, so the exposure is ≥ w/χ and the reacted fraction is
  ≳ (1 − e^{−εθw})/γ.
- **R2.** For unit windows, the depth loss must be made small first. One waits until the particle comes within γ^{−1/2}
  of the origin, where the depth below it is ≤ ¼. The drift is inward everywhere, so this happens before time ½
  with probability ≳ 1/log γ (comparison with free Brownian motion). From then on the flat-top comparison keeps the second
  moment ≤ m₂* ≈ ½, and Cramér–Rao gives exposure ≳ 1/χ in the remaining half unit of time.

No relaxation estimate and no comparison of ρ₁ with a Gibbs state is used. The slowly varying potential enters only through
the sign ∂_sU ≤ 0 and through the bounds μ ≥ μ_H, which hold up to τ_C.

---

## 1. Setting, notation and standing facts

### 1.1 Notation
(S) is as in `blind_statements_H.md`, and (ρ₁, ρ₂) is the global solution of [KNRY, Thm 3.3], as in the paper, §11.
The radial function ρ₂(·,s) is also written as a function of r = |x|. For s ≥ 0:
- Φ(x,s) := χ(−Δ)^{−1}ρ₂(·,s)(x) = −(χ/2π)∫log|x−y| ρ₂(y,s)dy;
- μ(r,s) := (χ/2π)∫_{B_r}ρ₂(y,s)dy = χ∫_0^r ρ₂(σ,s)σ dσ;
- U(x,s) := Φ(0,s) − Φ(x,s) (the depth of the well below x);
- r₁ := 1/√2; H is the flat-top potential (4.11); μ_H(r) := −rH'(r) = (γ/2)(min{r²,1} − ½)⁺;
  b_H(r) := H'(r) + 1/r = (1 − μ_H(r))/r (paper (eq:Hprime) and (eq:b));
- π_H := e^H dx/∫e^H; m₂*(γ) := ∫|x|²e^H dx / ∫_{|x|≥1/2}e^H dx;
- E₁(z) := ∫_z^∞ e^{−v}dv/v.

"Absolute" means independent of ε, θ, χ, L, M₀, η and ρ₁(·,0), and of γ beyond the stated threshold.

### 1.2 Black boxes (verified results of the paper or the source, used within their hypotheses)
- **(B1)** (S1)–(S5) of the paper (§11), and its weak form (eq:weak) for ψ ∈ C_c^∞(ℝ²×[0,∞)). Hypothesis of
  [KNRY, Thm 3.3]: nonnegative data in L¹ ∩ H^m(ℝ²) with m = 2 > d/2. This holds under (S): θη ∈ C_c^∞ and
  ρ₁(·,0) ∈ L¹ ∩ H².
- **(B2)** [KNRY, (4.2)], used in the paper as (eq:radialdrift) and (eq:driftbounds). For radial, bounded, compactly supported
  ρ₂(·,s): ∂_rΦ(r,s) = −μ(r,s)/r.
- **(B3)** Lemma `rep` (a), (b), (e), (f), for the flat-top flow (eq:SDE) dX = ∇H(X)dt + √2dW.
- **(B4)** Lemma `masscomp`: under (S), for every finite t ≤ τ_C, M(r,t) ≥ ∫_{B_r}P_tρ₁(·,0)dx − D(t).
- **(B5)** Lemma `trap`: for γ ≥ 1000, |z| = 1 and u ≥ ½, φ(u) := P(|X^z_u| < ½) ≥ c₃, with an absolute c₃ ∈ (0,1)
  (flat-top flow).
- **(B6)** §8.1 (`besq`): if |y| = r₀ > 1, then τ₁^y := inf{t : |X^y_t| ≤ 1} (flat-top flow) has the law of T_{1/2}, the
  hitting time of ½ by the squared Bessel process of dimension 2 − 2μ, μ = γ/8, started at r₀²/2.
- **(B7)** Theorem O: under (S), τ_C > L²/(16(ω+4)Λ_A), where
  Λ_A = max{1, γ, 8 min{log⁺(εM₀L²), log⁺(2M₀/θ)}} and ω = ‖η‖₁/π ∈ [1,4].
- **(B8)** Corollary Q(a): under (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c and (1.6) with B ≥ B₁(c),
  τ_C ≤ 4L²/Q + 2, with Q = max{γ, log(εM₀)}.

### 1.3 The potential
**(P1)** For x ≠ 0: ∇Φ(x,s) = −μ(|x|,s) x/|x|², so x·∇Φ = −μ and |∇Φ| = μ/|x|. Also ΔΦ = −χρ₂.
This is (B2); ρ₂(·,s) is radial by (S4).

**(P2)** 0 ≤ μ(r,s) ≤ min{γr²/2, 2γ}; μ is nondecreasing in r and nonincreasing in s; |∇Φ| ≤ γ; ∇Φ(·,s) is γ-Lipschitz.
*Proof.* By (S2), 0 ≤ ρ₂ ≤ θη ≤ θ1_{B₂} and ∂_sρ₂ = −ερ₁ρ₂ ≤ 0. So μ ≤ χθr²/2 and μ ≤ (χ/2π)θ|B₂| = 2γ. Then
|∇Φ| = μ/r ≤ min{γr/2, 2γ/r} ≤ γ. The eigenvalues of D²Φ are ∂_r²Φ = μ/r² − χρ₂ ∈ [−γ, γ/2] and
∂_rΦ/r = −μ/r² ∈ [−γ/2, 0]. ∎

**(P3)** (uses τ_C) For finite s ≤ τ_C and all r ≥ 0, μ(r,s) ≥ μ_H(r). In particular μ(r,s) ≥ γ/4 for r ≥ 1.
*Proof* (as in the proof of Lemma `masscomp`). By (S5), D(s) ≤ πθ/2 for s ≤ τ_C. Since θη − ρ₂(·,s) ≥ 0 and
η ≥ χ_{B₁}, we get ∫_{B_r}ρ₂(·,s) ≥ θ∫_{B_r}η − D(s) ≥ πθ(min{r²,1} − ½). Also μ ≥ 0. ∎

**(P4)** (regularity) Fix T < ∞ and α ∈ (0,1). Since ρ₁ ∈ C([0,∞); H²) and H²(ℝ²) ⊂ C_b^{0,α}, ρ₁ is bounded and jointly
continuous on ℝ²×[0,T], and α-Hölder in x uniformly in s ≤ T. By (S5), ρ₂ = θη exp(−ε∫_0^sρ₁) is jointly continuous,
α-Hölder in x uniformly in s ≤ T, and C¹ in s with ∂_sρ₂ = −ερ₁ρ₂.

Consequently:
- ∂_sμ(r,s) = −εχ∫_0^r ρ₁ρ₂σdσ ∈ [−εχθ‖ρ₁‖_∞ min{r²/2, 2}, 0];
- ∂_sΦ = −εχ(−Δ)^{−1}(ρ₁ρ₂) is continuous;
- D²Φ is continuous on ℝ²×[0,∞), with D²Φ(0,s) = −(χρ₂(0,s)/2)I, because μ(r,s)/r² → χρ₂(0,s)/2 as r → 0;
- |∂_s∇Φ| = |∂_sμ|/r ≤ εχθ‖ρ₁‖_{L^∞(ℝ²×[0,T])} on ℝ²×[0,T].

So Φ ∈ C^{2,1}(ℝ²×[0,∞)), and ∇Φ is Lipschitz in x and in s on ℝ²×[0,T].

**(P5)** U(x,s) = ∫_0^{|x|} μ(ρ,s)dρ/ρ belongs to C^{2,1}, with ∇U = −∇Φ, ΔU = χρ₂ and 0 ≤ U(x,s) ≤ γ|x|²/4 (by (P2)).
Moreover ∂_sU(x,s) = ∫_0^{|x|} ∂_sμ(ρ,s)dρ/ρ ≤ 0 (by (P4)).

### 1.4 The particle process
For t ≥ 0 and y ∈ ℝ², let X = X^{t,y} solve dX_s = ∇Φ(X_s,s)ds + √2 dW_s for s ≥ t, with X_t = y, where W is a planar
Brownian motion with filtration (F_s).
- By (P2) and (P4) the drift is bounded, continuous and γ-Lipschitz in x. So there is a pathwise unique strong solution
  [KS, Thm 5.2.5 and 5.2.9], and (X^{t,y}) is a strong Markov family.
- By Girsanov's theorem (bounded drift; Novikov's condition holds), the law of X on [t,T] is equivalent to that of
  y + √2W. Hence for y ≠ 0, a.s. X_s ≠ 0 for all s ≥ t [RY, Ch. V].
- By Itô's formula and Lévy's characterization, R := |X| satisfies

  (1.1) dR_s = b(R_s,s)ds + √2 dβ_s,  b(r,s) := (1 − μ(r,s))/r,  β := ∫_t^· |X_u|^{−1}X_u·dW_u (a standard BM).

  This is the time-dependent analogue of Lemma `rep`(f).
- The killing functional is A^{t,y}_T := ε∫_t^T ρ₂(X_s,s)ds ∈ [0, εθ(T−t)].

---

## 2. Lemmas

### Lemma A (Feynman–Kac representation of the consumption)
Assume (S) and let 0 ≤ t < T < ∞. For every bounded Borel f on ℝ²,

 (A.1) ∫f(x)ρ₁(x,T)dx = ∫ρ₁(y,t) E[f(X^{t,y}_T) e^{−A^{t,y}_T}] dy,

 (A.2) D(T) − D(t) = ∫ρ₁(y,t) E[1 − e^{−A^{t,y}_T}] dy ≥ ∫_{B_{1/2}} ρ₁(y,t) E[1 − e^{−A^{t,y}_T}] dy.

*Proof.*

(i) *Backward problem.* Let f ∈ C_c^∞(ℝ²) and L_s := Δ + ∇Φ(·,s)·∇ − ερ₂(·,s). The diffusion matrix is the identity. By
(P2) and (P4), the coefficients are bounded and α-Hölder in (x,s) for the parabolic metric on ℝ²×[0,T]: ∇Φ is Lipschitz
in x and in s, and ρ₂ is α-Hölder in x and Lipschitz in s. By Schauder theory for the Cauchy problem [LSU, Ch. IV, §5]
(see also [Fr, Ch. 1]), the problem ∂_sv + L_sv = 0 on ℝ²×[t,T), v(·,T) = f, has a solution v such that v, ∇v, D²v and
∂_sv are bounded and continuous on ℝ²×[t,T].

(ii) *Feynman–Kac.* Let A_s := ε∫_t^s ρ₂(X_u,u)du. Itô's formula gives
d(v(X_s,s)e^{−A_s}) = √2 e^{−A_s}∇v(X_s,s)·dW_s. Since ∇v is bounded this is a martingale, so
v(y,t) = E[f(X^{t,y}_T)e^{−A^{t,y}_T}] [KS, Thm 5.7.6].

(iii) *Duality.* The weak form (eq:weak) holds for ψ ∈ C_c^∞(ℝ²×[0,∞)); subtracting it at two times gives the identity
between t' and T'.
- *Mollification.* For ψ ∈ C^{2,1}(ℝ²×[t,T]) with compact support in x and t < t' < T' < T, mollify ψ in (x,s). The
  mollified functions converge to ψ together with ∂_sψ, ∇ψ, D²ψ, uniformly on ℝ²×[t',T'], so the identity holds for ψ
  between t' and T'. Let t' ↓ t and T' ↑ T, using ρ₁ ∈ C([0,∞); L¹) and the continuity of ψ.
- *Cutoffs.* Apply this to ψζ(·/n) with ψ, ∇ψ, D²ψ, ∂_sψ bounded and continuous, exactly as in the paper's proof of Lemma
  `lyap`. The terms containing derivatives of ζ(·/n) are bounded by Cn^{−1}ρ₁, and sup_s‖ρ₁(s)‖₁ ≤ M₀.

This gives, for such ψ,
∫ρ₁(T)ψ(T) − ∫ρ₁(t)ψ(t) = ∫_t^T∫ρ₁(∂_sψ + Δψ + ∇Φ·∇ψ − ερ₂ψ).
With ψ = v the integrand vanishes, so ∫ρ₁(T)f = ∫ρ₁(t)v(·,t), which is (A.1) for f ∈ C_c^∞.

(iv) *Extension to bounded Borel f.* Both sides of (A.1) are integrals of f against finite nonnegative Borel measures, and
they agree on C_c^∞. Hence they agree for all bounded Borel f.

(v) *Proof of (A.2).* Take f ≡ 1 and use D(T) − D(t) = ‖ρ₁(t)‖₁ − ‖ρ₁(T)‖₁ (S5); the integrand is nonnegative. ∎

### Lemma B (pathwise reaction identity; no restriction to [0, τ_C])
Let t ≥ 0, y ∈ ℝ², X = X^{t,y}, let T ≥ t be finite, and let σ be a stopping time with t ≤ σ ≤ T. Then, a.s.,

 (B.1) χ∫_σ^T ρ₂(X_s,s)ds = ∫_σ^T|∇Φ(X_s,s)|²ds + U(X_T,T) − U(X_σ,σ) − ∫_σ^T ∂_sU(X_s,s)ds
                 + √2∫_σ^T ∇Φ(X_s,s)·dW_s,

and consequently

 (B.2) χ E[∫_σ^T ρ₂(X_s,s)ds | F_σ] ≥ E[∫_σ^T |∇Φ(X_s,s)|²ds | F_σ] − U(X_σ,σ)
                    ≥ E[∫_σ^T |∇Φ(X_s,s)|²ds | F_σ] − γ|X_σ|²/4.

*Proof.* U ∈ C^{2,1} by (P5), and the generator of X is ∂_s + Δ + ∇Φ·∇. Itô's formula gives
dU(X_s,s) = (∂_sU + ΔU + ∇Φ·∇U)ds + √2∇U·dW = (∂_sU + χρ₂ − |∇Φ|²)ds − √2∇Φ·dW.
Integrating from σ to T gives (B.1).

For (B.2), take conditional expectations. The stochastic integral has zero conditional mean because |∇Φ| ≤ γ.
Also U(X_T,T) ≥ 0, −∂_sU ≥ 0 and U(X_σ,σ) ≤ γ|X_σ|²/4, all by (P5). ∎

### Lemma C (second moments)
Let t ≥ 0, y ∈ ℝ², X = X^{t,y}.

(a) For a finite T ≥ t and a stopping time t ≤ σ ≤ T:
 2E[∫_σ^T μ(|X_s|,s)ds | F_σ] = 4(T − σ) + |X_σ|² − E[|X_T|² | F_σ].

(b) (uses τ_C) If γ > 16, |y| ≤ ½ and T ≤ τ_C (T finite), then
 E∫_t^T |X_s|²ds ≤ (T − t)γ/(γ − 16) + 1/(16(γ − 16)).

*Proof.*

(a) By (P1), d|X|² = (4 + 2X·∇Φ)ds + 2√2X·dW = (4 − 2μ)ds + 2√2X·dW. All moments of X are finite (bounded drift), so the
stochastic integral from σ has zero conditional mean.

(b) Since L|x|⁴ = ∇Φ·4|x|²x + Δ|x|⁴ = −4|x|²μ + 16|x|², Itô's formula gives d|X|⁴ = 4|X|²(4 − μ)ds + martingale.
Hence E∫_t^T 4|X|²(μ − 4)ds = |y|⁴ − E|X_T|⁴ ≤ 1/16.
For s ≤ T ≤ τ_C, (P3) gives μ ≥ γ/4 on {|X_s| ≥ 1}, so 4|X|²(μ − 4) ≥ (γ − 16)|X|²1_{|X|≥1} − 16·1_{|X|<1}.
Therefore (γ − 16)E∫_t^T|X|²1_{|X|≥1} ≤ 1/16 + 16(T − t), and
E∫_t^T|X|² ≤ (T − t) + (1/16 + 16(T − t))/(γ − 16), which is the claim. ∎

### Lemma D (dynamic Cramér–Rao inequality)
For a finite T and a stopping time σ ≤ T,
 (E[∫_σ^T μ(|X_s|,s)ds | F_σ])² ≤ E[∫_σ^T |X_s|²ds | F_σ] · E[∫_σ^T |∇Φ(X_s,s)|²ds | F_σ].

*Proof.* μ(|x|,s) = |x||∇Φ(x,s)| by (P1); apply the conditional Cauchy–Schwarz inequality on Ω×[σ,T]. ∎

### Lemma E (radial comparisons and flat-top confinement)
Let t ≥ 0, y ≠ 0, X = X^{t,y}, R = |X|, and β as in (1.1).

(a) Let R⁰ solve dR⁰ = ds/R⁰ + √2dβ for s ≥ t, with R⁰_t = |y|. Then R⁰ exists for all s ≥ t and has the law of
(|y + √2W'_{s−t}|)_{s≥t} for a planar BM W'. Moreover R_s ≤ R⁰_s for all s ≥ t.

(b) (uses τ_C) Let T ≤ τ_C be finite and σ a stopping time with t ≤ σ ≤ T. Let R^H solve dR^H = b_H(R^H)ds + √2dβ on
[σ,∞), with R^H_σ = R_σ. Then R_s ≤ R^H_s on [σ,T]. Moreover, for every s ∈ [t,T],
 E[R_s² 1_{σ≤s} | F_σ] ≤ m₂*(γ) 1_{σ≤s} on the event {R_σ ≤ ½},
and, for γ > 16,
 m₂*(γ) ≤ ½ + 4√(8π/(3γ)) + 32(2/e)^{γ/8}/(γ − 16)  (≤ 0.6158 for γ ≥ 10⁴, ≤ 0.8662 for γ ≥ 1000).

*Proof.*

(a) *Existence and law.* The drift 1/r is locally Lipschitz on (0,∞), so a unique strong solution exists up to the exit time
ζ from (0,∞). By Itô's formula, |y + √2W'| solves the same equation, and it never leaves (0,∞) because planar Brownian
motion does not hit points [RY, Ch. V]. Pathwise uniqueness gives uniqueness in law up to the exit time, by the
Yamada–Watanabe argument; hence ζ = ∞ a.s., and R⁰ has the stated law.

*Comparison.* Δ := R − R⁰ is C¹ (the martingale parts cancel and the drifts are continuous along the paths), with
Δ(t) = 0 and Δ' = b(R,s) − 1/R⁰ ≤ 1/R − 1/R⁰. Suppose Δ(s₁) > 0 for some s₁, and let s₀ := sup{s ≤ s₁ : Δ(s) ≤ 0}.
Then Δ > 0 on (s₀,s₁], hence Δ' < 0 there, and Δ(s₁) = ∫_{s₀}^{s₁}Δ' < 0, a contradiction.

(b) *Comparison.* For s ≤ T ≤ τ_C, (P3) gives b(r,s) ≤ b_H(r). The function b_H is continuous on (0,∞) and Lipschitz on
compact subintervals. R^H exists for all times and stays positive: after σ it is driven by the BM β_{σ+·} − β_σ, and by
Lemma `rep`(f) and pathwise uniqueness it has the law of the radial part of the flat-top flow started at radius R_σ.
On [σ,T], Δ := R − R^H is C¹, with Δ(σ) = 0 and Δ' ≤ b_H(R) − b_H(R^H). Both paths lie in a random compact K ⊂ (0,∞),
on which b_H has a Lipschitz constant ℓ_K. So d(Δ⁺)²/ds ≤ 2ℓ_K(Δ⁺)², and Δ⁺ ≡ 0 by Gronwall's inequality.

*Invariance.* Since γ > 8, e^H ∈ L¹ and ∇e^H = e^H∇H. So e^H is a stationary nonnegative distributional solution of (5.1)
in C([0,∞); L¹), and by Lemma `rep`(b), ∫e^{H(x)}P(X^{H,x}_u ∈ A)dx = ∫_A e^H for all Borel A and u ≥ 0 (this is the
argument of Step 2 of the proof of Lemma `trap`). Write P_r for the law of R^H started at r. By Lemma `rep`(e),(f), the law
of |X^{H,x}| is P_{|x|}. Hence the radial marginal π^ρ of π_H is invariant: ∫P_r(R^H_u ∈ ·)π^ρ(dr) = π^ρ.

*Monotone coupling.* Solutions of the R^H equation driven by the same BM from r ≤ r' stay ordered (same Gronwall argument).
So E_r[(R^H_u)²] ≤ E_{r'}[(R^H_u)²] for r ≤ ½ ≤ r'. Averaging over r' ~ π^ρ(· | [½,∞)) and using invariance,
E_r[(R^H_u)²] ≤ π^ρ([½,∞))^{−1}∫E_{r'}[(R^H_u)²]π^ρ(dr') = π^ρ([½,∞))^{−1}∫r'²π^ρ(dr') = m₂*.

*Conditioning.* Given F_σ, (R^H_{σ+u})_{u≥0} is the strong solution from R_σ driven by β_{σ+·} − β_σ, a BM independent of
F_σ. So E[(R^H_s)²1_{σ≤s} | F_σ] = 1_{σ≤s} E_r[(R^H_u)²]|_{r=R_σ, u=s−σ} ≤ m₂* on {R_σ ≤ ½}. Combine this with
R_s ≤ R^H_s.

*The bound on m₂\*.* By (4.11), e^{H−H(0)} = 1 on B_{r₁}. On [r₁,1], H − H(0) = (γ/4)h with h(r) = log(√2r) + ½ − r²,
h(r₁) = h'(r₁) = 0 and h'' ≤ −3, so h ≤ −(3/2)(r − r₁)². For |x| ≥ 1, e^{H−H(0)} = (2/e)^{γ/8}|x|^{−γ/4}. Hence
- ∫_{|x|≥1/2} e^{H−H(0)} ≥ π(r₁² − ¼) = π/4;
- ∫|x|²e^{H−H(0)} ≤ π/8 + 2π∫_{r₁}^∞ e^{−3γ(r−r₁)²/8}dr + 2π(2/e)^{γ/8}∫_1^∞ r^{3−γ/4}dr
  ≤ π/8 + π√(8π/(3γ)) + 8π(2/e)^{γ/8}/(γ − 16).
Dividing gives the bound. The numerical values are in `constants.out`. ∎

### Lemma F (small-ball hitting for planar Brownian motion)
Let W be a planar BM, |x| ≤ ½ and 0 < δ ≤ 1. Then
 P(min_{0≤u≤½} |x + √2W_u| ≤ δ) ≥ E₁((|x| + δ)²/2) / (1 + log(2/δ²)).
For δ ≤ 0.01 the right side is ≥ E₁(0.51²/2)/(1 + log(2/δ²)) ≥ 1.588/(1 + log(2/δ²)), since E₁(0.13005) = 1.5886.

*Proof.* If |x| ≤ δ there is nothing to prove. Otherwise let O := ∫_0^{1/2} 1_{|x+√2W_u|≤δ}du and
S := inf{u : |x + √2W_u| ≤ δ}. Then O > 0 only if S ≤ ½.
- *Lower bound for E O.* The density of x + √2W_u is (4πu)^{−1}e^{−|z−x|²/(4u)}. For |z| ≤ δ it is at least
  (4πu)^{−1}e^{−a/u} with a := (|x|+δ)²/4. So E O ≥ ∫_0^{1/2}(δ²/(4u))e^{−a/u}du = (δ²/4)E₁(2a).
- *Upper bound given a hit.* By the strong Markov property at S, E O ≤ P(S ≤ ½) sup_{|z|=δ}E∫_0^{1/2}1_{|z+√2W_u|≤δ}du.
  The density bound (4πu)^{−1} gives sup ≤ ∫_0^{1/2}min{1, δ²/(4u)}du = (δ²/4)(1 + log(2/δ²)).
Dividing the two bounds gives the claim. E₁ is decreasing, and E₁(0.13005) is from [DLMF §6.2]; `constants.out`
evaluates it as 1.58856. ∎

### Lemma G (arrival at the unit circle; the first bound of Lemma `early`, re-proved)
For γ ≥ 8, |y| > 1 and s > 0 (flat-top flow), P(τ₁^y ≤ s) ≥ e^{−|y|²/(4s)}.

*Proof.* By (B6), τ₁^y has the law of T_{1/2} for the squared Bessel process Y of dimension δ = 2 − 2μ ≤ 0 (μ = γ/8 ≥ 1)
started at |y|²/2 > ½. By continuity of Y, T_{1/2} ≤ T₀. By [GJY] (the law of T₀ for squared Bessel processes of dimension
δ < 2 started at x > 0: T₀ =_d x/(2G_{1−δ/2})), T₀ has the law of |y|²/(4G_μ), with G_μ ~ Gamma(μ,1). Since μ ≥ 1, G_μ
stochastically dominates an Exp(1) variable. Hence P(τ₁^y ≤ s) ≥ P(G_μ ≥ |y|²/(4s)) ≥ e^{−|y|²/(4s)}. ∎

### Lemma H (trapped mass; the statement of Proposition `T0`, re-proved)
Assume (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L} and γ ≥ 1000. Then for every finite t ∈ (½, τ_C],
 M(½,t) ≥ c₃M₀ exp(−L²/(4(t − ½))) − πθ/2.

*Proof.* By (B4) at time t, M(½,t) ≥ ∫_{B_{1/2}}P_tρ₁(·,0) − D(t) ≥ ∫_{B_{1/2}}P_tρ₁(·,0) − πθ/2. By Lemma `rep`(b),
∫_{B_{1/2}}P_tρ₁(·,0) = ∫ρ₁(y,0)P(|X^y_t| < ½)dy.

For y in the support, |y| ≥ L/2 ≥ 4 > 1 and |X^y_{τ₁^y}| = 1. By the strong Markov property at τ₁^y (Lemma `rep`(a)), by
Lemma `rep`(e) (φ does not depend on the point of the unit circle), and by (B5) with u = t − τ₁^y ≥ ½ on
{τ₁^y ≤ t − ½},
P(|X^y_t| < ½) ≥ E[1_{τ₁^y ≤ t−1/2} φ(t − τ₁^y)] ≥ c₃P(τ₁^y ≤ t − ½).
This is the step "arrival and trapping" of the proof of Theorem P. Lemma G with s = t − ½ and |y| ≤ L finishes the
proof. ∎

---

## 3. Proofs of R1–R6 (in logical order)

### 3.1 R5 (static bound): proved, with c = 4(1 − 16/γ)
Let γ > 16, and let ρ₂ be radial, bounded and measurable, with 0 ≤ ρ₂ ≤ θη and ∫(θη − ρ₂) ≤ πθ/2. Let
Φ = χ(−Δ)^{−1}ρ₂ and μ(r) := (χ/2π)∫_{B_r}ρ₂.

*Properties of Φ and μ.* By [KNRY, (4.2)], Φ' = −μ/r, with μ Lipschitz and μ' = χrρ₂ a.e. Also:
- μ ≤ γr²/2;
- μ(r) ≥ γ/4 for r ≥ 1, because ∫_{B_r}ρ₂ ≥ θ∫_{B_r}η − πθ/2 ≥ πθ/2;
- μ ≡ κ := (χ/2π)‖ρ₂‖₁ ≥ γ/4 > 4 for r ≥ 2.
So e^{Φ(r)} = e^{Φ(2)}(r/2)^{−κ} for r ≥ 2, π_Φ is a probability measure, and E_π|X|^p < ∞ for p < κ − 2.

*Three identities.* Integrate by parts radially on (0,R) and let R → ∞; the boundary terms are O(R^{4−κ}) → 0.
1. (rΦ')' = −χρ₂r a.e. Hence χ∫_0^R ρ₂e^Φ r dr = μ(R)e^{Φ(R)} + ∫_0^R rΦ'²e^Φ dr, so
   **χ∫ρ₂dπ_Φ = E_π|∇Φ|²**.
2. (r²e^Φ)' = 2re^Φ − rμe^Φ, so **E_πμ = 2**.
3. (r⁴e^Φ)' = 4r³e^Φ − r³μe^Φ, so **E_π[μ|X|²] = 4E_π|X|²**.

*Conclusion.* From identity 3 and μ ≥ γ/4 on {|x| ≥ 1}, 4E_π|X|² ≥ (γ/4)E_π[|X|²1_{|X|≥1}]. Hence
E_π|X|² ≤ 1 + (16/γ)E_π|X|², that is, E_π|X|² ≤ γ/(γ − 16). By Cauchy–Schwarz and μ = |X||∇Φ|,
2 = E_πμ ≤ (E_π|X|²)^{1/2}(E_π|∇Φ|²)^{1/2}. Therefore

 ∫ρ₂ dπ_Φ = χ^{−1}E_π|∇Φ|² ≥ 4(1 − 16/γ)/χ = 4(1 − 16/γ)θ/γ ≥ 3.36 θ/γ for γ ≥ 100. ∎

Numerically (`static_R5.out`), the smallest value of γ∫ρ₂dπ_Φ/θ found is about 20.0, 36.6 and 43.7 for γ = 100, 10³ and
10⁴, i.e. about (4.3–5.6)·log γ, attained near a partially eaten core. The identity in item 1 holds to relative error ≤ 10⁻⁴.

### 3.2 R1 (long windows): proved, with γ₁ = 200 and c = 1
Let γ ≥ 200, t ≥ 0, w ≥ γ/4 and t + w ≤ τ_C. If M(½,t) = 0 there is nothing to prove. Otherwise let
ν := ρ₁(·,t)1_{B_{1/2}}/M(½,t), a probability density on B_{1/2}, and E_ν := ∫ν(y)E[ · ^{t,y}]dy.

*Step 1 (reduction to the exposure).* By concavity, 1 − e^{−a} ≥ (a/a₀)(1 − e^{−a₀}) for 0 ≤ a ≤ a₀. Apply this with
a₀ := εθw ≥ A^{t,y}_{t+w}. By (A.2),
 D(t+w) − D(t) ≥ M(½,t) · ((1 − e^{−εθw})/(εθw)) · ε E_ν∫_t^{t+w}ρ₂(X_s,s)ds.
So it suffices to show **χE_ν∫_t^{t+w}ρ₂ ≥ w**: then D(t+w) − D(t) ≥ (1/γ)(1 − e^{−εθw})M(½,t).

*Step 2 (moments and the choice of w').* Let K := γ/(γ − 16) ≤ 1.08696 and d₀ := 1/(16(γ − 16)) ≤ 3.4·10⁻⁴. By Lemma C(b)
(T = t + w ≤ τ_C, integrated over ν), E_ν∫_t^{t+w}|X|² ≤ Kw + d₀. The map v ↦ E_ν|X_{t+v}|² is continuous, so there is
w' ∈ [w/2, w] with
E_ν|X_{t+w'}|² ≤ (2/w)∫_{w/2}^w E_ν|X_{t+v}|²dv ≤ 2K + 2d₀/w ≤ 2.174.

*Step 3 (Cramér–Rao).* By Lemma C(a) with σ = t and T = t + w', dropping E_ν|X_t|² ≥ 0:
E_ν∫_t^{t+w'}μ ≥ 2w' − 1.087. By Lemma C(b), E_ν∫_t^{t+w'}|X|² ≤ Kw' + d₀. By Lemma D (under P_ν),
 E_ν∫_t^{t+w'}|∇Φ|² ≥ (2w' − 1.087)²/(Kw' + d₀) = w'(2 − 1.087/w')²/(K + d₀/w') ≥ 3.52 w'.
The last step uses that (2 − 1.087/w')²/(K + d₀/w') is increasing in w', and w' ≥ γ/8 ≥ 25.

*Step 4 (identity).* By Lemma B with σ = t and T = t + w', and since U(x,t) ≤ γ|x|²/4 ≤ γ/16 ≤ w/4 on B_{1/2}:
 χE_ν∫_t^{t+w}ρ₂ ≥ χE_ν∫_t^{t+w'}ρ₂ ≥ 3.52w' − w/4 ≥ 1.76w − 0.25w ≥ w. ∎

All times used are ≤ t + w ≤ τ_C, which is where (P3) enters, through Lemma C(b). The arithmetic is checked in
`constants.out`: the margin is 1.51w for γ = 200 and grows with γ.

### 3.3 R2 (unit windows; Lemma T): proved, with γ₁ = 10⁴, c = 2 and C = 2
Let γ ≥ 10⁴, t ≥ 0 and t + 1 ≤ τ_C, and let ν be as in §3.2; ν gives no mass to {0}. Put δ := γ^{−1/2} ≤ 0.01. For
y ∈ B_{1/2}∖{0}, let X = X^{t,y}, R = |X|, σ := inf{s ≥ t : R_s ≤ δ} ∧ (t + ½) and G := {R_σ ≤ δ} ∈ F_σ.

*Step 1 (getting close to the centre).* By Lemma E(a), R ≤ R⁰, and R⁰ has the law of |y + √2W'|. So by Lemma F,
 P(G) ≥ P(min_{u≤1/2}|y + √2W'_u| ≤ δ) ≥ 1.588/(1 + log 2γ).

*Step 2 (exposure after σ).* On G, σ ≤ t + ½, R_σ ≤ δ ≤ ½, and ℓ := t + 1 − σ ∈ [½, 1]. By Lemma E(b) with
T = t + 1 ≤ τ_C, and by conditional Fubini, on G:
- E[∫_σ^{t+1}R_s²ds | F_σ] ≤ m₂*ℓ and E[R_{t+1}² | F_σ] ≤ m₂*, with m₂* ≤ 0.6158;
- by Lemma C(a), E[∫_σ^{t+1}μ | F_σ] ≥ 2ℓ − m₂*/2 > 0;
- by Lemma D, E[∫_σ^{t+1}|∇Φ|² | F_σ] ≥ (2ℓ − m₂*/2)²/(m₂*ℓ) ≥ (1 − m₂*/2)²/(m₂*/2) ≥ 1.554. The middle expression is
  increasing in ℓ, so the minimum is at ℓ = ½;
- by Lemma B from σ, with γR_σ²/4 ≤ γδ²/4 = ¼: χE[∫_σ^{t+1}ρ₂ | F_σ] ≥ 1.554 − 0.25 = 1.304.

*Step 3 (conclusion).* χE∫_t^{t+1}ρ₂(X_s,s)ds ≥ χE[1_G∫_σ^{t+1}ρ₂] ≥ 1.304 P(G) ≥ 2.07/(1 + log 2γ).
Integrating over y ~ ν and arguing as in Step 1 of §3.2 with w = 1,
 D(t+1) − D(t) ≥ [2.07/(γ(1 + log 2γ))] (1 − e^{−εθ}) M(½,t) ≥ 2γ^{−2}(1 − e^{−εθ}) M(½,t),
since 1 + log 2γ ≤ γ. ∎

*Variant for γ ≥ 1000.* The same proof applies. Lemma F holds for δ ≤ 1 with E₁((½ + γ^{−1/2})²/2) ≥ E₁(0.1414) ≥ 1.515,
and m₂* ≤ 0.8662, so the Cramér–Rao bound is ≥ 0.742 and the exposure after σ is ≥ 0.492/χ. This gives
D(t+1) − D(t) ≥ [0.74/(γ(1 + log 2γ))](1 − e^{−εθ})M(½,t) for γ ≥ 1000, since 0.492·1.515 ≥ 0.74; the bounds are monotone
in γ.

### 3.4 R3 (upper bound in the gap regime): proved, with γ₀ = 1000 and C = C₃ := 8/c₃
Let γ ≥ 1000 and Λ := m − log(C₃γ) > 0; the statement assumes Λ ≥ 1, but Λ > 0 suffices. Put T := L²/Λ, t₀ := T/2 + ½
and W := T/2 + γ/4. Suppose, for contradiction, that τ_C > t₀ + W. Note that e^m = C₃γe^Λ, and both εM₀L² and M₀/θ are
≥ e^m.

*Trapped mass.* By Lemma H at t₀ (finite, > ½, ≤ τ_C), with L²/(4(t₀ − ½)) = Λ/2,
M(½,t₀) ≥ c₃M₀e^{−Λ/2} − πθ/2. Since c₃M₀e^{−Λ/2} ≥ c₃C₃γθe^{Λ/2} = 8γθe^{Λ/2} ≥ πθ, this gives
M(½,t₀) ≥ (c₃/2)M₀e^{−Λ/2}.

*Reaction.* W ≥ γ/4 and t₀ + W < τ_C, so R1 (c = 1) gives
 πθ/2 > D(t₀ + W) − D(t₀) ≥ γ^{−1}(1 − e^{−εθW})(c₃/2)M₀e^{−Λ/2}.
- *Case εθW ≥ 1.* The right side is ≥ γ^{−1}(1 − e^{−1})(c₃/2)C₃γθe^{Λ/2} = 4(1 − e^{−1})θe^{Λ/2} ≥ 2.52θ > πθ/2.
- *Case εθW < 1.* Here 1 − e^{−εθW} ≥ (1 − e^{−1})εθW ≥ 0.632εθL²/(2Λ). So the right side is
  ≥ 0.158c₃θ εM₀L² e^{−Λ/2}/(γΛ) ≥ 0.158c₃C₃θ e^{Λ/2}/Λ ≥ 0.158·8·(e/2)θ = 1.718θ > πθ/2, using min_{Λ>0} e^{Λ/2}/Λ = e/2.

Both cases are contradictions. Hence τ_C ≤ t₀ + W = L²/Λ + γ/4 + ½ ≤ L²/Λ + γ/4 + C. ∎

The times used are t₀ ≤ τ_C (Lemma H, through (B4)) and the window [t₀, t₀ + W] ⊂ [0, τ_C) (R1).

### 3.5 R4 (two-sided formula): proved, with c₀ = 1/1735 and C = C₃ = 8/c₃
Let m₀ ≥ 1 be the least number such that log(C₃m) ≤ m/2 for all m ≥ m₀ (absolute; it exists by concavity), and let
B₂(c) := max{B₁(c), 1000, m₀}. Assume the hypotheses of R4. By (1.6), γ ≥ B, εM₀ ≥ Bγ ≥ 1 and M₀/θ ≥ B ≥ 1, so m ≥ 0
and Q* = max{γ, m} ≥ γ ≥ 1000.

*Lower bound.* We have log⁺(εM₀L²) = log(εM₀L²) and log⁺(2M₀/θ) ≤ log 2 + log(M₀/θ), so
Λ_A ≤ max{1, γ, 8(m + log 2)} ≤ (8 + 8 log 2)Q* ≤ 13.55Q*. With ω ≤ 4, (B7) gives
τ_C > L²/(128·13.55·Q*) ≥ L²/(1735Q*).

*Upper bound.*
1. *m ≤ γ.* Then Q* = γ ≤ Q, and (B8) gives τ_C ≤ 4L²/Q + 2 ≤ 4L²/Q* + 2.
2. *m > γ and log(εM₀) ≥ m/2.* Then Q ≥ m/2 = Q*/2, and (B8) gives τ_C ≤ 8L²/Q* + 2.
3. *m > γ and log(εM₀) < m/2.* Since m ≤ log(εM₀) + 2 log L, we get L² > e^{m/2} > m²/4 (e^x > x² for x > 0), so
   m/4 < L²/m. Since m > γ ≥ m₀, log(C₃γ) < log(C₃m) ≤ m/2, so Λ ≥ m/2 ≥ 1. R3 (γ ≥ 1000) gives
   τ_C ≤ 2L²/m + γ/4 + C₃ ≤ 2L²/m + m/4 + C₃ ≤ 3L²/Q* + C₃.

Since C₃ ≥ 8, in all cases τ_C ≤ C₃(L²/Q* + 1). ∎

### 3.6 R6 (failure of the source's formula): proved
Let c = 1, fix B ≥ B₂(1), and let γ = χ = B, θ = 1, ε = e^{−N}, M₀ = B²e^N and L = e^{N/2}, with N ≥ 5 (so L ≥ 8).
Take any admissible η and ρ₁(x,0) := M₀ψ(|x|/L)/(L²∫ψ(|z|)dz), with 0 ≤ ψ ∈ C_c^∞((½,1)), ψ ≢ 0.
- *Hypotheses.* (S) and supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L} hold. (1.6) holds: M₀ε/γ = B, γ = B, M₀/θ = B²e^N ≥ B.
  Also χγ/ε = B²e^N ≥ 1.
- *Upper bound.* m = log min{B²e^N, B²e^N} = N + 2 log B, and Λ = N + log(B/C₃) ≥ 1 for large N. R3 gives
  τ_C ≤ e^N/(N + log(B/C₃)) + B/4 + C₃.
- *Conclusion.* max{γ, log(εM₀)} = max{B, 2 log B} = B, so
  τ_C·max{γ, log εM₀}/L² ≤ B/(N + log(B/C₃)) + (B/4 + C₃)B e^{−N} → 0 as N → ∞. ∎

By R4, in this family τ_C ≍ L²/Q* = e^N/(N + 2 log B), whereas (1.7) gives e^N/B + log B. The same holds with γ → ∞
slowly, e.g. γ = χ = max{B₂(1), N^{1/2}} with the other parameters as above; the ratio is then O(N^{−1/2}).

---

## 4. Remarks

**4.1 What is new relative to the paper's discussion.** Remark `gap`(d) suggested that the trapped mass must be compared
with the Gibbs state of the current potential, which would need a quantitative relaxation estimate in a slowly varying
potential together with a static bound. The present proof avoids both:
- The static identity of R5 has a pathwise dynamic version (Lemma B), in which the time dependence of the potential enters
  only through −∫∂_sU ≥ 0. This sign holds because consumption only decreases μ.
- The static Cramér–Rao inequality has a dynamic version (Lemma D), for which the needed moments come from μ ≥ μ_H up to
  τ_C (Lemmas C and E).

**4.2 Losses.** The proved exposure rates are 1/χ = θ/γ per unit time for long windows (R1) and ≳ θ/(γ log γ) for unit
windows (R2). The numerics suggest the true minimal rate is ≈ 5θ log γ/γ (static minimum of R5; Monte Carlo exposures in
§5). The factor 1/log γ in R2 is an artifact of the small-ball step. The term γ/4 in R3 comes from the window w ≥ γ/4 of
R1, which is needed to absorb the well depth γ/16. Constants were not optimized (owner directive).

**4.3 Relation to (T) of Remark `gap`(b).** Since ε∫_t^{t+1}∫ρ₁ρ₂ = D(t+1) − D(t) (S5), (T) is equivalent to
D(t+1) − D(t) ≥ κεθγ^{−C}M(½,t). By R2 (γ ≥ 10⁴):
- if εθ ≤ 1, then 1 − e^{−εθ} ≥ (1 − e^{−1})εθ, and D(t+1) − D(t) ≥ 1.26γ^{−2}εθM(½,t);
- if εθ > 1, then χγ/ε ≥ c gives cεθ/γ² ≤ 1, so D(t+1) − D(t) ≥ 1.26γ^{−2}M(½,t) ≥ 1.26cγ^{−4}εθM(½,t).
So (T) holds for all t ≥ 0 with t + 1 ≤ τ_C, with C = 4 and κ = min{1, c}, and with C = 2 and κ = 1 if εθ ≤ 1. By the
variant in §3.3, it also holds for γ ≥ 1000 with κ = 0.46 min{1, c}. The conditional statements of Remark `gap`(b)–(c)
therefore hold. R3 and R6 give them directly, with a cleaner logarithm: only log(Cγ) is subtracted from m.

**4.4 Consequence for the question of the problem sheet.** Under the hypotheses of the source's Theorem 1.1 (radial data,
supp ρ₁(·,0) in the annulus, χγ/ε ≥ c, (1.6) with B ≥ B₂(c)),
 τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}},
up to the additive constant in the upper bound (R4). The lower bound of Theorem O is therefore the truth, also in the gap
regime. The formula τ_C ≍ L²/max{γ, log εM₀} and the belief quoted from the source (sharpness of (1.7) up to a logarithmic
correction in γ) fail in part of the gap regime (R6), as Remark `gap`(c) anticipated conditionally.

**4.5 What is not claimed.** Non-radial data are not treated; radiality enters through (P1). No statement is made for
γ < 200 (R1) or γ < 1000 (R2, R3, R4). R2 is stated with the factor (1 − e^{−εθ}), which is the natural one. By (S5),
D(t+1) − D(t) ≤ ‖ρ₁(·,t)‖₁, so a lower bound growing linearly in εθ cannot hold for all εθ when most of ρ₁ lies in B_{1/2}.
Under χγ/ε ≥ c the two forms are equivalent up to powers of γ (§4.3).

---

## 5. Numerics (evidence only; `out/code_blind_H/`, one thread, each run ≤ 3 min)

| Script / log | What it checks | Result |
|---|---|---|
| `constants.py` / `.out` | arithmetic of every constant above (floating point, not certified) | R1 margin 1.51w at γ = 200 (≥ 1.70w for γ ≥ 1000); m₂* bound 0.6158 (quadrature 0.5008) at γ = 10⁴; F* ≥ 1.555; E₁(0.13005) = 1.5886; R2 gain 2.074/(1 + log 2γ); R3 cases 2.53 and 1.72 > π/2; 128(8 + 8 log 2) = 1733.8, so c₀ = 1/1735 works; R5 c = 3.36 at γ = 100 |
| `static_R5.py` / `.out` | γ∫ρ₂dπ_Φ/θ over intact, eaten and partially eaten cores, 300 random step profiles and a random descent; identity 1 and E_πμ = 2 | minimum ≈ 20.0 / 36.6 / 43.7 for γ = 10² / 10³ / 10⁴ (≈ 4.3–5.6·log γ), ≥ the proved 3.36–3.99; identity relative error ≤ 1.2·10⁻⁴; E_πμ = 2.0000 |
| `mc_identity.py` / `.out` | Euler–Maruyama, 3000 paths, prescribed time-decreasing ρ₂ (core eaten linearly or exponentially, static partial core, growing hole, eaten core), γ = 200 and 1000, starts at 0, ½ and uniform on B_{1/2} | ∫∂_sU ≤ 0 on every path; unit-window exposure χE∫ρ₂ between 39.7 and 632, against 2.07/(1 + log 2γ) ≈ 0.24–0.30; long windows (γ = 200, w = 50): χE∫ρ₂/w between 42.7 and 102.5, against the proved 1.51 |
| `mc_dt_check.py` / `.out` | time-step refinement of the residual of identity (B.1) | the residual halves with each halving of dt (first-order Euler bias): relative residual 4.4% → 0.6%, 1.8% → 0.23%, 3.6% → 0.47% |
| `coupled_pde.py` / `.out` | coupled radial finite-volume solver of (1.4) (Scharfetter–Gummel fluxes, implicit), L = 8, γ = 200 and 1000, τ_C = 323–469 | mass balance ≤ 1.2·10⁻⁵; min over t of γ(D(t+w) − D(t))/((1 − e^{−εθw})M(½,t)) = 52.7, 53.7, 96.4 for w = γ/4 (R1 proves ≥ 1) and 56.4, 56.5, 114.9 for w = 1 |

The numerics confirm the signs and identities used in the proofs, and show that the proved rates are far from sharp. No proof
depends on them.

---

## 6. Checks requested by the task

**Hypotheses of cited results.** See §1.2 and the places of use.
- (B4) is used only at a finite t₀ ≤ τ_C.
- (B5) is used with γ ≥ 1000, |z| = 1 and u ≥ ½.
- (B6) is used with r₀ ≥ L/2 > 1.
- (B7) needs only (S).
- (B8) is used under its exact hypotheses (B ≥ B₁(c)).
- [GJY] is used for dimension 2 − γ/4 < 0 and a start > 0.
- [LSU]/[Fr] are used with bounded coefficients that are Hölder in (x,s) on ℝ²×[0,T] (P4).
- [KS, Thm 5.7.6] is used for a bounded classical solution with bounded coefficients.
- The one-dimensional SDEs have locally Lipschitz drifts on (0,∞); non-exit is shown by identifying the laws.

**Restriction t ≤ τ_C.** It enters only through (P3).
- (P3) is used in Lemma C(b) (μ ≥ γ/4 on {|x| ≥ 1}) and Lemma E(b) (b ≤ b_H), and (B4) in Lemma H.
- R1: all times are ≤ t + w ≤ τ_C.
- R2: all times are ≤ t + 1 ≤ τ_C.
- R3: all times are ≤ t₀ + W < τ_C under the contradiction hypothesis.
- R4 and R6: through R3, (B7) and (B8).
- Lemmas A, B, D, F and G need no such restriction.

**Uniformity in γ.** Every constant is absolute and depends on nothing else:
- γ₁ = 200 and c = 1 (R1);
- 10⁴, 2.07, 2 and 2 (R2), or 1000 and 0.74;
- γ₀ = 1000 and C₃ = 8/c₃ (R3, with c₃ from Lemma `trap`, absolute for γ ≥ 1000);
- c₀ = 1/1735, C = C₃ and m₀ (R4);
- 4(1 − 16/γ) ≥ 3.36 (R5).
No constant depends on ε, θ, χ, L, M₀, η or ρ₁(·,0). The thresholds enter only through the explicit monotone bounds
m₂*(γ) ≤ … and K = γ/(γ − 16), and through E₁ evaluated at a γ-independent point.

---

## 7. Access disclosure

- **Read:** only the seven allowed files in `/tmp/n178_blindH/` (listed in the header), read-only.
- **Written:** only `/tmp/n178_blindH/out/blind_reconstruction_H.md` and `/tmp/n178_blindH/out/code_blind_H/` (five `.py`
  scripts, their `.out` logs, and a temporary Python bytecode cache created by an import, since deleted).
- **Not done:** nothing under `/workspace` or any other directory was opened, listed or searched. Shell commands used explicit
  paths under `/tmp/n178_blindH/`. No git command was run, and no web page was consulted.
- **Tool labels.** The file-search tool labels each result with the attribute `workspace_path="/workspace"`. Every search was
  restricted to paths inside `/tmp/n178_blindH/`, and every returned line came from the allowed files.
- **Text not from the allowed files.** The environment's initial context contained a one-line repository status for
  `/workspace` (`## main...origin/main [ahead 1]`), together with generic environment instructions. I did not act on them;
  they contain no mathematics. `ROLES.md`, an allowed file, mentions the repository path `/workspace` as the repository root.
- **Context compaction.** My working context was compacted once during the session. The summary covered only my own work
  on the allowed files. The environment offered a way to retrieve the full session transcript; I did not use it.
- **Proofs.** No proof, write-up or audit of the eighth pass was seen. The proofs above are my own. Where they reuse an
  argument of a verified result of the paper (Step 2 of Lemma `trap`, the "arrival and trapping" step of Theorem P, the
  cutoff argument of Lemma `lyap`), this is stated at the place of use.
