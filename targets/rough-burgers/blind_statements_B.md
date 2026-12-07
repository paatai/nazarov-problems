# Blind reconstruction B — statements only (target rough-burgers, problem N170)

Setting and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §§6–7, `constructor_A.md`, any audit file, `code_A/`, or
`blind_statements_A.md`). 𝕋 = ℝ/ℤ; Λ = (−∂_xx)^{1/2} (symbol 2π|k|); H̃ = conjugate function (symbol −i sgn k), Λ = ∂_x H̃.
Equation (B): u_t + u u_x + Λu = 0. Definition D (distributional solution with datum u₀ ∈ L¹) and the classes 𝒲_p(T), 𝒲^b_p(T), 𝒲^∞(T):
as in `NOTE.md` §2. "ess osc_x f(·,t)" = ess sup_x f(·,t) − ess inf_x f(·,t).

Known facts you may use without proof (KNS 2008 = `data/src/P046/`, `data/pdf/P046.txt`; companion paper `paper/burgers-continuity/main.tex`,
final and audited, Prop. 4.2 `prop:S`, Lemmas 2.2, 2.6, 3.5, 4.4): for u₀ ∈ L¹(𝕋) the KNS solution S(t)u₀ ∈ C([0,∞); L¹) is the L¹-limit,
uniformly in t, of the smooth solutions with smooth data ψ_N → u₀ in L¹, and
- (S1) ‖S(t)u₀ − S(t)v₀‖₁ ≤ ‖u₀ − v₀‖₁, ∫(S(t)u₀ − S(t)v₀)₊ ≤ ∫(u₀ − v₀)₊; constants are fixed points;
- (S2) ‖S(t)u₀‖₂ ≤ ‖u₀‖₂;
- (S3) for u₀ ∈ L^p, 1 < p < ∞: S(t)u₀ ∈ H¹(𝕋) ⊂ C(𝕋) for t > 0, and S(·)u₀ is smooth and classical on 𝕋 × [t₁, t₂] for 0 < t₁ < t₂;
- (S4) for mean-zero u₀ ∈ L^p, −S(t)(−u₀) is the solution of KNS Theorem 5.3; in particular S(t)u₀ → u₀ in L^p; KNS (96) for its sup norm;
- (S5) ‖S(t)u₀‖_q ≤ ‖u₀‖_q for 1 ≤ q < ∞;
- the semigroup property; Galilean invariance S(t)u₀ = τ_{−mt}S(t)(u₀ − m) + m (m = mean of u₀); the Oleinik bound
  S(t)u₀(x + h) − S(t)u₀(x) ≤ h/t (h > 0) (companion Lemma 4.4(ii)); the maximum principle facts of companion Lemmas 2.2 and 3.5.
Standard facts on linear parabolic-type equations with smooth coefficients may be used with precise justification.

## Claims to reconstruct (prove or refute each, with your own proof)

**B1.** Let 0 < T < ∞, u₀ ∈ L¹(𝕋), and let u, v ∈ L²(𝕋 × (0,T)) be distributional solutions of (B) on [0,T) with datum u₀. Assume there are a
measurable c : (0,T) → ℝ and θ ∈ [0,1) with |u(x,t) + v(x,t) − 2c(t)| ≤ 2θ for a.e. (x,t). Then u = v a.e. Quantitatively: for two such
solutions on (t₁,T) attaining w(t₁) := u(t₁) − v(t₁) ∈ L² in the sense of Definition D on [t₁,T), ‖u − v‖_{L²(𝕋×(t₁,T))} ≤ (1 − θ)^{−1}(T − t₁)^{1/2}‖w(t₁)‖_{L²}.

**B2.** (a) If u, v ∈ L^∞(𝕋 × (0,T)) are distributional solutions with the same datum and ess osc_x u(·,t) + ess osc_x v(·,t) ≤ 4θ for a.e. t, with
θ < 1, then u = v.
(b) Let u₀ ∈ L^∞(𝕋) with δ₀ := ess sup u₀ − ess inf u₀ < 2. Then S(t)u₀ takes values in [ess inf u₀, ess sup u₀] and is the only distributional
solution v ∈ L^∞(𝕋 × (0,T)) with datum u₀ such that ess osc_x v(·,t) ≤ δ for a.e. t, for any fixed δ < 4 − δ₀ (in particular, the only one obeying
the maximum principle ess inf u₀ ≤ v ≤ ess sup u₀).
(c) The constant 1 in B1 (θ < 1) is the exact operator norm on L²(𝕋 × (0,T)) of f ↦ ∫₀ᵗ ∂_x e^{−(t−s)Λ} f(s) ds (so θ < 1 cannot be relaxed by an
argument based on this operator alone).

**B3.** Let 1 < p < ∞, u₀ ∈ L^p(𝕋), T > 0, and let v ∈ C([0,T]; L¹(𝕋)) ∩ L²_loc(𝕋 × [0,T)) be a distributional solution of (B) with datum u₀ such
that for every ε ∈ (0,T) there is κ_ε < ∞ with
  v(x + h, t) − v(x, t) ≤ κ_ε h  for a.e. t ∈ (ε,T), every h > 0, a.e. x.        (O)
Then v(t) = S(t)u₀ for all t ∈ [0,T]. In particular, the KNS solution is the unique distributional solution in C([0,T]; L¹) satisfying the Oleinik
bound v(x + h, t) − v(x, t) ≤ h/t.

**B4.** Consider "Lemma M": if t₁ < t₂ and v ∈ L^∞(𝕋 × (t₁,t₂)) ∩ C([t₁,t₂]; L¹) is a distributional solution of (B) on [t₁,t₂) with datum v(t₁),
then v(t) = S(t − t₁)v(t₁) for t ∈ [t₁,t₂]. Claim: Lemma M implies uniqueness in 𝒲^b_p(T) for every p ∈ (1,∞) (and in 𝒲^∞(T)).
