Curated by Paata Ivanisvili

# N112, n = 3, second pass: two exact energy inequalities for convex bodies in ℝ³ and an explicit neighbourhood for Problem 5

**Target:** busemann-petty-5-r3 (Problem 5 of Busemann and Petty in ℝ³). **Constructor pass A2**, 22 December 2026, started 12:19 PT.

**STATUS.** Problem 5 in ℝ³ and the inequality (I) of `NOTE.md` (for arbitrary bodies) stay **OPEN**. **Proved here:** Theorem E (two sharp inequalities for all convex bodies in ℝ³, with exact remainder terms) and Theorem F (explicit neighbourhood: a solution K of Problem 5 with 𝓔 ⊂ K ⊂ 1.001𝓔 for some ellipsoid 𝓔 is an ellipsoid; no smoothness). The numerical results on bodies with the symmetries of a regular polytope and the report on (I) are in `NOTE_I.md`; nothing of them is used here.

## Claims

**Notation.** 𝔼 is the mean over S² (rotation invariant probability measure σ); ∇, Δ, div belong to S². For a convex body K ⊂ ℝ³ with 0 in the interior, h = h_K is the support function and ρ = ρ_K the radial function on S². For almost every u ∈ S², x(u) = h(u)u + ∇h(u) is the boundary point with the normal u; put R(u) = |x(u)| = (h² + |∇h|²)^{1/2}. For Λ ∈ C^∞(S²) let Q_Λ = |∇Λ|² + div div(∇Λ⊗∇Λ).

> **Theorem E.** Let K ⊂ ℝ³ be a convex body with 0 in its interior.
>
> (a) For every Λ ∈ C^∞(S²) and every Ω ≥ (max h)³,
>
> 𝔼|∇log ρ|² ≤ 𝔼[2(R−h)/h + 2R|∇h|²/h³] + 2𝔼[R²ΔΛ] + 2Ω𝔼[h Q_Λ].
>
> For Λ = 0 the right-hand side is at most 3𝔼|∇log h|² + 𝔼|∇log h|⁴.
>
> (b) 𝔼 log(h/ρ) ≤ 𝔼|∇log h|² and 𝔼 log(h/ρ) ≤ 𝔼|∇log ρ|². The constant 1 is best possible in both inequalities, also for origin-symmetric bodies.
>
> **Theorem F.** Let K = −K ⊂ ℝ³ be a convex body such that h_K(u)·|K∩u^⊥| = C for all u ∈ S². If there is an ellipsoid 𝓔 with centre 0 and 𝓔 ⊂ K ⊂ 1.001·𝓔, then K is an ellipsoid.
>
> **Proposition F′.** Let K be as in Theorem F, and suppose that ρ_K² has no spherical harmonic part of degree 2 and that max ρ_K ≤ e^{0.00295} min ρ_K. Then K is a ball.

*What is new.* That Problem 5 has a positive answer in *some* neighbourhood of the ball is a theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (all n ≥ 3; arXiv:2101.08384), without an explicit size. For n = 3 Theorem F gives an explicit neighbourhood, with a short proof. By `constructor_A.md`, (B3), every solution satisfies 𝓔 ⊂ K ⊂ 1.285·𝓔 for some 𝓔; so the open range is now 1.001 to 1.285. The constant was not optimized (see Section 5). Theorem E was not found in two web searches (functionals ∫log h − ∫log ρ occur in the transport approach to Alexandrov's problem, Oliker, arXiv:math/0701398; an upper bound by the energy was not seen there); a careful search is still to be done.

| item | status |
|---|---|
| Theorem E | [proved], Section 1; the algebra of (1.4), (1.5) was also checked symbolically (`code_A2/check_theorem_E.py`) |
| Proposition F′, Theorem F | [proved], Sections 2–4; four numbers are checked in interval arithmetic (`code_A2/check_theorem_F.py`) |

---

## 1. Proof of Theorem E

**1.1. Smooth bodies.** Let K be of class C^∞₊. Let A = ∇²h + h·Id (a positive definite field of symmetric matrices on the tangent planes; its determinant f is the density of the surface area measure), P = ∇h, C = (tr A)Id − A. Then

(1.1) A P = ∇(|P|²/2) + ∇(h²/2) = ½∇(R²) = R∇R, div C = 0, ⟨C,A⟩ = 2f, tr C = tr A, C A = f·Id.

(A is a Codazzi tensor on S², so div A = ∇tr A; the rest is linear algebra in dimension 2.)

**Lemma 1.** Let F(h,R) be a smooth function for 0 < h ≤ R. Define for R > h

G₁ = (R²−h²)^{−1}∫_h^R sF(h,s)ds, G₂ = hG₁ − (R²−h²)∂_hG₁.

They extend smoothly to R = h, and

(1.2) 𝔼[F f] = 𝔼[2hG₂ − |P|²∂_hG₂] + 𝔼[(∂_hG₁ − R^{−1}∂_RG₂)⟨AP,P⟩],

where all functions are taken at (h(u),R(u)).

*Proof.* Note |P|² = R²−h². For a function G of h and R, by (1.1),

div(G·CP) = G⟨C,∇²h⟩ + ⟨∇G,CP⟩ = G(2f − h tr A) + ∂_hG·⟨P,CP⟩ + R^{−1}∂_RG·⟨AP,CP⟩, with ⟨P,CP⟩ = |P|²tr A − ⟨AP,P⟩, ⟨AP,CP⟩ = f|P|²;

div(G·P) = G(tr A − 2h) + ∂_hG·|P|² + R^{−1}∂_RG·⟨AP,P⟩.

The first line with G = G₁ gives 𝔼[(2G₁+R^{−1}|P|²∂_RG₁)f] = 𝔼[G₂ tr A] + 𝔼[∂_hG₁⟨AP,P⟩], and 2G₁ + R^{−1}(R²−h²)∂_RG₁ = R^{−1}∂_R((R²−h²)G₁) = F. The second line with G = G₂ gives 𝔼[G₂tr A] = 𝔼[2hG₂ − |P|²∂_hG₂ − R^{−1}∂_RG₂⟨AP,P⟩]. ∎

The map u ↦ w = x(u)/|x(u)| is a diffeomorphism of S² with the Jacobian h f/R³ (cone measure). At w one has ρ(w) = R(u) and |∇log ρ|(w) = tan α, where cos α = h(u)/R(u) is the cosine of the angle between w and u; so |∇log ρ|²(w) = |P|²/h². Hence

(1.3) 𝔼|∇log ρ|² = 𝔼[F f] with F = (R²−h²)/(hR³); 𝔼 log ρ = 𝔼[F f] with F = h(log R)/R³.

For the first F: (R²−h²)G₁ = (R−h)²/(hR), so G₁ = (R−h)/(hR(R+h)), and one computes

G₂ = (R−h)(R+2h)/(h²(R+h)), ∂_hG₁ = −(R²+2hR−h²)/(Rh²(R+h)²), ∂_RG₂ = (R²+2hR+3h²)/(h²(R+h)²), ∂_hG₂ = −2R/h³ + 2/(R+h)².

So ∂_hG₁ − R^{−1}∂_RG₂ = −2/(Rh²), 2hG₂ − (R²−h²)∂_hG₂ = 2(R−h)/h + 2R(R²−h²)/h³, and (1.2) reads

(1.4) 𝔼|∇log ρ|² = 𝔼[2(R−h)/h + 2R|∇h|²/h³] − 2𝔼[⟨A∇h,∇h⟩/(R h²)].

For the second F: (R²−h²)G₁ = 1 + log h − (h/R)(1+log R). In the same way one gets the coefficient 1/(hR(R+h)) of ⟨AP,P⟩ and the scalar part log h − |P|²/h². [Check: with ℓ = log R one has ∂_h((R²−h²)G₁) = 1/h − (1+ℓ)/R, so −2hG₁ + (R²−h²)∂_hG₁ = (R−h(1+ℓ))/(hR), and G₂ = hG₁ − (R²−h²)∂_hG₁ = −hG₁ − (R−h(1+ℓ))/(hR); the rest is direct.] So

(1.5) 𝔼 log(h/ρ) = 𝔼|∇log h|² − 𝔼[⟨A∇h,∇h⟩/(hR(R+h))].

Both computations were repeated with a computer algebra system.

**1.2. The inequalities for smooth bodies.** As A ≥ 0, (1.5) gives the first inequality in (b). The second one is the first one for the polar body, because h_{K°} = 1/ρ_K and ρ_{K°} = 1/h_K.

(a) For a positive semidefinite matrix A, a number w ≥ 1/Ω > 0 and vectors P, W: w⟨AP,P⟩ ≥ 2⟨AP,W⟩ − w^{−1}⟨AW,W⟩ ≥ 2⟨AP,W⟩ − Ω⟨AW,W⟩. Use this with w = 1/(Rh²), P = ∇h, W = ∇Λ; here Rh² ≤ (max h)³, because R ≤ max ρ = max h. By (1.1), 𝔼⟨A∇h,∇Λ⟩ = ½𝔼⟨∇R²,∇Λ⟩ = −½𝔼[R²ΔΛ], and 𝔼⟨A∇Λ,∇Λ⟩ = 𝔼[h|∇Λ|² + ⟨∇²h,∇Λ⊗∇Λ⟩] = 𝔼[hQ_Λ]. Insert this into (1.4).

For Λ = 0: with t = |∇log h| = |∇h|/h one has R/h = (1+t²)^{1/2} ≤ 1+t²/2, so 2(R−h)/h ≤ t² and 2R|∇h|²/h³ = 2t²(1+t²)^{1/2} ≤ 2t²+t⁴.

**1.3. All convex bodies.** Let K_j → K in the Hausdorff metric, K_j of class C^∞₊. Then h_j → h and ρ_j → ρ uniformly. The functions h_j and 1/ρ_j are restrictions of convex functions on ℝ³; so ∇h_j → ∇h and ∇ρ_j → ∇ρ at almost every point, and the gradients are uniformly bounded. So all terms in (a) (with Ω = (max h_j)³ for K_j; this converges to (max h)³, and 𝔼[hQ_Λ] = 𝔼⟨A∇Λ,∇Λ⟩ ≥ 0, so Ω may be increased) and in (b) converge, by dominated convergence. ∎

**1.4. Sharpness.** Let K be the unit ball cut by the two planes ⟨x,±e⟩ = cos ε. For u at the distance s < ε from e one has h(u) = cos(ε−s), ρ(u) = cos ε/cos s, |∇log h| = tan(ε−s); outside of the two caps h = ρ = 1. So, up to the factor 1+O(ε²), 𝔼 log(h/ρ) is ∫₀^ε s(ε−s)·s ds = ε⁴/12, and 𝔼|∇log h|² is ∫₀^ε(ε−s)²s ds = ε⁴/12. The quotient tends to 1. For the second inequality take the polar bodies. ∎

*Remarks.* 1. For this body 𝔼|∇log ρ|² ~ ∫₀^εs²·s ds = ε⁴/4, so the constant 3 in (a) is sharp as well. 2. For small smooth perturbations of the ball the quotient in (b) is ½, not 1; the difference is the term with A. The last inequality in (a) with a suitable Λ uses a part of this term.

## 2. The equation, and the spectral side

Let K = −K satisfy h_K(u)|K∩u^⊥| = C, let (ρ²)₂ = 0, r = min ρ = min h, R₀ = max ρ = max h, ω = log(R₀/r) ≤ 0.00295. Let 𝖥f(u) be the mean of f over the great circle u^⊥; on harmonics of even degree k it is multiplication by λ_k = P_k(0): λ₂ = −1/2, λ₄ = 3/8, λ₆ = −5/16, λ₈ = 35/128, λ₁₀ = −63/256, and |λ_k| decreases. Put m_k = 2λ_k.

Let G = 1/h and X = ρ². As |K∩u^⊥| = π𝖥X(u), the equation is G = c𝖥X with c = π/C, that is G_k = cλ_kX_k. We scale K such that 𝔼G = 1; then c𝔼X = 1. All functions are even, and G₂ = X₂ = 0. Since 1/R₀ ≤ G ≤ 1/r and 𝔼G = 1, we have r ≤ 1 ≤ R₀, so r ≥ e^{−ω}, R₀ ≤ e^ω. Put

y_k = k(k+1)‖G_k‖², Y = Σ_{k≥4}y_k = 𝔼|∇G|² (k even).

With D_ψ = 𝔼|∇log h|² and D_φ = 𝔼|∇log ρ|² (φ = log ρ, ψ = log h) we get

(2.1) D_ψ = 𝔼|∇G|²/G² ≤ e^{2ω}Y, D_φ = 𝔼|∇X|²/(4X²) ≥ 𝔼|∇X|²/(4R₀⁴) = (4c²R₀⁴)^{−1}Σλ_k^{−2}y_k ≥ e^{−4ω}Σ_km_k^{−2}y_k,

because c^{−1} = 𝔼X ≥ r².

**Lemma 2.** −𝔼⟨∇ψ,∇φ⟩ ≥ Σ_km_k^{−1}y_k − ½(e^{3ω}−1)Σ_k(τm_k^{−2}+τ^{−1})y_k for every τ > 0.

*Proof.* ∇ψ = −∇G/G and ∇φ = ∇X/(2X), so −𝔼⟨∇ψ,∇φ⟩ = ½𝔼[⟨∇G,∇X⟩/(GX)]. If 1/(GX) is replaced by c, we get ½cΣk(k+1)𝔼[G_kX_k] = ½Σλ_k^{−1}y_k = Σm_k^{−1}y_k. Further 1/(cGX) = 𝔼X·h/ρ² lies between r³/R₀² ≥ e^{−3ω} and R₀³/r² ≤ e^{3ω}. So the error is at most ½c(e^{3ω}−1)(𝔼|∇G|²𝔼|∇X|²)^{1/2} = (e^{3ω}−1)(YΣm_k^{−2}y_k)^{1/2}. ∎

## 3. Two inequalities for e = 𝔼 log(h/ρ)

**Lemma 3** (all K). 2e ≥ (1−ω)D_φ − 𝔼⟨∇ψ,∇φ⟩.

*Proof.* g = 1/ρ = e^{−φ} is the restriction to S² of a convex function that is homogeneous of degree 1; so Δg+2g ≥ 0 as a measure, that is 2+|∇φ|²−Δφ ≥ 0. The Lipschitz function δ = ψ−φ satisfies 0 ≤ δ ≤ ω. Hence 0 ≤ 𝔼[δ(2+|∇φ|²)] + 𝔼⟨∇δ,∇φ⟩ ≤ 2e + ωD_φ + 𝔼⟨∇ψ,∇φ⟩ − D_φ. ∎

**Lemma 4** (all K). For β ≥ 0, Λ ∈ C^∞(S²) and κ = R₀³/(2+β),

D_φ + 2βe ≤ (1+2e^ω+2β)D_ψ + 𝔼[R²ΔΛ] + κ𝔼[hQ_Λ].

*Proof.* For smooth bodies add (1.4) and 2β times (1.5): the factor of −⟨AP,P⟩ is w = 2/(Rh²)+2β/(hR(R+h)) ≥ (2+β)/R₀³ = 1/κ, since R,h ≤ R₀. As in 1.2, −𝔼[w⟨AP,P⟩] ≤ −2𝔼⟨AP,∇Λ⟩+κ𝔼⟨A∇Λ,∇Λ⟩ = 𝔼[R²ΔΛ]+κ𝔼[hQ_Λ]. Finally 2(R−h)/h ≤ |∇ψ|² and 2R|∇h|²/h³ = 2(R/h)|∇ψ|² ≤ 2e^ω|∇ψ|². General bodies: approximation as in 1.3. ∎

## 4. Proofs of Proposition F′ and Theorem F

**4.1. The test function.** Let V = G₆, s = max|V|, f′ > 0, Λ = −f′V, so ΔΛ = 42f′V.

(i) *Size of V.* V(u) = cλ₆·13𝔼_v[X(v)P₆(⟨u,v⟩)]. As 𝔼P₆ = 0, X may be replaced by X minus the midpoint of its range, and c(R₀²−r²) ≤ (R₀²−r²)/r² = e^{2ω}−1. So s ≤ (5/16)·13·½(e^{2ω}−1)·∫₀¹|P₆| with ∫₀¹|P₆|dx = 0.23849….

(ii) R² = h²+|∇h|² and h² = G^{−2} = 3−2G+(G−1)²(1+2G)/G², where 0 < (1+2G)/G² = h²+2h ≤ 3e^{2ω}. Since 𝔼V = 0, 𝔼[GV] = ‖V‖² = y₆/42 and 𝔼(G−1)² ≤ Y/20, we get 𝔼[h²V] ≤ −2y₆/42 + 0.15e^{2ω}sY. Also ∇h = −h²∇G, so 𝔼[|∇h|²V] ≤ e^{4ω}sY. Hence

𝔼[R²ΔΛ] = 42f′𝔼[R²V] ≤ −2f′y₆ + 42f′s(0.15e^{2ω}+e^{4ω})Y.

(iii) 𝔼[hQ_V] = 𝔼[h|∇V|²] − 𝔼⟨∇h, ΔV∇V+∇²V∇V⟩. On every great circle V is a trigonometric polynomial of degree ≤ 6, so by Bernstein's inequality |∇²V| ≤ 36s (operator norm); |ΔV| ≤ 42s. So 𝔼[hQ_V] ≤ e^ωy₆ + 78s·e^{2ω}Y^{1/2}y₆^{1/2} ≤ e^ωy₆+78se^{2ω}Y.

**4.2. The final inequality.** By Lemma 4, Lemma 3, (2.1), Lemma 2 and 4.1, with κ ≤ e^{3ω}/(2+β):

Σ_{k≥4, even}F_ky_k ≤ 0, where

F_k = [(1+β(1−ω))e^{−4ω} − ½βτ(e^{3ω}−1)]m_k^{−2} + βm_k^{−1} − ½βτ^{−1}(e^{3ω}−1) − (1+2e^ω+2β)e^{2ω} − 42f′s(0.15e^{2ω}+e^{4ω}) − 78s f′²e^{5ω}/(2+β) + 1_{k=6}·(2f′ − f′²e^{4ω}/(2+β)).

(For ω = 0 this is (1+β)m_k^{−2}+βm_k^{−1}−3−2β, plus 2f′−f′²/(2+β) for k = 6.) Choose β = 2, f′ = 2.6, τ = 0.65. For ω = 0.00295 interval arithmetic gives

F₄ ≥ 0.10, F₆ ≥ 0.04, F₈ ≥ 5.7, F₁₀ ≥ 0.31.

F_k decreases in ω for fixed k (every term does; for the last term note f′²e^{4ω}), so these bounds hold for 0 ≤ ω ≤ 0.00295. For k ≥ 12 write μ = 1/|m_k| > μ₁₀ = 1/|m₁₀| = 2.03…: F_k ≥ aμ²−βμ−(the same constants as for k = 10), a > 2.9, and this increases in μ for μ > β/(2a); so F_k ≥ F₁₀ > 0.

Hence y_k = 0 for all k ≥ 4, G is constant, h is constant, and K is a ball. This proves Proposition F′. ∎

**4.3. Position.**

**Lemma 5.** Let B ⊂ K ⊂ (1+ε)B with ε = 10^{−3}. There is a symmetric matrix S with tr S = 0 and operator norm |S| ≤ s₀ = 9.72·10^{−4} such that ρ² of the body e^SK has no part of degree 2.

*Proof.* For a bounded function f let M[f] = 𝔼[f(θ)(θ⊗θ−⅓Id)]. This is a symmetric matrix with trace 0, M[1] = 0, and for even f M[f] = 0 iff f₂ = 0. Its operator norm is at most q·sup|f| with q = ∫₀¹|x²−⅓|dx = 4/(9√3).

Let |S| ≤ s₀ and write ⟨θ,e^{−2S}θ⟩ = 1−η. Then |η−2⟨θ,Sθ⟩| ≤ 2|S|²e^{2|S|} and |η| ≤ 2.01|S|, so ρ²_{e^SB}(θ) = 1/(1−η) = 1+2⟨θ,Sθ⟩+ζ with |ζ| ≤ 2|S|²e^{2|S|}+η²/(1−|η|) ≤ 6.1|S|². Further M[⟨θ,Sθ⟩] = (2/15)S. From ρ²_{e^SB} ≤ ρ²_{e^SK} ≤ (1+ε)²ρ²_{e^SB} we get ρ²_{e^SK} = ρ²_{e^SB}(1+ε′+ϑ) with ε′ = ε+ε²/2, |ϑ| ≤ ε′; and ρ²_{e^SB} ≤ e^{2s₀}. So

(1+ε′)^{−1}M[ρ²_{e^SK}] = (4/15)S + E(S), |E(S)| ≤ q(6.1s₀² + e^{2s₀}ε′),

and the continuous map S ↦ S − (15/4)(1+ε′)^{−1}M[ρ²_{e^SK}] = −(15/4)E(S) maps the ball {|S| ≤ s₀} of the space of symmetric matrices with trace 0 into itself, because (15/4)q(6.1s₀²+e^{2s₀}ε′) < 9.71·10^{−4} < s₀. By Brouwer's theorem it has a fixed point S, and M[ρ²_{e^SK}] = 0. ∎

*Proof of Theorem F.* The equation is invariant under linear maps (C changes); so we may assume 𝓔 = B. Take S from Lemma 5. The body K′ = e^SK is a solution, (ρ²_{K′})₂ = 0, and e^{−s₀}B ⊂ K′ ⊂ (1+ε)e^{s₀}B; so log(max ρ_{K′}/min ρ_{K′}) ≤ log(1+ε)+2s₀ < 0.00295. By Proposition F′ K′ is a ball. ∎

## 5. Remarks

1. *Where the constant comes from.* The numbers F₄, F₆, F₁₀ for ω = 0 are 1.00, 0.99, 1.32 (β = 2, f′ = 2.6). Most of the loss is the estimate of the cubic term 𝔼[|∇h|²V] by max|V|. In this term the harmonics of degree 4 have almost no self-interaction (𝔼[|∇G₄|²V] = −𝔼[G₄²V]), and those of degree k ≥ 12 have much room. A finer estimate should give a neighbourhood of several per cent, not more: the cubic terms are then of the same order as the quadratic ones.
2. *What Theorem E says about solutions.* A solution of Problem 5 satisfies 𝔼|∇log h|² ≥ 𝔼 log(h/ρ) ≥ log(4C/(3|K|)) ≥ 0 (C ≥ ¾|K| is Fei's inequality). [Second inequality: log(h/ρ) = log(C/π)−log 𝖥(ρ²)−log ρ, and 𝔼 log 𝖥(ρ²) ≤ log 𝔼ρ² ≤ ⅔log 𝔼ρ³, 𝔼 log ρ ≤ ⅓log 𝔼ρ³, |K| = (4π/3)𝔼ρ³.] In the classes of `NOTE_I.md`, Section 1, the opposite of the first inequality is what the numerics show.
3. *Linear comparison.* If h_K(u)|K∩u^⊥| ≤ C for all u, then g = 1/ρ_K satisfies g(v)+2𝖥g(v) ≥ 3(π/C)^{1/3} for all v ∈ S². [ρ(v)|K∩v^⊥| ≤ C means 𝖥(g^{−2})(v) ≤ (C/π)g(v); use x^{−2} ≥ 3a^{−2}−2a^{−3}x with a = (π/C)^{1/3}.] The set of all norms g with this property h_K|K∩u^⊥| ≤ C is convex, because it is given by the inequalities ⟨θ,v⟩·½∫_{v^⊥}g^{−2} ≤ C g(θ), θ, v ∈ S².

## 6. Checks

1. `code_A2/check_theorem_E.py` (output `.txt`): (1.4) and (1.5) by computer algebra from Lemma 1.
2. `code_A2/chk_ident.py`, `code_A2/chk_e.py`: Theorem E for the cube, octahedron, icosahedron, a box, random polytopes (also not symmetric), a ball with two caps [num]. The quotient 𝔼 log(h/ρ)/𝔼|∇log h|² is between 0.39 and 0.60 for polytopes with few vertices and 0.993 for the ball with caps; the quotient of the two sides of (a) with Λ = 0 is 0.99 for the ball with caps.
3. `code_A2/check_theorem_F.py`: the numbers F_k and the constants in Lemma 5 in interval arithmetic.
4. `code_A2/chk_chain.py` [num]: the inequalities (2.1), Lemma 2 and 4.1 together, for 300 random zonal functions X without a part of degree 2 (difference of the two sides minus ΣF_ky_k is ≥ 0); Lemmas 3 and 4 for five polytopes.

## 7. Steps that an auditor should attack

1. Lemma 1: signs and the smoothness of G₁ at R = h; the Jacobian hf/R³ in (1.3).
2. 1.3: convergence of all terms; the role of Ω.
3. Lemma 3: the sign of the measure 2+|∇φ|²−Δφ and the integration by parts with Lipschitz functions.
4. Lemma 2: the range of 1/(cGX).
5. 4.1 (ii): the exact remainder of x^{−2}; (iii): Bernstein's inequality on great circles.
6. Lemma 5: the constants.
