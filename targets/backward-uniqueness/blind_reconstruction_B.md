# Blind reconstruction B — backward uniqueness for (d/dt)(Ax) = −x + G(x)

**Level: 1** (only the original hypotheses and claimed conclusions (C1)–(C3) were used; sources consulted in Phase 1:
`targets/ROLES.md` and the source TeX `data/src/P134/main.tex`, Nazarov–Zumbrun, arXiv:2203.14862, for definitions and for
their Lemma 2.3 / Steps 1–2 of the proof of Theorem 1.1). Phase 1 (Sections 0–4) was written **before** opening any other file
in `targets/backward-uniqueness/`. Phase 2 (Section 5) was written afterwards.

## 0. Setting, notation, standard facts

H real separable Hilbert space (complexified as H_C = H + iH where needed; bounded operators extend with the same norm and
self-adjoint operators stay self-adjoint). A bounded self-adjoint. A *weak L²_loc solution* on (0,∞) is x ∈ L²_loc((0,∞);H)
with Ax ∈ H¹_loc((0,∞);H) and (Ax)' = −x + G(x) in L²_loc. For G Lipschitz, G∘x is strongly measurable and |G(x)| ≤ |G(0)|+Lip(G)|x|,
so the equation makes sense. γ := Lip(G). For two solutions x₁,x₂ put e := x₁ − x₂; then e ∈ L²_loc, Ae ∈ H¹_loc, and

  (Ae)' = −e + [G(x₁) − G(x₂)],  |G(x₁) − G(x₂)| ≤ γ|e|.                                              (0.1)

Ae has a continuous representative (H¹_loc ⊂ C), used throughout.

**Lemma 0 (energy identity; = NZ Lemma 2.3).** If x ∈ L²_loc, Ax ∈ H¹_loc, A bounded self-adjoint, then t ↦ ⟨Ax,x⟩ agrees a.e.
with an absolutely continuous function whose derivative is 2⟨(Ax)',x⟩ a.e.

*Proof.* On [a,b] ⋐ (0,∞) mollify: x_δ = x∗ρ_δ (δ < a/2). Then x_δ ∈ C^∞([a,b];H), A x_δ' = (Ax)∗ρ_δ' = ((Ax)')∗ρ_δ, and by
self-adjointness d/dt⟨Ax_δ,x_δ⟩ = ⟨(Ax_δ)',x_δ⟩ + ⟨x_δ, A x_δ'⟩ = 2⟨((Ax)')∗ρ_δ, x_δ⟩. Integrate over [t₁,t₂] and let δ → 0:
x_δ → x and ((Ax)')∗ρ_δ → (Ax)' in L²(a,b;H), and ⟨Ax_δ,x_δ⟩ → ⟨Ax,x⟩ in L¹(a,b), hence a.e. along a subsequence. So
⟨Ax,x⟩(t₂) − ⟨Ax,x⟩(t₁) = 2∫_{t₁}^{t₂}⟨(Ax)',x⟩ for a.e. t₁,t₂. ∎

Applied to (0.1): E(t) := ⟨Ae,e⟩ is (a.e. equal to) an AC function with

  E' = −2|e|² + 2⟨G(x₁) − G(x₂), e⟩ ≤ −2(1−γ)|e|²  a.e.                                                  (0.2)

If e = 0 a.e. on (t',∞) then E = 0 on [t',∞) (continuity), hence for 0 < t < t'

  E(t) = −∫_t^{t'} E' ≥ 2(1−γ) ∫_t^{t'} |e|² ≥ 0.                                                         (0.3)

**Lemma R (instantaneous H¹ smoothing for Lipschitz G; = NZ Steps 1–2 with 1/4 replaced by γ < 1).** Let G(0)=0, γ = Lip(G) < 1,
and x a weak L²_loc solution with x ∈ L^∞(0,∞). Then x ∈ L²(0,∞) and x ∈ H¹(t,∞) for every t > 0; in particular x is continuous on (0,∞).

*Proof.* (i) By Lemma 0, (d/dt)⟨Ax,x⟩ = −2|x|² + 2⟨G(x),x⟩ ≤ −2(1−γ)|x|² (uses |G(x)| ≤ γ|x|), and |⟨Ax,x⟩| ≤ ‖A‖‖x‖²_∞, so
∫_0^∞|x|² ≤ ‖A‖‖x‖²_∞/(1−γ). (ii) Fix τ > 0, y := τ^{-1}(x(·+τ) − x), h := Ay = τ^{-1}Δ_τ(Ax) ∈ H¹_loc. Then
(Ay)' = −y + τ^{-1}Δ_τG(x) with |Δ_τG(x)| ≤ γ|Δ_τx|, so by Lemma 0, (d/dt)⟨h,y⟩ ≤ −2(1−γ)|y|²; and
|h| = |τ^{-1}∫_t^{t+τ}(−x+G(x))| ≤ (1+γ)‖x‖_∞. Both h,y ∈ L²(0,∞) by (i). NZ Corollary 2.2 (whose proof is elementary: with
F = ⟨h,y⟩, F' ≤ −c F²/(|h|²+η) and the comparison Lemma 2.1, then a sequence t_k → ∞ with F(t_k) → 0) gives, with c = 2(1−γ),
c∫_t^∞|y|² ≤ ∫_{t''}^t|h|² /(c (t−t'')²) for 0 < t'' < t. Taking t'' → 0 gives sup_τ ∫_t^∞|τ^{-1}Δ_τx|² ≤ (1+γ)²‖x‖²_∞/(c² t) < ∞,
so x ∈ H¹(t,∞) by the difference-quotient characterisation of H¹ (NZ Lemma A.1(i)). ∎

## 1. (C2): A ≤ 0 ⇒ backward uniqueness for every G with Lip(G) = γ < 1   — **proved**

Let x₁,x₂ be weak L²_loc solutions (no smallness, no L^∞ bound and no G(0)=0 needed) with e = 0 a.e. on (t',∞).
A ≤ 0 gives E(t) = ⟨Ae(t),e(t)⟩ ≤ 0 for a.e. t, hence for all t (continuity). With (0.3): 0 ≥ E(t) ≥ 2(1−γ)∫_t^{t'}|e|², so e = 0 a.e.
on (t,t') for every t ∈ (0,t'). ∎

*Remarks.* (a) The hypothesis γ < 1 cannot be dropped: A = 0 (which is ≤ 0) and G = Id (Lip = 1, G(0) = 0) make every bounded
measurable x a solution. (b) For A ≤ 0, G(0) = 0, γ < 1 the only L^∞(0,∞) solution is in fact x ≡ 0 (E ≤ 0, E' ≤ (2(1−γ)/‖A‖)E, so
E(t₀) < 0 would force E → −∞), so in the stated class (C2) is even trivial; the argument above does not need this.

## 2. (C3), linear part: G = L bounded linear, ‖L‖ = γ < 1   — **proved, and in fact for every bounded self-adjoint A**

The difference of two solutions is a solution, so let e be a weak L²_loc solution of (Ae)' = −Be, B := I − L, with e = 0 a.e. on
(t',∞). Fix s ∈ (0,t'), T := t'. Define the entire H_C-valued function

  g(λ) := ∫_s^T e^{λ(t−s)} e(t) dt,  λ ∈ ℂ   (Bochner integral; e ∈ L²(s,T) ⊂ L¹(s,T)).

**Identity.** Integrating by parts the H¹(s,T;H_C) function Ae against e^{λ(t−s)}, and using Ae(T) = 0 (continuity, since Ae = 0
a.e. on (t',∞)):  −Bg(λ) = ∫_s^T e^{λ(t−s)}(Ae)' = −Ae(s) − λAg(λ), i.e.

  (B − λA) g(λ) = Ae(s)   for all λ ∈ ℂ.                                                                 (2.1)

**Resolvent bound.** For v ∈ H_C, |v| = 1: ⟨(B−λA)v,v⟩ = 1 − z − λa with z = ⟨Lv,v⟩, |z| ≤ γ, and a = ⟨Av,v⟩ ∈ ℝ (A self-adjoint).
The distance from 1 to the real line ℝλ is |sin φ| (φ = arg λ), so |⟨(B−λA)v,v⟩| ≥ |sin φ| − γ. The same holds for
(B−λA)* = B* − λ̄A. Hence, whenever |sin φ| > γ, B − λA is invertible and ‖(B−λA)^{-1}‖ ≤ (|sin φ| − γ)^{-1}.

**Growth bounds for g.** |g(λ)| ≤ ‖e‖_{L¹(s,T)} for Re λ ≤ 0 and |g(λ)| ≤ ‖e‖_{L¹(s,T)} e^{(T−s)|λ|} always.

**Phragmén–Lindelöf.** Let θ := arcsin γ < π/2 and fix θ' ∈ (θ, π/2). On the rays arg λ = ±θ', and on the whole region
θ' ≤ |arg λ| ≤ π/2, (2.1) gives |g(λ)| ≤ M := |Ae(s)|/(sin θ' − γ). On the left half plane |g| ≤ ‖e‖_{L¹}. In the sector
|arg λ| < θ', of opening 2θ' < π, g is of exponential type (order 1 < π/(2θ')) and bounded by M on the boundary, so |g| ≤ M there
(Phragmén–Lindelöf for sectors). Thus g is a bounded entire function, hence constant (Liouville), and since g(λ) → 0 as λ → −∞
(dominated convergence), g ≡ 0. In particular ∫_s^T e^{iω(t−s)}e(t)dt = 0 for all ω ∈ ℝ, so (testing against a countable dense set
of h ∈ H and using Fourier uniqueness) e = 0 a.e. on (s,T). As s ∈ (0,t') is arbitrary, e = 0 a.e. on (0,∞). ∎

*Remarks.* (a) No sign condition on A, no L^∞ bound, no smallness of the solutions is used; only ‖L‖ < 1. The A ≥ 0 hypothesis of
(C3) is therefore superfluous in the linear case. (b) ‖L‖ < 1 is needed: A = 0, L = I gives non-uniqueness. (c) Equivalent view for
A ≥ 0 injective: in the energy space with ⟨u,v⟩_A = ⟨Au,v⟩, K = A^{-1}B is m-sectorial with numerical range in the disk D(1,γ)
times ℝ₊, i.e. in the sector |arg| ≤ arcsin γ, so −K generates an analytic, hence injective, semigroup. The Laplace argument above
avoids having to identify weak solutions with semigroup orbits.

## 3. (C3), gradient part: A ≥ 0, G = ∇Φ ∈ C², Lip(G) = γ < 1, G(0) = 0   — **proved** (for L^∞(0,∞) solutions)

What is used: DG(p) = D²Φ(p) is symmetric, ‖DG‖ ≤ γ, and DG is Lipschitz on compact sets (true if G ∈ C², since then D²G is
continuous, hence bounded on compact sets; C^{1,1}_loc would suffice).

Let x₁,x₂ ∈ L^∞(0,∞) be weak L²_loc solutions, e = x₁ − x₂ = 0 a.e. on (t',∞). By Lemma R, x₁,x₂,e ∈ H¹(a,∞) for all a > 0, so
(Ae)' = Ae'. Put G̃ := I − G (so DG̃ = I − DG is symmetric and ⟨G̃(p)−G̃(q),p−q⟩ ≥ (1−γ)|p−q|²), and

  w := G̃(x₁) − G̃(x₂) = −(Ae)' = −Ae',  E := ⟨Ae,e⟩ ≥ 0,  D := ⟨w,e⟩ ≥ (1−γ)|e|²,  E' = −2D.

Suppose e ≢ 0 on (0,t') and let T* := inf{τ > 0 : e = 0 a.e. on (τ,∞)} ∈ (0,t']. Then E(T*) = 0 and, by (0.3), E(t) > 0 for t < T*.
Fix t₁ ∈ (0,T*) and let K be the compact set {x₂(t) + θe(t) : t ∈ [t₁,T*], θ ∈ [0,1]} (continuous image of a compact set);
C_K := sup_K ‖D²G‖ < ∞, so ‖DG(p) − DG(q)‖ ≤ C_K|p − q| for p,q on any segment contained in K.

**Derivative of D.** By the chain rule for C¹ maps along H¹ curves, w ∈ H¹_loc with w' = DG̃(x₁)x₁' − DG̃(x₂)x₂', and D is AC with
D' = ⟨w',e⟩ + ⟨w,e'⟩. Write ⟨w',e⟩ = ⟨e', DG̃(x₁)e⟩ + ⟨(DG(x₂) − DG(x₁))x₂', e⟩ (symmetry of DG̃(x₁)), and
DG̃(x₁)e − w = ∫_0^1 (DG(x₂+θe) − DG(x₁)) e dθ, of norm ≤ C_K|e|²/2. Hence

  D' = 2⟨w,e'⟩ + R = −2⟨Ae',e'⟩ + R,  |R| ≤ C_K(|e'|/2 + |x₂'|)|e|² ≤ 2C_K ρ(t)|e|²,  ρ := |x₁'| + |x₂'| ∈ L¹(t₁,T*).

**Frequency function.** On [t₁,T*) let N := D/E ≥ 0 (AC on every [t₁,t₂], t₂ < T*, since E ≥ E(t₂) > 0 there). Using D = −⟨Ae',e⟩
and Cauchy–Schwarz for the semi-inner product ⟨A·,·⟩ (here A ≥ 0 is used), ⟨Ae',e⟩² ≤ ⟨Ae',e'⟩E, so

  N' = (D'E + 2D²)/E² = 2(⟨Ae',e⟩² − ⟨Ae',e'⟩E)/E² + R/E ≤ |R|/E ≤ 2C_K ρ |e|²/E ≤ (2C_K/(1−γ)) ρ N.

Gronwall: N ≤ N̄ := N(t₁) exp((2C_K/(1−γ))∫_{t₁}^{T*}ρ) < ∞ on [t₁,T*). Then (log E)' = −2N ≥ −2N̄, so
E(t) ≥ E(t₁)e^{−2N̄(t−t₁)} for t < T*, and by continuity E(T*) ≥ E(t₁)e^{−2N̄(T*−t₁)} > 0, contradicting E(T*) = 0. ∎

*Remarks.* (a) The L^∞(0,∞) hypothesis enters only through Lemma R (x_i ∈ H¹_loc). (b) If "C² gradient map" were read as
Φ ∈ C² (G only C¹), this proof does not apply (the remainder R needs a modulus of continuity of DG times |x'|); I make no claim there.
(c) A ≥ 0 is essential for the Cauchy–Schwarz step; I do not know whether the gradient case holds for indefinite A.

## 4. (C1): counterexamples for every γ ∈ (0,1], ε > 0   — **proved** (explicit construction + Kirszbraun)

**Reduction.** It suffices to find a curve x: (0,∞) → H, x ≢ 0, x(t) = 0 for t ≥ t', with Ax ∈ C¹((0,∞);H), sup|x| ≤ ε, such that
F(t) := (Ax)'(t) + x(t) satisfies the two-point condition

  |F(t₁) − F(t₂)| ≤ γ|x(t₁) − x(t₂)|  for all t₁,t₂ > 0   (and F(t) = 0 when x(t) = 0).                    (4.1)

Then G₀(x(t)) := F(t) is a well-defined γ-Lipschitz map on S = x((0,∞)) ∋ 0 with G₀(0) = 0, and Kirszbraun's theorem (valid for
arbitrary Hilbert spaces) extends it to G: H → H with Lip(G) ≤ γ. x is then a (classical, hence weak L²_loc) solution, x₂ ≡ 0 is
another one (G(0) = 0), both have sup-norm ≤ ε, they coincide on [t',∞) and differ on (0,t').

**Log variable.** H = L²(0,1), A = multiplication by s. U: L²(0,1) → L²(0,∞) ⊂ L²(ℝ), (Uf)(u) = e^{−u/2}f(e^{−u}), is unitary and
UAU^{-1} = multiplication by e^{−u}. Write y = Ux; the equation reads e^{−u}∂_t y + y = UF.

**Ansatz.** Fix κ ∈ (0,1/4], δ := √κ, χ ∈ C_c^∞(−1,1) real, χ ≢ 0, φ(v) := χ(v/δ), t' := 1, and for 0 < t < 1

  σ(t) := κ(1 − t) = e^{−μ(t)},  b(t) := b_* σ(t)^{1/κ} = b_* e^{−μ(t)/κ},  y(t,u) := b(t) φ(u − μ(t)),  y(t) := 0 for t ≥ 1.

So μ' = κe^{μ}, b' = −e^{μ}b, and with v = u − μ, e^{−u} = e^{−μ}e^{−v}, a direct computation gives

  e^{−u}∂_t y + y = b(t) Ψ(u − μ(t)),  Ψ(v) := (1 − e^{−v})φ(v) − κ e^{−v} φ'(v).                         (4.2)

(In the s variable: x(t,s) = b(t) s^{−1/2} φ(log(σ(t)/s)), a bump at s ≈ σ(t) → 0 of relative width √κ whose amplitude dies like
(1−t)^{1/κ}; one checks s∂_t x + x = b s^{−1/2} Ψ(log(σ/s)) directly.) Support: s ∈ [σe^{−δ}, σe^{δ}] ⊂ (0, κe^{1/2}] ⊂ (0,1).
Since φ ∈ C_c^∞, t ↦ y(t), e^{−u}y(t) are C¹ in L² on (0,1); |y(t)| = b|φ| → 0 and |(UAx)'(t)| = b|Ψ − φ| → 0 as t ↑ 1, so
Ax ∈ C¹((0,∞);H) with Ax = 0 on [1,∞), x is continuous, and sup|x| = b_*κ^{1/κ}|φ| ≤ ε for b_* small.

**Two-point condition ⇒ one static inequality.** For t₁ < t₂ < 1 put h := μ(t₂) − μ(t₁) > 0, ρ := e^{−h/κ} ∈ (0,1). Translation
invariance of the L²(ℝ) norm gives |y(t₁) − y(t₂)| = b(t₁)|φ − ρτ_hφ|, and the same with Ψ for F, where τ_hf = f(· − h). With
R_f(h) := ⟨f,τ_hf⟩ and ω(h) := γ²R_φ(h) − R_Ψ(h):

  γ²|φ − ρτ_hφ|² − |Ψ − ρτ_hΨ|² = (1+ρ²)ω(0) − 2ρω(h) = 2ρ[cosh(h/κ) ω(0) − ω(h)].

Now ω(0) − ω(h) = (γ²/2)|φ − τ_hφ|² − (1/2)|Ψ − τ_hΨ|² ≥ −(h²/2)|Ψ'|² (since |Ψ − τ_hΨ| ≤ h|Ψ'|), and cosh y − 1 ≥ y²/2, so

  cosh(h/κ)ω(0) − ω(h) ≥ (h²/2)[ω(0)/κ² − |Ψ'|²] ≥ 0   provided   |Ψ|² + κ²|Ψ'|² ≤ γ²|φ|².                (4.3)

The case t₂ ≥ 1 (x(t₂) = F(t₂) = 0) needs |Ψ| ≤ γ|φ|, implied by (4.3). So (4.3) implies (4.1).

**Verification of (4.3) for small κ.** With a₁ := |χ'|/|χ|, a₂ := |χ''|/|χ| (L²(ℝ) norms): |φ| = δ^{1/2}|χ|, |φ'| = δ^{−1/2}|χ'|,
|φ''| = δ^{−3/2}|χ''|. On supp φ ⊂ [−δ,δ] ⊂ [−1/2,1/2]: e^{−v} ≤ c₀ := e^{1/2}, |1 − e^{−v}| ≤ c₀δ. Hence
|Ψ| ≤ c₀(δ|φ| + κ|φ'|) = c₀(1 + a₁)√κ |φ|, and from Ψ' = e^{−v}φ + (1 − e^{−v})φ' + κe^{−v}φ' − κe^{−v}φ'',
|Ψ'| ≤ c₀(1 + a₁ + √κ a₁ + a₂)|φ| ≤ c₀(1 + 2a₁ + a₂)|φ|. Therefore

  |Ψ|² + κ²|Ψ'|² ≤ c₀² κ [(1+a₁)² + (1+2a₁+a₂)²] |φ|²,

and (4.3) holds as soon as κ ≤ min{1/4, γ² / (c₀²[(1+a₁)² + (1+2a₁+a₂)²])}. This gives (C1) for H = L²(0,1), A = mult. by s,
for every γ ∈ (0,1] and ε > 0. ∎

*Numerical sanity check (evidence only, not used in the proof):* with χ = (1−v²)⁴ on [−1,1], κ ∈ {10⁻², 10⁻³, 2·10⁻⁴}, a grid
check gave max over h of |Ψ − ρτ_hΨ|/|φ − ρτ_hφ| = 0.2535, 0.0772, 0.0344, never above √(static ratio) = 0.2596, 0.0774, 0.0344.

**Indefinite A = multiplication by a(ξ) = ξ₁/⟨ξ⟩ on L²(ℝ³) (with or without a positive smooth weight).** The construction lives in
L²(0,c) for c = κe^{1/2}, and works verbatim on L²(0,c) for any c > 0 (choose t' with κt'e^{1/2} ≤ c). On {ξ₁ > 0, |ξ_⊥| < 1},
(ξ₁,ξ_⊥) ↦ (a(ξ),ξ_⊥) is a diffeomorphism onto a set containing (0,2^{-1/2}) × B₁ with positive Jacobian j; for η ∈ L²(B₁), |η| = 1,
Vf(ξ) := f(a(ξ)) η(ξ_⊥) (j/w)^{1/2}(ξ) (w the weight, j = ∂a/∂ξ₁ > 0) on that set, 0 elsewhere, is an isometry
L²(0,2^{-1/2}) → H with V(sf) = aVf. Then x̃ := Vx solves (Ãx̃)' = −x̃ + G̃(x̃) with G̃ := VGV*, Lip(G̃) ≤ γ, G̃(0) = 0, |x̃| = |x|.

**Consistency.** G is a Kirszbraun extension, neither linear nor a gradient, so there is no conflict with Sections 2–3. Along the
trajectory the frequency N = ⟨x − G(x),x⟩/⟨Ax,x⟩ = (1 + κ/2)e^{μ(t)} → ∞ as t ↑ 1, which is exactly what Section 3 rules out for
gradient G: the non-symmetric transport term −κe^{−v}φ' pushes mass toward s = 0.

## Phase 1 summary (before reading the constructor)

(C1) proved: explicit self-similar trajectory moving toward s → 0, plus Kirszbraun; works for every γ ∈ (0,1] and ε > 0.
(C2) proved: the energy ⟨Ae,e⟩ is ≤ 0 and is nonincreasing, needs only γ < 1.
(C3-linear) proved with Laplace transform and Phragmén–Lindelöf; needs only ‖L‖ < 1, any self-adjoint A.
(C3-gradient) proved with a frequency function, using A ≥ 0, DG locally Lipschitz (G ∈ C²), γ < 1, and L^∞ solutions.

## 5. Phase 2 — comparison with `constructor_B.md` (written after reading it)

**(C1) ↔ constructor T1, C4.1.** It is the same mechanism: a bump in u = log s moving linearly toward s = 0 with amplitude e^{−τ} at
the local decay rate, with transport speed μ = δ² (my κ) and width δ = √κ, followed by a Kirszbraun extension. Checked line by line:
formula (3.2) for Ug (agrees with my (4.2) under v ↦ −v); C¹ regularity across t' (needs 1/μ > 1); Lemma 3.2, the exact identity
‖f − aTf‖² = (1−a)²‖f‖² + a‖f − Tf‖², which is a cleaner, exact form of my cosh(h/κ) inequality; Lemma 3.3, including the end point
τ₂ = ∞; and Lemmas 3.4–3.5 with (P1), (P2). Numerical spot check (evidence only): the formula for R(c) holds to 7.6·10⁻¹²;
min ρ(c)/min(c²,1) = 1.25 ≥ 1/3; ‖Γ̃‖ = 1.81 ≤ 1.94 and ‖Γ̃'‖ = 5.70 ≤ 7.17; the exact sup of the Lipschitz ratio is 0.133, 0.0328, 0.0065
for γ = 1, 1/4, 1/20, always ≤ γ. Kirszbraun–Valentine is used correctly. C4.1's isometry V is correct (for fixed ξ_⊥, ξ₁ ↦ a maps
(0,∞) onto (0,1); my Section 4 used a needlessly smaller range, which is harmless). **Verdict (C1): VALID.**

**(C2) ↔ constructor P4.2.** Identical energy argument, γ < 1, no smallness of the solutions needed. **Verdict (C2): VALID.**

**(C3)-linear ↔ constructor P5.2.** Their route: A ≥ 0 **injective**, the form k(y,z) = ⟨(I−L)A^{-1/2}y, A^{-1/2}z⟩ on V = Ran A^{1/2},
an m-sectorial operator, a holomorphic semigroup (Kato VI.2.1, IX.1.24) and the Lions–Magenes lemma. Under its hypotheses the argument
is correct; the hypotheses of the cited results are met. Scope gap: the claim does not assume A injective, and for non-injective A
the step A^{1/2}x(a) = 0 ⇒ x(a) = 0 fails. My Section 2 (Laplace transform plus Phragmén–Lindelöf) closes the gap and also removes the
sign condition: ‖L‖ < 1 suffices for every bounded self-adjoint A. **Verdict (C3-linear): VALID** (for the claim; the written proof
only covers injective A, and Section 2 here is the complete proof).

**(C3)-gradient ↔ constructor Lemma 5.3′ / P5.3.** Same frequency-function idea (N = D/E with Cauchy–Schwarz for ⟨A·,·⟩). The written
proof assumes (i) A **injective** (used for "E > 0 iff e ≠ 0") and (ii) **C¹ solutions** with P ∈ C¹ in operator norm. It reaches
weak L^∞ solutions only "for G as in NZ's main theorem" (C^∞ with bounded derivatives). So for G merely a C² gradient map, as in the
claim, the written proof does not cover the stated solution class. Both gaps are closed in my Section 3:
(i) T* := inf{τ : e = 0 a.e. on (τ,∞)} together with (0.3) gives E > 0 on (0,T*) with no injectivity;
(ii) Lemma R (NZ Steps 1–2 hold for any Lipschitz G with γ < 1) gives x_i ∈ H¹_loc, and the H¹ version of the computation bounds the
remainder by 2C_K(|x₁'|+|x₂'|)|e|², which is integrable. This needs only D²G continuous, so bounded on the compact trajectory set, and
no global derivative bounds. **Verdict (C3-gradient): VALID** (for the claim; the written proof covers injective A and C¹ solutions,
and Section 3 here is the complete proof).

**Items outside (C1)–(C3)** (T4.3, P5.1, R5.4/ML, P5.5) were not part of this reconstruction and were not audited. Nothing in them
conflicts with Sections 1–4.

**Summary (level 1):** (C1) VALID; (C2) VALID; (C3) VALID, both parts. The constructor's written (C3) proofs need two specified scope
fixes: drop injectivity of A, and handle weak L^∞ solutions for C² gradient G. Both fixes are written out in Sections 2–3. The linear
case holds without any sign condition on A.
